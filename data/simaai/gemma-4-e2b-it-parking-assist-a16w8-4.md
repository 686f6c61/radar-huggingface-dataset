# simaai/Gemma-4-E2B-it-parking-assist-a16w8-4

## Resumen

Gemma 4 E2B Parking Assist a16w8-4 es un artefacto de despliegue publicado por simaai que empaqueta el modelo base google/gemma-4-E2B-it junto con un adaptador LoRA específico para asistencia de aparcamiento (parking_assist), compilado para el kit de desarrollo Modalix de 16 GB. No se trata de un modelo entrenado desde cero, sino de una build precompilada con LLiMa 0.6.1 y Model SDK 3.0.0 a partir del checkpoint original en FP/BF16, con cuantización híbrida: activaciones en BF16, pesos INT8 en la fase de prefill e INT4 en la fase de decodificación.

El modelo está pensado para integrarse en Palette IVI, una demo de asistente de cabina de vehículo que combina reconocimiento de voz (Whisper small), vigilancia por despertador y cámara, junto con el modelo de lenguaje y visión de Gemma 4. La variante E2B corresponde a la configuración de menor rendimiento, orientada a evaluación en hardware de 16 GB frente a la variante E4B de 32 GB, que según el autor ofrece mayor consistencia en la calidad de respuesta e interpretación de comandos.

La relevancia de esta ficha es acotada: se trata de una prueba de concepto (proof of concept) de bajo rendimiento declarada explícitamente por el autor, sin métricas de memoria ni latencia publicadas, y con cero descargas e interacciones en el momento de la consulta. Es útil como referencia de compilación y despliegue de Gemma 4 con LoRA en hardware empotrado, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (encoder de visión nativo + capas de lenguaje), con adaptador LoRA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (máximo de tokens configurado en la build) |
| Tipos de cuantizacion | Actividades BF16; pesos INT8 en prefill e INT4 en decode; embeddings y KV cache cuantizados |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; el modelo base Gemma 4 se declara bajo Apache 2.0 |
| Formato de pesos | Artefacto compilado LLiMa/Model SDK (devkit/, elf_files/, npy_files/); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La build parte del checkpoint google/gemma-4-E2B-it en FP/BF16 y lo compila con LLiMa 0.6.1 y Model SDK 3.0.0. La arquitectura subyacente es la de Gemma 4 E2B: un transformer multimodal con encoder de visión nativo que procesa imágenes a 288 × 864 píxeles (alto × ancho) y capas de lenguaje que reciben las activaciones. Sobre las capas de lenguaje se aplica un adaptador LoRA entrenado específicamente para la tarea parking_assist, con rango 16 y alpha 32, limitado a las capas de lenguaje (no afecta al encoder visual). La compilación no parte de un modelo prequantizado tipo GPTQ, sino del checkpoint original, y retiene la plantilla de chat generada por el compilador.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset del adaptador ni si hubo fases de RLHF o DPO. El autor advierte que los recuentos de aparcamiento son sensibles al prompt y recomienda evaluar con escenas conocidas, lo que sugiere un adaptador entrenado sobre un conjunto acotado de escenarios. La build está diseñada para ejecutarse con la plataforma 3.0.0 y el runtime Neat/LLiMa/PyNeat 0.6.1, y requiere mantener juntos los directorios devkit/, elf_files/ y npy_files/.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imagen y texto de forma conjunta gracias al encoder de visión nativo de Gemma 4.
- Asistencia de aparcamiento: interpretación de comandos y recuento de plazas en escenas de aparcamiento, según el adaptador parking_assist.
- Comprensión de imagen a resolución 288 × 864, adecuada para tomas de cámara de cabina o exterior en formato panorámico.
- Integración con pipeline de voz: la demo Palette IVI combina este modelo con Whisper small para entrada por voz.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de asistencia de aparcamiento en cabina: el modelo recibe una imagen de cámara y un comando de voz transcrito, y devuelve una interpretación de la escena y el recuento de plazas; es el caso para el que fue entrenado el adaptador parking_assist.
- Prototipado de asistentes de cabina multimodales: sirve como bloque de lenguaje y visión dentro de la demo Palette IVI, combinado con Whisper small para la parte de voz y con los componentes de despertador y cámara del backend.
- Validación de pipelines de compilación LLiMa: útil para verificar que un checkpoint Gemma 4 E2B con un LoRA concreto se compila y ejecuta correctamente en el Modalix DevKit de 16 GB antes de pasar a la variante E4B de 32 GB.
- Demostraciones de cuantización híbrida en hardware empotrado: permite medir el comportamiento de una configuración INT8 prefill / INT4 decode con embeddings y KV cache cuantizados en un entorno de recursos limitados.
- Pruebas de sensibilidad al prompt: dado que el autor advierte que los recuentos de aparcamiento dependen del prompt, el modelo sirve para experimentar con plantillas de instrucciones y comparar resultados sobre escenas conocidas.
- Integración en prototipos de automoción con requisitos de memoria ajustados: al caber en un kit de 16 GB, es adecuado para maquetas de cabina donde no se dispone del hardware de 32 GB de la variante E4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las mediciones de memoria y latencia de pila completa para esta build aún no están disponibles, y que la calidad de respuesta e interpretación de comandos es menos consistente que en la configuración E4B sobre 32 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ocupa 6,8 GB en el repositorio y está diseñado para un kit de 16 GB.
- Hardware objetivo: Modalix DevKit de 16 GB, con plataforma 3.0.0 y runtime Neat/LLiMa/PyNeat 0.6.1.
- GPU de consumo: no disponible; el artefacto es una build compilada para hardware específico, no un modelo en safetensors o GGUF ejecutable en GPU convencional.
- Opciones de despliegue: runtime LLiMa/Neat de simaai sobre Modalix; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara que las mediciones de pila completa aún no se han realizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simaai/Gemma-4-E2B-it-parking-assist-a16w8-4 | no disponible | 4.096 tokens | Modalix 16 GB | no disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| simaai/Gemma-4-E4B-it-parking-assist-a16w8-4 | no disponible | no disponible | Modalix 32 GB | no disponible (base Apache 2.0) | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | GPU convencional | Apache 2.0 | Hugging Face |

La comparación relevante es con la variante E4B del mismo autor, que según la model card ofrece mayor consistencia en calidad de respuesta e interpretación de comandos al ejecutarse sobre 32 GB. El modelo base google/gemma-4-E2B-it es la referencia sin adaptador ni compilación. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Prueba de concepto declarada de bajo rendimiento por el propio autor; no apta para producción sin evaluación previa.
- Calidad de respuesta e interpretación de comandos menos consistente que la variante E4B sobre 32 GB.
- Sin métricas publicadas de memoria ni latencia de pila completa.
- Sensibilidad al prompt en los recuentos de aparcamiento; el autor recomienda evaluar con escenas conocidas.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para conversaciones largas o documentos extensos.
- No se debe sustituir el adaptador E2B por el E4B; la build está acoplada a su adaptador y a la versión de runtime (plataforma 3.0.0, Neat/LLiMa/PyNeat 0.6.1).
- Licencia del artefacto no declarada en la model card; la atribución Apache 2.0 se refiere únicamente al modelo base de Google.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingüe más allá del que herede el modelo base.
- Formato compilado propietario (devkit/, elf_files/, npy_files/), no portable a otros runtimes sin recompilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/Gemma-4-E2B-it-parking-assist-a16w8-4
- Variante E4B: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-a16w8-4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo Palette IVI: https://github.com/SiMa-ai/demo-palette-ivi
- Guía de configuración del backend: https://github.com/SiMa-ai/demo-palette-ivi/blob/main/backend/README.md
- Licencia del modelo base (Apache 2.0): licenses/Gemma4-Apache-2.0.txt (dentro del repositorio)
