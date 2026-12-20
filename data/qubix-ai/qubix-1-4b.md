# qubix-ai/Qubix-1.4B

## Resumen

Qubix-1.4B es un modelo de generacion de texto en formato GGUF publicado por qubix-ai, derivado del modelo base Qwen/Qwen3.5-0.8B. Aunque la etiqueta comercial del repositorio indica "1.4B", el recuento real de parametros de los pesos es de aproximadamente 752 millones (0,75B), tal como el propio autor aclara en la model card: el nombre es una marca de producto y no implica un modelo preentrenado de 1.400 millones de parametros.

El modelo se distribuye unicamente como archivo GGUF para ejecucion con llama.cpp (y llama-cpp-python), con cuantizacion generada mediante imatrix. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 0,5 GB, lo que lo hace adecuado para entornos con recursos limitados.

Su relevancia actual radica en ofrecer una variante cuantizada y lista para despliegue local de la arquitectura Qwen3.5, con soporte de plantilla de chat y tokenizer exportados en el propio GGUF, pensada para inferencia en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun modelo base Qwen/Qwen3.5-0.8B) |
| Parametros totales | ~752.393.024 (aproximadamente 0,75B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura n_ctx=4096 |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qubix-1.4.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 con aproximadamente 0,75B de parametros. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponderian al modelo base y no se documentan en este repositorio.

La innovacion principal de este repositorio es la cuantizacion GGUF realizada con imatrix, orientada a preservar la calidad de los pesos tras la compresion para su uso con llama.cpp. El GGUF incluye el tokenizer y los metadatos de la plantilla de chat exportados junto al modelo, con los tokens especiales nativos de Qwen (`<|im_start|>` y `<|im_end|>`), que no han sido renombrados. El autor advierte explicitamente de que no debe sustituirse la plantilla por una plantilla personalizada adivinada, ya que podria romper los limites de rol y el manejo de fin de mensaje.

## Capacidades

- Generacion de texto conversacional en un unico turno o en conversaciones multi-turno mediante plantilla de chat.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-0.8B (no se documentan capacidades especificas en la model card).
- Soporte de plantilla de chat con tokens especiales nativos de Qwen (`<|im_start|>`, `<|im_end|>`).
- Compatibilidad con llama.cpp y llama-cpp-python para inferencia local.
- No incluye proyector multimodal: el runner incluido es solo de texto y no carga `mmproj-F32.gguf`.
- No implementa ejecucion de herramientas ni acciones externas: cualquier protocolo de enrutamiento de herramientas debe implementarse y probarse en el runtime.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Chat local en equipos con recursos limitados: el modelo, de ~0,75B de parametros en GGUF, puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp, sirviendo como asistente conversacional basico sin conexion.
- Prototipado rapido de aplicaciones de texto: gracias a su tamano reducido y a la licencia Apache 2.0, es adecuado para validar pipelines de generacion de texto y plantillas de chat antes de escalar a modelos mayores.
- Integracion en aplicaciones de escritorio o embebidas: el formato GGUF y el bajo consumo de memoria permiten incrustar el modelo en herramientas locales donde no es viable un modelo de varios miles de millones de parametros.
- Educacion y experimentacion con cuantizacion: el repositorio sirve como ejemplo practico de cuantizacion con imatrix y de exportacion de tokenizer y plantilla de chat en GGUF.
- Generacion de texto en entornos sin GPU: con llama.cpp en CPU, puede utilizarse para tareas de generacion de texto de baja latencia en servidores sin acelerador.
- Base para ajustes o derivados: al estar bajo Apache 2.0 y partir de Qwen3.5-0.8B, puede servir como punto de partida para experimentos de fine-tuning o para comparar el efecto de la cuantizacion frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0,75B de parametros en GGUF, el modelo ocupa del orden de 0,5 GB en disco y puede cargarse integramente en memoria en la mayoria de configuraciones.
- GPU recomendadas: no se especifican; el ejemplo de uso emplea `n_gpu_layers=-1` para descargar todas las capas a GPU si hay una disponible.
- Cabe en GPU de consumo: si, al tratarse de un modelo de ~0,75B en GGUF; el autor no detalla modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (requiere una build reciente con soporte de arquitectura Qwen3.5) y llama-cpp-python; el repositorio incluye un runner Python (`run.py`) con conversacion de terminal temporal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qubix-1.4B | ~0,75B | no disponible (ejemplo con 4096) | GGUF | Apache 2.0 | Cuantizacion imatrix de Qwen3.5-0.8B; solo texto |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | no disponible en la informacion | Modelo base del que deriva Qubix-1.4B |
| Otros modelos de ~0,5B-1B en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- El nombre "1.4B" es una marca de producto: el modelo tiene aproximadamente 0,75B de parametros, no 1.400 millones.
- Riesgo de alucinacion: como modelo de ~0,75B, la model card advierte de que no debe afirmar haber usado herramientas, abierto archivos, cambiado ajustes, navegado en vivo ni completado acciones externas sin evidencia del runtime.
- El runner incluido es un ejemplo basico de chat de texto: no proporciona control de escritorio, memoria persistente, acceso a archivos, acceso web ni ejecucion de herramientas Qubix.
- No incluye capacidades multimodales: no se carga ningun proyector multimodal y no se requiere `mmproj-F32.gguf` para el runner de solo texto.
- La plantilla de chat no debe sustituirse por una plantilla personalizada adivinada; hacerlo puede romper los limites de rol, el manejo de fin de mensaje o la generacion.
- Requiere una build reciente de llama.cpp con soporte de arquitectura Qwen3.5; en algunos sistemas instalar llama-cpp-python puede exigir un wheel precompilado compatible o una compilacion local.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qubix-ai/Qubix-1.4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
