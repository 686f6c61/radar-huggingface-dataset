# Rupert-Griffin12/Naidan-Better-Hand-Control

## Resumen

Naidan-Better-Hand-Control es un LoRA de control de manos para modelos de generacion de texto a imagen, publicado por Rupert-Griffin12 bajo la etiqueta de serie "Naidan". Su objetivo es dirigir con precision la composicion de las manos en la imagen generada: que objeto sostiene cada mano, cuantos dedos lo envuelven, donde presiona el pulgar y hacia donde mira la palma. Con ello aborda uno de los fallos clasicos de los modelos text-to-image, como son los dedos deformes, los recuentos incorrectos de dedos y los agarres fisicamente imposibles.

El repositorio distribuye dos variantes en formato safetensors de archivo unico: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con el disparador `handholdcontrol`. Segun el autor, el LoRA se entreno con 150 fotografias cotidianas de personas sosteniendo objetos. Es relevante ahora por su enfoque quirurgico en el control anatomico de manos especifico de cada mano (izquierda y derecha), un detalle que la mayoria de LoRAs generalistas no resuelven.

Se trata de un adaptador anadido a un checkpoint base, no de un modelo autonomo: requiere ComfyUI u otro runtime de difusion compatible con LoRA y un modelo base tipo Krea 2 o MOSS Image, de arquitectura de difusion, cuyos parametros totales no se indican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (adaptador de archivo unico, libreria `diffusion-single-file`) |
| Parametros totales | no disponible (no es un modelo completo; tamano de archivo: 234,7 MB Krea 2 / 148,7 MB MOSS Image) |
| Parametros activos | no disponible (no aplica, no es MoE) |
| Longitud de contexto | no disponible (no aplica a un LoRA de difusion) |
| Tipos de cuantizacion | no disponible (pesos safetensors; se emplea con checkpoints bf16) |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | mitnc-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (archivo unico, uno por variante) |

## Arquitectura y entrenamiento

El modelo es un LoRA (Low-Rank Adaptation) disenado para inyectarse sobre modelos de difusion text-to-image. El repositorio ofrece dos adaptadores separados: `handholdcontrol_krea2--v3485613.safetensors` para Krea 2 y `handholdcontrol_moss--v3486623.safetensors` para MOSS Image. Segun las notas de la model card, el entrenamiento se realizo con 150 fotografias de la vida cotidiana de personas sosteniendo objetos, predominantemente de una sola persona y con algunos casos de dos personas intercambiandose objetos; los objetos incluyen tazas, palillos, llaves, raquetas, guitarras, volantes de coche y herramientas. Los parametros completos del modelo base (capas, dimensiones, atencion, tokens de entrenamiento, RLHF/DPO) no se detallan en la informacion disponible.

La innovacion tecnica reside en la granularidad del control: el LoRA responde a prompts que describen de forma explicita que hace cada mano, cuantos dedos agarran el objeto, donde se situa el pulgar y la orientacion de la palma, manteniendo el recuento correcto de dedos incluso en agarres complejos y en planos cercanos a dos manos. La model card reporta que la variante Krea 2 se probo con 8 pasos, CFG 1 y muestreador Euler/simple, y la de MOSS Image con 35 pasos, CFG 3 y muestreador er_sde/simple.

## Capacidades

- Control de manos especifico por lado (derecha e izquierda), con prompts que describen cada mano por separado.
- Especificacion de agarre: numero de dedos que envuelven el objeto, posicion del pulgar y orientacion de la palma (arriba o abajo).
- Mantenimiento del recuento correcto de dedos, tambien en agarres dificiles (palillos, asas de taza, raquetas, mangos de paraguas).
- Precision en planos cercanos de dos manos, con dedos contables.
- Gestion de la mano vacia mediante descripcion explicita en el prompt.
- Prompting bilingue: chino e ingles.
- Compatible con ComfyUI y con flujos de LoRA estandar; la model card indica que puede combinarse con otros LoRAs (algunos ejemplos usados llevan otros LoRAs con fuerza adicional).
- Disparador de activacion: `handholdcontrol`.

## Casos de uso

- Fotografia editorial de producto: generar imagenes de una persona sosteniendo una taza o un objeto con un agarre creible, especificando palma, pulgar y dedos para que el producto quede sujetado de forma natural.
- Ilustracion de personajes para juegos: controlar que la mano derecha empune una espada y la izquierda un escudo, describiendo cada mano por separado para evitar fusiones y dedos deformes.
- Planos cercanos de manos para moda y accesorios: usar la instruccion de camara cercana (unos 50 cm) para mostrar anillos, guantes o relojes con dedos contables y agarre correcto.
- Escenas de intercambio de objetos entre dos personas: representar un pase de objeto describiendo ambas manos, con la precision reportada por el autor en dos personas.
- Composicion de escenas con acciones especificas: generar alguien sosteniendo un mango de paraguas, una raqueta o palillos, agarres que el autor declara resueltos correctamente.
- Integracion en pipelines de generacion con ComfyUI: aplicar el LoRA sobre un checkpoint base (Krea 2 o MOSS Image) para estandarizar la calidad de manos en cadenas de produccion de imagenes por lotes.
- Contenido para redes y publicidad: crear imagenes de personas con objetos de marca (moviles, bebidas) donde el agarre sea fisicamente plausible y la mano se lea correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP, precision de deteccion de manos) y solo describe cualitativamente el comportamiento en los ejemplos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el LoRA; los requisitos dependen del checkpoint base (Krea 2 o MOSS Image) y no se listan en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor reporta pruebas con checkpoints bf16 (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`), que en general requieren GPU de gama alta con suficiente VRAM, aunque la cifra concreta no se especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (compatibilidad indicada en las etiquetas y en el flujo de pruebas); no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un LoRA de difusion).
- Latencia y throughput: no disponible; la card indica configuraciones de 8 pasos (Krea 2) y 35 pasos (MOSS Image), lo que influye en la velocidad, pero no se aportan tiempos medidos.
- Tamanos de archivo: 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); el repositorio completo ocupa 0,4 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Rendimiento en manos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Better-Hand-Control | LoRA de control de manos | 234,7 MB (Krea 2) / 148,7 MB (MOSS Image) | no disponible | Control detallado por mano y dedo segun el autor | mitnc-1.0 | Hugging Face y Civitai |
| LoRAs de manos genericos | LoRA de difusion | no disponible | no disponible | No se dispone de datos comparativos | no disponible | no disponible |
| Checkpoints base Krea 2 / MOSS Image | modelos text-to-image completos | no disponible | no disponible | Sin control de manos especifico; el LoRA se aplica encima | no disponible | no disponible |

No se dispone de datos objetivos para establecer una comparativa numerica: no hay benchmarks publicados y los modelos alternativos citados no tienen mediciones en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA depende de un checkpoint base concreto (Krea 2 o MOSS Image): usar la variante equivocada o un base distinto puede reducir o anular el efecto.
- La model card advierte de que cuando las manos de dos personas se cruzan pueden confundirse; el escenario mas fiable es una sola persona usando ambas manos.
- El entrenamiento se basa en 150 imagenes, un conjunto muy reducido; la cobertura de objetos, estilos e iluminacion es limitada.
- Riesgo de alucinacion o deformacion en agarres no presentes en los datos de entrenamiento; el autor solo garantiza los casos descritos (palillos, asas, raquetas, mangos de paraguas).
- Idiomas de prompt limitados a chino e ingles; no se garantiza comportamiento en castellano u otros idiomas.
- Licencia mitnc-1.0 etiquetada como "other": las condiciones exactas deben consultarse en el archivo LICENSE; no se confirma si permite uso comercial.
- Los ejemplos publicados usan checkpoints base con nombres que sugieren contenido para adultos (`pornmasterMoss_mix_v2_bf16`); relevante para politicas de uso y despliegue.
- No hay benchmarks cuantitativos que respalden las afirmaciones de calidad; la evidencia es cualitativa y basada en ejemplos.
- El modelo esta orientado exclusivamente a texto-a-imagen; no ofrece tool calling, agentes ni razonamiento textual.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Hand-Control
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Hand-Control/blob/main/LICENSE
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Hand-Control/blob/main/SHA256SUMS.txt
- Descarga variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Hand-Control/resolve/main/handholdcontrol_krea2--v3485613.safetensors?download=true
- Descarga variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Hand-Control/resolve/main/handholdcontrol_moss--v3486623.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de control y gestos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control/control-gestures
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3062338
- Civitai modelo: https://civitai.com/models/3062338
- Civitai version Krea 2: https://civitai.com/models/3062338?modelVersionId=3485613
- Civitai version MOSS Image: https://civitai.com/models/3062338?modelVersionId=3486623
- Ejemplos en Civitai: https://civitai.com/images/150031261, https://civitai.com/images/150031253, https://civitai.com/images/149954945, https://civitai.com/images/149954927, https://civitai.com/images/149954944
