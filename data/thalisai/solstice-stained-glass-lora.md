# ThalisAI/solstice-stained-glass-lora

## Resumen

Solstice Stained Glass LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar los sprites de pixel art generados por el modelo base en imagenes con estetica de vidriera: el sujeto se divide en paneles planos de color saturado unidos por lineas oscuras de plomo de 1 px. Se activa anteponiendo la etiqueta `stained glass` al prompt.

El adaptador tiene rango 16 y 2,5 millones de parametros en fp32, y se distribuye en formato safetensors (tambien en bf16). Esta disenado especificamente para los pesos d62-1211 de Solstice 62M, un modelo de difusion de 62 millones de parametros para pixel art de 32 px, y funciona tambien sobre las variantes Turbo del modelo base.

Es relevante porque demuestra un flujo de trabajo de personalizacion de modelos generativos pequenos mediante LoRA: bajo coste de entrenamiento (1.500 pasos, batch 16), datos sinteticos generados por script a partir de los propios sprites del modelo base y un adaptador de 2,5M de parametros que cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 2,5 M (adaptador LoRA, rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros safetensors) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stained-glass.safetensors`, `stained-glass.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP, ademas de las capas de pixel del modelo base. El modelo base, Solstice 62M (release d62-1211), es un modelo de difusion de 62 millones de parametros para generar sprites de pixel art de 32 px; el LoRA se ajusta exclusivamente a esos pesos d62-1211.

Los datos de entrenamiento son sinteticos: 253 sujetos dibujados por el modelo base a partir de captions planos, a los que un script aplico el estilo de vidriera (fusion del sombreado en regiones planas, subdivision en paneles, lineas de plomo oscuras en cada frontera y en el contorno exterior, y relleno de cada panel con una version mas brillante y saturada de su color). Se conservaron 238 pares, con 24 apartados para validacion. La receta: AdamW a 2e-4, batch 16, 1.500 pasos, mirroring activado, y la mitad de cada batch compuesta por el conjunto previo (los 238 sprites planos sin la etiqueta). La perdida de validacion en los pares apartados bajo de 0,1716 (modelo base) a 0,1387 a 750 pasos y 0,1334 a 1.500 pasos; se publico el checkpoint de 750 pasos por seleccion visual. En 256 sprites ordinarios apartados sin la etiqueta, la perdida del LoRA de 750 pasos es un 4,3 % superior a la del modelo base (7,8 % en el de 1.500 pasos).

## Capacidades

- Generacion de imagenes text-to-image con estetica de vidriera (paneles planos, saturados, con lineas de plomo oscuras de 1 px).
- Transformacion de sprites de pixel art de 32 px del modelo base Solstice 62M.
- Control de fuerza del efecto mediante `--lora-strength`: de 0,5 a 1,0; a 0,5 solo algunas areas se rompen en paneles, a 0,75 el sujeto completo es vidrio.
- Color derivado del caption: cada panel toma una version mas brillante y saturada del color del sujeto; blancos y grises se convierten en vidrio claro palido.
- Fondo transparente: solo el sujeto se dibuja como vidrio, con la linea de plomo como contorno.
- Comportamiento controlado sin la etiqueta: los prompts sin `stained glass` se mantienen cerca del modelo base.
- Compatibilidad con las variantes Turbo del modelo base (efecto potencialmente mas fuerte, requiere bajar la fuerza).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Generacion de assets para videojuegos con estetica de vidriera: usar el LoRA con prompts como `stained glass, red apple with a green leaf, front view` para producir sprites de 32 px con paneles de color y contorno de plomo, listos para exportar con fondo transparente.
- Creacion de iconografia tematica para menus o tiendas de juegos: objetos simples y de formas grandes (manzana, cangrejo, pez, pato, tetera) se leen como piezas de vidrio claras en sus propios colores, adecuados para iconos de inventario.
- Prototipado rapido de estilos visuales en pipelines de arte: el adaptador de 2,5M de parametros permite alternar entre el estilo base y el de vidriera con un simple flag (`--lora-strength`) sin reentrenar el modelo.
- Integracion en flujos de ComfyUI para artistas tecnicos: cargar el LoRA con el nodo de Pixel Art Nodes y combinar con otros LoRA de Solstice 62M para explorar variaciones de estilo sobre el mismo sprite.
- Generacion de decoracion para interfaces retro o pixel art: motivos como peces, cangrejos o teteras en estilo vidriera para fondos, marcos o elementos decorativos de baja resolucion (32 px).
- Experimentacion en investigacion sobre personalizacion eficiente: el caso sirve como referencia reproducible de LoRA con datos sinteticos generados por script, con configuracion completa en `train-config.json` y validacion documentada.
- Educacion y demostraciones de difusion en GPU de consumo: el flujo completo con el text encoder Prism 60M cabe en 1,0 a 1,4 GB de memoria GPU, lo que permite ejecutar y estudiar el modelo en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos son de perdida de validacion durante el entrenamiento:

| Metrica | Modelo base | LoRA 750 pasos (publicado) | LoRA 1.500 pasos |
|---|---|---|---|
| Perdida de validacion en pares apartados con etiqueta | 0,1716 | 0,1387 | 0,1334 |
| Perdida en 256 sprites apartados sin etiqueta (respecto al base) | referencia | +4,3 % | +7,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de memoria GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es gated y no se detalla su requisito.
- GPU recomendadas: no disponible; por el consumo de memoria indicado, cabe en cualquier GPU de consumo moderna con al menos 2 GB de VRAM.
- Cabe en GPU consumer: si, segun el dato de 1,0 a 1,4 GB con Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. La configuracion de muestreo usada para las imagenes de muestra es de 30 pasos Heun con guidance 4.0.

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de estilo para Solstice 62M ni de adaptadores comparables en la informacion proporcionada. La unica referencia es el propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Stained Glass LoRA | 2,5 M (LoRA r16) | no aplica | perdida val. 0,1387 (750 pasos) | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M (base, d62-1211) | 62 M | no aplica | perdida val. 0,1716 | no disponible en la informacion | Hugging Face (ThalisAI) |
| Otros LoRA de Solstice 62M | no disponible | no aplica | no disponible | no disponible | listados en Hugging Face con la etiqueta `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

## Limitaciones y advertencias

- Las formas grandes y simples (manzana, cangrejo, pez, pato, tetera) se leen mejor; caras y figuras pequenas se rompen en paneles y pierden detalle (el arquero y el mago conservan silueta y colores pero pierden caras y manos; la armadura del caballero se vuelve vidrio azul).
- Los sujetos marrones derivan a rojo-naranja (gato, bota y silla salen naranjas o rojas; la silla puede adquirir un panel morado).
- Las lineas de plomo son oscuras y finas, cercanas al color de un fondo oscuro: los paneles se leen mejor sobre fondo claro.
- El LoRA solo encaja con los pesos d62-1211 de Solstice 62M; no es compatible con otras versiones del modelo base.
- En las variantes Turbo el efecto puede ser mas fuerte y sobrepasarse; hay que reducir la fuerza del LoRA.
- El checkpoint de 1.500 pasos produce paneles mas pequenos y rotos (el caballero y el arquero se deshacen, la seta pierde las manchas); se publico el de 750 pasos por seleccion visual.
- El LoRA introduce un coste del 4,3 % en la perdida sobre sprites sin la etiqueta, es decir, pequenas desviaciones respecto al modelo base cuando no se usa el trigger.
- El text encoder por defecto es gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia; no se indican restricciones adicionales.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero el modelo puede generar sprites que no correspondan fielmente al sujeto descrito en prompts complejos o con figuras detalladas.
- No se declaran sesgos conocidos ni idiomas soportados; los ejemplos de prompt estan en ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-stained-glass-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Configuracion de entrenamiento: `train-config.json` (en el repositorio de Hugging Face)
- Imagenes de muestra: `images/showcase.png`, `images/showcase-seed43.png`, `images/untriggered.png` (en el repositorio de Hugging Face)
