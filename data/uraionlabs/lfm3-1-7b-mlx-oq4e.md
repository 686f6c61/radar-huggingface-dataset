# UraionLabs/LFM3-1.7B-MLX-oQ4e

## Resumen

LFM3-1.7B-MLX-oQ4e es una cuantización de 4 bits del modelo LiquidAI/LFM3-1.7B, publicada por Uraion Labs para ejecución nativa en Apple Silicon mediante MLX. El modelo base lo desarrolla Liquid AI y emplea una arquitectura tri-híbrida (`Lfm3ForCausalLM`) que combina convoluciones cortas con puerta (gated short convolutions), atención de ventana deslizante y atención global, pensada para agentes locales, tool calling y salidas estructuradas con un contexto de 262.144 tokens.

La relevancia de esta ficha está en su enfoque de despliegue: con 1,73 mil millones de parámetros y un archivo de pesos de 1,04 GB, el modelo cabe holgadamente en cualquier Mac con Apple Silicon (M1 a M5) y ofrece velocidades de decodificación del orden de 200 tokens por segundo en un M5 Pro según las mediciones del autor. La cuantización oQ4e aplica precisión mixta (4/5/6/8 bits según capa) guiada por análisis de sensibilidad, con un tamaño efectivo de ~4,80 bits por peso.

No es un modelo nuevo desde cero, sino una distribución empaquetada: el trabajo de Uraion Labs es la cuantización, el empaquetado en safetensors MLX y la validación de runtime con oMLX y mlx-vlm. El modelo base conserva la licencia LFM Open v1.0, que conviene revisar antes de un uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` (`lfm3`), tri-híbrida: 13 convoluciones cortas con puerta, 5 atenciones de ventana deslizante (ventana 256) y 6 atenciones globales, sobre 24 capas |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrada + salida) |
| Tipos de cuantizacion | oQ4e (4 bits base, perfil mixto 4/5/6/8 bits: 37 capas a 5 bits, 2 a 6 bits, 4 puertas de atención a 8 bits), grupo 64, modo affine |
| Idiomas soportados | 16: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | MLX safetensors (un único `model.safetensors`, 1.037.627.479 bytes) |

Datos adicionales: vocabulario de 128.000 tokens; atención GQA con 16 cabezas de consulta y 4 de clave/valor, dimensión de cabeza 128; tamaño del repo 1,1 GB; bits efectivos por peso ~4,80.

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 24 capas que intercala tres tipos de bloque: 13 capas de convolución corta con puerta, 5 capas de atención de ventana deslizante con ventana de 256 tokens y 6 capas de atención global. Esta mezcla busca reducir el coste computacional y de memoria de la atención completa en secuencias largas, manteniendo capacidad de modelado global gracias a las capas de atención global. La atención usa GQA (16 cabezas de consulta, 4 de clave/valor) con dimensión de cabeza 128, y el vocabulario es de 128.000 tokens.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal más allá de la propia arquitectura híbrida. La model card sí indica capacidades de razonamiento nativo (etiquetas think), tool calling en XML y búsqueda diferida de herramientas, lo que sugiere un ajuste orientado a agentes, pero sin cifras de entrenamiento publicadas.

La cuantización oQ4e es el aporte técnico de esta distribución: asigna precisión por capa mediante análisis de sensibilidad, con 43 overrides (37 capas a 5 bits en proyecciones q/k/v/o, down-proj de FFN y embeddings; 2 capas a 6 bits; 4 puertas de atención a 8 bits), embeddings y cabeza de salida compartidos a 5 bits y grupo de 64 con escala y sesgo por grupo.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento nativo (etiquetas think).
- Tool calling y function calling en formato XML, con soporte de búsqueda diferida de herramientas.
- Salidas estructuradas (structured output) para integración en pipelines.
- Capacidades agénticas y razonamiento multi-paso, orientadas a agentes locales.
- Contexto largo de 262.144 tokens, útil para documentos extensos y conversaciones prolongadas.
- Multilingüe en 16 idiomas, incluidos español, árabe, chino, japonés, coreano, hindi y las principales lenguas europeas.
- Ejecución on-device en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Agentes locales en macOS: el modelo puede ejecutarse íntegramente en un Mac con Apple Silicon y gestionar bucles de tool calling en XML, lo que permite asistentes que consultan APIs locales sin enviar datos a la nube.
- Asistente de atención al cliente con contexto largo: sus 262.144 tokens permiten mantener historiales de conversación extensos y adjuntar documentación de producto en el mismo contexto.
- Automatización de extracción de datos: con salidas estructuradas y tool calling, encaja en pipelines que convierten texto libre en JSON validado para bases de datos o sistemas internos.
- Copiloto de código en el editor: un modelo de 1,04 GB puede cargarse en memoria junto al IDE y responder con baja latencia (~200 tok/s en M5 Pro) para autocompletado y explicación de fragmentos.
- Procesamiento de documentos multilingües: al cubrir 16 idiomas, sirve para resumir y clasificar contratos o informes en español, francés, alemán, árabe o chino en un mismo flujo local.
- Prototipado e investigación en edge AI: su tamaño reducido y su velocidad permiten iterar sobre prompts y evaluar comportamiento agéntico en portátiles, sin GPU dedicada.
- Chatbot embebido en aplicaciones de escritorio: la distribución MLX facilita integrarlo en apps macOS nativas con MLX u oMLX como runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba de humo (smoke test): las cuatro variantes de cuantización resolvieron correctamente una comprobación matemática corta y generaron una llamada de herramienta `get_weather` válida en estilo OpenAI a través del servidor oMLX; oQ4e y oQ8e fueron probados en tool calling. No se aportan cifras de MMLU, HumanEval, GSM8K ni similares.

Datos de rendimiento medidos por el autor (Apple M5 Pro, 64 GB, macOS 27, oMLX 0.7.3, 800 tokens generados, media de 2 ejecuciones):

| Variante | Bits base | Perfil mixto | Cabeza de salida | Tamano | Velocidad de decodificacion |
|---|---|---|---|---|---|
| oQ8e | 8 bits | uniforme 8 bits | 8 bits | 1,84 GB | ~130 tok/s |
| oQ6e | 6 bits | mixto 6/8 bits (33 capas a 8 bits) | 6 bits | 1,45 GB | ~152 tok/s |
| oQ5e | 5 bits | mixto 5/6/8 bits (29 a 6b, 8 a 8b) | 6 bits | 1,23 GB | ~174 tok/s |
| oQ4e (esta ficha) | 4 bits | mixto 4/5/6/8 bits (37 a 5b, 2 a 6b, 4 a 8b) | 5 bits | 1,04 GB | ~203 tok/s |

## Requisitos de hardware

- VRAM/unified memory estimada: ~1,04 GB de pesos; con overhead de runtime y caché KV para contexto largo, el consumo crece de forma proporcional a la longitud de contexto. Para contexto muy largo (cientos de miles de tokens) se recomienda un Mac con 16 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon M1 a M5; las mediciones del autor se hicieron en un M5 Pro con 64 GB. No se soportan GPUs NVIDIA ni AMD con esta distribución MLX.
- Cabe en cualquier Mac con Apple Silicon; el requisito principal es memoria unificada suficiente para el contexto que se vaya a usar.
- Opciones de despliegue: oMLX (runtime recomendado por el autor) y mlx-vlm >= 0.7.11 (carga LFM3 como modelo solo de texto). El soporte en mlx-lm está aún en desarrollo upstream. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta distribución.
- Latencia y throughput: ~203 tokens/s de decodificación en un solo flujo sobre M5 Pro con oQ4e. No se publican cifras de prefill, latencia total ni throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-MLX-oQ4e (esta ficha) | 1,73B | 262.144 | MLX safetensors, oMLX / mlx-vlm | LFM Open v1.0 | Cuantización 4 bits mixta, ~1,04 GB, ~203 tok/s en M5 Pro |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 | safetensors (formato original) | LFM Open v1.0 | Modelo sin cuantizar; referencia de calidad |
| UraionLabs/LFM3-1.7B-MLX-oQ6e | 1,73B | 262.144 | MLX safetensors | LFM Open v1.0 | 1,45 GB, ~152 tok/s, calidad cercana a 8 bits |
| UraionLabs/LFM3-1.7B-MLX-oQ8e | 1,73B | 262.144 | MLX safetensors | LFM Open v1.0 | 1,84 GB, ~130 tok/s, máxima calidad de la familia |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes (por ejemplo, alternativas de ~1-2B parámetros de otras familias) en cuanto a benchmarks, por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias

- No se han publicado benchmarks formales; la validación se limita a pruebas de humo de matemáticas y tool calling, insuficientes para estimar calidad en producción.
- La cuantización a 4 bits con perfil mixto puede degradar el razonamiento y la fidelidad de las salidas estructuradas frente al modelo base; conviene validar en la tarea concreta antes de desplegar.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; no debe usarse como fuente de verdad sin verificación.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo multilingüe entrenado con datos web, es previsible un sesgo hacia el inglés y los idiomas con más representación.
- Limitaciones de contexto: aunque soporta 262.144 tokens, el rendimiento en ventanas muy largas no está medido y el consumo de memoria crece con el contexto.
- Restricciones de licencia: la LFM Open License v1.0 (etiquetada como `other`) impone condiciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- Dependencia de plataforma: solo funciona en Apple Silicon con MLX; el soporte en mlx-lm está en desarrollo y se recomienda oMLX o mlx-vlm >= 0.7.11.
- El repositorio tiene pocas descargas (119) y cero likes en el momento de la consulta, lo que reduce la validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ4e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante oQ8e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ5e
- Runtime oMLX: https://github.com/jundot/omlx
- Runtime mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Sitio de Uraion Labs: https://www.uraionlabs.com/
- Licencia (referenciada en el repo): LICENSE dentro del repositorio de Hugging Face
