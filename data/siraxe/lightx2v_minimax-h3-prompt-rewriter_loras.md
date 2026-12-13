# siraxe/lightx2v_MiniMax-H3-Prompt-Rewriter_loras

## Resumen

Este repositorio contiene un conjunto de adaptadores LoRA para reescritura de prompts (prompt rewriting) construidos sobre el modelo Qwen3.8-27B, orientados al ecosistema MiniMax H3. El autor publica dos variantes, FL2VA y Ref2VA, derivadas de los modelos base `lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA` y `lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA`, respectivamente. El objetivo declarado es transformar instrucciones breves o ambiguas en prompts detallados y estructurados, presumiblemente para alimentar pipelines de generacion de video o imagen dentro de ComfyUI.

El paquete esta pensado para integrarse en ComfyUI mediante el nodo nativo Generate Text (`TextGenerateV2`) junto con el cargador `LoadLoraTextEncoder`, sin necesidad de nodos personalizados adicionales. Los pesos se distribuyen en formato safetensors en bf16 con rango 32, ya convertidos para el cargador nativo, y el repositorio ocupa 4,2 GB. La model card esta redactada integramente en ingles y no documenta datos de entrenamiento, licencia ni resultados de evaluacion.

La relevancia de esta publicacion es practica y acotada: no se trata de un modelo fundacional nuevo, sino de un artefacto de adaptacion para un caso de uso muy concreto (reescritura de prompts en flujos de trabajo de generacion visual). Su interes para desarrolladores radica en la integracion con ComfyUI y en la posibilidad de alternar entre un encoder de 27B y otro de 9B dentro del mismo flujo de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3.8-27B); no disponible el detalle exacto de la arquitectura base |
| Parametros totales | no disponible (el modelo base se denomina Qwen3.8-27B; el tamano del adaptador LoRA no se especifica) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores en bf16 (rango 32); la model card menciona un encoder en formato `w4a8` para el flujo de ejemplo |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (variantes `*_comfy.safetensors` para el cargador nativo de ComfyUI) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 en bf16 aplicado sobre el modelo Qwen3.8-27B, que actua como text encoder dentro de ComfyUI. La model card no detalla la arquitectura interna del modelo base mas alla de su identificador, ni describe el proceso de entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documenta la funcion de perdida ni la duracion del entrenamiento.

La innovacion tecnica destacable es de caracter operativo: los LoRA se convierten en tiempo de ejecucion para encajar con el cargador `LoadLoraTextEncoder` del nodo nativo `TextGenerateV2`, de modo que el usuario solo debe apuntar el cargador al fichero `.safetensors`. Existen dos variantes funcionales, FL2VA y Ref2VA, presumiblemente orientadas a distintos tipos de entrada (texto a video/imagen frente a referencia a video/imagen), aunque la model card no explica la diferencia entre ambas mas alla de los nombres.

## Capacidades

- Reescritura de prompts: transforma instrucciones breves en descripciones detalladas y estructuradas, segun el proposito declarado del proyecto.
- Generacion de texto: hereda la capacidad de generacion del text encoder Qwen3.8-27B subyacente.
- Integracion nativa en ComfyUI mediante los nodos `CLIPLoader`, `LoadLoraTextEncoder` y `TextGenerateV2`.
- Compatibilidad con nodos ComfyUI-QwenVL (rama especifica con cambios) a traves del nodo QwenVL (GGUF) u otros cargadores de LoRA para LLM.
- Alternancia entre encoders de 27B y 9B dentro del mismo flujo de trabajo de ejemplo.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Enriquecimiento de prompts en ComfyUI: el LoRA se carga sobre el text encoder y se ejecuta en `TextGenerateV2` para expandir una idea escueta en un prompt completo antes de pasarlo a un pipeline de generacion visual.
- Estandarizacion de prompts en produccion audiovisual: permite fijar una plantilla de reescritura comun para todos los operadores de un estudio, reduciendo la variabilidad entre prompts escritos por distintas personas.
- Prototipado rapido de flujos texto-a-video o referencia-a-video: las variantes FL2VA y Ref2VA cubren dos modos de entrada distintos dentro del mismo entorno, lo que simplifica las pruebas comparativas.
- Migracion entre tamanos de encoder: el flujo de ejemplo permite alternar entre el encoder de 27B y el de 9B, util para desplegar en hardware limitado y subir de calidad cuando haya GPU disponible.
- Investigacion sobre reescritura de prompts: sirve como punto de partida para experimentar con LoRA de rango 32 sobre un encoder grande en tareas de reformulacion controlada.
- Integracion en herramientas de terceros: al ser un LoRA en safetensors, puede cargarse con otros cargadores de LoRA para LLM fuera de ComfyUI, lo que facilita su incorporacion en scripts propios de generacion de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 4,2 GB, pero corresponde solo a los adaptadores; el modelo base de 27B en bf16 requiere del orden de decenas de GB, y la model card sugiere un encoder cuantizado `w4a8` para reducir requisitos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del encoder base, un modelo de 27B en precision completa exige GPU de clase profesional (A100, H100) o varias GPU consumer.
- Cabe en GPU consumer: no confirmado. La variante de encoder de 9B mencionada en el flujo de ejemplo es mas viable en GPU consumer, pero no se detallan requisitos.
- Opciones de despliegue: ComfyUI (nodos nativos `CLIPLoader`, `LoadLoraTextEncoder`, `TextGenerateV2`), nodos ComfyUI-QwenVL con nodo QwenVL (GGUF), y otros cargadores de LoRA para LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| siraxe/lightx2v_MiniMax-H3-Prompt-Rewriter_loras (este) | LoRA sobre base de 27B | no disponible | no disponible | safetensors (bf16, rango 32) | Hugging Face, 0 descargas |
| lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA | 27B (base) | no disponible | no disponible | no disponible | Hugging Face |
| lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA | 27B (base) | no disponible | no disponible | no disponible | Hugging Face |
| nynxz/Qwen3.5-9B (version LoRA alternativa citada) | 9B (base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo base sin informacion sobre su dataset, no puede descartarse la herencia de sesgos del mismo.
- Riesgo de alucinacion: no evaluado. Al tratarse de un reescritor de prompts, puede introducir detalles no solicitados en la descripcion generada.
- Limitacion de idioma: el repositorio declara unicamente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; debe consultarse con el autor antes de desplegarlo en produccion.
- Madurez: el repositorio tiene 0 descargas y 4 likes, con creacion en noviembre de 2026, lo que indica una adopcion muy limitada y escasa validacion por parte de la comunidad.
- Dependencia del ecosistema: la integracion recomendada esta ligada a ComfyUI y a los modelos base de lightx2v; cambios en esos nodos o en los encoders pueden romper la compatibilidad.
- Falta de documentacion tecnica: no se detallan datos de entrenamiento, hiperparametros, evaluacion ni diferencias funcionales precisas entre FL2VA y Ref2VA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/siraxe/lightx2v_MiniMax-H3-Prompt-Rewriter_loras
- Modelo base FL2VA: https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA
- Modelo base Ref2VA: https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Version LoRA sobre Qwen3.5-9B: https://huggingface.co/nynxz/Qwen3.5-9B
- Directorio comfy del repositorio: https://huggingface.co/siraxe/lightx2v_MiniMax-H3-Prompt-Rewriter_loras/tree/main/comfy
- Flujo de trabajo de ejemplo (FL2VA): https://huggingface.co/siraxe/lightx2v_MiniMax-H3-Prompt-Rewriter_loras/blob/main/comfy/H3_FL2VA_prompt_gen_27B_9B.json
- Repositorio ComfyUI-QwenVL: https://github.com/siraxe/ComfyUI-QwenVL
- Flujo de ejemplo de mejora de prompts: https://github.com/siraxe/ComfyUI-QwenVL/blob/main/example_workflows/Q3.8_27B_H3_promt_enhance.json
