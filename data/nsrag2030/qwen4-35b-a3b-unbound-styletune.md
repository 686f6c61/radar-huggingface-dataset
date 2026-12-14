# nsrag2030/Qwen4-35B-A3B-Unbound-Styletune

## Resumen

Qwen4-35B-A3B-Unbound-Styletune es un modelo de lenguaje de tipo merge publicado por el usuario nsrag2030 en Hugging Face. Se construye combinando dos modelos derivados de la familia Qwen4: nokeepai/Qwen4-35B-A3B-Unbound (version 1.4) y Gryphe/Qwen4-35B-A3B-StyleTune. El objetivo declarado es conservar el comportamiento sin censura y las correcciones de razonamiento de Unbound v1.4, aplicando al mismo tiempo el estilo de prosa creativa de StyleTune.

Tecnicamente no se trata de un entrenamiento nuevo, sino de una fusion selectiva: el backbone completo del transformer (40 capas, capas MoE y el componente denominado Engram) se toma intacto de Unbound v1.4, mientras que unicamente la proyeccion de salida (`lm_head.weight`) se mezcla con una ponderacion 0,80/0,20 entre StyleTune y Unbound v1.4. El resultado es un modelo orientado a roleplay, escritura creativa y conversacion, con un pipeline declarado de image-text-to-text.

El modelo es relevante para quienes trabajan con modelos abiertos sin censura y buscan un tono de escritura menos estereotipado sin sacrificar las capacidades de razonamiento y tool calling del modelo base. El repositorio ocupa 113,7 GB y los pesos completos declarados en los metadatos del Hub son 56.823.261.843 parametros, lo que sugiere un modelo MoE con aproximadamente 35B de parametros activos (A3B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, con componente Engram), 40 capas |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | aproximadamente 35B (segun nomenclatura A3B, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un merge, no un entrenamiento desde cero. La receta declarada en la model card es explicita: el backbone del transformer (todas las 40 capas, incluidas las capas MoE y el componente Engram) se copia con peso 1,00 desde nokeepai/Qwen4-35B-A3B-Unbound v1.4, preservando su alineamiento sin rechazos, razonamiento, tool calling y las correcciones de ritmo e idioma de la version 1.4. La unica modificacion es la proyeccion de salida (`lm_head.weight`), que se fusiona con pesos 0,80 para Gryphe/Qwen4-35B-A3B-StyleTune y 0,20 para Unbound v1.4, con el fin de orientar la seleccion de tokens hacia una prosa creativa mas natural y menos cliches, anclando al mismo tiempo los tokens especiales de la version 1.4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en los modelos de origen; la model card no los detalla. La innovacion tecnica destacable es precisamente la estrategia de merge quirurgico sobre `lm_head`, que permite modificar el estilo de generacion sin alterar el resto de la red. La model card recomienda el template ChatML y mantener el modo de razonamiento (etiquetas think) activado en esfuerzo bajo para roleplay y escritura creativa.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y ficcion.
- Razonamiento con modo thinking (etiquetas think) configurable en nivel de esfuerzo.
- Tool calling y function calling, heredados del backbone de Unbound v1.4.
- Comportamiento sin censura (zero-refusal) segun la model card del modelo base.
- Pipeline declarado image-text-to-text, lo que sugiere capacidad multimodal de entrada (imagen y texto); no se detalla en la model card.
- Soporte de conversaciones multi-turno mediante template ChatML.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Integracion con SillyTavern mediante preset incluido en el repositorio (`sillytavern_qwen4_unbound_v1_4.json`).

## Casos de uso

- Roleplay conversacional: el modelo esta disenado para mantener personajes y estilo narrativo en conversaciones largas, con el preset de SillyTavern incluido y el modo thinking en esfuerzo bajo para respuestas agiles.
- Escritura creativa y ficcion: la fusion de `lm_head` con StyleTune reduce cliches y produce prosa mas natural, adecuada para generar relatos, dialogos y descripciones.
- Generacion de dialogos para videojuegos o narrativa interactiva: el comportamiento sin censura permite cubrir tramas adultas o violentas sin rechazos, util en prototipado de contenido ficticio.
- Asistente de escritura sin filtros: para autores que necesitan explorar tonos, temas o voces que otros modelos rechazan, manteniendo coherencia estilistica.
- Agentes con tool calling en entornos de creacion de contenido: el backbone conserva las capacidades de llamada a funciones de Unbound v1.4, lo que permite orquestar busquedas, generacion de imagenes u otras herramientas desde un flujo narrativo.
- Despliegue local con cuantizacion GGUF: el repositorio GGUF asociado permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, util para escritores que trabajan sin conexion.
- Experimentacion en investigacion sobre merges: sirve como caso de estudio de como una modificacion unicamente en `lm_head` altera el estilo sin tocar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56,8B parametros totales, en precision BF16 se necesitarian aproximadamente 114 GB de VRAM; en cuantizacion de 8 bits, unos 57 GB; en 4 bits, unos 29-32 GB.
- GPU recomendadas: para BF16, multiples A100 80GB o H100 80GB; para cuantizaciones de 8 bits, una A100 80GB o H100; para 4 bits, una RTX 4090 (24 GB) puede resultar justa y una RTX 5090 o A6000 de 48 GB seria mas holgada.
- Cabe en GPU de consumo: probablemente en 4 bits con GPUs de 24 GB o mas, aunque el modelo es MoE y el reparto de expertos puede afectar al rendimiento; no hay datos confirmados.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp u Ollama mediante los GGUF del repositorio asociado, y potencialmente vLLM o TGI si el soporte de la arquitectura Qwen4 MoE esta disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Styletune | 56,8B totales (aprox. 35B activos) | no disponible | no disponible | Merge de roleplay y escritura creativa sin censura |
| nokeepai/Qwen4-35B-A3B-Unbound (v1.4) | mismo backbone | no disponible | no disponible | Sin censura, razonamiento y tool calling |
| Gryphe/Qwen4-35B-A3B-StyleTune | mismo backbone | no disponible | no disponible | Estilo de prosa creativa |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un merge, hereda los sesgos y limitaciones de los modelos de origen, que no se detallan en la model card.
- El comportamiento sin censura implica riesgo de generar contenido ofensivo, ilegal o danino; requiere moderacion en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; es imprescindible verificar las licencias de los modelos base antes de desplegarlo.
- La longitud de contexto y los idiomas soportados no estan documentados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- La modificacion del `lm_head` puede degradar capacidades no estilisticas (razonamiento, tool calling) de forma sutil; se recomienda evaluar antes de usar en produccion.
- El pipeline declarado image-text-to-text no se detalla en la model card; la capacidad multimodal debe verificarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune
- GGUF: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Modelo base Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
