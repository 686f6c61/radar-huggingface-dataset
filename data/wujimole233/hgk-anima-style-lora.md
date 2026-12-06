# wujimole233/hgk-anima-style-lora

## Resumen

HGK Anima Style LoRA (V3 final, epoch 18) es un adaptador de estilo de bajo rango (LoRA) para generacion de imagenes, entrenado sobre el modelo base `circlestone-labs/Anima` (pesos `anima-base-v1.0.safetensors`). Lo publica el usuario wujimole233 en Hugging Face y su funcion es transferir un estilo de ilustracion de anime japones concreto a las generaciones del modelo base, sin necesidad de reentrenar el modelo completo. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de difusion que modifica el comportamiento del UNet del modelo Anima.

El adaptador esta pensado para usarse en ComfyUI mediante el nodo `LoraLoaderModelOnly` y se activa con la palabra disparadora `@hgkstyle` al inicio del prompt positivo. El autor declara compatibilidad tanto con la variante Anima 1.2b Turbo (pocas pasos, CFG 1.0) como con Anima Base (mas pasos, CFG 4.0-5.5), y proporciona rangos de peso y resoluciones recomendadas para cada caso. El repositorio ocupa 0.4 GB y contiene un unico archivo safetensors de rango 64 y alpha 32.

La relevancia de esta ficha es acotada: se trata de un LoRA de estilo de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin benchmarks publicados. Resulta util como referencia para quienes ya trabajan con el ecosistema Anima y quieren incorporar un estilo de ilustracion concreta, pero no aporta capacidades nuevas al modelo base ni dispone de documentacion tecnica extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet (`networks.lora_anima`), rango 64 / alpha 32, solo UNet, precision bf16 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Anima no se detalla en la informacion) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors bf16; el autor no documenta cuantizaciones del LoRA) |
| Idiomas soportados | no disponible (los prompts del ejemplo estan en ingles; la model card esta en ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`hgk_anima_v3-000018.safetensors`) |
| Modelo base | `circlestone-labs/Anima` (`anima-base-v1.0.safetensors`) |
| Tamano del repositorio | 0.4 GB |
| Palabra disparadora | `@hgkstyle` |
| Epoch | 18 (V3 final) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo `networks.lora_anima` aplicado exclusivamente al UNet del modelo base Anima, con rango 64 y alpha 32 en precision bf16. Al ser un LoRA de estilo, no modifica el text encoder ni el VAE; su efecto se limita a las capas del UNet, lo que explica que el autor indique que debe cargarse con `LoraLoaderModelOnly` en ComfyUI. El archivo entregado corresponde a la epoch 18, etiquetada como V3 final.

La informacion disponible no detalla el dataset de entrenamiento: no se especifica el numero de imagenes, su procedencia, la composicion del conjunto, ni si se aplicaron tecnicas de regularizacion o aumento de datos. Tampoco se documentan hiperparametros de entrenamiento mas alla del rango, alpha, precision y la restriccion al UNet. El autor menciona que algunas builds de ComfyUI requieren el nodo de parcheo `ComfyUI-Anima-2.9B-loraPatch` para que las claves del LoRA se mapeen correctamente, lo que sugiere que el formato de claves del ecosistema Anima no esta estandarizado en todas las versiones del software.

## Capacidades

- Transferencia de estilo de ilustracion de anime japones al modelo base Anima, activada mediante la palabra disparadora `@hgkstyle`.
- Compatibilidad declarada con dos variantes del modelo base: Anima 1.2b Turbo y Anima Base.
- Generacion de retratos y escenas de personajes (el ejemplo de la model card describe `1girl, solo, brown hair, gentle smile, white shirt, sunlit window, warm afternoon light`).
- Ajuste fino del efecto de estilo mediante el peso del LoRA, con rangos recomendados distintos para Turbo (0.65-0.85) y Base (0.70-0.90).
- Apilamiento con LoRAs de personaje, con un rango de peso reducido (0.60-0.75) para evitar que el estilo domine sobre el personaje.
- Integracion en flujos de trabajo de ComfyUI mediante `LoraLoaderModelOnly`.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision ni audio: es un adaptador de difusion para imagenes, no un modelo de lenguaje.

## Casos de uso

- Ilustracion de personajes en estilo anime: cargando el LoRA en ComfyUI con `LoraLoaderModelOnly` y anteponiendo `@hgkstyle` al prompt, se obtienen ilustraciones con la estetica del adaptador sobre el modelo Anima Base con 20-28 pasos y CFG 4.0-5.5.
- Prototipado rapido de bocetos: con Anima 1.2b Turbo, 8-12 pasos, CFG 1.0 y peso 0.65-0.85, el adaptador permite iterar variaciones de una misma escena en pocos segundos por imagen, lo que encaja en sesiones de exploracion visual.
- Ilustracion editorial o de portada: el estilo permite generar imagenes de acompanamiento para articulos, portadas de capitulos o material promocional de proyectos de anime, siempre que la licencia del modelo base y del adaptador lo permitan (dato no disponible).
- Combinacion con LoRAs de personaje: el autor documenta el apilamiento con pesos de 0.60-0.75, util para proyectos que necesitan mantener la identidad de un personaje concreto bajo una estetica consistente.
- Creacion de assets para videojuegos o novelas visuales: generacion de retratos y expresiones de personajes con una direccion de arte unificada, usando resoluciones de 832x1216 o 1024x1024.
- Exploracion de estilos para direccion de arte: comparar el mismo prompt con y sin el LoRA, o con distintos pesos, para decidir la estetica de un proyecto antes de encargar ilustraciones definitivas.
- Uso educativo y de investigacion: estudiar como un LoRA de rango 64 sobre el UNet modifica el sesgo estilistico del modelo base sin alterar el text encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, comparaciones cualitativas con otros LoRAs) ni comparaciones con adaptadores similares.

## Requisitos de hardware

- El adaptador pesa 0.4 GB, por lo que el requisito real de VRAM lo determina el modelo base Anima, no el LoRA.
- No se dispone de datos sobre el tamano del modelo base Anima ni sobre su huella de VRAM en la informacion proporcionada; el nombre del nodo de parcheo (`ComfyUI-Anima-2.9B-loraPatch`) sugiere un modelo del orden de 2.9B parametros, pero este dato no esta confirmado en la model card.
- GPU recomendadas: no disponible. Al ser un LoRA sobre un modelo de difusion, se espera que quepa en GPUs de consumo con VRAM suficiente para el modelo base, pero no hay cifras oficiales.
- Opciones de despliegue: ComfyUI (documentado por el autor), con el nodo `LoraLoaderModelOnly` y, si la build lo requiere, `ComfyUI-Anima-2.9B-loraPatch`. No se documentan otros entornos (Diffusers, Automatic1111, Forge).
- Latencia y throughput: no disponibles. El autor solo indica el numero de pasos recomendado (8-12 en Turbo, 20-28 en Base), sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRAs de estilo para Anima ni adaptadores comparables, y no se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los terminos de uso, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante para produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa de la calidad del adaptador.
- Sin benchmarks ni evaluacion cualitativa publicada: la calidad del estilo solo puede juzgarse por inspeccion visual propia.
- Dependencia estricta del modelo base `circlestone-labs/Anima`: el LoRA no funcionara con otras arquitecturas ni con variantes incompatibles de Anima.
- Posible necesidad de parcheo de claves en ComfyUI (`ComfyUI-Anima-2.9B-loraPatch`): en builds sin ese nodo el LoRA puede no cargarse correctamente.
- Riesgo de sobreajuste al estilo: con pesos altos puede dominar sobre LoRAs de personaje apilados; el autor recomienda bajar a 0.60-0.75 en esos casos.
- Sesgos: no documentados. Al ser un LoRA de estilo de anime, es esperable que herede los sesgos del dataset de entrenamiento y del modelo base, pero no hay informacion al respecto.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede producir anatomia incorrecta, textos ilegibles o incoherencias en escenas complejas; no se documentan mitigaciones.
- Idiomas: la model card esta en ingles y chino; no se confirma el soporte multilingue de los prompts, aunque el ejemplo usa ingles.
- Fecha de creacion futura (2026-12-06) en los metadatos del repositorio: conviene verificar la vigencia y el estado del repositorio antes de integrarlo en un proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wujimole233/hgk-anima-style-lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Nodo de parcheo mencionado por el autor: `ComfyUI-Anima-2.9B-loraPatch` (no se proporciona URL en la informacion disponible)
- Paper, blog o demo adicionales: no disponible
