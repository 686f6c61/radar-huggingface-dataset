# omko-ai/Omko-SpeakerID-2MB-STM32N6-ONNX

## Resumen

Omko-SpeakerID-2MB-STM32N6-ONNX es un modelo de identificacion de hablante (speaker identification) en formato ONNX, desarrollado por omko-ai y disenado especificamente para ejecutarse en el microcontrolador STM32N6 de STMicroelectronics, que incorpora una NPU (Neural-ART). El modelo ocupa aproximadamente 2 MB y trabaja con cuantizacion INT8, lo que lo hace apto para inferencia en streaming sobre hardware embebido con memoria y computo muy limitados.

Su relevancia radica en que traslada una tarea de clasificacion de audio, habitualmente reservada a servidores o GPUs, a un microcontrolador de bajo consumo. Esto habilita autenticacion por voz, personalizacion de dispositivos y deteccion de locutor en el borde (edge), sin depender de la nube ni de conexiones de red. El pipeline declarado en Hugging Face es `audio-classification` y la libreria es ONNX.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos. La licencia indicada es "ooml" (etiquetada como `license:other`), cuyos terminos concretos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de audio en ONNX; no se especifica si es CNN, transformer o híbrido) |
| Parametros totales | no disponible (el identificador sugiere un tamano de modelo de ~2 MB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; no se especifica ventana de audio) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible (tarea independiente del idioma; solo se identifica al hablante) |
| Licencia | ooml (`license:other`) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los tags indican que es un modelo de identificacion de hablante orientado a la NPU Neural-ART del STM32N6, con cuantizacion INT8 y capacidad de procesamiento en streaming. El identificador "2MB" sugiere un modelo compacto de aproximadamente 2 MB, coherente con las restricciones de memoria de un microcontrolador.

Tampoco se especifican el numero de tokens de audio, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste como RLHF o DPO. No hay datos publicados sobre innovaciones tecnicas concretas (por ejemplo, atencion lineal o decodificacion especulativa) en la informacion disponible.

## Capacidades

- Identificacion de hablante (speaker identification) y reconocimiento de locutor (speaker recognition) a partir de audio.
- Clasificacion de audio en streaming, adecuada para procesamiento continuo en tiempo real sobre hardware embebido.
- Inferencia cuantizada en INT8 optimizada para la NPU Neural-ART del STM32N6.
- Ejecucion en microcontrolador con aproximadamente 2 MB de huella de modelo, sin necesidad de GPU ni de nube.
- Integracion con el ecosistema OpenMV, segun los tags del repositorio.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Autenticacion por voz en dispositivos empotrados: el modelo puede verificar la identidad del usuario a partir de su voz directamente en el STM32N6, sin enviar audio a un servidor, lo que reduce la latencia y protege la privacidad.
- Personalizacion de dispositivos de consumo: un altavoz, wearable o electrodomestico inteligente puede reconocer al miembro de la familia que habla y ajustar perfiles, volumen o contenidos en funcion del locutor.
- Control de acceso fisico: cerraduras o terminales con microcontrolador pueden validar al hablante antes de desbloquear, usando la NPU integrada y un modelo de 2 MB.
- Deteccion de locutor en sistemas de vigilancia o domotica: identificar quien habla en un entorno con varios usuarios para activar rutinas o registrar eventos, procesando el audio localmente en streaming.
- Robotica educativa y plataformas OpenMV: proyectos de vision y audio en microcontroladores que incorporan reconocimiento de locutor como parte de una interaccion multimodal sin conexion.
- Ahorro energetico en aplicaciones de borde: al ejecutarse en la NPU del STM32N6 con cuantizacion INT8, el modelo permite mantener la identificacion de hablante activa de forma continua en dispositivos alimentados por bateria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el modelo esta pensado para la NPU Neural-ART del microcontrolador STM32N6 con cuantizacion INT8 y un tamano aproximado de 2 MB.
- GPU recomendadas: no disponibles; el destino es hardware embebido STM32N6, no GPU de servidor.
- Compatibilidad con GPU de consumo: no aplica; el modelo esta orientado a microcontrolador, no a RTX 4090 ni similares.
- Opciones de despliegue: runtime ONNX sobre la NPU Neural-ART del STM32N6; integracion con el ecosistema OpenMV segun los tags. No se indican opciones como vLLM, llama.cpp, Ollama o TGI, que no son relevantes para este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los modelos habituales de identificacion de hablante (por ejemplo, ECAPA-TDNN o modelos basados en embeddings como x-vector) no aparecen referenciados en el repositorio, por lo que no es posible establecer una comparativa con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia "ooml" (`license:other`): los terminos concretos no estan detallados en la informacion disponible, por lo que debe revisarse antes de cualquier uso comercial.
- No se especifican sesgos conocidos, tasas de alucinacion ni limitaciones de idioma o de contexto de audio.
- Al ser un modelo de identificacion de hablante, su rendimiento puede verse afectado por ruido ambiental, calidad del microfono y variabilidad de la voz; no se documentan metricas de robustez.
- No hay resultados de benchmarks publicados que permitan evaluar su precision frente a alternativas.
- El modelo esta atado a un hardware concreto (STM32N6 con NPU Neural-ART); su portabilidad a otras plataformas no esta documentada.
- No se indica el tamano real de la ventana de audio en streaming ni el numero de hablantes soportados.

## Enlaces

- Hugging Face: https://huggingface.co/omko-ai/Omko-SpeakerID-2MB-STM32N6-ONNX
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
