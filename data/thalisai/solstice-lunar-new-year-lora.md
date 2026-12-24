# ThalisAI/solstice-lunar-new-year-lora

## Resumen

Solstice Lunar New Year LoRA es un adaptador de estilo de rango 16 entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de texto a imagen de 62 millones de parametros especializado en pixel art a 32x32. Lo desarrolla ThalisAI (thalismind) y su funcion es decorar cualquier sujeto con motivos de Año Nuevo Lunar: farolillos rojos redondos con borlas doradas colgando a los lados y emblemas o ribetes rojos y dorados sobre superficies planas, sin alterar la forma ni los colores originales del sujeto.

El adaptador ocupa 2,5 millones de parametros en fp32 (version bf16 a la mitad de tamano) y se aplica anteponiendo la cadena `lunar new year, ` al pie de imagen habitual. Esta pensado para el release d62-1211 y es compatible con las variantes Regular y Turbo del modelo base. Es relevante porque muestra un flujo de trabajo completo y reproducible de entrenamiento de LoRA por pares imagen-imagen sobre un modelo pequeno, con configuracion de entrenamiento publicada, perdida de validacion documentada y pesos en safetensors.

Su publicacion el 16 de diciembre de 2026 coincide con una coleccion mas amplia de LoRAs para Solstice 62M, cada una cubriendo un estilo o tematica concreta. Al estar bajo licencia Apache 2.0 y ser extremadamente ligero en memoria, puede probarse en GPU de consumo y usarse ilustrativamente en pipelines de generacion de sprites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de texto a imagen; rango 16 en todas las lineas lineales de atencion y MLP mas las capas de pixel |
| Parametros totales | 2,5 millones (solo el adaptador LoRA); el modelo base Solstice 62M declara 62 millones |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos del adaptador en fp32 y bf16 |
| Idiomas soportados | no disponible (las indicaciones de la ficha del modelo figuran como no disponibles; las etiquetas del repositorio estan en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lunar-new-year.safetensors` en fp32 y `lunar-new-year.bf16.safetensors` en bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211, variantes Regular y Turbo) |
| Version | d62-1211 (16 de diciembre de 2026) |
| Tipo de alta de archivo | 0,0 GB en el repositorio |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base y a las capas de pixel. El modelo base es un modelo de difusion de texto a imagen de 62 millones de parametros parametrizado para generar sprites de 32x32 pixeles; el LoRA se entrena como adaptador independiente, no modifica los pesos base y se carga de forma conjunta en tiempo de inferencia. Los pesos se distribuyen en dos formatos: fp32 (2,5 millones de parametros) y bf16 (aproximadamente la mitad del tamano). Se documenta la muestra de 30 pasos con el sampler Heun, guidance 4.0 y semillas 42 y 43 para las imagenes de ejemplo.

El conjunto de entrenamiento se genero a partir de los propios sprites del modelo base: cada sprite se amplio y se redibujo mediante Krea 2 usando un LoRA de pixel art de ThalisAI, en image-to-image con fuerza 0.9, con un prompt que describia el sujeto decorado para el Año Nuevo Lunar con farolillos rojos y borlas doradas, y despues se redujo de nuevo a 32x32. Cada par de entrenamiento consistia en el sprite redibujado (la version decorada) bajo el pie de imagen original, sin la etiqueta de activacion, con la cadena de activacion antepuesta. El diez por ciento de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento. La receta habitual es AdamW con tasa 2e-4, lote de 16, 1.500 pasos y espejo activado; la mitad de cada lote se compuso con el conjunto previo (sprites sin decorar, sin la cadena de activacion). El checkpoint de 750 pasos se eligio por criterio visual ante una perdida de validacion de 0,1452 frente a 0,1798 del modelo base; la perdida en sprites de validacion normales sin la etiqueta de activacion se situa un 1,9 % por encima del modelo base.

## Capacidades

- Generacion de pixel art de 32x32 con el modelo base a partir de descripciones textuales en ingles.
- Añadir decoracion de Año Nuevo Lunar a un sujeto ya descrito: farolillos rojos redondos con remates y borlas doradas a los lados, emblemas rojos y dorados y ribetes sobre superficies planas.
- Mantener la forma y los colores originales del sujeto: los colores rojo y oro se añaden y no sustituyen a los colores propios del objeto.
- Comportamiento inverso al estilo: sin la cadena de activacion `lunar new year, `, las imagenes generadas se mantienen cerca del modelo base.
- Control de la intensidad del efecto mediante el parametro de fuerza del LoRA: a 0,5 aparece un farolillo o emblema pequeno; entre 0,75 y 1,0 uno o dos farolillos por sujeto; a 1,25 se cuelgan mas farolillos alrededor.
- Compatible con el nodo LoRA de ComfyUI a traves del paquete Pixel Art Nodes.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de sprites tematicos para videojuego: definir una biblioteca de sprites de un juego de gestión o de plataformas donde los objetos del mundo luzcan decoracion festiva estacional sin redibujar el arte base; el LoRA se aplica por fuerza y permite alternar entre versiones limpias y decoradas.
- Variaciones estacionales de assets existentes: a partir de un set de sprites ya aprobado, producir una segunda version ambientada en el Año Nuevo Lunar, aprovechando que el adaptador conserva la forma y el color del sujeto.
- Ilustraciones para tarjetas, pegatinas o avatares con temática festiva: pies de imagen cortos como `lunar new year, orange cat with a white chest, sitting, side view` producen composiciones con farolillos laterales y un sujeto legible, adecuadas para merchandising digital.
- Entrenamiento de pipelines de estilos y series festivas: el repositorio sirve de plantilla completa (receta, configuracion, loRA de Krea 2 con image-to-image a 0,9 y validacion reservada) reproducible en un modelo base de 62 millones de parametros que cabe en GPU de consumo.
- Prototipado en ComfyUI: integrar el nodo de LoRA de Pixel Art Nodes en un flujo nodular para que diseñadores no tecnicos alternen el estilo festivo con un control deslizante de fuerza.
- Uso como referencia de investigacion sobre adaptadores ligeros: comparar el comportamiento del adaptador entre las variantes Regular y Turbo del modelo base y medir la deriva de la salida sin la etiqueta de activacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos publicados del entrenamiento son los siguientes:

| Metrica | Valor |
|---|---|
| Perdida de validacion del modelo base en pares reservados | 0,1798 |
| Perdida de validacion del LoRA a 750 pasos | 0,1452 |
| Rango de perdida de validacion entre 750 y 1.500 pasos | 0,1452 - 0,1460 |
| Perdida en sprites de validacion sin la etiqueta de activacion (checkpoint de 750 pasos) | +1,9 % frente al modelo base |
| Configuracion de muestra | 30 pasos Heun, guidance 4,0, semillas 42 y 43 |
| Pasos de entrenamiento | 1.500 (checkpoint elegido: 750) |

## Requisitos de hardware

- Memoria VRAM: el adaptador LoRA ocupa 2,5 millones de parametros en fp32 (el archivo bf16 mide aproximadamente la mitad); con el codificador de texto Prism 60M el flujo completo se ejecuta en 1,0-1,4 GB de VRAM segun la model card.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para inferencia con el codificador de texto alternativo Prism 60M; el codificador de texto por defecto es gated, por lo que su requisito de memoria no se documenta en la informacion disponible.
- GPU de consumo: si cabe en GPU de consumo segun la propia model card (entre 1,0 y 1,4 GB con Prism 60M); no se recomienda ninguna tarjeta concreta.
- Opciones de despliegue: `generate.py` del modelo base, pesos en safetensors compatibles con PyTorch y nodo LoRA para ComfyUI mediante Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI por ser un modelo de difusion de texto a imagen.
- Latencia y throughput estimados: no disponible; los unicos parametros de muestreo publicados son 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-lunar-new-year-lora | LoRA de estilo sobre difusion texto a imagen | 2,5 M (adaptador); base de 62 M | no disponible | perdida de validacion 0,1452 a 750 pasos frente a 0,1798 del base; +1,9 % en sprites sin etiqueta | Apache 2.0 | Hugging Face, 0 descargas, 0 me gusta |
| ThalisAI/solstice-62m-pixel-art | Difusion texto a imagen de pixel art | 62 M | no disponible | base de referencia del LoRA; perdida de validacion 0,1798 | no disponible en la informacion proporcionada | Hugging Face |
| Otros LoRAs para Solstice 62M | Adaptadores de estilo de la misma familia | rango 16 (2,5 M) en el mismo formato | no disponible | no disponible | Apache 2.0 segun la model card del adaptador | indice de LoRAs de la familia en Hugging Face |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art usado para generar los datos de entrenamiento | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (ThalisAI) |

## Limitaciones y advertencias

- Las advertencias de sesgo son no disponibles; no consta un analisis de sesgos.
- Riesgo de alucinacion: al ser un adaptador de difusion, la interpretacion puede variar entre semillas; la model card advierte de que en los modelos Turbo el efecto puede ser mas fuerte y puede pasarse de intensidad, y recomienda bajar la fuerza en ese caso.
- El adaptador encaja exclusivamente con los pesos del release d62-1211; no es compatible con otras versiones del modelo base.
- La etiqueta de activacion `lunar new year, ` debe escribirse al principio del pie de imagen; sin ella el resultado se mantiene cerca del modelo base y no se obtiene la decoracion.
- El efecto no es selectivo: los emblemas aparecen sobre superficies planas de cualquier objeto y los farolillos se cuelgan a los lados, lo que puede no encajar con todos los sujetos.
- El codificador de texto por defecto es gated y su descarga requiere acceso; hay que usar la alternativa Prism 60M para evitar ese paso.
- El idioma de los avisos de la ficha del modelo figura como no disponible; los ejemplos de pie de imagen publicados estan en ingles.
- Licencia: Apache 2.0, sin barrera comercial documentada, siempre que se respete la licencia del modelo base y del codificador de texto.
- El repositorio no registra descargas ni me gusta en el momento de la consulta y tiene un tamano de 0,0 GB en la ficha, por lo que conviene verificar que los archivos de pesos esten efectivamente subidos antes de integrarlo en produccion.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-lunar-new-year-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art de Krea 2 usado para los datos: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Atlas del autor: https://thalismind.github.io/solstice-lora-atlas/#lora=lunar-new-year
- Embedding Atlas del autor: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor en GitHub: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
