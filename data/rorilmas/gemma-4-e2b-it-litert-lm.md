# rorilmas/gemma-4-E2B-it-litert-lm

## Resumen

Gemma 4 E2B es un modelo de lenguaje ligero desarrollado por Google, construido con la misma tecnología de investigación que los modelos Gemini. Esta ficha concreta corresponde a la conversión publicada por el usuario rorilmas del modelo `google/gemma-4-E2B-it` al formato `.litertlm`, listo para su despliegue en Android, iOS, escritorio, IoT y web mediante el framework LiteRT-LM. El objetivo del modelo es habilitar IA generativa privada y totalmente offline en dispositivos de borde, sin necesidad de conexión a internet ni de enviar datos a servidores externos.

La relevancia de esta conversión radica en su esquema de cuantización mixta (2, 4 y 8 bits) diseñado por Google para Gemma 4 en móvil, que reduce la huella de pesos en memoria hasta aproximadamente 0,8 GB en casos de solo texto, usando mapeo de memoria para los 1,12 GB de parámetros de embedding. Los módulos de visión y audio se cargan bajo demanda para recortar aún más el consumo. LiteRT-LM actúa como capa de orquestación sobre LiteRT (con XNNPack para CPU y ML Drift para GPU), gestionando KV-cache, plantillas de prompt y function calling.

El repositorio ocupa 33,2 GB y no registra descargas ni interacciones en el momento de la consulta. La licencia declarada es Apache 2.0, aunque el modelo base pertenece a la familia Gemma de Google, por lo que conviene verificar los términos aplicables al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B "effective 2B"); detalles internos no disponibles |
| Parametros totales | no disponible (variante E2B, "effective 2B") |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 2048 tokens (usado en benchmarks); máximo exacto no disponible |
| Tipos de cuantizacion | Mixta: 2 bits, 4 bits y 8 bits (esquema Gemma-4 mobile quantization) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base Gemma de Google) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B, un transformer ligero de la familia Gemma 4 de Google, entrenado con la misma investigación y tecnología empleadas en Gemini. La variante "E2B" hace referencia a un tamaño efectivo de aproximadamente 2 mil millones de parámetros, orientado a inferencia en dispositivo. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

La innovación técnica principal de esta conversión es el esquema de cuantización móvil de Gemma 4, que combina pesos de 2, 4 y 8 bits para minimizar la huella en memoria. LiteRT-LM añade gestión de KV-cache, plantillas de prompt y soporte de function calling sobre el runtime LiteRT, con aceleración por XNNPack en CPU y ML Drift en GPU. Los módulos de visión y audio se cargan de forma diferida, y el runtime emplea mapeo de memoria para los embeddings, lo que reduce el consumo de memoria de trabajo en plataformas con restricciones.

## Capacidades

- Generación de texto y conversación multi-turno (modelo "it", ajustado para instrucciones).
- Razonamiento y respuesta a preguntas en dispositivo.
- Capacidades multimodales: visión y audio, cargados bajo demanda mediante módulos separados.
- Soporte de function calling / tool calling a través de LiteRT-LM.
- Ejecución totalmente offline y privada, sin conexión a internet.
- Despliegue multiplataforma: Android, iOS, escritorio, IoT y web.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de IA en aplicaciones móviles: integración mediante LiteRT-LM en Android e iOS para ofrecer chat generativo privado sin enviar datos a la nube, aprovechando la huella de memoria reducida (desde ~0,8 GB en solo texto).
- Procesamiento de documentos con visión en el dispositivo: uso del módulo de visión cargado bajo demanda para describir imágenes o extraer información de capturas y fotos en apps de campo, sin conexión.
- Transcripción y análisis de audio local: activación del módulo de audio para tareas de comprensión de voz en dispositivos IoT o aplicaciones de accesibilidad, manteniendo los datos en el dispositivo.
- Automatización de flujos con function calling: el soporte de tool calling de LiteRT-LM permite que el modelo invoque APIs locales o servicios del sistema operativo en agentes móviles y de escritorio.
- Aplicaciones web sin backend: despliegue en el navegador mediante el formato `.litertlm` y el runtime LiteRT, útil para demos y herramientas educativas que deben funcionar sin servidor.
- Dispositivos IoT y edge computing: inferencia en hardware con recursos limitados gracias a la cuantización mixta y a la carga diferida de módulos multimodales, para tareas de clasificación, resumen o asistencia local.
- Prototipado rápido con Google AI Edge Gallery: uso de la app de demostración de Google para probar el modelo en dispositivo antes de integrarlo en un producto.

## Benchmarks y rendimiento

La model card indica que los benchmarks se tomaron con 1024 tokens de prefill y 256 tokens de decode, con una longitud de contexto de 2048 tokens, mediante LiteRT-LM. Sin embargo, los resultados numéricos concretos no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: huella de pesos de aproximadamente 0,8 GB para casos de solo texto; 1,12 GB de embeddings gestionados por mapeo de memoria; los módulos de visión y audio se cargan bajo demanda y añaden consumo adicional.
- GPU recomendadas: no se especifican modelos concretos; la aceleración GPU se realiza vía ML Drift dentro de LiteRT.
- CPU: aceleración mediante XNNPack, lo que permite ejecución en CPU de móviles, escritorio e IoT.
- ¿Cabe en GPU de consumo? El modelo está diseñado para dispositivos de borde, por lo que su huella es compatible con hardware móvil y de consumo; no se detallan requisitos de GPU de escritorio dedicada.
- Opciones de despliegue: LiteRT-LM (CLI de escritorio, Android, iOS, IoT, web), Google AI Edge Gallery (Android/iOS) y el Space de Hugging Face para web.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Gemma 4 E2B (esta conversión) | E2B (~2B efectivos) | al menos 2048 tokens | Apache 2.0 | `.litertlm` / LiteRT-LM |
| Gemma 4 E2B original (`google/gemma-4-E2B-it`) | E2B (~2B efectivos) | no disponible | Apache 2.0 | pesos originales de Hugging Face |
| Otros modelos ligeros on-device | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos específicos en la información disponible; al ser un modelo de Google entrenado con datos web, es probable que herede sesgos presentes en esos datos.
- Riesgo de alucinación inherente a los modelos de lenguaje; en un modelo de ~2B parámetros efectivos el riesgo puede ser mayor que en modelos de mayor tamaño.
- Capacidades multilingües no documentadas; el rendimiento fuera del inglés podría ser limitado.
- La longitud máxima de contexto no está confirmada; los benchmarks usan 2048 tokens, por lo que contextos más largos podrían degradar el rendimiento.
- Aunque la licencia declarada es Apache 2.0, el modelo base es de la familia Gemma de Google; conviene revisar los términos de uso de Gemma antes de un despliegue comercial.
- El repositorio no registra descargas ni validación de la comunidad (0 descargas, 0 likes), por lo que la conversión no ha sido contrastada de forma independiente.
- El formato `.litertlm` está ligado al runtime LiteRT-LM; no es directamente compatible con vLLM, llama.cpp u otros motores de inferencia habituales.
- El tamaño del repositorio (33,2 GB) es elevado para una conversión orientada a dispositivo; verificar qué artefactos incluye antes de descargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rorilmas/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Blog de Google sobre cuantización aware training para Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM (escritorio e IoT): https://ai.google.dev/edge/litert-lm/cli
- Google AI Edge Gallery en Android: https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery en iOS: https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Demo web en Hugging Face Spaces: https://huggingface.co/spaces/tylermullen/Gemma4
