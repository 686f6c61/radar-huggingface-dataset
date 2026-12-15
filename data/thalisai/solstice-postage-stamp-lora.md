# ThalisAI/solstice-postage-stamp-lora

## Resumen

Solstice Postage Stamp LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier sujeto descrito en un prompt en un diseno de sello postal con borde perforado, marco crema y una pequena ilustracion enmarcada del sujeto, manteniendo la estetica pixel art de 32 px del modelo base.

El adaptador se activa anteponiendo la etiqueta "postage stamp" al caption y permite un control aproximado de la epoca mediante palabras de decada (por ejemplo, "1930s stamp"), que empujan el resultado hacia un aspecto grabado en sepia y gris. Se distribuye como un unico archivo safetensors de rango 16 con 2,5 millones de parametros en fp32, compatible exclusivamente con los pesos d62-1211 de Solstice 62M.

Es relevante ahora porque demuestra un caso de uso muy especializado de LoRA sobre un modelo de difusion pequeno (62M de parametros) que puede ejecutarse en 1,0 a 1,4 GB de VRAM con el text encoder Prism 60M, lo que permite generar activos graficos de estilo retro en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5M (adaptador); modelo base: 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en fp32; el modelo base admite ejecucion en 1,0-1,4 GB de VRAM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo `postage-stamp.safetensors`, rango 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un modelo de difusion text-to-image especializado en pixel art de 32 px. El adaptador solo es compatible con los pesos d62-1211 de Solstice 62M (version Regular; en los estudiantes Turbo se recomienda fuerza 0,75 porque a 1,0 el borde perforado se desvanece).

El entrenamiento utilizo aproximadamente 1.163 sprites: unos 1.000 escaneos de sellos de dominio publico redibujados como sprites de 32 px con Krea 2 y el LoRA de pixel art del autor, mas unos 300 sellos generados de otros sujetos. Los captions de los sprites basados en escaneos siguen el formato `postage stamp, <decade> stamp, <caption>`, mientras que los generados usan `postage stamp, <caption>`. Se incluyo un conjunto previo (prior set) de 240 sprites sin trigger para reducir el desplazamiento sobre prompts ordinarios. La receta emplea AdamW a 2e-4, batch 16, 10.000 pasos y mirroring activado, con la mitad de cada batch compuesta por el prior set. Se publica el checkpoint de 2.000 pasos: su perdida en 256 sprites ordinarios sin trigger es un 3,7% superior a la del modelo base (frente a 1,9% en 1.000 pasos, 5,7% en 3.000, 13,1% en 5.000, 23,5% en 7.500 y 35,1% en 10.000).

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art de 32 px con formato de sello postal.
- Activacion mediante la etiqueta "postage stamp" antepuesta al caption.
- Control aproximado de epoca mediante palabras de decada (rango entrenado de 1860s a 2010s), que empuja hacia un aspecto grabado en sepia y gris.
- Preservacion de los colores del caption cuando no se indica decada (por ejemplo, manzana roja, pez azul, rana verde).
- Conversión de cualquier sujeto (animales, objetos, plantas, personas) en una pequena imagen enmarcada dentro del sello.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de generacion de imagenes).
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de activos para videojuegos retro: el adaptador produce sprites de sellos postales de 32 px listos para usar como objetos coleccionables o elementos de interfaz en juegos con estetica pixel art, aprovechando la baja huella de VRAM (1,0-1,4 GB con el text encoder Prism 60M).
- Diseno de merchandising filatelico: permite generar variaciones de sellos con tematicas concretas (locomotoras, retratos, cohetes) y epocas aproximadas para prototipado rapido de colecciones impresas.
- Ilustracion editorial tematica: para articulos sobre filatelia, historia postal o coleccionismo, se pueden generar sellos ilustrativos con el dial de decada para ambientar la epoca del texto.
- Prototipado de estilos en pipelines de difusion: sirve como ejemplo reproducible de entrenamiento de LoRA de estilo sobre un modelo pequeno, con configuracion completa publicada en `train-config.json`.
- Generacion de avatares o iconos tematicos: los sujetos enmarcados en formato sello funcionan como iconos distintivos para perfiles, sellos digitales o insignias en comunidades.
- Creacion de conjuntos de datos sinteticos: el adaptador puede generar sellos etiquetados por decada para entrenar o evaluar clasificadores de estilo filatelico.
- Uso en ComfyUI dentro de flujos de trabajo de pixel art: integracion directa con el nodo LoRA de Pixel Art Nodes para combinar este estilo con otros LoRAs del ecosistema Solstice 62M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El autor reporta una metrica interna de deriva sobre 256 sprites ordinarios sin trigger: la perdida del checkpoint publicado (2.000 pasos) es un 3,7% superior a la del modelo base, dentro del umbral del 5% que se marca el autor.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU con el text encoder Prism 60M; el text encoder por defecto es gated y requiere descarga autenticada.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM efectiva; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, gracias al tamano reducido del modelo base (62M) y del adaptador (2,5M).
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponible. La configuracion de muestreo recomendada es 30 pasos Heun con guidance 4.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Postage Stamp LoRA | LoRA de estilo sobre difusion text-to-image | 2,5M (adaptador) / 62M (base) | no aplica | Apache 2.0 | Hugging Face (ThalisAI) |
| Otros LoRAs de Solstice 62M | LoRAs de estilo del mismo ecosistema | no disponible | no aplica | Apache 2.0 (segun el ecosistema) | Hugging Face (coleccion `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) |
| Krea 2 Pixel Art LoRAs | LoRAs de pixel art sobre Krea 2 | no disponible | no aplica | no disponible | Hugging Face (ThalisAI) |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones.
- En los estudiantes Turbo se recomienda fuerza 0,75; a 1,0 el borde perforado se desvanece.
- A fuerza 0,5 el borde y las perforaciones aparecen en la mayoria de sujetos, pero algunos (como una espada) quedan sin enmarcar.
- El dial de decada es un ajuste aproximado, no un control preciso: las decadas son dificiles de distinguir entre si y la diferencia mas clara es entre usar una palabra de decada y no usarla.
- Se pierde detalle fino dentro del marco pequeno (armas de un caballero o arco de un arquero ocupan solo unos pocos pixeles).
- Los sujetos complejos (locomotora, barco) pueden convertirse en una disposicion laxa de formas, especialmente con palabra de decada.
- La deriva sobre prompts ordinarios sin trigger es del 3,7% en perdida, superior a la de otros LoRAs de estilo del mismo autor (aunque dentro del umbral del 5%).
- Algunas semillas generan sujetos con menos claridad (por ejemplo, velero o locomotora con seed 43); se recomienda probar varias semillas.
- El text encoder por defecto es gated; para evitar la descarga autenticada hay que usar `--text-encoder prism-60m`.
- No se dispone de informacion sobre sesgos ni sobre idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-postage-stamp-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Coleccion de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Repositorio Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
