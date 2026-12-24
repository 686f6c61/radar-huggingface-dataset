# ThalisAI/solstice-alien-vines-lora

## Resumen

Solstice Alien Vines LoRA es un adaptador de estilo de bajo rango (rank 16, 2,5 millones de parametros) desarrollado por ThalisAI para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es anadir un motivo visual concreto —musgo turquesa en la base, lianas violeta oscuro y racimos de perlas luminosas— a cualquier sprite generado, activado mediante la frase disparadora `alien vines and glowing pearls` situada al inicio del caption.

El adaptador resuelve un problema de control estilistico fino en modelos de difusion pequenos: permite incorporar un motivo vegetal alienigena coherente sin reentrenar el modelo base ni modificar el resto de la composicion. Se entrena con 239 pares sprite/redibujado generados a partir de imagenes del propio Solstice 62M, redibujadas con Krea 2 mediante un LoRA de pixel art y leidas de vuelta a 32x32, lo que mantiene el estilo y la paleta del modelo base.

Es relevante porque demuestra un flujo de trabajo de LoRAs de estilo economicos (2,5M de parametros, inferencia en 1,0–1,4 GB de VRAM con el codificador de texto opcional) y porque expone una receta reproducible completa: datos, hiperparametros, validacion y comparativa con/sin trigger. El adaptador solo encaja con los pesos de la release d62-1211 de Solstice 62M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 2,5 M (adaptador, rank 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-image; contexto limitado por el codificador de texto del modelo base) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo `alien-vines.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`alien-vines.safetensors`, `alien-vines.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Entrena sobre los pesos de Solstice 62M en su release d62-1211 (version Regular), y segun el autor tambien funciona sobre las versiones Turbo, donde el efecto puede ser mas fuerte y conviene reducir la intensidad.

Los datos de entrenamiento son 239 pares: cada sprite plano generado por el modelo base con su caption, y el mismo sprite redibujado con el motivo de lianas mediante Krea 2 (image-to-image, strength 0,75, prompt con el caption original mas una descripcion del crecimiento). El LoRA aprende el sprite redibujado bajo el caption plano con el trigger antepuesto; el sprite plano sin trigger actua como conjunto previo. 24 pares se reservan para validacion y ninguno de los 16 sujetos mostrados en las imagenes de muestra esta en el conjunto.

La receta es AdamW con learning rate 2e-4, batch 16, 1500 pasos, mirroring activado y la mitad de cada batch formada por el conjunto previo sin trigger. La perdida de validacion baja de 0,2056 (modelo base) a 0,1818 en el paso 750 y se mantiene (0,1812 en el paso 1500); se publica el checkpoint de 1500 pasos. Las muestras se generan con 30 pasos Heun y guidance 4,0.

## Capacidades

- Generacion text-to-image specializada en sprites pixel art de 32x32 px con el motivo de lianas alienigenas y perlas luminosas.
- Control de intensidad del efecto mediante `--lora-strength`: 0,5 anade unas pocas perlas y musgo; 0,75 produce un envoltorio parcial; 1,0 es el crecimiento completo; por encima de 1,0 el crecimiento domina y en sujetos pequenos los tapa.
- Preservacion del sujeto original: forma y colores del sprite se mantienen; el crecimiento se anade alrededor y por encima.
- Aplicacion selectiva mediante trigger: los prompts sin la frase disparadora permanecen proximos al modelo base, con pequenos cambios de dibujo en algunos casos.
- Mayor efecto en sujetos delgados (espadas, arcos), que quedan envueltos a lo largo de su longitud.
- Capacidades heredadas del modelo base Solstice 62M: generacion de sprites pixel art a partir de captions descriptivos; no se documentan tool calling, agentes ni modo thinking en el adaptador.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con el codificador de texto opcional Solstice Prism 60M para ejecutar sin descargas con gating.

## Casos de uso

- Generacion de sprites para videojuegos indie con ambientacion alienigena o de ruinas vegetales: anteponer el trigger al caption de cada objeto (espada, silla, rana) produce un set coherente con el mismo motivo de musgo, lianas y perlas en 32x32.
- Creacion de variantes tematicas de un catalogo existente: aplicar el LoRA sobre captions ya usadas en el proyecto permite obtener la version "invadida por lianas" de cada asset sin regenerar el catalogo desde cero.
- Prototipado rapido de tilesets y props de escenario: los sprites de tema vegetal alienigena sirven como base para escenarios de mazmorra o jardin abandonado en juegos de rol 2D.
- Composicion de escenas en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar este adaptador en un grafo junto al modelo base; hay que dejar margen alrededor del sujeto porque el musgo y las perlas sobresalen del contorno.
- Ilustracion de fichas de items o bestiario: los sujetos delgados (espadas, arcos) quedan envueltos por las lianas, lo que resulta util para representar objetos corrompidos o encantados de forma consistente.
- Exploracion de estilos en herramientas de diseno: el visor LoRA Atlas permite previsualizar el efecto y el Embedding Atlas explora los embeddings de prompt asociados, facilitando la eleccion de intensidad antes de lanzar un lote.
- Pruebas de mitigacion de catastrofe olvidadiza en LoRAs de estilo: el conjunto previo de 239 sprites sin trigger sirve como referencia para comparar el comportamiento del adaptador con y sin la frase disparadora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdida de validacion en los pares retenidos: 0,2056 para el modelo base, 0,1818 en el paso 750 y 0,1812 en el paso 1500.

| Metrica | Modelo base | LoRA paso 750 | LoRA paso 1500 |
|---|---|---|---|
| Perdida de validacion (24 pares retenidos) | 0,2056 | 0,1818 | 0,1812 |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de memoria GPU usando el codificador de texto alternativo `--text-encoder prism-60m` (Solstice Prism 60M); con el codificador por defecto (con gating) el requisito no esta especificado.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de memoria, cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente para la ruta con Prism 60M.
- Si cabe en consumer GPU: si, con holgura en tarjetas de gama de entrada actuales segun la cifra de 1,0–1,4 GB indicada por el autor.
- Opciones de despliegue: script `generate.py` del modelo base con `--lora` y `--lora-strength`; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo en la informacion disponible).
- Latencia y throughput: no disponibles; la configuracion de muestreo de las imagenes de ejemplo es de 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Alien Vines LoRA | LoRA de estilo | 2,5 M (rank 16) | Solstice 62M d62-1211 | Apache 2.0 | Hugging Face, ComfyUI (Pixel Art Nodes) |
| Krea-2-Pixel-Art-LoRAs (ThalisAI) | LoRA de pixel art | no disponible | Krea 2 | no disponible en la informacion | Hugging Face |
| Otros LoRAs para Solstice 62M | LoRA de estilo | no disponible | Solstice 62M | no disponible | Listados en Hugging Face con el tag `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos de la release d62-1211 de Solstice 62M; sobre otras releases o versiones Turbo puede no aplicar o comportarse de forma distinta (en Turbo el efecto puede ser mas fuerte y requerir menor intensidad).
- Por encima de strength 1,0 el crecimiento domina la imagen y los sujetos pequenos pueden desaparecer; conviene mantener 0,5–1,0 segun el nivel de envoltorio deseado.
- El sprite crece: el musgo y las perlas sobresalen del contorno, lo que puede romper composiciones ajustadas o spritesheets con celdas fijas de 32x32.
- Los prompts sin la frase disparadora no son identicos al modelo base: el autor documenta pequenos cambios de dibujo en algunos casos.
- Es un adaptador de nicho: los sujetos sobre los que se valido son 16 y el entrenamiento usa 239 pares, por lo que la generalizacion a categorias de objeto muy distintas a las vistas no esta garantizada.
- El trigger esta pensado en ingles segun los ejemplos; el comportamiento con prompts en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion visual: como cualquier modelo generativo, puede producir artefactos en el pixel art; no se han publicado tasas de fallo ni evaluaciones cuantitativas de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador por defecto tienen condiciones propias (el codificador por defecto esta sujeto a gating) que deben verificarse por separado.
- No se dispone de informacion sobre sesgos del modelo adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-alien-vines-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas (visor de LoRAs): https://thalismind.github.io/solstice-lora-atlas/#lora=alien-vines
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
