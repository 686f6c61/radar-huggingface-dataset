# rcsb/foldmatch-esm-codes

## Resumen

FoldMatch ESM3 residue codes es un conjunto de artefactos auxiliares publicado por RCSB (Research Collaboratory for Structural Bioinformatics) para su herramienta de búsqueda de proteínas FoldMatch. No es un modelo generativo al uso, sino un par de codificadores (encoders) que transforman los embeddings de ESM3 en códigos binarios compactos de 8 bytes por residuo, diseñados para sustituir a BLOSUM62 en la fase de scoring de alineamientos de secuencias. El repositorio alberga dos sistemas independientes: `esm-codes-v1`, orientado a alineamientos basados solo en secuencia, y `esm-codes-s8`, condicionado por estructura.

El sistema `esm-codes-v1` parte de ESM3 `esm3_sm_open_v1` (un transformer de proteínas con embeddings de 1536 dimensiones) y aplica una cadena de precisión fija: transformación lineal whitening en fp16/fp32, dos encoders de 1534→1024→64 con skip lineal y 3.471.360 parámetros en total, cuantización a bits por signo y empaquetado MSB-first en `uint8[L, 8]`. El scoring se realiza mediante Smith-Waterman sobre similitud coseno normalizada por filas y columnas, con penalizaciones de gap open 5.0 y extend 0.5, y produce E-values calibrados contra un panel de 1.000 secuencias UniRef50.

La relevancia actual del repositorio es acotada pero técnica: documenta un método de alineamiento sensible a estructura remota (F1 de 0.640 en pares CATH relacionados, 0.266 en remotos de validación) y fija revisiones con hashes sha256 para reproducibilidad. Está pensado exclusivamente para su uso dentro de FoldMatch, no como modelo independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoders MLP (1534→1024→64) sobre embeddings de ESM3 `esm3_sm_open_v1` (transformer de proteínas) |
| Parámetros totales | 3.471.360 (encoders); ESM3 subyacente no cuantificado en la información |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de ESM3 y de la longitud de la secuencia proteica) |
| Tipos de cuantización | Códigos binarios de 8 bytes por residuo (signo de 64 bits); query en fp16; transform en fp32 sin TF32 ni autocast |
| Idiomas soportados | No aplica (modelo de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, `weights_only=True`), `.npz` (NumPy, `allow_pickle=False`), `bundle.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El sistema no es un transformer monolítico sino una cadena de transformación sobre las representaciones internas de ESM3. Se toma el `per_residue_embedding` de la salida del último bloque antes del LayerNorm final (filas 1..L, sin BOS ni EOS, matriz `[L, 1536]`). A continuación se aplica una transformación whitening (`zcw50_clean`) que descarta las dimensiones 1361 y 1489, dejando 1534 dimensiones, y proyecta mediante una matriz `M` de 1534×1534 con offset asociado. Sobre esa representación actúan dos encoders independientes `f_q` (query) y `f_t` (target), cada uno con estructura `lin(x) + fc2(GELU_exact(fc1(x)))` y skip lineal, en fp32 estricto. El target se binariza por signo y se empaqueta en `uint8[L, 8]`; la query se mantiene en fp16 con 64 dimensiones.

El entrenamiento se realizó sobre embeddings de dominios CATH (modelo de investigación L2m_B8_s0, época 7), con el objetivo de reproducir correspondencias de residuos obtenidas por US-align. La función de pérdida combina entropía cruzada sobre objetivos US-align filtrados por distancia, destilación desde la similitud ESM3 blanqueada en precisión completa y un término de margen de Smith-Waterman. El pool de entrenamiento excluye todos los dominios de evaluación y sus superfamilias; el checkpoint y la configuración de Smith-Waterman se seleccionaron solo sobre pares de desarrollo. La calibración de E-values se fija con la versión `foldmatch-evalue-M8_s0-D_fmr-pnlU50s1000-M3t999-v1`, usando regresión lineal de λ y lnK sobre ln m en seis bins de longitud, con clamp fuera de ellos.

## Capacidades

- Cálculo de códigos de residuos a partir de embeddings ESM3 solo-secuencia (`esm-codes-v1`) y condicionados por estructura (`esm-codes-s8`).
- Alineamiento local Smith-Waterman sobre similitud coseno normalizada por filas y columnas, con score diferencial `S = S_f - S_r`.
- Producción de E-values calibrados contra panel UniRef50 de 1.000 secuencias.
- Scoring de candidatos de Stage-1 en FoldMatch (`--scoring esm-codes`).
- Alternativa a BLOSUM62 para alineamientos sensibles a estructura remota.
- No soporta tool calling, agentes, multilingüismo ni generación de texto: es un componente de scoring.

## Casos de uso

- Búsqueda de homólogos remotos en bases de datos proteicas: el sistema sustituye a BLOSUM62 en la fase de scoring de FoldMatch, permitiendo detectar relaciones estructurales que las matrices de sustitución clásicas no capturan (F1 de 0.266 en pares remotos de validación).
- Anotación funcional de proteínas sin estructura experimental: al usar solo secuencia como entrada, se puede aplicar a genomas recién secuenciados para inferir plegamientos similares a dominios CATH conocidos.
- Construcción de bases de datos de códigos de residuos: `fm-search build sequences --residue-codes` genera los códigos de 8 bytes por residuo junto a la base de secuencias, reutilizando el mismo pase de ESM3 que calcula los embeddings de cadena.
- Búsqueda estructural con `esm-codes-s8`: para consultas con estructura resuelta, el sistema condicionado por estructura produce TM-scores frente a la base de datos, útil en pipelines de cribado estructural.
- Reproducibilidad de pipelines bioinformáticos: los hashes sha256 y las revisiones fijas permiten reconstruir exactamente el scoring en entornos de producción o revisión por pares.
- Evaluación comparativa de métodos de alineamiento: el repositorio expone la configuración de Smith-Waterman y la calibración, lo que facilita la comparación con BLOSUM62 u otros esquemas en estudios metodológicos.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| F1 Smith-Waterman vs US-align, pares CATH relacionados (validación) | 0.640 |
| F1 Smith-Waterman vs US-align, pares remotos (validación) | 0.266 |
| F1 Smith-Waterman vs US-align, pares remotos (test) | 0.262 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje natural.

## Requisitos de hardware

- VRAM estimada: los encoders suman 3.471.360 parámetros (aprox. 14 MB en fp32), pero el coste real lo domina ESM3 `esm3_sm_open_v1`, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; ESM3 pequeño abierto suele ejecutarse en GPUs de consumo, pero no se confirma en la model card.
- Cabe en GPU de consumo: probablemente sí para los encoders; para ESM3 depende del tamaño del modelo, no especificado.
- Opciones de despliegue: uso vía FoldMatch (`fm-search build sequences --residue-codes`, `fm-search query sequences --scoring esm-codes`, `fm-search query structure --scoring structure`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoldMatch ESM3 residue codes | Encoders de scoring sobre ESM3 | 3,47 M (encoders) | No aplica | MIT | Hugging Face (rcsb/foldmatch-esm-codes) |
| BLOSUM62 | Matriz de sustitución clásica | No aplica | No aplica | Dominio público | Ampliamente distribuida |
| ESM3 `esm3_sm_open_v1` | Transformer de proteínas | No disponible | No disponible | No disponible en la información | Hugging Face (EvolutionaryScale/esm3-sm-open-v1) |

No se dispone de datos de rendimiento comparativo directo entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Los archivos no están pensados para usarse fuera de FoldMatch: la cadena exacta de precisión (fp16/fp32, sin TF32, sin autocast) forma parte del método y alterarla invalida los resultados.
- El sistema depende de una revisión concreta de ESM3 (`rcsb/rcsb-esm@636acb42...`) y de un blob de pesos con sha256 específico; cambios en ESM3 rompen la reproducibilidad.
- El rendimiento en pares remotos es modesto (F1 0.262–0.266), lo que limita su uso en escenarios de homología lejana sin validación adicional.
- No es un modelo generativo ni de lenguaje: no admite tool calling, agentes, ni capacidades multilingües.
- Riesgo de sesgo derivado del conjunto de entrenamiento CATH y del panel UniRef50, que pueden no representar familias proteicas poco estudiadas.
- La calibración de E-values está limitada a longitudes dentro de los seis bins definidos; fuera de ellos se aplica clamp, lo que puede degradar la precisión de los E-values.
- Aunque la licencia es MIT, el uso comercial debe verificar la licencia de ESM3 subyacente, no detallada en la información.

## Enlaces

- Hugging Face: https://huggingface.co/rcsb/foldmatch-esm-codes
- Repositorio FoldMatch: https://github.com/rcsb/foldmatch
- ESM3 `esm3_sm_open_v1` (EvolutionaryScale): https://huggingface.co/EvolutionaryScale/esm3-sm-open-v1
- Repositorio `rcsb/rcsb-esm` (revisión fijada): https://github.com/rcsb/rcsb-esm
