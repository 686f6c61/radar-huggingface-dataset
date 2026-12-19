# qualcomm/Gemma-4-26B-A4B-it

## Resumen

Gemma-4-26B-A4B-it es un modelo de lenguaje y vision (VLM) de tipo mixture-of-experts (MoE) desarrollado originalmente por Google DeepMind y distribuido en este repositorio por Qualcomm en una version pre-exportada y optimizada para dispositivos con chipsets Snapdragon. Cuenta con 25,2 mil millones de parametros totales y 3,8 mil millones de parametros activos por token, con una ventana de contexto de hasta 256K tokens, y acepta entrada de texto e imagen con salida de texto.

La relevancia de este repositorio concreto reside en que no contiene los pesos originales en formato estandar, sino un checkpoint cuantizado QAT Q4_0 en GGUF preparado para el runtime GenieX llama.cpp de Qualcomm, lo que permite ejecutar un modelo MoE de 26B en hardware movil y de borde. Qualcomm publica ademas metricas de rendimiento medidas sobre Snapdragon X Elite y Snapdragon X2 Elite, con tasas de respuesta de entre 10,7 y 31,7 tokens por segundo segun chipset y longitud de contexto.

El modelo esta publicado bajo licencia Apache 2.0 y esta entrenado en mas de 140 idiomas. Es relevante ahora porque combina tres tendencias simultaneas: arquitecturas MoE eficientes en inferencia, modelos multimodales de contexto muy largo y despliegue on-device fuera de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de vision |
| Parametros totales | 25,2B |
| Parametros activos | 3,8B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Q4_0 (QAT, GGUF) |
| Idiomas soportados | Multilingue (entrenado en mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint QAT Q4_0 para GenieX llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts con un codificador de vision acoplado, lo que lo convierte en un modelo multimodal de entrada texto/imagen y salida texto. El reparto de parametros es de 25,2B totales con 3,8B activos por token, una ratio de activacion de aproximadamente el 15 %, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano total. El modelo base ha sido entrenado por Google DeepMind; el informe tecnico asociado es el articulo arXiv 2607.02770.

El checkpoint distribuido en este repositorio emplea cuantizacion consciente del entrenamiento (QAT) en Q4_0, es decir, la cuantizacion se incorporo durante el entrenamiento en lugar de aplicarse a posteriori, lo que suele preservar mejor la calidad en precisiones bajas. No se dispone en la informacion proporcionada de datos sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en modo instruccion (instruction-tuned).
- Comprension de imagenes: entrada multimodal texto e imagen con salida de texto.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Gemma 4, aunque no se detallan en la informacion disponible.
- Multilingue: entrenado en mas de 140 idiomas.
- Contexto largo: ventana de hasta 256K tokens.
- Despliegue on-device mediante el runtime GenieX llama.cpp de Qualcomm.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo agente ni modo de razonamiento extendido.

## Casos de uso

- Asistente multimodal en movil: el modelo puede recibir una imagen capturada por la camara del dispositivo y generar una descripcion o respuesta textual, ejecutandose localmente en un Snapdragon X Elite o X2 Elite a 23-32 tokens/s con contexto de 512 tokens.
- Analisis de documentos largos en el borde: con 256K tokens de contexto, es adecuado para resumir o consultar contratos, informes o expedientes sin enviar datos a la nube, lo que resulta relevante por privacidad.
- Atencion al cliente en dispositivo: conversaciones multi-turno con contexto amplio ejecutadas en local, utiles en entornos con conectividad limitada o requisitos de soberania del dato.
- Accesibilidad: descripcion de escenas y lectura de texto en imagenes para usuarios con discapacidad visual, aprovechando la entrada de imagen y la baja latencia del despliegue on-device.
- Traduccion y asistencia multilingue: con soporte para mas de 140 idiomas, puede emplearse en aplicaciones de traduccion de texto y de texto en imagen para viajeros.
- Prototipado de agentes locales: al ser un MoE de solo 3,8B activos, permite experimentar con flujos de razonamiento multi-paso en portatiles con Snapdragon sin depender de GPU dedicada.
- Evaluacion de pipelines de cuantizacion: el checkpoint QAT Q4_0 sirve como referencia para medir la perdida de calidad al cuantizar modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de rendimiento de inferencia en dispositivo:

| Chipset | Contexto | Tokens por segundo (Q4_0, GenieX llama.cpp) |
|---|---|---|
| Snapdragon X2 Elite | 512 | 31,72 / 28,46 / 31,02 |
| Snapdragon X2 Elite | 4096 | 23,01 / 23,12 / 28,91 |
| Snapdragon X Elite | 512 | 23,11 / 13,88 / 14,81 |
| Snapdragon X Elite | 4096 | 10,69 / 12,16 / 13,39 |

Los tres valores por configuracion corresponden a ejecuciones repetidas del mismo perfil. El rendimiento cae de forma apreciable al pasar de 512 a 4096 tokens de contexto, mas acusadamente en el Snapdragon X Elite (de ~23 a ~11 tokens/s en el peor caso).

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint Q4_0 de un modelo de 25,2B parametros ocupa aproximadamente 13-14 GB, mas overhead de contexto KV; no se proporciona cifra oficial en la informacion disponible.
- Hardware objetivo: chipsets Qualcomm Snapdragon X Elite y Snapdragon X2 Elite, con NPU/GPU integrados.
- No se documenta ejecucion en GPU consumer (RTX 4090, etc.) ni en A100/H100 en este repositorio.
- Despliegue: runtime GenieX llama.cpp; exportacion personalizada mediante la libreria Qualcomm AI Hub Models (v0.70.0) y compilacion con Qualcomm AI Hub Workbench.
- Throughput medido: 10,7-31,7 tokens/s segun chipset y contexto (ver tabla anterior).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it (Qualcomm) | 25,2B totales / 3,8B activos | 256K | Texto + imagen | Apache 2.0 | GGUF Q4_0 para GenieX |
| Gemma-4-26B-A4B-it (Google) | 25,2B totales / 3,8B activos | 256K | Texto + imagen | Apache 2.0 | Pesos originales en HF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. La diferencia principal entre el repositorio de Qualcomm y el de Google es el formato y la optimizacion: el primero entrega un GGUF Q4_0 QAT listo para GenieX, el segundo los pesos de referencia.

## Limitaciones y advertencias

- La model card impone restricciones de uso explicitas: prohibe aplicaciones de acceso a servicios esenciales, administracion de justicia, reconocimiento de emociones, biometria y categorizacion de personas, educacion, gestion laboral, explotacion de vulnerabilidades, scoring social, fuerzas de seguridad, infraestructura critica, control migratorio, policia predictiva, identificacion biometrica remota en espacios publicos, sistemas de recomendacion en redes sociales, scraping de imagenes faciales y manipulacion subliminal.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, puede generar contenido factualmente incorrecto.
- No se documentan sesgos conocidos en la informacion proporcionada.
- El contexto maximo es de 256K tokens, pero las metricas de rendimiento publicadas solo cubren hasta 4096 tokens; el rendimiento a contextos mayores no esta medido.
- La cuantizacion Q4_0 implica perdida de precision frente a los pesos originales; no se publican comparativas de calidad entre ambas versiones.
- El repositorio esta orientado exclusivamente a hardware Qualcomm; no se garantiza soporte en otras plataformas.
- El modelo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un repositorio recien publicado y sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Gemma-4-26B-A4B-it
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint GGUF Q4_0: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/resolve/main/gemma-4-26B_q4_0-it.gguf
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/gemma_4_26b_a4b_it
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Ficha en Qualcomm AI Hub: https://aihub.qualcomm.com/models/gemma_4_26b_a4b_it
- Guia de inicio de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Licencia original: https://ai.google.dev/gemma/apache_2
- Comunidad AI Hub (Slack): https://aihub.qualcomm.com/community/slack
