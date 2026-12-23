# rcsb/foldmatch-esm-codes

## Resumen

FoldMatch ESM3 residue codes es un conjunto de artefactos de codificación de residuos proteicos publicados por RCSB PDB para su herramienta FoldMatch, un motor de búsqueda y alineamiento de secuencias y estructuras proteicas. El repositorio contiene dos sistemas de códigos (`esm-codes-v1` y `esm-codes-s8`) derivados de embeddings de ESM3, el modelo de lenguaje de proteínas de EvolutionaryScale. No es un modelo generativo al uso, sino un par de encoders entrenados que transforman cada residuo de una secuencia proteica en un código binario de 8 bytes (o una representación fp16 de 64 dimensiones para la consulta), de modo que el alineamiento Smith-Waterman sobre esos códigos reproduzca correspondencias estructurales calculadas con US-align.

El sistema `esm-codes-v1` opera sobre embeddings de ESM3 solo-secuencia (`esm3_sm_open_v1`) y se usa en `fm-search query sequences --scoring esm-codes` para calcular E-values calibrados, como alternativa a BLOSUM62. El sistema `esm-codes-s8` opera sobre embeddings condicionados por estructura y se usa en `fm-search query structure --scoring structure` para puntuar TM-scores. La relevancia actual reside en que sustituye una matriz de sustitución genérica (BLOSUM62) por una similitud aprendida que reproduce correspondencias estructurales reales, con calibración estadística de E-values y verificación de integridad por sha256.

El tamaño del repositorio es de 0,1 GB, con licencia MIT, y los archivos están diseñados para ser descargados por FoldMatch en una revisión fijada. No está pensado para uso fuera de FoldMatch: la cadena exacta de precisión (fp16, fp32 sin TF32, sin autocast) forma parte del método.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders MLP (1534 -> 1024 -> 64 con skip lineal) sobre embeddings de ESM3 (`esm3_sm_open_v1`), con alineamiento Smith-Waterman posterior |
| Parametros totales | 3.471.360 (encoders `f_q` y `f_t` combinados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del límite de ESM3; los códigos se generan por residuo) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en fp32; la consulta se codifica en fp16) |
| Idiomas soportados | no disponible (dominio proteico, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`esm_codes_v1_encoders.pt`, `weights_only=True`), NumPy (`esm_codes_v1_scoring.npz`), JSON (`bundle.json`) |

## Arquitectura y entrenamiento

El pipeline parte de ESM3 `esm3_sm_open_v1` en modo solo-secuencia, ejecutado a través de `rcsb/rcsb-esm` en el commit `636acb420daf674df37ab0220f56061a5de2f169`. Se extrae el tap `per_residue_embedding` (salida del último bloque antes del LayerNorm final), con filas 1..L tras eliminar BOS y EOS, de forma `[L, 1536]`. Las secuencias se normalizan previamente (se eliminan espacios ASCII, se pasan letras ASCII a mayúsculas y se rechazan caracteres no ASCII).

Sobre ese embedding se aplica una transformación de blanqueado (`zcw50_clean`, sin folding): conversión a fp16, selección de 1534 dimensiones (se excluyen las dimensiones 1361 y 1489), resta de un offset fp32 y multiplicación por una matriz `M` fp32 de `[1534, 1534]`. Después, dos encoders `f_q` (consulta) y `f_t` (objetivo) con arquitectura `lin(x) + fc2(GELU_exact(fc1(x)))`, de 1534 a 1024 a 64 con skip lineal, en fp32 sin TF32, sin autocast y sin dropout. El código objetivo se obtiene binarizando `f_t(xw)_k >= 0` y empaquetando con `numpy.packbits` MSB-first en `uint8[L, 8]`, decodificado como `2*bit - 1`. La consulta se guarda como `fp16(f_q(xw))` de forma `[L, 64]`.

El scoring (setting D) calcula similitud coseno entre la consulta y los códigos decodificados mediante GEMM fp32 por par, aplica z-scores por fila y columna (desviación poblacional; filas o columnas con std < 1e-6 contribuyen 0) y ejecuta Smith-Waterman sobre `z - 1.0` con gap open 5.0 y extend 0.5 (DP id `fmsw/1`). El score final es `S = S_f - S_r`, donde `S_r` alinea la similitud con filas invertidas. Los E-values se calibran con `S' = S - Q90(query)` (cuantil 0.9 sobre un panel fijo de 1.000 secuencias UniRef50) y `ln E = lnK(m) + ln m + ln N - lambda(m) S'`, con lambda y lnK lineales en ln m entre seis bins de longitud y clampados fuera de ellos. La versión de calibración es `foldmatch-evalue-M8_s0-D_fmr-pnlU50s1000-M3t999-v1`.

Los encoders (modelo de investigación L2m_B8_s0, epoch 7) se entrenaron sobre embeddings de ESM3 solo-secuencia de dominios CATH para reproducir correspondencias de residuos de US-align, con entropía cruzada sobre objetivos US-align filtrados por distancia, destilación de la similitud ESM3 blanqueada en precisión completa y un término de margen Smith-Waterman. El pool de entrenamiento excluye cada dominio de evaluación y su superfamilia; el checkpoint y el setting de Smith-Waterman se eligieron solo con pares de desarrollo. El F1 de Smith-Waterman frente a US-align en el setting distribuido es 0,640 en pares CATH relacionados de validación, 0,266 en pares remotos de validación y 0,262 en pares remotos de test.

## Capacidades

- Codificación de residuos proteicos a partir de embeddings de ESM3 solo-secuencia (`esm-codes-v1`) y condicionados por estructura (`esm-codes-s8`).
- Alineamiento Smith-Waterman sobre similitud de códigos con z-scores por fila y columna, en sustitución de BLOSUM62.
- Cálculo de E-values calibrados mediante regresión lineal por bins de longitud sobre un panel UniRef50 de 1.000 secuencias.
- Puntuación de TM-scores en búsqueda por estructura con `esm-codes-s8`.
- Integración con FoldMatch: construcción de códigos por residuo junto a la base de datos de secuencias (`fm-search build sequences --residue-codes`) y scoring de candidatos de Stage 1 (`fm-search query sequences --scoring esm-codes`).
- Verificación de integridad por sha256 de todos los archivos (`SHA256SUMS`, `bundle.json`).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es un componente de scoring bioinformático, no un LLM.

## Casos de uso

- Búsqueda de homólogos remotos en bases de datos proteicas: FoldMatch usa los códigos `esm-codes-v1` para puntuar los candidatos de Stage 1 con E-values calibrados, lo que permite detectar relaciones lejanas que BLOSUM62 puntúa peor, a coste de un almacenamiento de 8 bytes por residuo.
- Anotación funcional de proteínas sin estructura conocida: al operar sobre embeddings de ESM3 solo-secuencia, el sistema puede asignar una consulta a dominios CATH o UniRef50 anotados sin necesidad de PDB experimental, usando el alineamiento Smith-Waterman sobre códigos.
- Búsqueda por estructura con TM-score: `esm-codes-s8` puntúa consultas estructurales en `fm-search query structure --scoring structure`, útil para comparar modelos predichos (por ejemplo, AlphaFold) contra el PDB.
- Integración en pipelines de bioinformática reproducibles: los archivos se descargan en una revisión fijada y se validan por sha256, lo que permite fijar versiones de calibración (`foldmatch-evalue-M8_s0-D_fmr-pnlU50s1000-M3t999-v1`) en flujos de análisis con trazabilidad.
- Evaluación comparativa de matrices de sustitución: investigadores que quieran contrastar BLOSUM62 frente a una similitud aprendida que reproduce correspondencias US-align pueden usar el setting D y la calibración publicada como referencia reproducible.
- Construcción de índices de búsqueda a escala: la codificación de 8 bytes por residuo y 64 dimensiones fp16 por residuo de consulta reduce el coste de almacenamiento y de GEMM fp32 por par, adecuado para bases de datos grandes tipo UniRef50.
- Selección de checkpoints y settings en desarrollo de métodos de alineamiento: el repositorio documenta la partición de entrenamiento (exclusión de dominios de evaluación y superfamilias) y los F1 por conjunto, útil como base para experimentos de destilación estructural.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 Smith-Waterman vs US-align, pares CATH relacionados (validación) | 0,640 |
| F1 Smith-Waterman vs US-align, pares remotos (validación) | 0,266 |
| F1 Smith-Waterman vs US-align, pares remotos (test) | 0,262 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es un LLM y no aplica esa batería.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los encoders suman 3.471.360 parámetros (unos 13,9 MB en fp32), pero el coste dominante es la pasada de ESM3 `esm3_sm_open_v1` para generar los embeddings, cuyo requisito de VRAM no se detalla en el repositorio.
- GPU recomendadas: no disponible; el método exige fp32 sin TF32 y sin autocast, por lo que se recomienda hardware con soporte fp32 completo, pero el repositorio no especifica modelos concretos.
- Cabe en GPU consumer: no disponible como dato explícito; el tamaño de los encoders es pequeño, pero el requisito real depende de ESM3.
- Opciones de despliegue: integración vía FoldMatch (`fm-search build sequences --residue-codes`, `fm-search query sequences --scoring esm-codes`, `fm-search query structure --scoring structure`); no se documentan servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI, que no aplican a este componente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoldMatch ESM3 residue codes (`esm-codes-v1`) | 3.471.360 (encoders) | no disponible | F1 0,640 / 0,266 / 0,262 vs US-align | MIT | Hugging Face (rcsb/foldmatch-esm-codes) |
| BLOSUM62 (matriz de sustitución clásica) | 0 (matriz 20x20) | no aplica | no disponible en esta ficha | dominio público / uso libre | ampliamente distribuida |
| ESM3 `esm3_sm_open_v1` (modelo base) | no disponible | no disponible | no disponible en esta ficha | no disponible en la información proporcionada | EvolutionaryScale/esm3-sm-open-v1 |

La comparativa con otros sistemas de códigos de residuos aprendidos (por ejemplo, variantes de embeddings proteicos para alineamiento) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los archivos no están pensados para usarse fuera de FoldMatch: la cadena exacta de precisión (fp16, fp32 sin TF32, sin autocast, sin dropout) forma parte del método y su alteración invalida la calibración.
- El rendimiento en pares remotos es bajo (F1 0,266 en validación, 0,262 en test), por lo que la detección de homología lejana debe interpretarse con cautela.
- Los E-values dependen de la versión de calibración fijada (`foldmatch-evalue-M8_s0-D_fmr-pnlU50s1000-M3t999-v1`) y del panel UniRef50 de 1.000 secuencias; cambiar el panel o los bins de longitud invalida los valores.
- La normalización de secuencias rechaza caracteres no ASCII y elimina espacios, lo que puede afectar a entradas con anotaciones o formatos no estándar.
- El entrenamiento excluye dominios de evaluación y superfamilias, pero no se documentan sesgos específicos del dataset CATH ni riesgos de alucinación (no es un modelo generativo).
- Licencia MIT: permite uso comercial con atribución, pero el modelo base ESM3 subyacente tiene su propia licencia, no detallada en esta información.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un componente recién publicado y poco validado por la comunidad.
- No se documentan idiomas ni capacidades fuera del dominio proteico; no debe emplearse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/rcsb/foldmatch-esm-codes
- Repositorio FoldMatch: https://github.com/rcsb/foldmatch
- ESM3 `esm3_sm_open_v1` (EvolutionaryScale): https://huggingface.co/EvolutionaryScale/esm3-sm-open-v1
- Dependencia `rcsb/rcsb-esm` (commit fijado): https://github.com/rcsb/rcsb-esm/tree/636acb420daf674df37ab0220f56061a5de2f169
