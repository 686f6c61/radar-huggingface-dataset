# ThalisAI/solstice-autumn-forest-lora

## Resumen

Solstice Autumn Forest LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir un fondo de bosque otonal a cualquier sprite generado por el modelo base: al anteponer la frase activadora `autumn forest` a la descripcion, el sujeto se mantiene centrado con su forma y colores originales mientras el resto del tile de 32x32 se llena con arboles rojos y dorados, troncos altos, haces de luz y un suelo de hojas caidas.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en safetensors en fp32 (y una variante bf16 de la mitad de tamano). Esta pensado para el release d62-1211 de Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en pixel art de 32x32, y es compatible tambien con las variantes Turbo del modelo base. Su relevancia radica en que demuestra un flujo de entrenamiento de LoRA muy ligero (750 pasos efectivos) sobre un modelo pequeno que cabe en GPU de consumo, con datos sinteticos generados por un modelo de imagen externo (Krea 2) y un LoRA de pixel art propio.

La ficha se publica bajo licencia Apache 2.0 y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo `autumn-forest.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entrena con AdamW a una tasa de aprendizaje de 2e-4, batch de 16 y 1.500 pasos, con mirroring activado. La mitad de cada batch corresponde al conjunto previo (sprites planos sin la frase activadora), lo que ancla el comportamiento del modelo base cuando no se usa el trigger. El checkpoint final elegido es el de 750 pasos, seleccionado a ojo por menor deriva frente al de 1.500, que resulta visualmente casi identico.

Los datos de entrenamiento son sprites del propio modelo base redibujados por un modelo de imagen externo: cada sprite se amplia y se pasa por Krea 2 con un LoRA de pixel art propio, en modo image-to-image con fuerza 0.9, con prompts que describen el sujeto en un bosque otonal (arboles de arce naranjas y rojos, abedules dorados de tronco blanco, senderos cubiertos de hojas, troncos oscuros con hojas cobrizas) y variantes de iluminacion (sol de tarde calido, manana con niebla, cielo gris palido). El resultado se reduce de nuevo a 32x32. El LoRA se entrena sobre el sprite redibujado con la descripcion plana original (incluidas las palabras de color) y el trigger delante; el sprite plano con la misma descripcion sin trigger forma el conjunto previo. Un 10 % de los pares se reserva para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento.

## Capacidades

- Generacion de fondos de escena otonal para sprites de pixel art de 32x32 mediante la frase activadora `autumn forest`.
- Preservacion del sujeto: el sprite mantiene su forma, tamano y colores originales, centrado sobre el fondo.
- Variacion de fondo segun el sujeto: arboles naranjas y dorados, troncos altos, haces de luz y suelo de hojas.
- Control de intensidad: fuerza 0.75 a 1.0 produce una escena completa que llena el tile; a 1.25 los haces de luz lavan parte de la escena.
- Comportamiento seguro sin trigger: los prompts sin `autumn forest` se mantienen cerca del modelo base.
- Compatibilidad con las variantes Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un adaptador de estilo para generacion de imagenes.

## Casos de uso

- Generacion de fondos para videojuegos pixel art: usar el LoRA con fuerza 0.75-1.0 para producir tiles de escena otonal de 32x32 que sirvan como fondos de nivel o tarjetas de escena, manteniendo el sujeto centrado y reconocible.
- Creacion de iconos con fondo: como el sprite resultante es un tile opaco sin transparencia a partir de 0.75, encaja como icono de inventario o carta de personaje con fondo de bosque.
- Prototipado rapido de assets: con un modelo de 62M que corre en 1,0-1,4 GB de VRAM usando el text encoder Prism 60M, se pueden generar variantes de escena en segundos en una GPU de consumo para iterar sobre direccion de arte.
- Ilustracion de cartas o fichas para juegos de mesa digitales: el LoRA anade un marco narrativo otonal coherente a cualquier personaje descrito en el prompt, con control de semilla para reproducibilidad.
- Exploracion de prompts y embeddings: los atlas de LoRA y de embeddings del proyecto permiten comparar el efecto del trigger frente a descripciones sin el, util para estudiar como un LoRA de estilo modifica la salida de un modelo pequeno.
- Docencia e investigacion sobre LoRA: el repositorio incluye `train-config.json` y una receta completa (rango, pasos, composicion de batch, datos sinteticos), lo que lo convierte en un caso de estudio reproducible de ajuste fino ligero.
- Generacion de escenas tematicas por lotes: automatizar la generacion de un conjunto de sprites con fondo de bosque otonal para un catalogo o demo, variando semillas y sujetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta evaluaciones cualitativas (comparativas visuales con semillas 42 y 43, y notas sobre fuerza del trigger y deriva), sin metricas numericas como FID, CLIP score o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`) en lugar del encoder gated por defecto.
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM es suficiente para el modelo base de 62M mas el LoRA; no se requieren A100 ni H100.
- Cabe en GPU de consumo: si, incluidas GTX/RTX de gama baja y media con 2-4 GB.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Autumn Forest LoRA (este) | LoRA de estilo sobre difusion text-to-image | 2,5 M (rango 16) | no aplica | Apache 2.0 | Hugging Face, repo de 0,0 GB |
| Solstice 62M (modelo base) | Difusion text-to-image pixel art | 62 M | no aplica | no disponible en esta ficha | Hugging Face |
| Krea 2 + Pixel Art LoRAs | Modelo de imagen + LoRA de pixel art | no disponible | no aplica | no disponible | Hugging Face |
| Otros LoRA de Solstice 62M | LoRA de estilo para el mismo base | no disponible | no aplica | no disponible | listado en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos d62-1211 de Solstice 62M; no es portable a otras versiones ni a otros modelos base.
- A fuerza 0.75 o superior el sprite es un tile opaco: no hay fondo transparente, por lo que no sirve como sprite recortable.
- Los sujetos que ya son arboles se funden con el bosque a fuerza 1.0 y solo se vuelven naranjas a 0.75.
- A fuerza 1.25 los haces de luz lavan parte de la escena; la model card recomienda mantenerse en 0.75-1.0.
- En las variantes Turbo el efecto puede ser mas fuerte y requerir reducir la fuerza.
- Sin la frase activadora, el LoRA se comporta cerca del modelo base; el trigger sin LoRA solo anade un tono marron y algunas hojas, sin escena.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos, pero al ser un modelo de difusion pequeno (62M) la fidelidad a descripciones complejas es limitada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio figura con 0,0 GB de tamano y 0 descargas, lo que sugiere que los archivos pueden no estar subidos o el repo es muy reciente; conviene verificar la disponibilidad real de los safetensors antes de integrarlo en produccion.
- El text encoder por defecto es gated; para evitar la descarga restringida hay que usar `prism-60m`.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-autumn-forest-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=autumn-forest
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
