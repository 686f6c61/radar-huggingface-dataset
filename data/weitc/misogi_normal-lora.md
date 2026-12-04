# WeiTC/misogi_normal-lora

## Resumen

misogi_normal-lora es un adaptador LoRA de personaje publicado por el usuario WeiTC en Hugging Face. Su funcion es inyectar en el modelo base Anima 2B (anima-base-v1.0.safetensors) la identidad visual de un personaje concreto, activado mediante la palabra de activacion `misogi_normal`. El repositorio ocupa aproximadamente 0,1 GB y esta etiquetado como lora, anima, character y misogi_normal.

El modelo base declarado es Anima 2B, un modelo de generacion de imagenes que emplea Qwen3 como codificador de texto. El adaptador se entreno con el tipo de red `networks.lora_anima` con dimension 32 y alpha 16, a una resolucion de 1024x1024 y con un planificador de flow-matching (discrete_flow_shift 3.0). No se especifican el numero de pasos, el tamano del dataset ni la composicion de las imagenes de entrenamiento.

La relevancia de esta ficha es limitada: se trata de un LoRA de personaje sin descargas ni likes en el momento de la consulta, sin benchmarks publicados y sin documentacion sobre el proceso de entrenamiento mas alla de los hiperparametros basicos. Es util unicamente para quien quiera reproducir el personaje en un pipeline Anima 2B y acepte la licencia CreativeML OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (red `networks.lora_anima`) |
| Parametros totales | no disponible (adaptador LoRA, dim 32 / alpha 16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un LoRA de imagen; el codificador de texto es Qwen3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las palabras de activacion y prompts de ejemplo estan en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (inferido del modelo base y del ecosistema Anima; no confirmado en la model card) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre Anima 2B, un modelo de generacion de imagenes con codificador de texto Qwen3. La configuracion de red indicada es `networks.lora_anima` con dimension 32 y alpha 16, lo que implica un factor de escala de 0,5. El entrenamiento se realizo a 1024x1024 con un esquema de flow-matching y un `discrete_flow_shift` de 3.0.

No se documentan el numero de imagenes de entrenamiento, la procedencia del dataset, el numero de pasos, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o captions automaticos. Tampoco se indica si el LoRA cubre solo el bloque UNet/DiT o tambien el codificador de texto. La model card no menciona RLHF, DPO ni ninguna innovacion de decodificacion; es un adaptador de personaje convencional.

## Capacidades

- Generacion de imagenes del personaje `misogi_normal` sobre el modelo base Anima 2B.
- Control de identidad mediante palabra de activacion, con fuerza de LoRA recomendada entre 0,8 y 1,0.
- Composicion de escenas completas: el ejemplo de prompt incluye `1girl, solo, full body`, lo que sugiere soporte para planos de cuerpo entero.
- Compatibilidad con el ecosistema de prompts de Anima 2B (etiquetas tipo danbooru y prompts en ingles).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidades multilingues: no documentadas; los prompts de ejemplo estan en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Ilustracion de personaje consistente: usar el LoRA con fuerza 0,8-1,0 para mantener la identidad de `misogi_normal` en una serie de imagenes con distintos encuadres y fondos.
- Prototipado de arte para fan art: generar variaciones rapidas del personaje a 1024x1024 antes de un render final de mayor calidad.
- Creacion de hojas de personaje: combinar el LoRA con prompts de cuerpo entero y poses multiples para construir una referencia visual del personaje.
- Integracion en pipelines de ComfyUI o Automatic1111: cargar el adaptador junto a Anima 2B y encadenarlo con otros LoRA de estilo, ajustando pesos para evitar saturacion.
- Pruebas de concepto de video o comic: generar fotogramas clave del personaje que luego se animan o se componen en una narrative secuencial.
- Experimentacion con flow-matching: usar el LoRA como caso de estudio de adaptadores de bajo rango sobre un modelo base con planificador flow-matching y shift 3.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre un modelo base de 2B, la VRAM dependera de la precision y del pipeline de Anima 2B, no del adaptador (0,1 GB).
- GPU recomendadas: no disponibles en la model card; por el tamano del modelo base (2B) es plausible que funcione en GPU de consumo, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: no documentadas; el ecosistema habitual para LoRA de difusion incluye ComfyUI, Automatic1111 y diffusers, pero la model card no especifica ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| misogi_normal-lora (WeiTC) | Anima 2B | LoRA dim 32 / alpha 16 | no aplica | creativeml-openrail-m | Hugging Face, 0 descargas |
| LoRA de personaje generico sobre Anima 2B | Anima 2B | variable | no aplica | variable | no disponible |
| LoRA de personaje sobre SDXL | SDXL | variable | no aplica | creativeML OpenRAIL++-M | amplia en Hugging Face |

No se dispone de datos de rendimiento ni de alternativas directamente comparables documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Sin benchmarks ni ejemplos visuales en la model card: imposible verificar la fidelidad del personaje.
- La model card esta mayoritariamente en chino; la documentacion en ingles es minima.
- No se especifica el dataset de entrenamiento, lo que impide evaluar sesgos o riesgo de sobreajuste.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta o artefactos, especialmente con fuerza de LoRA alta.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos y obligacion de compartir la licencia con derivados); conviene revisar sus terminos antes de uso comercial.
- Dependencia estricta del modelo base Anima 2B y del codificador Qwen3; no es portable a otras arquitecturas sin reentrenamiento.
- No hay informacion sobre el idioma de los prompts ni sobre el soporte de texto en la imagen.

## Enlaces

- Hugging Face: https://huggingface.co/WeiTC/misogi_normal-lora
- Modelo base Anima 2B (anima-base-v1.0.safetensors): no disponible como enlace directo en la informacion proporcionada
- Codificador de texto Qwen3: no disponible como enlace directo en la informacion proporcionada
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
