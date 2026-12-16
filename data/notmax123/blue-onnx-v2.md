# notmax123/blue-onnx-v2

## Resumen

Blue ONNX v2 es un paquete de grafos ONNX (opset 17) para inferencia de texto a voz (TTS) del sistema Blue / Light Blue TTS mediante ONNX Runtime. Lo publica el usuario notmax123 como redistribución optimizada del proyecto BlueTTS de maxmelichov, y está pensado para ejecutar síntesis de voz multilingüe sin depender de PyTorch en tiempo de inferencia.

El repositorio contiene únicamente los grafos de inferencia (codificador de texto, estimador vectorial, vocoder y predictor de duración) más un fichero de configuración `tts.json`; los estilos de voz se distribuyen aparte como ficheros JSON por voz. Soporta inglés, hebreo, español, italiano y alemán, incluyendo mezcla de idiomas en línea mediante etiquetas de estilo XML en el texto de entrada.

Su relevancia práctica radica en el despliegue ligero: el bundle completo ocupa 0,7 GB, funciona con ONNX Runtime en CPU o GPU y se integra mediante el paquete de Python `blue-onnx`, lo que facilita incorporar TTS multilingüe en aplicaciones locales, servidores sin GPU o entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neuronal en cuatro grafos ONNX: codificador de texto, estimador vectorial (flow matching con CFG y latentes incondicionales integrados), vocoder (decodificador de códec neuronal) y predictor de duración condicionado por estilo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en TTS; la entrada es texto a sintetizar) |
| Tipos de cuantizacion | no disponible (se distribuyen grafos ONNX en opset 17; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (en), hebreo (he), alemán (de), español (es), italiano (it), con mezcla de idiomas en línea mediante etiquetas XML |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); los pesos PyTorch/safetensors originales están en el repositorio notmax123/blue-v2 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis de voz en cascada compuesta por cuatro módulos ONNX independientes. El `text_encoder.onnx` recibe identificadores de fonemas y tensores de estilo por voz (TTL); el `vector_estimator.onnx` implementa un campo vectorial de tipo flow matching con classifier-free guidance y latentes incondicionales ya integrados en el grafo; el `vocoder.onnx` actúa como decodificador de códec neuronal y devuelve la forma de onda con las estadísticas de normalización incorporadas; y el `duration_predictor.onnx` predice la duración condicionada por el estilo (`style_dp` procedente del JSON de voz).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovaciones técnicas destacables, el bundle integra CFG y latentes incondicionales dentro del grafo del estimador vectorial para simplificar el runtime, incorpora las estadísticas del vocoder en el propio grafo y separa el estilo de voz en ficheros JSON externos, lo que permite cambiar de voz sin recargar los pesos. Para el preprocesado G2P del hebreo se requiere un modelo ONNX adicional (`renikud`).

## Capacidades

- Síntesis de voz multilingüe en inglés, hebreo, alemán, español e italiano.
- Mezcla de idiomas en línea dentro de un mismo texto mediante etiquetas XML de estilo.
- Control de estilo de voz mediante ficheros JSON por voz (por ejemplo `female1.json`), con tensores de estilo TTL y `style_dp`.
- Predicción de duración condicionada por estilo para ajustar el ritmo de la locución.
- Inferencia mediante ONNX Runtime, sin dependencia de PyTorch en producción.
- Integración en Python a través del paquete `blue-onnx` (`BlueTTS`, `synthesize`, `load_voice_style`).
- Soporte de G2P para hebreo mediante el modelo `renikud` (dependencia externa).
- No se documentan capacidades de clonación de voz, control emocional fino, tool calling ni razonamiento; no aplica al tratarse de un modelo TTS.

## Casos de uso

- Locución de contenidos en español para vídeos y pódcast: el modelo sintetiza texto en español con un estilo de voz cargado desde JSON, lo que permite generar narraciones por lotes sin GPU dedicada gracias a ONNX Runtime en CPU.
- Asistentes de voz multilingües en aplicaciones de escritorio: al soportar cinco idiomas y mezcla en línea mediante etiquetas XML, un asistente puede leer respuestas que combinen términos en inglés y español en una misma frase.
- Accesibilidad y lectura de pantalla: el bundle de 0,7 GB se puede empaquetar dentro de una aplicación local y ejecutar en equipos sin GPU, ofreciendo lectura de texto en voz alta con latencia controlada por el predictor de duración.
- Atención al cliente con respuestas habladas: integrado en un backend Python mediante `blue-onnx`, permite convertir respuestas de un chatbot en audio en varios idiomas según la preferencia del usuario.
- Generación de audiolibros y material educativo: la separación entre pesos ONNX y estilos de voz en JSON facilita alternar entre voces (por ejemplo `female1.json`) para distintos personajes o secciones sin recargar el modelo.
- Prototipado y demos en navegador o servidor ligero: el proyecto ofrece una demo en Hugging Face Spaces y un sitio web, y el formato ONNX permite desplegar en entornos con ONNX Runtime Web o servidores sin CUDA.
- Síntesis en hebreo con preprocesado G2P: usando el modelo `renikud` junto al bundle se pueden generar locuciones en hebreo para aplicaciones de aprendizaje de idiomas o servicios locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el bundle completo pesa 0,7 GB, por lo que la huella en memoria es del orden de ese tamaño más los buffers de activación del vocoder y del estimador vectorial.
- GPU recomendadas: no se especifican; al ejecutarse con ONNX Runtime, es compatible con GPU NVIDIA (CUDA), DirectML y CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: ONNX Runtime (Python vía `blue-onnx`, y potencialmente otros bindings de ONNX Runtime); el proyecto también ofrece demo en Hugging Face Spaces y sitio web.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Blue ONNX v2 | TTS neuronal en cascada (ONNX) | en, he, de, es, it | MIT | ONNX (opset 17) | Hugging Face, PyPI (`blue-onnx`), demo web |
| Blue v2 (notmax123/blue-v2) | TTS neuronal (PyTorch) | en, he, de, es, it | MIT | PyTorch / safetensors | Hugging Face |
| Otros modelos TTS open source (por ejemplo Piper, Coqui XTTS) | TTS neuronal | variable | variable | ONNX / PyTorch | no disponible en la información proporcionada para comparación directa |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no incluye los estilos de voz; es obligatorio obtener los ficheros JSON de voz del repositorio BlueTTS o de releases complementarios.
- El hebreo requiere un modelo G2P adicional (`renikud`) colocado junto a la aplicación; sin él, la síntesis en hebreo no funcionará correctamente.
- No se documentan parámetros totales, datos de entrenamiento ni benchmarks, lo que dificulta evaluar calidad y comparar con alternativas.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta, y es una redistribución de un proyecto de terceros; conviene verificar la correspondencia exacta de versiones con el repositorio original BlueTTS.
- Al ser un modelo TTS, puede heredar sesgos de pronunciación y prosodia de los datos de entrenamiento originales; no se documentan análisis de sesgo.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del proyecto BlueTTS original y de las dependencias (ONNX Runtime, `renikud`) antes de desplegar en producción.
- No se documentan límites de longitud de texto por inferencia; textos muy largos probablemente deban segmentarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/notmax123/blue-onnx-v2
- Pesos PyTorch/safetensors: https://huggingface.co/notmax123/blue-v2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/notmax123/BlueV2
- Sitio web: https://bluetts.com
- Sitio web alternativo: https://lightbluetts.com
- Repositorio GitHub BlueTTS: https://github.com/maxmelichov/BlueTTS
- Paquete PyPI: https://pypi.org/project/blue-onnx/
- Modelo G2P para hebreo (renikud): https://huggingface.co/thewh1teagle/renikud
- ONNX: https://onnx.ai/
- ONNX Runtime: https://onnxruntime.ai/
