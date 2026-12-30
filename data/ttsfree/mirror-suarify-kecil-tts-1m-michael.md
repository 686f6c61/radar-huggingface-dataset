# ttsfree/mirror-suarify-kecil-tts-1m-michael

## Resumen

Mirror no modificado del modelo de sintesis de voz Suarify/kecil-tts-1m-michael, publicado por el usuario ttsfree para garantizar la disponibilidad de los ficheros de runtime que consume la aplicacion TTSFree4U (https://ttsfree4u.vercel.app) en caso de que el repositorio original se mueva o desaparezca. No anade ninguna licencia nueva: todos los derechos permanecen en los autores originales.

Se trata de un modelo TTS de la gama "Kecil TTS 1M" (en indonesio/malayo, "kecil" significa pequeno), pensado para la "fast tier" de TTSFree4U. El unico artefacto publicado es un fichero ONNX cuantizado de 990 289 bytes (aproximadamente 1 MB), lo que confirma que es un modelo extremadamente compacto orientado a inferencia en CPU o en dispositivos con recursos muy limitados. La arquitectura de referencia se atribuye a Paradee-8M (Apache-2.0).

Su relevancia actual es acotada pero practica: sirve como copia de seguridad verificada por SHA-256 de un modelo TTS pequeno con licencia CC BY 4.0, util para aplicaciones que necesitan voces ligeras en produccion sin depender de la disponibilidad de un unico repositorio en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural basado en Paradee-8M (Apache-2.0), segun notas de atribucion del mirror |
| Parametros totales | No disponible explicitamente; el nombre del modelo indica 1M y el ONNX cuantizado ocupa 990 289 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`); no se detalla el esquema exacto |
| Idiomas soportados | No disponible en la model card; el ecosistema asociado (Kucing TTS / G2P malayo) sugiere malayo/indonesio, sin confirmacion |
| Licencia | CC BY 4.0 (atribucion obligatoria) |
| Formato de pesos | ONNX (un unico fichero) |

## Arquitectura y entrenamiento

La model card del mirror no describe la arquitectura del modelo mas alla de las notas de atribucion de TTSFree4U, que indican que la arquitectura de referencia es Paradee-8M (Apache-2.0). El modelo pertenece a la familia Kecil TTS de Suarify, destilada a partir de voces Kecil-TTS. Segun esas mismas notas, el habla sintetica de entrenamiento se genero con Chatterbox Multilingual (Resemble AI, MIT) y las voces de referencia proceden de Kokoro-82M (Apache-2.0).

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con una voz concreta identificada como "michael" en el nombre del modelo.
- Inferencia mediante ONNX Runtime, lo que permite ejecucion en CPU y en entornos sin GPU.
- Modelo de huella minima (fichero cuantizado de ~1 MB), adecuado para despliegues embebidos o edge.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento.
- Capacidades multilingues: no disponibles; no hay confirmacion de idiomas soportados en la model card.
- No se documentan capacidades especiales (clonacion de voz, control de emocion, streaming, etc.).

## Casos de uso

- Sintesis de voz en aplicaciones web ligeras: el modelo ONNX de ~1 MB puede cargarse en el navegador o en un servidor pequeno para generar avisos hablados o confirmaciones de voz sin depender de APIs externas.
- Respaldos de disponibilidad en produccion: al ser un mirror verificado por SHA-256, permite a TTSFree4U seguir sirviendo la voz "michael" aunque el repositorio original se elimine o cambie de revision.
- Sistemas embebidos y edge: su tamano reducido lo hace viable en dispositivos con poca memoria (Raspberry Pi, moviles, IoT) para mensajes cortos de voz.
- Prototipado rapido de interfaces de voz: desarrolladores que quieran probar un pipeline TTS completo con ONNX Runtime sin descargar modelos de cientos de MB.
- Accesibilidad en aplicaciones locales: lectura de notificaciones o textos breves en escritorio sin conexion a internet.
- Educacion y demos tecnicas: ejemplo didactico de un modelo TTS cuantizado en ONNX, con licencia permisiva y trazabilidad de atribuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el fichero ONNX pesa ~1 MB y puede ejecutarse en CPU.
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente y cualquier GPU consumer (GTX/RTX, incluso integradas) puede acelerar la inferencia si se configura ONNX Runtime con proveedor CUDA/DirectML.
- Cabe en consumer GPU: si, en practicamente cualquier GPU y tambien en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), y potencialmente transformaciones a otros runtimes ONNX; no hay indicios de soporte directo en vLLM, llama.cpp, Ollama o TGI (orientados a LLM, no a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ttsfree/mirror-suarify-kecil-tts-1m-michael | ~1M (indicado en nombre) | No disponible | CC BY 4.0 | Mirror en Hugging Face |
| Kokoro-82M | 82M | No aplica (TTS) | Apache-2.0 | Hugging Face |
| Paradee-8M | 8M | No aplica (TTS) | Apache-2.0 | Referencia citada en notas de atribucion |
| Chatterbox Multilingual | No disponible | No aplica (TTS) | MIT | Hugging Face (Resemble AI) |

Los tres modelos citados aparecen en las notas de atribucion como inspiracion, arquitectura base o fuente de voces sinteticas, no como comparativa de rendimiento. No hay datos de benchmarks que permitan comparar calidad o velocidad.

## Limitaciones y advertencias

- Es un mirror, no un modelo original: cualquier problema de calidad o entrenamiento del modelo original se hereda sin cambios.
- La model card apenas documenta arquitectura, datos de entrenamiento, idiomas ni rendimiento; la evaluacion tecnica queda muy limitada.
- No se especifican idiomas soportados; asumir malayo/indonesio a partir de las notas de atribucion es una inferencia, no un dato confirmado.
- Riesgo de alucinacion o artefactos de sintesis: no hay benchmarks ni muestras documentadas que permitan estimarlo.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion adecuada, enlace a la licencia e indicacion de cambios. Ademas, las notas de atribucion mencionan dependencias con licencias Apache-2.0, MIT y CC BY-SA 4.0 (lexicon G2P malayo procedente de WikiPron/Wiktionary); si se redistribuye el modelo o sus componentes, conviene revisar esas obligaciones.
- El tamano del repositorio es de 0.0 GB y no hay descargas ni likes registrados: no existe validacion de la comunidad sobre el funcionamiento del artefacto.
- No hay garantia de mantenimiento ni de compatibilidad futura con ONNX Runtime u otras herramientas.

## Enlaces

- Repositorio del mirror: https://huggingface.co/ttsfree/mirror-suarify-kecil-tts-1m-michael
- Repositorio original: https://huggingface.co/Suarify/kecil-tts-1m-michael
- Aplicacion TTSFree4U: https://ttsfree4u.vercel.app
- Revision original fijada: `778c839b5ec59c6c0601e6916712f8d0f152e60d`
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
