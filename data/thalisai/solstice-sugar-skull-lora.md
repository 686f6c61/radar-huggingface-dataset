# ThalisAI/solstice-sugar-skull-lora

## Resumen

Solstice Sugar Skull LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es aplicar una estetica inspirada en las calaveras de azucar del Dia de los Muertos a cualquier sujeto descrito en un prompt de texto a imagen: flores pintadas, remolinos, puntos y petalos en rosa, turquesa y amarillo, con acentos de cempasuchil naranja. Muchos sujetos reciben ademas una cara de calavera pintada.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en safetensors (fp32 y bf16). Se activa anteponiendo el token `sugar skull` a la descripcion, y esta disenado especificamente para los pesos de la release d62-1211 de Solstice 62M, un modelo de pixel art de 62 millones de parametros con salida de 32x32 pixeles.

Su relevancia practica es limitada pero concreta: demuestra un flujo de entrenamiento de LoRA de estilo sobre un modelo pequeno de pixel art, con datos generados por redibujado de sprites propios mediante un modelo de imagen (Krea 2) y un LoRA auxiliar, y con un conjunto de validacion que mide la deriva respecto al modelo base cuando el trigger no esta presente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M, de tipo text-to-image para pixel art |
| Parametros totales | 2,5 millones (adaptador LoRA, rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuye en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`sugar-skull.safetensors` en fp32 y `sugar-skull.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M (release d62-1211), es un generador de pixel art de 62 millones de parametros que produce sprites de 32x32 pixeles; el LoRA solo es compatible con esos pesos concretos.

El conjunto de entrenamiento se construyo a partir de los propios sprites del modelo base, redibujados por un modelo de imagen: cada sprite se amplio y se redibujo con Krea 2 usando un LoRA de pixel art del mismo autor, en modo image-to-image con fuerza 0,9, con un prompt que pedia decorar el sujeto con un patron de calavera de azucar del Dia de los Muertos, remolinos florales pintados y cempasuchiles naranjas, y despues se redujo de nuevo a 32x32. Se descartaron los redibujados en los que el sujeto habia sido sustituido por una calavera completa. El LoRA se entreno sobre el sprite redibujado de cada par usando la descripcion original (con los terminos de color) y el trigger delante; los sprites originales con la misma descripcion sin trigger formaron el conjunto previo. Un 10 % de los pares se reservo para validacion y ningun sujeto de las imagenes de muestra esta en el conjunto.

La receta fue AdamW con tasa 2e-4, batch 16, 1.500 pasos y mirroring activado; la mitad de cada batch era el conjunto previo (sprites planos sin trigger). La perdida de validacion en los pares reservados bajo de 0,1863 (modelo base) a 0,1586 en el paso 750 y se mantuvo entre 0,1581 y 0,1587 hasta 1.500. Se eligio el guardado de 750 pasos por inspeccion visual, porque se mantiene mas cerca del modelo base sin trigger; en sprites reservados ordinarios sin trigger su perdida es un 2,4 % superior a la del modelo base. Los ajustes completos estan en `train-config.json`. Las imagenes de muestra se generaron con 30 pasos Heun, guidance 4,0 y semillas 42 y 43.

## Capacidades

- Generacion de imagenes de pixel art de 32x32 pixeles con un estilo decorativo concreto (calavera de azucar del Dia de los Muertos) aplicado a cualquier sujeto descrito en el prompt.
- Activacion mediante el trigger `sugar skull` antepuesto a la descripcion; sin el trigger, la salida se mantiene cercana al modelo base.
- Transferencia de estilo sobre sujetos variados: personas, animales, objetos redondos (manzanas, teteras, copas de arbol, caparazones) y prendas, que se cubren de bordados florales.
- Conservacion de formas y colores principales del sujeto bajo el patron (una manzana roja sigue siendo roja, un pez azul sigue siendo azul).
- Control de intensidad del efecto mediante la fuerza del LoRA: 0,5 aplica ya cara de calavera y algunas flores; 0,75 a 1,0 da el aspecto completo; 1,25 anade mas patron.
- Compatibilidad con los modelos Turbo de Solstice 62M, donde el efecto puede ser mas fuerte y conviene bajar la fuerza.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de soporte de tool calling, agentes, vision de entrada ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de sprites tematicos para videojuegos: el LoRA permite producir assets de pixel art de 32x32 con estetica de Dia de los Muertos a partir de descripciones de texto, util para eventos estacionales o niveles tematicos sin redisenar el pipeline de arte.
- Prototipado rapido de variantes de estilo: al mantener la forma y los colores principales del sujeto, se pueden generar varias versiones decoradas de un mismo sprite cambiando solo la semilla, lo que facilita comparar opciones antes de encargar arte final.
- Poblado de escenas y catalogos: con prompts como "orange cat with a white chest, sitting, side view", se generan sujetos decorados de forma coherente para fichas de personajes, bestiarios o inventarios de juego.
- Pruebas de concepto de LoRA de estilo sobre modelos pequenos: el repositorio documenta datos, receta, curvas de validacion y deriva respecto al base, por lo que sirve como referencia reproducible para quien quiera entrenar adaptadores similares con menos de 1 GB de VRAM.
- Integracion en flujos de ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA con otros nodos de generacion y posprocesado para producir lotes de sprites tematicos en un grafo automatizado.
- Demostraciones y material editorial: las imagenes de muestra con semillas fijas (42 y 43) y las comparativas con y sin trigger permiten ilustrar articulos o documentacion sobre adaptadores de estilo y control de deriva.
- Exploracion de prompts y fuerza del adaptador: la documentacion indica el efecto de cada rango de fuerza (0,5, 0,75-1,0, 1,25) y el comportamiento en modelos Turbo, lo que facilita ajustar el resultado en produccion sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa documentada es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion, modelo base | 0,1863 |
| Perdida de validacion, paso 750 | 0,1586 |
| Perdida de validacion, pasos 750-1.500 | 0,1581 a 0,1587 |
| Deriva en sprites reservados sin trigger (paso 750) | +2,4 % respecto al modelo base |

## Requisitos de hardware

- El modelo base completo con el codificador de texto por defecto (gated) requiere descargar los pesos de Solstice 62M (`generate.py`, `model.py`, `config.json`, `configs/` y `pytorch/d62-1211/teacher.safetensors`); el tamano del repo del LoRA es de 0,0 GB segun la ficha de Hugging Face, coherente con un adaptador de 2,5 millones de parametros.
- Con el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`) se puede evitar la descarga gated y ejecutar la inferencia en 1,0 a 1,4 GB de memoria de GPU.
- Al ser un modelo de 62 millones de parametros con salida de 32x32, cabe en GPU de consumo; no se especifican modelos concretos de GPU recomendados.
- Opciones de despliegue documentadas: el script `generate.py` del repositorio de Solstice 62M con los flags `--lora` y `--lora-strength`, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan latencia ni throughput estimados. La generacion de las muestras uso 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna del mismo ecosistema, el propio autor publica otros LoRA para Solstice 62M (listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) y un conjunto de LoRA de pixel art para Krea 2, pero no se incluyen especificaciones ni metricas de esos adaptadores en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Sugar Skull LoRA | 2,5 M (LoRA r16) | No disponible | Perdida de validacion 0,1586 (paso 750) | Apache 2.0 | Hugging Face |
| Otros LoRA de Solstice 62M | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos de la release d62-1211 de Solstice 62M; no funciona con otras versiones ni con otros modelos base.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado y requiere reducir la fuerza del adaptador.
- El trigger `sugar skull` por si solo, sin el LoRA, ya convierte caras en calaveras blancas simples (por ejemplo, un caballero pasa a esqueleto) pero no anade color ni flores; el LoRA es el que aporta el patron pintado.
- Los sujetos redondos (manzanas, teteras, copas de arbol, caparazones) pueden recibir una cara de calavera propia no solicitada, lo que puede ser indeseado segun el caso.
- En superficies de metal o madera lisas (hojas de espada, sillas) el patron aparece como una franja en lugar de cubrir toda la superficie a fuerza 0,75.
- Sin el trigger, el adaptador introduce una deriva del 2,4 % en la perdida sobre sprites reservados respecto al modelo base, por lo que no es completamente neutro si se deja cargado.
- El modelo base produce imagenes de 32x32 pixeles; no es adecuado para resoluciones mayores sin reescalado externo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un generador de imagenes, el riesgo principal es la generacion de contenido no deseado segun el prompt.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia y las condiciones del modelo base Solstice 62M y del codificador de texto gated por defecto.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-sugar-skull-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
