# rarevector/gemma-4-31B-it-VectorCut-GGUF

## Resumen

gemma-4-31B-it-VectorCut-GGUF es una cuantización GGUF del checkpoint BF16 gemma-4-31B-it-VectorCut-BF16, publicado por Rare Vector Labs (usuario rarevector en Hugging Face). Se trata de una variante quirúrgica del modelo Gemma 4 31B instruct de Google, en la que se han eliminado los disparadores de rechazo (refusals) sin recurrir a fine-tuning, mezcla de pesos ni datos sintéticos, preservando el resto de la red bit a bit. El resultado es un modelo multimodal image-text-to-text de 30.697 millones de parámetros, con ventana de contexto de 256K tokens y capacidad de visión mediante un proyector mmproj independiente.

La relevancia de esta ficha radica en su enfoque de modificación: el autor documenta mediante checksums SHA-256 por tensor que 1.089 de 1.188 tensores (incluidos los 356 tensores de visión y la totalidad de las capas de atención) permanecen idénticos al modelo original. Solo se han ajustado 99 tensores gated-MLP correspondientes a 33 "interruptores de rechazo". Esto lo diferencia de las builds abliterated convencionales, que suelen degradar razonamiento, visión o velocidad.

La release incluye tres cuantizaciones iMatrix (Q8_0, Q6_K_L y Q4_K_L), el proyector de visión mmproj, el fichero de calibración imatrix y variantes MLX para Apple Silicon. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, con soporte declarado de más de 35 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con proyector de visión separado (mmproj) y modo thinking integrado |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Q8_0, Q6_K_L, Q4_K_L (GGUF iMatrix); variantes MLX 8-bit, 6-bit y 4-bit en repos separados |
| Idiomas soportados | Más de 35 idiomas declarados (en, de, fr, es, it, pt, nl, pl, ru, uk, cs, sv, da, fi, no, tr, ar, he, hi, bn, ta, te, ur, vi, th, id, ms, zh, ja, ko, el, ro, hu, bg, fa, sw, tl); preentrenado en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj separado e imatrix de calibración); BF16 en el repo maestro; MLX en repos específicos |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B instruct, un transformer denso de aproximadamente 31.000 millones de parámetros con capacidad multimodal (image-text-to-text) y modo thinking integrado. La ventana de contexto es de 256K tokens. La visión se implementa mediante un proyector independiente (mmproj) que se carga junto con la cuantización elegida en llama.cpp, LM Studio o KoboldCpp. La variante MLX incluye además una cabeza draft de Multi-Token Prediction (MTP) fusionada y visión en BF16 sin cuantizar.

El proceso de modificación de VectorCut no emplea fine-tuning, datos sintéticos ni merges de pesos. Según la model card, se intervino únicamente sobre 33 interruptores de rechazo (99 tensores gated-MLP) y se verificó mediante checksum SHA-256 por tensor que el resto de la red, incluidos los 356 tensores de visión y todas las capas de atención, permanecía bit a bit idéntico al original antes de la cuantización. La cuantización GGUF se calibró con iMatrix. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset original de Gemma 4, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 256K tokens.
- Razonamiento profundo mediante modo thinking integrado (etiquetas think).
- Capacidades matemáticas y de instrucción, con preservación documentada en tareas como GSM8K y IFEval.
- Comprensión de imágenes mediante el proyector mmproj (pipeline image-text-to-text).
- Soporte multilingüe declarado en más de 35 idiomas.
- Escritura creativa, worldbuilding y brainstorming, uno de los ejes que el autor destaca como preservado.
- Uso en herramientas compatibles con llama.cpp: llama.cpp, LM Studio, Ollama, KoboldCpp.
- Variantes MLX para Apple Silicon con MTP y visión BF16 incluidas.
- No se documenta en la información disponible soporte explícito de tool calling o function calling, ni capacidades de audio.

## Casos de uso

- Escritura creativa y ficción larga: la ventana de 256K tokens permite mantener continuidad narrativa en novelas o guiones extensos, y el autor subraya que la modificación no degrada la "voz" creativa del modelo.
- Análisis de documentos extensos con imágenes: al combinar contexto de 256K y proyector de visión, se pueden procesar informes, contratos o papers con figuras y tablas en una sola pasada.
- Asistentes locales en estaciones de trabajo: con la cuantización Q4_K_L cabe en GPUs de 24 GB de VRAM, lo que permite desplegar un modelo de 31B en hardware de consumo mediante llama.cpp u Ollama.
- Procesamiento multilingüe: con más de 35 idiomas declarados, es adecuado para traducción, resumen o atención al cliente en entornos con usuarios de múltiples lenguas.
- Investigación sobre alineación y refusals: el checksum por tensor y la documentación del proceso de ablación quirúrgica lo convierten en un caso de estudio reproducible para estudiar cómo se comporta un modelo sin disparadores de rechazo pero con el resto de la red intacta.
- Generación de código y matemáticas asistidas: la preservación medida en GSM8K (96,66% frente a 96,74% del baseline 8-bit) sugiere que el modelo mantiene su capacidad de razonamiento aritmético para tareas de análisis o generación de código.
- Despliegue en Apple Silicon: las variantes MLX 8/6/4-bit con MTP y visión BF16 permiten ejecutar el modelo en Macs con memoria unificada, útil para prototipado local.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la build 8-bit oQ8e-mtp derivada del mismo checkpoint maestro BF16, medidos con lm_eval v0.4.13 a temperature=0.0 sobre 1.860 muestras totales. La tabla de la model card aparece truncada en la información disponible, por lo que solo se recogen las filas completas.

| Tarea | Metrica | VectorCut 8-bit (oQ8e-mtp) | Baseline 8-bit estandar | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot (n=1.319) | exact_match, strict-match | 96,66% | 96,74% | -0,08 pp |

El autor indica además que la mayor diferencia frente al baseline 8-bit sin modificar es de 0,12 pp y que hay tres empates exactos en IFEval, pero no se proporcionan en la información disponible las cifras completas de IFEval ni del resto de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_L es la opción compacta pensada para GPUs de 24 GB de VRAM o configuraciones con menos memoria; Q6_K_L y Q8_0 requieren más VRAM (el repo completo pesa 78,4 GB, aunque cada fichero individual es menor).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, Q4_K_L encaja en RTX 4090 (24 GB), mientras que Q8_0 requiere GPUs de mayor memoria (A100 40/80 GB, H100, o configuraciones multi-GPU).
- Cabe en GPU de consumo: sí, la cuantización Q4_K_L está diseñada para GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (con flag --mmproj para visión), LM Studio, Ollama, KoboldCpp; variantes MLX para Apple Silicon con oMLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos comparables. Se indica a continuación la comparación estructural con las variantes de la propia familia y con el modelo base, que es lo único documentado.

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-31B-it-VectorCut-GGUF (esta ficha) | ~31B | 256K | Si (mmproj) | Apache 2.0 | GGUF |
| gemma-4-31B-it-VectorCut-BF16 (maestro) | ~31B | 256K | Si (visual.* intacto) | Apache 2.0 | BF16 |
| gemma-4-31B-it-VectorCut-MLX-8/6/4-bit | ~31B | 256K | Si (BF16 + MTP) | Apache 2.0 | MLX |
| Gemma 4 31B it original (referencia) | ~31B | 256K | Si | Apache 2.0 | safetensors/BF16 |

No se han publicado en la información disponible comparativas con modelos de otros autores (por ejemplo, otras familias de 30B multimodales); ese dato figura como no disponible.

## Limitaciones y advertencias

- Al tratarse de una build con los rechazos eliminados quirúrgicamente, el modelo puede producir contenido que el Gemma 4 original rechazaría; el despliegue en producción exige filtros y políticas de moderación propios.
- El autor afirma preservar la inteligencia, pero la validación publicada se limita a un subconjunto de benchmarks (GSM8K completo, IFEval parcialmente descrito); no hay evaluación independiente disponible.
- Riesgo de alucinación inherente a los modelos de 31B, no cuantificado en la información disponible.
- La tabla de benchmarks de la model card aparece truncada en la información proporcionada, por lo que no se pueden verificar todas las cifras declaradas.
- El modelo es una cuantización: Q4_K_L y Q6_K_L introducen pérdida de precisión respecto al BF16, aunque el autor afirma que la calibración iMatrix la minimiza.
- La licencia Apache 2.0 se declara en el repo, pero conviene verificar los términos del modelo Gemma 4 original de Google antes de uso comercial, ya que la model card no detalla la cadena completa de licencias del modelo base.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso; su uso en pipelines de agentes requeriría validación propia.
- El repo tiene 0 likes y 1.143 descargas en el momento de la consulta, lo que indica una adopción todavía limitada y poca validación por parte de la comunidad.
- La fecha de creación del repo (2026-11-27) y la referencia a "Gemma 4" deben contrastarse con la disponibilidad real del modelo base en el momento de la lectura.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rarevector/gemma-4-31B-it-VectorCut-GGUF
- Checkpoint maestro BF16: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-BF16
- Variante MLX 8-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-4bit
- Perfil del autor: https://huggingface.co/RareVector
- Apoyo al proyecto: https://ko-fi.com/rarevector
