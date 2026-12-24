# qualcomm/SmolLM2-1.7B-Instruct

## Resumen

qualcomm/SmolLM2-1.7B-Instruct es una exportacion optimizada del modelo SmolLM2-1.7B-Instruct de Hugging Face TB, publicada por Qualcomm en su repositorio de Hugging Face. Se trata de un modelo de lenguaje de 1.700 millones de parametros ajustado para instrucciones y conversacion, orientado a inferencia en dispositivo (on-device) sobre plataformas Snapdragon y Dragonwing de Qualcomm. El repositorio incluye artefactos ya compilados (w4a16) para los runtimes Genie y GenieX de Qualcomm, lo que permite desplegarlo sin pasar por el proceso de conversion.

El modelo resuelve el problema de ejecutar un LLM de tamanio mediano en movil, PC con Snapdragon X y placas embebidas de Qualcomm, donde el limite es la memoria y la eficiencia energetica mas que la capacidad de computo. Su relevancia actual radica en que Qualcomm mantiene exportaciones versionadas (v0.70.0, QAIRT 2.51) para una lista amplia de chipsets concretos, lo que facilita la integracion en aplicaciones Android y en dispositivos con NPU/Hexagon.

La ficha se refiere exclusivamente a esta exportacion de Qualcomm; los detalles de arquitectura y entrenamiento heredan de SmolLM2-1.7B-Instruct, aunque la model card de este repositorio no los documenta de forma explicita. La identificacion del paper asociado en las etiquetas es arxiv:2502.02737.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct; no detallada en la model card) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a16 (exportaciones incluidas); el repositorio indica que se puede exportar con configuraciones personalizadas via ai-hub-models |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos pre-exportados para Genie y GenieX/QAIRT (.zip por chipset); libreria declarada: pytorch |

## Arquitectura y entrenamiento

La model card de esta exportacion no describe la arquitectura interna ni el proceso de entrenamiento: se limita a indicar que el modelo es una variante ajustada para instrucciones de SmolLM2-1.7B-Instruct, basada en la implementacion publicada por Hugging Face TB en `HuggingFaceTB/SmolLM2-1.7B-Instruct`. El dato disponible es que se trata de un modelo denso de 1,7B parametros con ajuste para seguimiento de instrucciones y tareas conversacionales.

Lo especifico de este repositorio es la capa de compilacion y diseno de ejecucion para hardware Qualcomm. Qualcomm AI Hub Workbench se encarga de compilar, perfilar y evaluar el modelo, y Qualcomm AI Hub Models (version v0.70.0) proporciona la libreria para exportar con configuraciones propias. Las exportaciones entregadas usan precision w4a16 (pesos en 4 bits y activaciones en 16 bits) sobre QAIRT 2.51 y se ofrecen en dos variantes de runtime: Genie y GenieX/QAIRT.

## Capacidades

- Generacion de texto y conversacion multi-turno con ajuste para instrucciones.
- Seguimiento de instrucciones en tareas de formato y transformacion de texto.
- Generacion y explicacion de codigo basica (heredada del modelo base; no documentada en esta model card).
- Razonamiento y resolucion de problemas de complejidad baja-media (heredado del modelo base; no documentado en esta model card).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento de multiples pasos: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (pipeline declarado: text-generation).
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en aplicaciones Android: el modelo se despliega con Genie/GenieX sobre el chipset del telefono y responde sin salida a red, lo que permite asistentes offline con coste marginal cero y latencia de red inexistente. La idoneidad viene de las exportaciones w4a16 ya listas para chipsets como Snapdragon 8 Elite y Snapdragon 8 Elite Gen 5 for Galaxy.
- Resumen y reescritura de texto en movil: integrado en un flujo de notas o correo, el modelo reformula y condensa contenido sin enviar datos del usuario a la nube, lo que reduce la exposicion de datos personales y el consumo de red.
- PCs con Snapdragon X: en portatiles con X Elite, X Plus 8-Core o X2 Elite se despliega como asistente local del sistema, con los paquetes GenieX/QAIRT proporcionados para QAIRT 2.51. Es adecuado porque el NPU de estos chipsets esta soportado de forma explicita en los listados de descarga.
- Dispositivos industriales y embebidos: las placas Qualcomm SA8775P, Dragonwing IQ-8275 e IQ-9075 figuran entre los destinos soportados, lo que permite asistente de operador, generacion de informes y traduccion de instrucciones en entornos donde no hay conectividad fiable.
- Clasificacion y extraccion de informacion estructurada en local: con prompts de plantilla se puede convertir texto libre en JSON o campos tabulados dentro de la app, sin depender de un servicio externo; adecuado porque el modelo de 1,7B cabe en memoria movil en w4a16.
- Prototipado y evaluacion de modelos on-device: mediante ai-hub-models v0.70.0 se pueden exportar variantes con configuraciones personalizadas y perfilarlas en Qualcomm AI Hub Workbench, lo que sirve para medir latencia y memoria reales antes de un despliegue en produccion.
- Generacion asistida de texto corto en interfaz de usuario: sugerencias de respuesta y autocompletado en teclados y mensajeria, donde el coste por invocacion debe ser minimo y la generacion debe operar dentro del presupuesto de energia del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible de esta exportacion. La model card menciona una seccion "performance summary" con detalles de rendimiento por dispositivo, pero los valores concretos no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: en w4a16, los pesos de 1,7B parametros ocupan aproximadamente 0,85 GB a 4 bits, mas activaciones y cache KV; el pico real depende de la longitud de contexto y de la implementacion, ambos no disponibles.
- GPU recomendadas: las GPU de escritorio no son el destino previsto. Los chipsets objetivo son Snapdragon 8 Elite, Snapdragon 8 Elite For Galaxy, Snapdragon 8 Elite Gen 5 For Galaxy, Snapdragon 8 Elite Gen 6 y Gen 6 Extreme, Snapdragon X Elite, X Plus 8-Core, X2 Elite, Qualcomm Dragonwing IQ-8275, IQ-9075 y Qualcomm SA8775P.
- Cabe en GPU de consumo: la model card no menciona GPU de consumo; el soporte declarado es para NPU/Hexagon de Qualcomm. No disponible para RTX 4090 ni similares en esta exportacion.
- Opciones de despliegue: Genie runtime (con aviso de que su soporte se declarara obsoleto proximamente), GenieX/QAIRT, Qualcomm AI Hub Workbench para compilacion y perfilado, y la libreria ai-hub-models v0.70.0 para exportacion personalizada. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino principal |
|---|---|---|---|---|
| qualcomm/SmolLM2-1.7B-Instruct | 1,7B | no disponible | Apache 2.0 | On-device en chipsets Qualcomm (Genie/GenieX) |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,7B | no disponible en esta ficha | Apache 2.0 | Inferencia general en PyTorch/transformers |
| Otros modelos de 1-2B para on-device | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es con el original de Hugging Face TB: misma familia, mismo numero de parametros y misma licencia, pero la exportacion de Qualcomm anade artefactos compilados por chipset y runtime de ejecucion en NPU. No se dispone de datos para comparar rendimiento numerico entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card de esta exportacion.
- Riesgo de alucinacion: inherente a un modelo de 1,7B con ajuste de instrucciones; no hay evaluaciones de fidelidad publicadas aqui.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles; conviene verificarlos en la documentacion del modelo base antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se deben mantener los avisos de licencia y de atribucion correspondientes. Las marcas Qualcomm, Snapdragon y Dragonwing estan sujetas a sus propias condiciones de uso.
- Dependencia de version: los artefactos Genie se vinculan a QAIRT 2.51 y a ai-hub-models v0.70.0; versiones distintas pueden requerir reexportar.
- Aviso de deprecacion: la model card indica que el soporte de Genie sera obsoleto proximamente, por lo que las nuevas integraciones deberian orientarse a GenieX/QAIRT.
- Los artefactos estan empaquetados por chipset: usar el paquete correspondiente al hardware destino, ya que no son intercambiables entre plataformas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion de la comunidad sobre estos artefactos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SmolLM2-1.7B-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/smollm2_1_7b_it
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Paper referenciado (arxiv): https://arxiv.org/abs/2502.02737
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
