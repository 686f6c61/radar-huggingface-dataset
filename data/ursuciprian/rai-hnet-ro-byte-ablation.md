# ursuciprian/rai-hnet-ro-byte-ablation

## Resumen

`rai-hnet-ro-byte-ablation` es un conjunto de seis checkpoints experimentales de modelos de lenguaje base en rumano, publicados por el usuario `ursuciprian`, que comparan una arquitectura H-Net sin tokenizador (procesamiento directo de bytes UTF-8 con `vocab=256`) frente a una línea base con tokenizador BPE de 64.000 entradas. El objetivo es la reproducibilidad local del troceado dinámico de bytes descrito en el artículo arXiv:2507.07955 y la comparación en métricas de bits por byte (bpb) sobre 200 pasajes rumanos reservados, no la puesta en producción.

Todos los checkpoints se entrenaron desde inicialización aleatoria exclusivamente sobre Wikipedia en rumano depurada (`rowiki-20251229`, CC BY-SA 4.0), con aproximadamente 444,0 millones de bytes UTF-8, sin ajuste supervisado ni alineación conversacional. El tronco común es un transformer de 12 capas y dimensión 768 con GQA completo, SwiGLU y QK-Norm; la variante BPE suma una tabla de embeddings BPE de 49,15 millones de parámetros y alcanza 124,5 millones de parámetros totales, mientras que las variantes H-Net sustituyen esa tabla por cuatro capas causales `GatedShortConv` de entrada y cuatro de salida, reduciendo el total un 28,0 % hasta 89,6 millones.

Su relevancia es metodológica: el repositorio publica hashes SHA-256 verificados, métricas exactas en bytes y el código de entrenamiento y evaluación en Apache 2.0, lo que permite auditar el compromiso entre eficiencia de parámetros y calidad de modelado del byte en un idioma morfológicamente rico como el rumano. La model card advierte explícitamente de que el estado de revisión es "unreviewed" y de que los pesos no son aptos para producción ni para preguntas y respuestas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (12 capas, 768 dimensiones, Full-GQA, SwiGLU, QK-Norm); las variantes H-Net añaden 4+4 capas causales `GatedShortConv` a nivel de byte |
| Parametros totales | 89,6 M (`hnet_dynamic`, 89.644.032); 89,3 M (`hnet_space` y `hnet_pool`, 89.349.120); 124,5 M (`bpe64k_shortconv`, 124.497.152) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada (pesos publicados en precisión completa en safetensors) |
| Idiomas soportados | Rumano (`ro`) |
| Licencia | CC BY-SA 4.0 en los pesos; Apache 2.0 en el codigo de entrenamiento y evaluacion |
| Formato de pesos | safetensors (6 ficheros en el repositorio; tamano total del repo 2,4 GB) |

## Arquitectura y entrenamiento

El tronco de razonamiento es idéntico en las cuatro variantes: 12 capas de 768 dimensiones con atención GQA completa, activación SwiGLU y QK-Norm, con 75,5 millones de parámetros. La rama con tokenizador (`bpe64k_shortconv`) emplea `bpe-64k-ro70` con vocabulario de 64.000 entradas y tabla de embeddings atada de 49,15 millones de parámetros (64.000 x 768), más capas `GatedShortConv`. Las ramas sin tokenizador (`hnet_dynamic`, `hnet_space`, `hnet_pool`) eliminan la tabla BPE y operan sobre bytes UTF-8 crudos con vocabulario de 256 símbolos, incorporando 4+4 capas `GatedShortConv` causales (14,0 millones de parámetros). Las tres políticas de troceado difieren en cómo se agrupan los bytes: dinámica, por espacios y por pooling.

El entrenamiento se realizó desde inicialización aleatoria sobre Wikipedia en rumano depurada (`rowiki-20251229`) durante unos 444,0 millones de bytes UTF-8, sin SFT ni alineación de chat, sin RLHF ni DPO. Se entrenaron dos semillas (42 y 43) para `hnet_dynamic` y `bpe64k_shortconv`, y una semilla (42) para `hnet_space` y `hnet_pool`. El código de entrenamiento (`overnight/hnet_byte_ablation.py`) está disponible en el repositorio `ursuciprian/rai-lab` bajo Apache 2.0, si bien la propia model card indica que no ha sido auditado de forma independiente por un revisor humano.

## Capacidades

- Modelado de lenguaje base en rumano a nivel de byte: predicción de la siguiente unidad de byte en el repertorio de 256 símbolos, sin tokenizador externo.
- Inspección del troceado dinámico de bytes aprendido y de los límites de chunk sobre texto rumano.
- Experimentación reproducible con métricas exactas en bytes (bpb, BPIC, tasa de cortes a mitad de secuencia UTF-8).
- Evaluación comparativa de sensibilidad ante tipografía legada con cedilla (`ş/ţ`) frente a caracteres con coma (`ș/ț`) y ante errores tipográficos aleatorios del 5 % de caracteres.
- Generación de bytes mediante la utilidad local de `overnight/hnet_byte_ablation.py`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multipaso, visión ni audio.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingüe limitada al rumano (`ro`); no es un modelo instructivo ni conversacional.

## Casos de uso

- Investigación sobre tokenizadores sin dependencia de vocabulario: el modelo permite medir directamente la degradación en bits por byte al sustituir un tokenizador BPE de 64.000 entradas por bytes UTF-8 crudos, con métricas publicadas sobre 200 pasajes reservados.
- Análisis de robustez ante normalización de texto legado: las variantes H-Net puntúan las secuencias de bytes sin normalizar, a diferencia de `bpe-64k-ro70`, que reescribe cedillas en 198 de 200 pasajes de prueba; el modelo sirve para cuantificar ese efecto de normalización.
- Evaluación de políticas de troceado: comparar `hnet_dynamic`, `hnet_space` y `hnet_pool` sobre el mismo corpus rumano para seleccionar la política que minimiza cortes a mitad de secuencia UTF-8 (0,000 % para `hnet_space` frente a 4,916 % para `hnet_pool`) o que reduce el bpb.
- Investigación de morfología rumana: el modelado a nivel de byte evita los segmentos fragmentados típicos del BPE en una lengua con flexión intensa, y permite estudiar qué patrones internos de palabra aprenden las capas `GatedShortConv`.
- Reproducción local en CPU o Apple Silicon: los tres checkpoints H-Net no requieren tokenizador externo y pueden inspeccionarse en CPU, MPS o CUDA con el script de `rai-lab`, lo que facilita la replicación de resultados en equipos sin GPU de datacenter.
- Aprendizaje y docencia sobre arquitecturas híbridas conv-attention: con 89,6 millones de parámetros y pesos de ~358 MB por checkpoint, el modelo es utilizable como ejemplo ejecutable de H-Net byte-level con verificación SHA-256 por fichero.
- Auditoría de artefactos de preentrenamiento: los seis checkpoints cuentan con hash SHA-256 publicado y tamaño de fichero exacto, lo que permite trazar experimentos reproducibles en un entorno de laboratorio.

## Benchmarks y rendimiento

Métricas en bits por byte (bpb) y cortes a mitad de secuencia UTF-8 sobre 200 pasajes rumanos reservados, según la model card:

| Variante | Tokenizador | Parametros | Semillas | BPIC (B/chunk) | bpb rumano limpio | bpb ASCII plano | bpb cedilla `ş/ţ` | bpb 5% errores de caracter | Cortes a mitad de UTF-8 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bpe64k_shortconv` | `bpe-64k-ro70` (vocab=64000) | 124,5 M | 2 | 3,63 | 0,9942 ± 0,0037 | 1,4405 | 0,9942* | 1,1681 | 0,575 % |
| `hnet_dynamic` | ninguno (bytes UTF-8, vocab=256) | 89,6 M | 2 | 5,29 | 1,1671 ± 0,0197 | 1,5619 | 1,7269 | 1,3135 | 1,749 % ± 0,519 % |
| `hnet_space` | ninguno (bytes UTF-8, vocab=256) | 89,3 M | 1 | 6,69 | 1,1563 | 1,5443 | 1,7045 | 1,3038 | 0,000 % |
| `hnet_pool` | ninguno (bytes UTF-8, vocab=256) | 89,3 M | 1 | 5,99 | 1,2246 | 1,7035 | 1,7946 | 1,3698 | 4,916 % |

*Nota de la model card: `bpe-64k-ro70` normaliza internamente las cedillas legadas (`ş/ţ -> ș/ț`) en 198 de los 200 pasajes de la prueba de cedilla (`norm_drift_count = 198/200`), mientras que las variantes H-Net puntúan la secuencia de bytes sin normalizar. La igualdad de longitud de bytes de origen (391.002 B) no implica texto procesado idéntico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors): alrededor de 360 MB por checkpoint H-Net (89,3–89,6 M de parámetros) y alrededor de 500 MB por checkpoint BPE (124,5 M de parámetros), más estado de activaciones y caché, muy inferior a 1 GB en todos los casos.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de memoria libre es suficiente; no se requiere A100, H100 ni RTX 4090 para la inferencia de estos tamaños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo GTX 1060 6 GB, RTX 3060, RTX 4090) y también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la model card documenta explícitamente ejecución en CPU, Apple Silicon MPS y CUDA mediante `overnight/hnet_byte_ablation.py` del repositorio `ursuciprian/rai-lab`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y los pesos publicados son safetensors en precisión completa, no GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Verificación de integridad: los seis ficheros tienen SHA-256 publicado; el de mayor tamano es `bpe64k_shortconv_s42_best.safetensors` con 497.998.168 B.

## Comparativa con modelos similares

| Modelo | Arquitectura / tokenizador | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| `rai-hnet-ro-byte-ablation` (`hnet_dynamic`) | Transformer 12L x 768d + H-Net byte-level, sin tokenizador | 89,6 M | no disponible | bpb 1,1671 ± 0,0197 en rumano limpio; 1,7269 en cedilla | CC BY-SA 4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face, 0 descargas, 0 likes, sin revisar |
| `rai-hnet-ro-byte-ablation` (`bpe64k_shortconv`) | Transformer 12L x 768d + `GatedShortConv`, BPE 64k | 124,5 M | no disponible | bpb 0,9942 ± 0,0037 en rumano limpio; 1,4405 en ASCII plano | CC BY-SA 4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face, 0 descargas, 0 likes, sin revisar |
| Otros modelos en rumano de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de terceros para comparar en la información proporcionada; la única comparación cuantitativa disponible es la interna entre las cuatro variantes del propio repositorio.

## Limitaciones y advertencias

- Estado de revisión "unreviewed": el código de entrenamiento (`overnight/hnet_byte_ablation.py`) no ha sido auditado por un revisor humano independiente.
- Modelos exclusivamente base, entrenados desde inicialización aleatoria sobre unos 444,0 millones de bytes UTF-8, sin SFT ni alineación de chat; no son aptos para preguntas y respuestas factuales ni para producción.
- Riesgo elevado de alucinación y de texto incoherente fuera del dominio de Wikipedia en rumano; la model card lo declara explícitamente.
- Idiomas: solo rumano (`ro`), según la etiqueta de idioma del repositorio.
- Longitud de contexto: no disponible; no debe asumirse una ventana larga.
- Desventaja de la variante sin tokenizador en calidad: `hnet_dynamic` obtiene bpb 1,1671 frente a 0,9942 de `bpe64k_shortconv` en rumano limpio, con un 28,0 % menos de parámetros, y empeora de forma marcada en cedilla (1,7269 frente a 0,9942, aunque esta última cifra no es directamente comparable por la normalización interna del tokenizador BPE).
- La variante `hnet_pool` produce un 4,916 % de cortes a mitad de secuencia UTF-8, lo que puede degradar la reconstrucción exacta de bytes en generación.
- `hnet_space` y `hnet_pool` se entrenaron con una sola semilla (42), por lo que no hay estimación de varianza; `hnet_dynamic` y `bpe64k_shortconv` usan dos semillas.
- La licencia CC BY-SA 4.0 de los pesos impone atribución y compartir-igual: los derivados deben distribuirse bajo la misma licencia, lo que condiciona cualquier uso comercial o de producto derivado.
- Los pesos derivan de Wikipedia en rumano (`rowiki-20251229`), por lo que heredan sus sesgos de cobertura, sesgo geográfico y sesgo editorial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay señales de comunidad ni de mantenimiento; el último commit de pesos es del 2026-12-30.
- No hay artefactos GGUF ni recetas de cuantización publicadas, de modo que el despliegue con llama.cpp u Ollama requeriría conversión manual no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ursuciprian/rai-hnet-ro-byte-ablation
- Repositorio de código (Apache 2.0): https://github.com/ursuciprian/rai-lab
- Informe completo de la ablación: https://github.com/ursuciprian/rai-lab/blob/main/results/hnet_exact_v2/HNET_BYTE_ABLATION_REPORT.md
- Espacio de leaderboard interactivo: https://huggingface.co/spaces/ursuciprian/rai-eval-sec-leaderboard
- Artículo de referencia sobre H-Net: https://arxiv.org/abs/2507.07955
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
