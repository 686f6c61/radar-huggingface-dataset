# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text

## Resumen

Muse Glimmer 1.5 30B LayerFit TCQ MLX 2bit text es una compilación cuantizada a 2 bits del modelo dense Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects el 21 de diciembre de 2026. El objetivo es ejecutar un modelo de 30.000 millones de parámetros en Macs con Apple Silicon de 16 GB de memoria unificada, algo imposible con el peso original en BF16. La cuantización emplea TCQ (trellis-coded quantization), una técnica que codifica los pesos de forma conjunta en lugar de uno a uno, más un ajuste por capas llamado LayerFit, para acercar el resultado al modelo de precisión completa.

El modelo base es un transformer dense de 30B orientado a código y tareas de agente, con contexto anunciado de 1.000.000 de tokens y esfuerzo de razonamiento ajustable. Esta variante "text" elimina el codificador de visión del repositorio original: conserva el decodificador y las capacidades de texto y tool calling, pero no procesa imágenes sin un complemento externo. El repositorio pesa 7,5 GB y se ejecuta en mlx-lm (0.32.2 probado) y en oMLX, ambos con Trust Remote Code activado.

Su relevancia es la combinación de tamaño y requisitos: deja el modelo base al alcance de portátiles Mac de 16 GB con una pérdida medida del 16,5% en coincidencia de siguiente token respecto al BF16 y un KL de 0,260 sobre las respuestas propias del modelo. No es una cuantización sin pérdida, pero el autor la sitúa como la opción más ligera de su familia de builds MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense (modelo base Muse-Glimmer-1.5-30B; cuantización TCQ + LayerFit por capas) |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado por el autor del repositorio) |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 1.000.000 de tokens según la model card del build; no verificado en este repositorio |
| Tipos de cuantizacion | MLX 2 bits con TCQ (trellis-coded quantization); pesos safetensors cuantizados con código personalizado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx; requiere `trust_remote_code=True` y código personalizado para el decodificador) |

Datos adicionales del repositorio: 7,5 GB de descarga, pico de memoria medido de 9,1 GB con un prompt de 4.096 tokens en mlx-lm sobre un MacBook Pro M5 Max de 128 GB. El pico de 10,6 GB corresponde a la variante 2-bit TCQ completa con visión.

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un transformer dense de 30.000 millones de parámetros desarrollado por Meta, diseñado para programación y flujos de agente. La model card cita esfuerzo de razonamiento ajustable y una ventana de contexto de 1M de tokens. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

Esta compilación concreta no reentrena nada: cuantiza el modelo base a 2 bits con TCQ y aplica LayerFit, un esquema de asignación de precisión por capas. Según el autor, TCQ codifica los pesos de forma conjunta y no individual, lo que reduce el error de reconstrucción a bajos bits. Los datos de calidad se midieron comparando con la versión BF16 de Meta ejecutada en MLX: coincidencia del 83,5% en el siguiente token sobre 5.142 tokens de respuestas propias del modelo y del 76,6% sobre 13.845 posiciones de documentos ajenos al proceso de cuantización; KL de 0,260 y 0,322 respectivamente, y 187/200 aciertos en GSM8K (200 preguntas, decodificación greed y respuesta directa sin razonamiento privado). El repositorio incluye el decodificador y excluye el codificador de visión, por lo que pesa 1,7 GB menos que la variante 2-bit TCQ completa (9,2 GB) con prestaciones de texto idénticas.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (composición exacta no disponible).
- Razonamiento ajustable mediante el parámetro `reasoning_effort`; la chat template emite etiquetas think y devuelve razonamiento y respuesta juntos.
- Tool calling y function calling, con peticiones de llamadas a herramientas verificadas en mlx-lm según el autor.
- Tareas de código (generación y análisis), con pruebas de prompts de código reportadas en mlx-lm.
- Aritmética y matemáticas: 187/200 en GSM8K en esta compilación, frente a 194/200 del BF16.
- Flujos de agente con múltiples pasos, aprovechando el contexto largo del modelo base.
- No incluye visión: la variante "text" omite el codificador de imagen y requiere un complemento opcional (MLX-VLM) para procesar imágenes.
- No disponible: soporte de audio, reconocimiento de voz u otras modalidades.

## Casos de uso

- Asistente de código local en un Mac portátil: empezar directamente desde `load()` de mlx-lm para generar o explicar código sin conexión a un servicio externo, con un pico de memoria de 9,1 GB compatible con Macs de 16 GB.
- Integración de tool calling en scripts de desarrollo: la chat template del modelo emite llamadas a funciones en el texto de salida y la prueba de prompts de tool call en mlx-lm confirma esta capacidad, util para automatizar tareas como consultas a APIs o acceso a ficheros.
- Agente multi-paso para tareas administrativas: procesos que encadenen varias herramientas con contexto largo dentro de la ventana del modelo base, siempre que la latencia sea aceptable con pesos a 2 bits.
- Resolución de problemas de matemáticas escolares: GSM8K con 187/200 aciertos es un punto de partida razonable para un tutor local que explique pasos, recordando que la calidad cae respecto al BF16 (194/200).
- Exploración de cuantización para investigadores: el repositorio actúa como referencia de un esquema TCQ en MLX y permite comparar la línea de builds del autor (del 2-bit al 8-bit) frente al BF16 con métricas de KL y coincidencia de token.
- Chat offline en equipos Apple Silicon sin GPU dedicada: es la alternativa de Meta-adquirida para entornos donde no hay NVIDIA o AMD y el modelo base no cabe en memoria.
- No apto para casos que requieran análisis de imagen: el codificador de visión fue eliminado del repositorio; para vision existe la variante 2-bit TCQ completa u otras builds de la familia.

## Benchmarks y rendimiento

El autor publica datos medidos el 21 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB), comparando esta compilación (idéntica a la 2-bit LayerFit TCQ en calidad) con otras builds de la familia y el BF16 de Meta. No hay benchmarks independientes de MMLU, HumanEval ni similares en la información disponible.

| Build | Tamaño | Coincidencia token, respuestas propias | Coincidencia token, documentos | KL respuestas propias | KL documentos | GSM8K (200) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| Meta BF16 (referencia) | No disponible | 100% | 100% | 0 | 0 | 194/200 (según build INT4) | No disponible |
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5% | 85,6% | 0,066 | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0% | 81,3% | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,260 | 0,322 | 187/200 | 10,6 GB |
| **2-bit LayerFit TCQ text only (este build)** | **7,5 GB** | **83,5%** | **76,6%** | **0,260** | **0,322** | **187/200** | **9,1 GB** |

La fila de BF16 no incluye cifras de coincidencia ni de memoria en la información suministrada; el dato de GSM8K del BF16 (194/200) se toma de la comparativa que el autor incluye para la build INT4 de Meta. Los valores de GSM8K se obtuvieron con decodificación greed y respuesta directa, sin razonamiento privado.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (ARM64 con Metal). La model card indica que no se ejecuta en tarjetas NVIDIA ni AMD, ni en LM Studio, Ollama o llama.cpp.
- Memoria: 9,1 GB de pico para esta build en mlx-lm con un prompt de 4.096 tokens; 10,6 GB para la variante 2-bit TCQ completa con visión. Cabe en Macs de 16 GB dejando margen para el sistema y otras aplicaciones, según el autor.
- GPU: Apple Silicon. Los datos del autor provienen de un MacBook Pro M5 Max (128 GB); no hay cifras publicadas para otros chips (M1-M4, Ultra).
- Latencia y throughput: no disponibles en la información suministrada.
- Despliegue: mlx-lm 0.32.2 (`--trust-remote-code`) y oMLX (Trust Remote Code activado). Para NVIDIA/AMD o llama.cpp hay builds GGUF separadas.
- Ejemplo de carga: `load("netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text", trust_remote_code=True)` con `mlx-lm`, pasando `reasoning_effort` en la chat template.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Calidad de referencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (2-bit LayerFit TCQ text only) | 30B dense, 2 bits | 1M (según model card) | Apache 2.0 | 83,5% coincidencia token; KL 0,260; GSM8K 187/200 | MLX, Apple Silicon, 7,5 GB |
| 2-bit LayerFit TCQ (completo, con visión) | 30B dense, 2 bits | 1M | Apache 2.0 | Las mismas cifras que este build | MLX, Apple Silicon, 9,2 GB |
| 4-bit LayerFit TCQ | 30B dense, 4 bits | 1M | Apache 2.0 | 96,0% coincidencia; KL 0,019; GSM8K 194/200 | MLX, Apple Silicon, 16,2 GB |
| 3-bit LayerFit (estándar) | 30B dense, 3 bits | 1M | Apache 2.0 | 88,2% coincidencia; KL 0,137; GSM8K 195/200 | MLX, apps MLX genéricas, 13,9 GB |
| Meta Muse-Glimmer-1.5-30B BF16 | 30B dense | 1M | No disponible | Referencia | Peso original completo |

No se han encontrado en la información suministrada modelos de terceros comparables (mismo tamaño y tarea) con los que contrastar cifras.

## Limitaciones y advertencias

- Cuantización agresiva: a 2 bits se pierde un 16,5% de coincidencia de siguiente token frente al BF16 y se degrada GSM8K de 194/200 a 187/200. Es esperable mayor tasa de alucinación y errores en tareas que dependen de precisión numérica o de razonamiento largo.
- Sin visión: este repositorio elimina el codificador de imagen; cualquier caso de uso multimodal requiere la build completa u otra variante.
- Plataforma cerrada: no funciona en NVIDIA, AMD, LM Studio, Ollama ni llama.cpp. Para esos entornos hay que usar las builds GGUF del mismo autor.
- Requiere ejecución de código remoto: el decodificador viene en el repositorio con código personalizado, por lo que hay que pasar `trust_remote_code=True`; conviene auditar el código antes de producción.
- Contexto de 1M no verificado: es un dato heredado de la model card del modelo base; el repositorio no documenta pruebas con prompts de longitud extrema y la memoria pico crece con el contexto.
- Idiomas no especificados: la model card no detalla la cobertura multilingüe; no asumir buen rendimiento fuera de inglés sin validar.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir con los términos del modelo base de Meta y verificar que no existan restricciones adicionales de la model card original.
- El recuento de parámetros no está verificado por el autor del repositorio y los datos de rendimiento provienen de un único equipo (M5 Max, 128 GB); el comportamiento en chips más lentos o con menos memoria puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GGUF para NVIDIA/AMD/llama.cpp/Ollama: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Build 8-bit MLX: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ (completa): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2.5-bit LayerFit TCQ text only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Explicación técnica de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
