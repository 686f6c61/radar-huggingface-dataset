# netprojects/Qwen-Concept-27B-MLX-8bit

## Resumen

Qwen-Concept-27B-MLX-8bit es una conversión a formato MLX, cuantizada a 8 bits, del modelo Qwen Concept 27B publicado por ConceptCountry. El modelo original parte de Qwen3.8-27B (Alibaba Cloud) y aplica una edición en el espacio de pesos sobre nueve proyecciones `mlp.down_proj` (capas 32 a 48) para que el modelo llegue a la respuesta con menos tokens de razonamiento. Esta build, publicada por NetProjects (Internet Projects Ltd), empaqueta el modelo para ejecutarse en Apple Silicon mediante `mlx-lm` (texto) y `mlx-vlm` (texto e imagen).

La arquitectura subyacente es un transformer denso de 27.356.728.560 parámetros (unos 27,36 mil millones) con torre de visión en bf16 y pesos del lenguaje cuantizados en 8 bits afines con grupo de 64. El repositorio ocupa 29,5 GB. La licencia es Apache-2.0, heredada del modelo original y de Qwen3.8-27B.

Su relevancia práctica es doble: por un lado, ofrece capacidades de visión-lenguaje y razonamiento sobre hardware de consumo Apple; por otro, la edición de pesos reduce de forma medible el consumo de tokens de pensamiento (hasta un 31% menos en pruebas del autor) manteniendo la precisión, lo que abarata y acelera inferencias con modo thinking activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con torre de vision; edicion de pesos en 9 `mlp.down_proj` |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afines (affine, group 64) en el LM; torre de vision en bf16. Existen builds de 4, 6 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo es una edición del checkpoint Qwen3.8-27B (revision `4c96373`, pesos bf16). La intervención de Concept Country modifica exclusivamente nueve tensores `mlp.down_proj` (capas 32, 34, 36, 38, 40, 42, 44, 46 y 48), con un cambio de norma de entre el 0,4% y el 0,6% en cada uno. Según la verificación del autor de la conversión, 842 de los 851 tensores del modelo de lenguaje son idénticos al original y exactamente nueve difieren, coincidiendo con el `EDIT_SPEC.json` incluido. No se ha reentrenado el modelo: se trata de una programación en el espacio de pesos (weight-space programming), no de un fine-tuning con datos nuevos.

La conversión a MLX cuantiza el modelo de lenguaje a 8 bits (afín, grupo 64) y conserva la torre de visión en bf16. La fidelidad respecto al build bf16 MLX se mide como porcentaje de "mismo siguiente token" sobre 12 prompts (thinking activado y desactivado, 96 tokens teacher-forced cada uno): el build de 8 bits alcanza el 99,0%, el de 6 bits el 98,6% y el de 4 bits el 95,3%. El paquete incluye además el `EDIT_SPEC.json` y el `NOTICE` con la atribución a Concept Country y Alibaba Cloud.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think), con recomendación de temperatura 1.0, top-p 0.95 y top-k 20.
- Razonamiento matemático y resolución de problemas de nivel alto (MATH-500 nivel 5 en las pruebas del autor).
- Comprensión de imagen y texto (pipeline `image-text-to-text`): descripción de escenas y preguntas sobre imágenes mediante `mlx-vlm`.
- Inferencia en Apple Silicon mediante `mlx-lm` y `mlx-vlm`, con servidores compatibles con la API de OpenAI (`mlx_lm.server` y `mlx_vlm.server`).
- Integración con LM Studio (etiqueta declarada en la model card).
- Reducción del consumo de tokens de pensamiento respecto al modelo base, manteniendo o mejorando la precisión en las pruebas publicadas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingüe concreta: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matemático asistido en local: el modelo resuelve problemas de competición con modo thinking y, gracias a la edición de pesos, finaliza el razonamiento dentro de límites de tokens ajustados con más frecuencia (83% frente a 58% del modelo base en las pruebas del autor), lo que lo hace adecuado para entornos con presupuesto de tokens fijo.
- Análisis de documentos e imágenes en un Mac: con `mlx-vlm` se pueden enviar capturas, fotografías o diagramas junto a una pregunta y obtener descripciones o respuestas en local, sin enviar datos a la nube.
- Prototipado de asistentes conversacionales en Apple Silicon: los servidores `mlx_lm.server` y `mlx_vlm.server` exponen una API compatible con OpenAI, lo que permite conectar el modelo a aplicaciones existentes sin cambiar el código cliente.
- Evaluación de investigación sobre edición de pesos: el paquete incluye `EDIT_SPEC.json` y la verificación tensor a tensor, lo que facilita reproducir y auditar el efecto de la edición sobre el comportamiento de razonamiento.
- Automatización de tareas de razonamiento con latencia reducida: la menor media de tokens de pensamiento (1.202 frente a 1.746 en 4 bits) y el menor tiempo de ejecución (12 min frente a 19 min en el mismo conjunto) lo hacen útil en pipelines por lotes donde el coste por consulta importa.
- Despliegue de visión-lenguaje en estaciones de trabajo con memoria unificada: con 29,5 GB de pesos, un Mac con 64 GB o más puede mantener el modelo en memoria y atender consultas multimodales sin GPU dedicada.
- Docencia y demostraciones offline: al ejecutarse íntegramente en local con licencia Apache-2.0, sirve para talleres y demostraciones sin dependencia de servicios externos.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (MATH-500 nivel 5, thinking activado, decodificación greedy, MacBook Pro M5 Max de 128 GB, 10 de noviembre de 2026, 40 problemas, límite de 3.072 tokens, ambos modelos en 4 bits):

| Metrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (31% menos) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Finaliza el pensamiento dentro del límite | 58% | 83% |
| Respuesta final correcta | 55% | 73% |
| Tiempo de la ejecucion | 19 min | 12 min |

Subconjunto de los primeros 16 problemas con límite de 2.048 tokens, media de tokens de pensamiento: Qwen3.8-27B 4-bit 1.178; Qwen Concept 4-bit 876; 6-bit 801; 8-bit 909. Concept Country declara entre un 27% y un 54% menos de tokens de pensamiento en sus propios benchmarks a Q8. La puntuación se basa en coincidencia exacta del resultado encajado; la mayor parte de la diferencia de precisión proviene de finalizar dentro del límite con más frecuencia.

Fidelidad de cuantización (mismo siguiente token que el build bf16 MLX, 12 prompts, 96 tokens teacher-forced): 8-bit 99,0%; 6-bit 98,6%; 4-bit 95,3%.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 29,5 GB para el build de 8 bits; 22,8 GB para el de 6 bits; 16,1 GB para el de 4 bits; 54,7 GB para el bf16.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor reporta pruebas en un MacBook Pro M5 Max de 128 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por esta build, que depende de MLX; para esas GPU habría que usar el modelo original en otro formato.
- Cabe en GPU de consumo Apple: sí, en equipos con al menos 32 GB de memoria unificada para el build de 4 bits y 64 GB o más para el de 8 bits, dejando margen para el contexto y la torre de visión.
- Opciones de despliegue: `mlx-lm` (texto), `mlx-vlm` (texto e imagen), `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI, y LM Studio. Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: no disponible de forma agregada; en el benchmark del autor, 40 problemas de matemáticas con límite de 3.072 tokens se completaron en 12 minutos en un M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen-Concept-27B-MLX-8bit | ~27,36 B | no disponible | MLX 8-bit, Apple Silicon | Apache-2.0 | 99,0% mismo siguiente token que bf16; 29,5 GB |
| netprojects/Qwen-Concept-27B-MLX-6bit | ~27,36 B | no disponible | MLX 6-bit, Apple Silicon | Apache-2.0 | 98,6% mismo siguiente token; 22,8 GB; recomendado por el autor |
| netprojects/Qwen-Concept-27B-MLX-4bit | ~27,36 B | no disponible | MLX 4-bit, Apple Silicon | Apache-2.0 | 95,3% mismo siguiente token; 16,1 GB |
| mlx-community/Qwen3.8-27B-4bit | ~27,36 B | no disponible | MLX 4-bit, Apple Silicon | Apache-2.0 | Modelo base sin edicion; 1.746 tokens de pensamiento de media y 55% de acierto en la prueba del autor |

No se dispone de datos de benchmarks estandarizados que permitan comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- La edición de pesos altera el comportamiento de razonamiento; los resultados de precisión publicados proceden de un conjunto reducido (40 problemas de MATH-500 nivel 5) y no garantizan el mismo efecto en otras tareas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de calibración para esta build.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Longitud de contexto: no disponible; el límite efectivo puede verse reducido por la memoria disponible en el equipo.
- La cuantización a 8 bits introduce una divergencia del 1,0% en el siguiente token respecto al bf16; en tareas sensibles a la precisión exacta conviene considerar el build de 6 bits (98,6%) o el bf16.
- Dependencia exclusiva de MLX y Apple Silicon: no es desplegable en CUDA, ROCm ni CPU x86 sin reconvertir el modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el `NOTICE` exige mantener la atribución a Concept Country y Alibaba Cloud; el autor de la conversión no está afiliado a ninguna de las dos.
- El repositorio tiene pocas descargas (124) y ningún "like" en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Paper de programación en el espacio de pesos: https://concept.country/research/weight-space-programming
- Build de 6 bits (recomendado por el autor): https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-bf16
- Modelo base sin edición en MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Publicador de la conversión: https://netprojects.com
