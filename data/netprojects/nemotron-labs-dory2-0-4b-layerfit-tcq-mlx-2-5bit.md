# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit es una cuantización de 2,5 bits por peso del modelo NVIDIA Nemotron-Labs Dory 2.0 4B, creada por NetProjects (Paris Michalas) para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un transformer "looped" de 4.000 millones de parámetros que ejecuta un bloque compartido de 24 capas entre una y cuatro veces por token, lo que permite intercambiar velocidad por precisión sin cargar un segundo checkpoint.

Esta build aplica la receta LayerFit con TCQ (trellis-coded quantization): codifica las matrices de pesos principales sobre un trellis a 2,5 bits por peso, manteniendo en 8 bits la maquinaria del bucle y dos proyecciones de puerta pequeñas, y en 3 bits los embeddings y la capa de salida. El resultado pesa 1,55 GB y alcanza un 81,2 % de coincidencia de siguiente token con el modelo bf16 frente al 74,4-76,0 % de una cuantización 3-bit plana, con un KL de 0,189 a 4 bucles. Es relevante porque permite ejecutar un modelo con razonamiento y tool calling en Macs con 8 GB de memoria unificada, eligiendo 1-4 bucles en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" con bloque compartido de 24 capas (16 capas recurrentes Gated DeltaProduct y 6 capas de atención), 1-4 bucles por token |
| Parametros totales | 4B (valor nominal del nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE); el bloque compartido se ejecuta 1-4 veces por token |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA en el modelo base |
| Tipos de cuantizacion | 2,5 bits TCQ (LayerFit) en matrices principales; 8 bits en maquinaria del bucle y dos proyecciones de puerta por capa recurrente; 3 bits en embeddings y capa de salida |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en la ficha de Hugging Face) |
| Formato de pesos | safetensors (MLX) más código personalizado `dory2_tcq.py` con el decodificador trellis |

## Arquitectura y entrenamiento

El modelo base Dory 2.0 4B de NVIDIA es un transformer de arquitectura looped: un juego único de 24 capas se aplica de una a cuatro veces a cada token, de modo que el número de bucles es un hiperparámetro de inferencia, no un peso distinto. Cada bucle pasa por 16 capas recurrentes Gated DeltaProduct y 6 capas de atención estándar. El mecanismo de bucle (acondicionamiento de bucle, entrada y salida del bucle, actualización de estado y adaptadores por capa) forma parte del checkpoint; en esta cuantización esos tensores se mantienen a 8 bits porque intervienen en cada pasada.

La cuantización LayerFit TCQ de NetProjects codifica las matrices principales a 2,5 bits por peso ponderando cuánto importa cada entrada sobre texto de muestra, y redondea cada peso teniendo en cuenta cómo lo usan realmente los bucles a 2 y 4 pasadas, ya que las capas del bloque compartido aprenden de todas las pasadas. Los tensores cuya forma no admite el formato trellis (dos proyecciones de puerta pequeñas por capa recurrente) se dejan a 8 bits. La receta completa está en `layerfit-recipe.json`. NVIDIA reporta para el modelo base que más bucles mejora el razonamiento y reduce el número de tokens generados, y que el modelo "piensa" antes de responder por defecto. No se dispone de detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (pensamiento antes de responder); se puede desactivar mediante argumentos de la plantilla de chat.
- Soporte de tool calling / function calling: el autor confirma que las llamadas a herramientas funcionan en esta build y que todas las builds de NetProjects respondieron correctamente a una llamada de herramienta de prueba.
- Ajuste del compromiso precisión/velocidad en tiempo de arranque o entre peticiones mediante `DORY2_LOOPS` (1-4 bucles), `n_recurrent_loops` o `model.set_loops()`.
- Contexto largo: NVIDIA validó contextos de hasta 256K tokens en el modelo base.
- Matemáticas: NVIDIA reporta 94,6 en AIME25 a 4 bucles; el autor indica que todas las builds de la tabla resolvieron una pregunta de matemáticas.
- Ingeniería de software: NVIDIA reporta 65,5 en SWE-bench Verified a 4 bucles.
- Capacidad multilingüe: no disponible (idiomas no especificados en la información).
- Despliegue como servidor compatible con la API de OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Asistente de razonamiento y matemáticas en local: usar la build con `DORY2_LOOPS=4` en un Mac para preguntas de matemáticas competitivas y problemas de múltiples pasos; el modelo base reporta 94,6 en AIME25 a 4 bucles y el modo de pensamiento viene activado por defecto.
- Agente de programación con tool calling: lanzar `mlx_lm.server` en modo compatible con OpenAI y conectar un cliente agéntico (edición de ficheros, ejecución de comandos) aprovechando el soporte de llamadas a herramientas y el rendimiento de SWE-bench Verified (65,5 a 4 bucles).
- Prototipado de aplicaciones de IA en Apple Silicon sin GPU dedicada: la build ocupa 1,55 GB en disco y 2,2 GB de pico de memoria a 2 bucles, por lo que cabe en Macs con 8 GB de memoria unificada y permite probar modelos de razonamiento en portátiles.
- Atención al cliente o chat multi-turno con contexto extenso: el modelo base valida hasta 256K tokens de contexto y la build soporta peticiones conversacionales; para conversaciones largas conviene usar 2-3 bucles y reconstruir la caché de prompt tras cambiar el número de bucles.
- Inferencia de baja latencia en servicios locales: con 103 tok/s a 2 bucles (M5 Max, 128 GB) y 1 bucle para máxima velocidad, es adecuado para servicios personales o de equipo con poca concurrencia donde importa más el coste cero de GPU que el throughput agregado.
- Evaluación comparativa de cuantizaciones: el modelo de bucles permite estudiar cómo afecta el número de pasadas a la calidad de una cuantización agresiva (la tabla del autor muestra métricas de coincidencia de siguiente token y KL a 2 y 4 bucles), útil para investigadores que analizan compresión de modelos.
- Generación de documentación o código en flujos CI de un equipo de desarrollo macOS: integrable como servidor OpenAI-compatible dentro de scripts o pipelines que corren en estaciones Apple Silicon sin acceso a GPUs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta build cuantizada en AIME25, SWE-bench Verified, MMLU, HumanEval o GSM8K. Las únicas métricas disponibles son las del autor sobre fidelidad frente al bf16 y velocidad en un MacBook Pro M5 Max (128 GB), medidas el 23 de diciembre de 2026 (coincidencia de siguiente token y KL sobre 8.192 posiciones de documentos y código no usados para crear las builds; velocidad para una petición de 128 tokens):

| Build | Tamano | Mismo siguiente token, 2 bucles | Mismo siguiente token, 4 bucles | KL, 2 bucles | KL, 4 bucles | Velocidad a 2 bucles | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3 % | 98,1 % | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada) | 3,41 GB | 96,3 % | 96,2 % | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1 % | 90,5 % | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit plana | 2,42 GB | 86,9 % | 87,3 % | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2 % | 84,9 % | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit | 1,91 GB | 79,7 % | 79,6 % | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit plana | 1,92 GB | 74,4 % | 76,0 % | 0,334 | 0,324 | – | – |
| **2,5-bit LayerFit TCQ (esta build)** | 1,55 GB | 80,7 % | 81,2 % | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2 % | 75,7 % | 0,350 | 0,344 | 107 tok/s | 2,0 GB |
| 2-bit plana | 1,43 GB | 37,4 % | 38,6 % | 2,417 | 2,351 | – | – |

Del modelo base, NVIDIA reporta 94,6 en AIME25 y 65,5 en SWE-bench Verified a 4 bucles; no se especifica el número de bucles al que corresponden más allá de indicar que con más bucles el rendimiento mejora.

## Requisitos de hardware

- Memoria: 2,2 GB de pico a 2 bucles según el autor (2,0 GB para la build de 2 bits; 2,4 GB para la de 3 bits TCQ). El tamaño del repositorio es de 1,6 GB.
- Hardware objetivo: Macs con Apple Silicon y memoria unificada; las mediciones del autor son de un MacBook Pro M5 Max (128 GB). No hay datos de rendimiento en otras GPUs.
- Cabe en equipos consumer Apple: con 2,2 GB de pico, encaja en Macs de 8 GB de memoria unificada.
- Opciones de despliegue: la librería `mlx-lm==0.32.2` con `--trust-remote-code`; línea de comandos con `mlx_lm.generate`; servidor compatible con OpenAI con `mlx_lm.server`; carga desde Python con `load(...)` y `model.set_loops(n)`.
- Latencia y throughput: 103 tok/s a 2 bucles en M5 Max (una petición de 128 tokens); 1 bucle es la opción más rápida y 3-4 bucles, las de mayor precisión. No hay datos de throughput con concurrencia.
- No compatible con vLLM, TGI, llama.cpp ni Ollama: el formato MLX y el decodificador trellis personalizado (`dory2_tcq.py`) exigen el runtime de MLX. El autor enlaza builds GGUF en la ficha de 6 bits, pero esta build no es GGUF.
- Número de bucles configurable con `DORY2_LOOPS` (CLI y servidor) o `n_recurrent_loops` (Python).

## Comparativa con modelos similares

| Build / modelo | Tamano | Mismo siguiente token (4 bucles) | KL (4 bucles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (2,5-bit LayerFit TCQ MLX) | 1,55 GB | 81,2 % | 0,189 | openmdw-1.1 | Hugging Face (NetProjects, MLX) |
| 3-bit LayerFit TCQ MLX (NetProjects) | 1,75 GB | 84,9 % | 0,112 | openmdw-1.1 | Hugging Face |
| 3-bit LayerFit MLX (NetProjects) | 1,91 GB | 79,6 % | 0,266 | openmdw-1.1 | Hugging Face |
| 3-bit plana (mismo tamano) | 1,92 GB | 76,0 % | 0,324 | según base | Usada como referencia por el autor |
| 2-bit LayerFit TCQ MLX (NetProjects) | 1,36 GB | 75,7 % | 0,344 | openmdw-1.1 | Hugging Face |
| NVIDIA Dory2.0-4B BF16 (base) | No disponible en la información | Referencia | 0 | openmdw-1.1 | Hugging Face |

Frente a alternativas externas de 4B en Apple Silicon (por ejemplo, modelos 4B de otras familias): no disponible, porque la información proporcionada solo cubre las builds de NetProjects y el modelo base.

## Limitaciones y advertencias

- Es una cuantización de 2,5 bits: la coincidencia de siguiente token con el bf16 es del 80,7-81,2 % y el KL es de 0,189-0,192, de modo que la calidad es claramente inferior al modelo original; el propio autor recomienda la build de 6 bits (3,41 GB) como opción de referencia y sitúa el 3-bit LayerFit TCQ (1,75 GB) por encima de esta.
- Requiere `--trust-remote-code` y ejecuta código incluido en el repositorio (`dory2_tcq.py`, decodificador trellis y arquitectura MLX): hay que auditar o aceptar ese código antes de usarlo en producción.
- Dependencia del ecosistema MLX: no hay ruta oficial a vLLM, llama.cpp, TGI u Ollama; el rendimiento solo está medido en Apple Silicon (M5 Max).
- Licencia openmdw-1.1, etiquetada como "other" en Hugging Face: las condiciones completas están en el enlace de la licencia y deben revisarse antes de uso comercial; no se dispone de un resumen de restricciones en la información.
- Idiomas soportados no especificados: no se puede asumir calidad multilingüe fuera de la documentación de NVIDIA.
- Riesgo de alucinación estándar en modelos de 4B y mayor al cuantizar agresivamente; el modo de pensamiento incrementa el número de tokens generados y el coste por petición.
- Cambiar el número de bucles entre peticiones exige iniciar una nueva caché de prompt.
- Proyecto de terceros no afiliado a NVIDIA; LayerFit es una marca de NetProjects. Los resultados del modelo base (AIME25, SWE-bench) corresponden a NVIDIA y no están verificados en esta build cuantizada.
- No se han verificado el recuento de parámetros ni la integridad de los pesos más allá de lo indicado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Build de referencia de 6 bits (incluye enlaces a bf16 y GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
