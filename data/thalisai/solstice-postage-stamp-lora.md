# ThalisAI/solstice-postage-stamp-lora

## Resumen

Solstice Postage Stamp LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M Pixel Art, desarrollado por ThalisAI. Su funcion es convertir cualquier prompt de texto a imagen en una representacion de sello postal: borde perforado, marco crema y una pequena imagen enmarcada del sujeto descrito. Actua como un modificador de estilo ligero que se superpone al modelo base sin alterar su arquitectura.

El adaptador tiene un peso muy reducido: 0,6 millones de parametros en rango 4, y se distribuye en formato safetensors (fp32 y bf16). Se activa anteponiendo la palabra clave `postage stamp` al pie de imagen, con una fuerza recomendada de 0,75 a 1,0. Es relevante por su enfoque minimalista y su integracion directa con el ecosistema de Solstice 62M y ComfyUI mediante nodos especificos.

El modelo base sobre el que opera es Solstice 62M, un difusor de 62 millones de parametros orientado a pixel art de 32 px, lo que limita el detalle fino de las imagenes generadas. El adaptador fue entrenado sobre escaneos de sellos de dominio publico y sellos generados sinteticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusor text-to-image Solstice 62M |
| Parametros totales | 0,6 M (rango 4, fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 que se aplica sobre las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno originalmente a rango 16 con alpha 16 y posteriormente se redujo a rango 4 mediante el comando `reduce` del entrenador de la release. El entrenamiento uso AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch de 16, 10.000 pasos y mirroring activado. La mitad de cada batch correspondio al conjunto previo (sprites planos sin la palabra clave).

Los datos de entrenamiento consisten en escaneos de sellos de dominio publico redibujados como sprites de 32 px con Krea 2 y el LoRA de pixel art del mismo autor, junto con sellos generados de otros sujetos. Las leyendas de los sprites basados en escaneos siguen el formato `postage stamp, <decada> stamp, <caption>`, mientras que los generados usan `postage stamp, <caption>`. La version d62-1224 (1.0) es la actual; existe una version beta para d62-1211 en el directorio `d62-1211/`.

## Capacidades

- Generacion de imagenes text-to-image con estilo de sello postal: borde perforado, marco crema y sujeto enmarcado.
- Control de estilo mediante palabra clave `postage stamp` y fuerza de LoRA ajustable (0,5 a 1,0).
- Dial de decada: palabras como `1880s stamp` o `1970s stamp` inclinan el resultado hacia un aspecto grabado en sepia y gris.
- Preservacion de colores del prompt cuando no se especifica decada.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con el modelo base Solstice 62M (version d62-1224) y con el encoder de texto alternativo Solstice Prism 60M para ejecucion en 1,0 a 1,4 GB de VRAM.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un adaptador de estilo de imagen).

## Casos de uso

- Generacion de sellos postales personalizados: anteponer `postage stamp` a cualquier descripcion y usar una fuerza de 0,75 a 1,0 para obtener un sello con borde perforado y marco crema, util para proyectos de impresion o merchandising.
- Creacion de assets de pixel art con estetica filatelica: integrar el LoRA en pipelines de generacion de sprites de 32 px para videojuegos o ilustracion retro, aprovechando que el modelo base ya produce pixel art.
- Exploracion de estilos historicos: usar el dial de decada (1860s a 2010s) para generar variaciones de sellos con aspecto grabado, adecuado para diseno editorial o ambientacion de epoca.
- Prototipado rapido en ComfyUI: cargar el LoRA con el nodo de Pixel Art Nodes y ajustar la fuerza en tiempo real para iterar sobre composiciones de sellos sin reentrenar.
- Educacion y demostracion de LoRAs: el reducido tamano (0,6 M de parametros) y la documentacion detallada lo convierten en un ejemplo didactico de adaptadores de bajo rango aplicados a difusores.
- Generacion de colecciones tematicas: combinar el trigger con sujetos variados (animales, objetos, plantas, personas) para producir series coherentes de sellos con un mismo estilo visual.
- Investigacion sobre control de estilo en difusores pequenos: permite estudiar como un LoRA de rango 4 modifica un modelo de 62 M de parametros sin alterar su arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU usando el encoder de texto Solstice Prism 60M en lugar del encoder por defecto (que es gated).
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria, cabe en GPUs consumer de gama media (por ejemplo, RTX 3060 o superiores) y en cualquier GPU con al menos 2 GB de VRAM.
- Cabe en consumer GPU: si, dado el bajo consumo de memoria del modelo base (62 M) y del adaptador (0,6 M).
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, ComfyUI mediante Pixel Art Nodes, y el formato safetensors compatible con el ecosistema de Solstice.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- El detalle fino se pierde en el marco pequeno: armas de un caballero o un arco solo ocupan unos pocos pixeles.
- Los sujetos complejos (locomotoras, barcos) pueden convertirse en una disposicion suelta de formas, especialmente con palabra de decada.
- El dial de decada es un empuje suave, no un control preciso: las decadas son dificiles de distinguir entre si y la diferencia mas clara es entre usar una decada y no usarla.
- La palabra clave por si sola ya enmarca algunos sujetos en el modelo base (tetera, calavera, cangrejo, rana) sin necesidad del LoRA.
- En los estudiantes Turbo se recomienda fuerza 0,75; a 1,0 el borde perforado se desvanece.
- Los archivos solo son compatibles con los pesos d62-1224 (1.0); los de `d62-1211/` corresponden a la version beta.
- Algunas semillas generan sujetos (velero, locomotora) con menos claridad; se recomienda probar varias semillas.
- El encoder de texto por defecto esta gated; es necesario usar `--text-encoder prism-60m` para evitar la descarga restringida.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-postage-stamp-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Encoder de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=postage-stamp
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
