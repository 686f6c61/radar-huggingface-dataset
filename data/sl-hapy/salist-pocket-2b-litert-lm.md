# sl-hapy/Salist-Pocket-2B-litert-lm

## Resumen

Salist-Pocket-2B-litert-lm es un modelo multimodal de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) desarrollado por sl-hapy (Salist Labs) y distribuido en Hugging Face bajo el identificador `sl-hapy/Salist-Pocket-2B-litert-lm`. El modelo esta orientado a ejecucion en dispositivo (on-device) en moviles y entornos con recursos limitados, con soporte explicito para persian (fa) e ingles (en), vision por computador (pipeline `image-text-to-text`), tool calling y modo de razonamiento con etiquetas think.

La relevancia de este lanzamiento radica en su combinacion de tamano reducido (2B), capacidades multimodales y un formato especifico para LiteRT-LM, el runtime de Google para inferencia en dispositivo. El repositorio incluye pesos en formato GGUF y un conjunto de benchmarks propios en persian (`sl-hapy/salist-persian-benchmarks`), lo que lo convierte en una opcion poco comun para aplicaciones en persian que requieren procesamiento de imagen y texto sin depender de la nube.

El modelo se publico el 13 de diciembre de 2026 y se actualizo el 19 de diciembre de 2026, acumulando 4462 descargas. Su licencia es Polyform Strict 1.0.0, una licencia restrictiva que limita el uso comercial sin acuerdo previo con el titular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; niveles de cuantizacion concretos no especificados) |
| Idiomas soportados | persian (fa), ingles (en) |
| Licencia | Polyform Strict 1.0.0 (`polyform-strict-1.0.0`) |
| Formato de pesos | GGUF (libreria `gguf`); compatible con LiteRT-LM |
| Tamano del repositorio | 27.7 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-19 |
| Descargas | 4462 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, componentes de vision, etc.). Los metadatos indican que se trata de un modelo multimodal de tipo image-text-to-text con 1.881.825.088 parametros, empaquetado en formato GGUF y disenado para el runtime LiteRT-LM de Google, lo que sugiere una arquitectura optimizada para inferencia en dispositivo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. El autor publica un dataset de benchmarks en persian (`sl-hapy/salist-persian-benchmarks`) que sugiere un enfasis en la evaluacion y el ajuste para ese idioma. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en persian e ingles.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): el modelo acepta entradas de imagen y texto y produce respuestas textuales.
- Tool calling / function calling: los tags del repositorio incluyen `tool-calling`, lo que indica soporte para invocacion de herramientas.
- Modo de razonamiento con etiquetas think (el tag `thinking` aparece en los metadatos).
- Ejecucion en dispositivo (on-device) y en moviles: el tag `on-device` y el formato LiteRT-LM apuntan a despliegue local sin nube.
- Conversacion multi-turno: el tag `conversational` y el pipeline indican uso conversacional.
- Capacidades multilingues limitadas a persian e ingles.

## Casos de uso

- Asistente movil en persian con vision: el modelo puede procesar capturas de pantalla o fotos tomadas con el movil y responder en persian, aprovechando su formato LiteRT-LM para ejecutarse localmente sin conexion.
- Traduccion y comprension de documentos con imagenes: extraccion de texto y descripcion de imagenes en persian e ingles dentro de una app de productividad, usando la capacidad image-text-to-text.
- Agentes locales con tool calling: integracion en un asistente que invoca funciones del dispositivo (calendario, contactos, ajustes) mediante function calling, con la ventaja de no enviar datos a la nube.
- Atencion al cliente en persian: conversaciones multi-turno con contexto gestionado por la app, adecuado para negocios iranies que necesitan privacidad y baja latencia en dispositivo.
- Accesibilidad visual: descripcion de escenas o lectura de texto en imagenes para usuarios con discapacidad visual, ejecutandose en el propio telefono.
- Clasificacion y moderacion de contenido multimodal: analisis de imagenes y texto en persian para filtrar contenido en plataformas locales, con inferencia on-device que reduce costes de servidor.
- Razonamiento con modo think en tareas de matematicas o logica sencilla: el tag `thinking` permite activar cadenas de razonamiento para problemas acotados en movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor mantiene un dataset de benchmarks en persian (`sl-hapy/salist-persian-benchmarks`) y un Space de demostracion, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K, etc.) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,88B parametros, una cuantizacion de 4 bits rondaria los 1,0-1,2 GB de pesos, y 8 bits unos 2 GB, pero el repositorio no detalla los niveles de cuantizacion ni el consumo real.
- GPU recomendadas: no disponible. El modelo esta disenado para LiteRT-LM y ejecucion en dispositivo (moviles, SoC con NPU/GPU integrada), no para GPU de servidor.
- Cabe en consumer GPU: previsiblemente si en GPUs de consumo con 4-8 GB de VRAM si se dispone de una cuantizacion GGUF adecuada, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: LiteRT-LM (runtime principal), GGUF (compatible con llama.cpp y derivados como Ollama, aunque la compatibilidad multimodal con vision en llama.cpp no esta confirmada en la informacion). vLLM y TGI no estan mencionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se podria comparar con otros modelos multimodales de ~2B orientados a on-device (por ejemplo, variantes pequenas de Gemma o Qwen-VL), pero no hay cifras de benchmarks ni contexto verificable en los datos disponibles para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Salist-Pocket-2B-litert-lm | 1,88B | no disponible | Polyform Strict 1.0.0 | Hugging Face (GGUF, LiteRT-LM) |
| Alternativas ~2B multimodales on-device | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: Polyform Strict 1.0.0 limita el uso comercial; es necesario revisar el archivo LICENSE y contactar con el titular para usos comerciales.
- Idiomas limitados: solo persian e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo de ~2B, la probabilidad de alucinacion es elevada, especialmente en tareas de vision o razonamiento complejo; no se han publicado evaluaciones de fidelidad.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar conversaciones largas o documentos extensos.
- Sesgos conocidos: no disponibles; no hay documentacion sobre sesgos de genero, etnia o sesgos culturales en persian.
- Compatibilidad de despliegue: el formato LiteRT-LM esta orientado a dispositivos moviles; la compatibilidad con runtimes de servidor (vLLM, TGI) no esta confirmada.
- Repositorio de gran tamano (27.7 GB) pese al numero reducido de parametros, lo que puede indicar multiples cuantizaciones o artefactos adicionales; conviene revisar los archivos antes de descargar.
- Ausencia de benchmarks publicados: no hay cifras verificables de rendimiento, lo que dificulta la evaluacion objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B-litert-lm
- README en ingles: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks en persian: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Space de demostracion: https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- Repositorio GitHub: https://github.com/sl-HapY/salist-pocket
- Sitio web del autor: https://salist.ir
- Canal de Telegram: https://t.me/salistai
- Apoyo financiero (Daramet): https://daramet.com/salist
