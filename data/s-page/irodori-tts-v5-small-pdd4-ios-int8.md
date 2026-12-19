# s-page/Irodori-TTS-v5-Small-PDD4-iOS-int8

## Resumen

Irodori-TTS v5 Small PDD4 iOS int8 es una conversion no oficial a Core ML de un modelo japones de sintesis de voz (text-to-speech) desarrollada por el usuario s-page. El modelo original es Irodori-TTS v5 Small PDD-4step de DeNA, un sistema TTS en japones de cuatro pasos de difusion (PDD4), y esta version lo adapta para su ejecucion en dispositivos iOS 18 o superiores mediante el formato Core ML.

La ficha corresponde a un paquete de inferencia de aproximadamente 1,4 GB que no incluye pesos de voz preentrenados: el flujo requiere una fase de creacion (Creation) en la que se analiza una voz de referencia y se guardan los resultados, y a partir de ahi se sintetiza habla con los archivos restantes. Parte de los pesos estan cuantizados a int8, mientras que el decodificador usa FP16 con anchura w384, y la salida de audio es a 48 kHz.

Su relevancia es practica: permite ejecutar un TTS japones de calidad en iPhone y iPad sin conexion a la nube, a traves de Core ML y de una implementacion en Swift. No es un modelo de proposito general ni un LLM, sino un componente especializado de sintesis de voz con restricciones de licencia y uso etico explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS de difusion en 4 pasos, PDD4, convertido a Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo TTS) |
| Tipos de cuantizacion | int8 en parte de los pesos; decodificador en FP16 con anchura w384 |
| Idiomas soportados | Japones (ja) |
| Licencia | Other (licencia personalizada; consultar NOTICE y LICENSES del repositorio) |
| Formato de pesos | Core ML (formato nativo de Apple para iOS/macOS) |

## Arquitectura y entrenamiento

El modelo base es Irodori-TTS v5 Small PDD-4step, un sistema de sintesis de voz por difusion con un esquema de cuatro pasos (PDD4). Esta version ha sido convertida a Core ML a partir de los pesos de DeNA, incluyendo el cuerpo del modelo, la proyeccion de condicionamiento y la tabla temporal. Para completar el pipeline se emplean componentes comunes de la conversion Core ML de AILogDev y el decodificador destilado Semantic-DACVAE-Japanese-32dim de DeNA.

La cuantizacion aplica int8 a una parte de los pesos y mantiene el decodificador en FP16 con w384, con una frecuencia de muestreo de salida de 48 kHz. El paquete incorpora anadidos respecto a implementaciones previas: soporte para PDD4, guardado y restauracion de resultados de analisis, y uso de enlaces duros en tiempo de ejecucion para compartir pesos entre multiples anchos de entrada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz en japones a partir de texto, con salida de audio a 48 kHz.
- Generacion de habla en cuatro pasos de difusion (PDD4), pensada para baja latencia en dispositivo.
- Fase de creacion de voz: analiza una voz de referencia y guarda los resultados para reutilizarlos en sintesis posteriores.
- Ejecucion local en iOS 18 o superior mediante Core ML, sin dependencia de servicios en la nube.
- Integracion con una implementacion en Swift (Corvelis/irodori-tts-coreml) ampliada con PDD4 y persistencia de analisis.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en aplicaciones iOS: integrar el modelo en una app de lectura de noticias o libros para leer articulos en japones sin conexion, aprovechando Core ML y la salida a 48 kHz.
- Accesibilidad: generar voz sintetica para usuarios con discapacidad visual en apps japonesas, con la ventaja de que todo el procesamiento ocurre en el dispositivo y no se envia texto a servidores externos.
- Asistentes de voz offline: usar el modelo como capa de sintesis en asistentes locales en iPhone o iPad, donde la latencia de cuatro pasos de difusion es adecuada para respuestas conversacionales cortas.
- Audiolibros y narracion personalizada: tras la fase de creacion con una voz de referencia autorizada, sintetizar capitulos completos con una voz consistente y guardar el analisis para reutilizarlo entre sesiones.
- Aprendizaje de idiomas: reproducir frases y vocabulario en japones con pronunciacion sintetica dentro de apps educativas, sin coste de API ni requisito de red.
- Prototipado de interfaces conversacionales: validar experiencias de voz en apps iOS antes de pasar a un servicio TTS en la nube, usando el modelo como referencia local.
- Sistemas de navegacion o avisos en vehiculo: generar avisos hablados en japones en un dispositivo Apple embebido, con la ventaja de funcionar sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete ocupa aproximadamente 1,4 GB en disco; se recomienda reservar al menos 2 GB de almacenamiento libre para los archivos de analisis y la cache.
- Dispositivos objetivo: iPhone y iPad con iOS 18 o superior; el modelo esta disenado para ejecutarse en el Neural Engine y la GPU de Apple.
- No se especifican requisitos de VRAM ni de memoria unificada; al ser Core ML, la memoria se comparte con el sistema del dispositivo.
- No cabe en GPU de escritorio en el sentido habitual (NVIDIA/AMD); el despliegue esta orientado a hardware Apple.
- Opciones de despliegue: Core ML en iOS 18+, con la implementacion Swift de Corvelis/irodori-tts-coreml adaptada con PDD4 y persistencia de analisis. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que el esquema PDD4 usa cuatro pasos de difusion.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS v5 Small PDD4 iOS int8 (esta ficha) | TTS por difusion, 4 pasos | Japones | Core ML | Other | Hugging Face (s-page) |
| Irodori-TTS v5 Small PDD-4step (DeNA) | TTS por difusion, 4 pasos | Japones | No disponible | No disponible | Hugging Face (dena-ai) |
| AILogDev Irodori-TTS v5 Small PDD CoreML | TTS por difusion, Core ML | Japones | Core ML | No disponible | Hugging Face (AILogDev) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de otros sistemas TTS japoneses en la informacion proporcionada. Las diferencias principales entre las tres son el empaquetado (Core ML con cuantizacion int8 y decodificador FP16 w384 en esta version), los componentes reutilizados y las modificaciones de la implementacion Swift.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- No incluye voces preentrenadas: requiere una fase de creacion con una voz de referencia autorizada.
- La licencia es "other" con condiciones personalizadas; es obligatorio revisar NOTICE y LICENSES antes de cualquier uso comercial o redistribucion.
- La model card prohibe explicitamente clonar voces de terceros sin permiso, suplantar identidades, difundir desinformacion o enganar a otras personas.
- Es una conversion no oficial: no cuenta con soporte del autor original (DeNA) y puede requerir cambios para usarse con el SDK original.
- Requiere iOS 18 o superior; no es compatible con versiones anteriores del sistema.
- Al ser un modelo TTS, el riesgo de alucinacion se traduce en posibles errores de pronunciacion o prosodia en texto complejo, aunque no se han documentado tasas concretas.
- No se dispone de datos de rendimiento, latencia ni evaluaciones subjetivas de calidad (MOS) en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/s-page/Irodori-TTS-v5-Small-PDD4-iOS-int8
- Modelo base DeNA PDD4: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step/tree/a18e2a2f21398e3b870af86110804d551a6d216c
- Conversion Core ML de AILogDev: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML/tree/cda7a7b70966d7c5c0276010bd88091a9d0e09b4
- Decodificador destilado de DeNA: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Implementacion Swift de Corvelis: https://github.com/Corvelis/irodori-tts-coreml/tree/398f4c191b171a9b6b0b4554cae78f8fe5ec65c9
