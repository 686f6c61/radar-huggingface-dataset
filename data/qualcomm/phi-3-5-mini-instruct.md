# qualcomm/Phi-3.5-mini-instruct

## Resumen

Phi-3.5-mini-instruct es un modelo de lenguaje de 3.800 millones de parametros desarrollado originalmente por Microsoft, basado en la familia Phi-3 y entrenado con datos sinteticos y contenido web publico filtrado, con enfasis en datos densos en razonamiento. Esta ficha concreta corresponde a la version redistribuida por Qualcomm, que ha exportado y optimizado el modelo para su despliegue en dispositivos con chipset Snapdragon mediante el runtime GENIE y el SDK QAIRT.

El modelo resuelve el problema de ejecutar un LLM de calidad razonable completamente en local, sin conexion y en hardware movil o de PC ligero. Qualcomm proporciona assets pre-exportados en cuantizacion w4a16 (con algunas capas en w8a16) para chipsets Snapdragon X2 Elite, X Elite y X Plus 8-Core, con ventanas de contexto configurables de 512 a 4096 tokens.

Es relevante ahora porque permite integrar generacion de texto en aplicaciones Android y Windows on ARM con latencia aceptable y sin depender de la nube. La version original soporta 128K tokens de contexto, pero la exportacion de Qualcomm limita la longitud de contexto practica a 4096 tokens, un compromiso tipico del despliegue on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3) |
| Parametros totales | 3.800 millones (3,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512, 1024, 2048, 3072 y 4096 tokens en la exportacion de Qualcomm; 128K en el modelo original de Microsoft |
| Tipos de cuantizacion | w4a16 con algunas capas en w8a16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo original de Microsoft es multilingue) |
| Licencia | MIT |
| Formato de pesos | assets pre-exportados para GENIE/QNN (archivos binarios de contexto QNN); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 3,8B parametros, perteneciente a la familia Phi-3 de Microsoft. El entrenamiento original combino datos sinteticos de alta calidad con webs publicas filtradas, orientados a razonamiento denso. El proceso de alineamiento incluyo supervised fine-tuning, optimizacion con PPO (proximal policy optimization) y DPO (direct preference optimization) para mejorar el seguimiento de instrucciones y la seguridad.

La contribucion especifica de Qualcomm no es el entrenamiento, sino la exportacion y optimizacion: compilacion mediante Qualcomm AI Hub Workbench, cuantizacion w4a16 con capas selectivas en w8a16 y empaquetado para el runtime GENIE con un prompt processor de 128 tokens de longitud de entrada. No se detallan en la informacion proporcionada innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto e instrucciones en modo chat (modelo instruct).
- Razonamiento denso sobre problemas de complejidad media, segun el diseno del dataset de entrenamiento.
- Generacion de codigo y matematicas basicas e intermedias (capacidad heredada del modelo base).
- Ejecucion completamente on-device, sin conexion a red.
- Soporte de contexto configurable hasta 4096 tokens en la exportacion de Qualcomm.
- Capacidades multilingues heredadas del modelo original (idiomas concretos no disponibles en la informacion proporcionada).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta version.

## Casos de uso

- Asistentes de texto en aplicaciones Android: integracion via GENIE para autocompletado, resumen y reescritura sin enviar datos a la nube, aprovechando la cuantizacion w4a16 para reducir huella de memoria.
- Procesamiento de documentos en local en PCs Snapdragon X Elite: resumen y extraccion de informacion de documentos de hasta 4096 tokens, con respuesta a 10,2 tokens/s en X Elite y 34,25 tokens/s en X2 Elite.
- Chatbots embebidos en dispositivos de campo sin conectividad: el modelo corre en el chipset sin red, adecuado para entornos industriales o remotos.
- Prototipado rapido de funciones de generacion de texto en Windows on ARM: uso del SDK QAIRT 2.43 y los assets pre-exportados para validar experiencias de usuario antes de invertir en infraestructura cloud.
- Filtrado y clasificacion de texto on-device: tareas de moderacion o etiquetado ligero ejecutadas localmente para preservar la privacidad del contenido del usuario.
- Educacion y demostraciones de IA local: despliegue en dispositivos Snapdragon para talleres y pruebas de concepto de LLM en el borde, con contexto de 512 a 4096 tokens.
- Asistentes de redaccion en aplicaciones de productividad movil: generacion de borradores y respuestas sugeridas con latencia aceptable en X2 Elite (34,25 tokens/s).

## Benchmarks y rendimiento

La informacion proporcionada solo incluye metricas de velocidad de generacion (response rate) medidas por Qualcomm, no resultados de benchmarks academicos como MMLU, HumanEval o GSM8K.

| Modelo | Runtime | Precision | Chipset | Contexto | Tokens/s |
|---|---|---|---|---|---|
| Phi-3.5-Mini-Instruct | QNN_CONTEXT_BINARY | w4a16 | Snapdragon X2 Elite | 4096 | 34,25 |
| Phi-3.5-Mini-Instruct | QNN_CONTEXT_BINARY | w4a16 | Snapdragon X Elite | 4096 | 10,2 |
| Phi-3.5-Mini-Instruct | QNN_CONTEXT_BINARY | w4a16 | Dragonwing IQ-X7181 | 4096 | 10,2 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo cuantizado w4a16 ocupa aproximadamente 2 GB de pesos (3,8B parametros a 4 bits), mas overhead de activaciones y cache KV; el requisito exacto no esta disponible en la informacion proporcionada.
- Hardware objetivo: chipsets Qualcomm Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core y Dragonwing IQ-X7181.
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090); los assets son binarios QNN especificos de chipset.
- Despliegue: runtime GENIE con QAIRT SDK 2.43.1 o superior; exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- Latencia y throughput: 34,25 tokens/s en X2 Elite y 10,2 tokens/s en X Elite e IQ-X7181 con contexto de 4096 tokens.
- El modelo original de Microsoft puede desplegarse en GPU con vLLM, llama.cpp, Ollama o TGI, pero esta exportacion concreta no.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue on-device Qualcomm |
|---|---|---|---|---|
| Phi-3.5-mini-instruct (Qualcomm) | 3,8B | 4096 (exportacion); 128K (original) | MIT | Si, via GENIE |
| Phi-3.5-mini-instruct (Microsoft) | 3,8B | 128K | MIT | No especifico |
| Otros modelos de ~3-4B para movil | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento comparativo con otros modelos de la misma categoria, por lo que la comparativa de calidad queda como no disponible.

## Limitaciones y advertencias

- La exportacion de Qualcomm limita el contexto a 4096 tokens, muy por debajo de los 128K del modelo original.
- La cuantizacion w4a16 puede degradar la calidad frente al modelo en precision completa; no se aportan metricas de esa degradacion.
- Riesgo de alucinacion inherente a los LLM de este tamano, especialmente en tareas de conocimiento factual.
- Sesgos potenciales heredados de los datos de entrenamiento (datos sinteticos y web filtrada); no se detallan sesgos concretos.
- La licencia MIT permite uso comercial, pero la model card de Qualcomm impone restricciones de uso: prohibe aplicaciones de servicios esenciales, justicia, reconocimiento emocional, biometria, educacion, empleo, explotacion de vulnerabilidades, puntuacion social, fuerzas de seguridad, infraestructura critica, migracion, policia predictiva, identificacion biometrica remota en espacios publicos, recomendadores de redes sociales, scraping de imagenes faciales y manipulacion subliminal.
- Los assets son especificos de chipset y version de SDK; no son portables a otro hardware sin reexportacion.
- Idiomas soportados no documentados en esta version; verificar antes de desplegar en produccion multilingue.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Phi-3.5-mini-instruct
- Modelo original de Microsoft: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Licencia del modelo original: https://huggingface.co/microsoft/Phi-3.5-mini-instruct/blob/main/LICENSE
- Paper tecnico Phi-3: https://arxiv.org/abs/2404.14219
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/phi_3_5_mini_instruct
- Tutorial de despliegue LLM on-device: https://github.com/quic/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/phi_3_5_mini_instruct
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Comunidad Slack de AI Hub: https://aihub.qualcomm.com/community/slack
- Contacto de soporte: mailto:ai-hub-support@qti.qualcomm.com
