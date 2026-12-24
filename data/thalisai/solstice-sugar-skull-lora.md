# ThalisAI/solstice-sugar-skull-lora

## Resumen

Solstice Sugar Skull LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Su funcion es aplicar el estilo decorativo de las calaveras de azucar del Dia de los Muertos a cualquier sujeto descrito en el prompt: patrones florales pintados en rosa, turquesa y amarillo, puntos y petalos, con acentos de cempasuchil naranja. El activador es la expresion "sugar skull" al inicio del caption.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en safetensors (fp32 y bf16). Esta entrenado especificamente para los pesos d62-1211 de Solstice 62M, un modelo de difusion de 62 millones de parametros orientado a sprites pixel art de 32x32. Se publica bajo licencia Apache 2.0 y su relevancia radica en demostrar el ajuste fino de estilo sobre modelos pequenos de generacion de imagenes, ejecutable en 1,0-1,4 GB de VRAM con el codificador de texto Prism 60M.

No hay datos publicados sobre idiomas soportados, benchmarks de calidad de imagen ni latencia; el repositorio ocupa 0,0 GB segun Hugging Face y no registra descargas ni likes en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M Pixel Art |
| Parametros totales | 2,5 millones (rango 16 en capas de atencion, MLP y capas de pixel) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (los dos formatos publicados del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`sugar-skull.safetensors` en fp32, `sugar-skull.bf16.safetensors` en bf16) |

Datos adicionales: version del adaptador d62-1211 (2026-12-16), modelo base ThalisAI/solstice-62m-pixel-art (release d62-1211, variante Regular; compatible tambien con las variantes Turbo), pipeline text-to-image, resolucion de salida 32x32 (el script `generate.py` anade el prefijo `pixel art, 32px, `).

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Esta acoplado a los pesos d62-1211 de Solstice 62M y no es transferible a otras versiones del modelo base. El entrenamiento uso AdamW con tasa de aprendizaje 2e-4, tamano de lote 16, 1.500 pasos y aumento de datos por espejo horizontal.

Los datos se generaron a partir de los propios sprites del modelo base: cada sprite se amplio y se redibujo con Krea 2 y el LoRA de pixel art del autor (image-to-image, fuerza 0,9), con un prompt que pedia el caption decorado con patrones de calavera de azucar del Dia de los Muertos, espirales florales pintadas y cempasuchiles naranjas; despues se reescalo a 32x32. Se descartaron los redibujados en los que el sujeto se habia sustituido por una calavera completa. El LoRA se entreno con el sprite redibujado bajo el caption original (con palabras de color) y el activador delante. Un 10 % de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento. La mitad de cada lote correspondia al conjunto prior (sprites sin redibujar, sin activador) para evitar que el adaptador altere prompts sin "sugar skull". La perdida de validacion bajo de 0,1863 en el modelo base a 0,1586 en el paso 750, estabilizandose entre 0,1581 y 0,1587 hasta el paso 1.500; se eligio el guardado de 1.500 pasos por incorporar un poco mas de patron.

## Capacidades

- Generacion de imagenes text-to-image de estilo pixel art a 32x32 sobre el modelo base Solstice 62M.
- Aplicacion de estilo mediante el activador `sugar skull` al inicio del caption: patrones florales pintados en rosa, turquesa y amarillo, puntos, petalos y acentos de cempasuchil naranja.
- Conversion de rostros en calaveras decoradas: las personas reciben maquillaje de calavera, los animales marcas de calavera y los objetos redondos (manzana, tetera, copa de arbol, caparazon de cangrejo) suelen adquirir una cara de calavera pintada.
- Control de intensidad del estilo: fuerza 0,75-1,0 para el efecto completo, 0,5 para un efecto parcial, 1,25 para mayor densidad de patron.
- Preservacion de formas y colores principales del sujeto (una manzana roja sigue roja, un pez azul sigue azul bajo el patron).
- Neutralidad en prompts sin activador: la salida se mantiene cercana al modelo base.
- No dispone de capacidades de razonamiento, codigo, tool calling, agentes, vision de entrada, audio ni multilingueismo documentadas.

## Casos de uso

- Generacion de sprites tematicos para videojuegos: asset pipeline para juegos con estetica pixel art que necesiten enemigos, NPC o props ambientados en una celebracion de Dia de los Muertos, con sprites de 32x32 listos para integrar en un tilemap.
- Ilustracion editorial para calendario festivo: articulos, entradas de blog o boletines sobre el 1 y 2 de noviembre con cabeceras o iconos generados a partir de captions descriptivos y el activador `sugar skull`.
- Prototipado rapido de variantes de estilo: evaluacion del impacto de un activador frente a peso de LoRA (0,5 / 0,75 / 1,0 / 1,25) sobre un conjunto de captions y semillas fijas, usando el script `generate.py` con `--lora-strength`.
- Contenido para redes sociales de baja resolucion: avatares, stickers e iconos pixelados de tematica festiva que se renderizan con poca VRAM (1,0-1,4 GB), por ejemplo en portatiles o GPUs de gama de entrada.
- Flujos de trabajo en ComfyUI: integracion del LoRA mediante el nodo LoRA de Pixel Art Nodes para construir grafos con el modelo base y variantes Turbo, lo que permite iterar visualmente sin escribir codigo.
- Docencia y experimentacion con ajuste fino: ejemplo reproducible de LoRA con datos sinteticos (redibujado por Krea 2), conjunto prior y seleccion de checkpoint por perdida de validacion, documentado en `train-config.json`.
- Generacion de conjuntos de datos tematicos: creacion por lotes de sprites decorados con semillas controladas para entrenar o evaluar otros modelos de estilo o de clasificacion de estilo pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion sobre los pares reservados del conjunto de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion, modelo base | 0,1863 |
| Perdida de validacion, paso 750 | 0,1586 |
| Perdida de validacion, pasos 750-1.500 | 0,1581 - 0,1587 |
| Checkpoint seleccionado | 1.500 pasos |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,4 GB de GPU cuando se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`), segun la model card; el codificador por defecto es de acceso restringido (gated) y no se detalla su requisito de memoria.
- GPU recomendadas: por el tamano del modelo base (62 millones de parametros), cualquier GPU con 2 GB o mas de VRAM es suficiente; no se publican pruebas en modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo moderna (RTX 3060/4060 y superiores), dado el consumo de memoria de 1,0-1,4 GB.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M junto con `model.py`, `config.json` y `configs/`; en ComfyUI mediante los Pixel Art Nodes del autor (nodo LoRA). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que son herramientas de modelos de lenguaje y no aplican a este caso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Sugar Skull LoRA | LoRA de estilo sobre modelo de difusion | 2,5 M (rango 16) | 32x32 px (salida del base) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en la fecha de consulta |
| Solstice 62M Pixel Art | Modelo base de difusion text-to-image | 62 M | 32x32 px | no disponible en esta ficha | Hugging Face (ThalisAI) |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | no disponible | no disponible | no disponible | Hugging Face (ThalisAI) |
| Solstice Prism 60M | Codificador de texto alternativo | 60 M | no disponible | no disponible | Hugging Face (ThalisAI), gated segun la model card del base |

No hay datos de rendimiento comparado ni modelos de terceros con la misma combinacion de tamano y tematica en la informacion disponible. Las filas de la comparativa se limitan a los artefactos relacionados del mismo autor mencionados en la model card.

## Limitaciones y advertencias

- Acoplamiento total a los pesos d62-1211 de Solstice 62M: el LoRA no funciona con otras versiones del modelo base.
- En las variantes Turbo del modelo base el efecto puede ser mas intenso y sobrepasar el estilo buscado; la model card recomienda reducir la fuerza.
- A fuerza 0,75 los objetos de metal o madera lisos (hoja de espada, silla) reciben solo una banda de patron en lugar de cobertura completa.
- Personas y animales pueden convertirse en calaveras o recibir marcas de calavera de forma no deseada; los objetos redondos tienden a adquirir cara de calavera pintada.
- La ropa y las togas se llenan de bordados florales, lo que puede modificar detalles del diseno original.
- Validacion limitada: las notas de comportamiento cualitativo provienen de dos semillas (42 y 43); no hay evaluacion cuantitativa externa.
- Riesgo de sobreajuste al estilo en prompts que ya describan calaveras: el modelo base con el activador pero sin LoRA convierte rostros en calaveras blancas lisas, sin color ni flores.
- No hay informacion sobre sesgos, alucinacion visual, idiomas de prompt soportados ni latencia.
- Restricciones de licencia: Apache 2.0 del adaptador; los terminos del codificador de texto por defecto son de acceso restringido y deben revisarse aparte.
- Repositorio de 0,0 GB y sin descargas registradas: no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-sugar-skull-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=sugar-skull
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia: https://huggingface.co/ThalisAI/solstice-sugar-skull-lora/blob/main/LICENSE
