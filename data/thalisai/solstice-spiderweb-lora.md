# ThalisAI/solstice-spiderweb-lora

## Resumen

Solstice Spiderweb LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI. Su funcion es anadir el concepto de telarana de arana (spiderweb/cobweb) a las generaciones del modelo base, actuando como un estilo o accesorio que cubre al sujeto con hilos de seda blanca y dibuja telaranas de forma autonoma. El disparador es la palabra `spiderweb`, que se antepone a cualquier caption.

El adaptador tiene rango 16 y 2,5 millones de parametros en fp32, y se distribuye en formato safetensors. La licencia es Apache 2.0. El modelo base es un modelo de difusion de 62 millones de parametros especializado en pixel art de 32x32, por lo que el LoRA hereda todas sus caracteristicas de tamano y contexto.

Es relevante porque demuestra un flujo de entrenamiento sintetico completo: los datos se generaron redibujando sprites del propio modelo base con un modelo de imagen externo (Krea 2) y un LoRA de pixel art, lo que permite crear adaptadores de estilo con muy pocos recursos y sin necesidad de datasets etiquetados manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (principal), bf16 (version alternativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`spiderweb.safetensors`, `spiderweb.bf16.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Tiene rango 16 en todas ellas, con un total de 2,5 millones de parametros. El entrenamiento se realizo con AdamW a una tasa de aprendizaje de 2e-4, batch de 16, 1.500 pasos y aumento de datos por espejo (mirroring) activado. La mitad de cada batch corresponde al conjunto previo (prior set): sprites planos sin el disparador, para preservar el comportamiento original del modelo base.

Los datos de entrenamiento se generaron de forma sintetica: se tomaron sprites del propio modelo base, se ampliaron y se redibujaron con Krea 2 usando un LoRA de pixel art a fuerza 0,9 en image-to-image, con un prompt que describia una telarana blanca grande sobre el sujeto y telaranas polvorientas en los bordes, y se reescalaron de vuelta a 32x32. Ademas se anadieron sprites de telaranas generados por texto (orbitales, de esquina, rotas, polvorientas, con rocio, escarchadas, brillantes y doradas). El LoRA se entreno con el sprite redibujado bajo el caption plano (incluyendo palabras de color) con el disparador delante. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento. Se eligio el checkpoint de 750 pasos por inspeccion visual, ya que el de 1.500 pasos producia resultados casi identicos.

## Capacidades

- Generacion de imagenes pixel art de 32x32 con el concepto de telarana de arana aplicado al sujeto.
- Aplicacion del efecto con el disparador `spiderweb` antepuesto a cualquier caption.
- Dibujo de telaranas de forma autonoma: orbitales, de esquina, rotas, polvorientas, con rocio, escarchadas, brillantes y doradas.
- Control de intensidad del efecto mediante el parametro `--lora-strength` (rango recomendado 0,5 a 1,0; el efecto se vuelve mas denso hasta 1,25).
- Preservacion de la forma y los colores del sujeto hasta fuerza 1,25.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Soporte de prompts sin disparador que se mantienen cercanos al modelo base.

## Casos de uso

- Generacion de sprites tematicos de Halloween: anteponiendo `spiderweb` a captions de objetos (calaveras, cofres, gatos), el modelo produce sprites de 32x32 con telaranas integradas, adecuados para videojuegos de terror o eventos estacionales.
- Creacion de assets decorativos de esquina: con prompts como `spiderweb, corner spiderweb, a triangle of silk threads...` se generan telaranas independientes para usar como elementos de UI o fondos de escena.
- Prototipado rapido de variaciones de estilo: al ser un LoRA de rango 16 y 2,5M de parametros, se puede cargar y probar en segundos, lo que permite iterar sobre estilos de accesorios sin reentrenar el modelo base.
- Pipeline de generacion por lotes en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos de postprocesado para producir conjuntos completos de sprites tematicos.
- Investigacion sobre entrenamiento sintetico de LoRAs: el flujo documentado (redibujado con Krea 2, reescalado a 32x32, conjunto previo del 50%) sirve como receta reproducible para crear adaptadores de concepto con datos generados.
- Demostracion de transferencia de concepto en modelos pequenos: con solo 62M de parametros en el base, el LoRA muestra que es posible ensenar un concepto nuevo a un modelo de difusion compacto con 1.500 pasos y datos sinteticos.
- Generacion de sprites para juegos retro: los sprites de 32x32 con telaranas encajan en tilesets de juegos 2D de bajo presupuesto, donde el coste de inferencia es minimo (1,0 a 1,4 GB de VRAM con el text encoder Prism 60M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto (gated) el requisito es mayor pero no se especifica.
- GPU recomendadas: no se indica un modelo concreto; por el rango de VRAM, cualquier GPU consumer con al menos 2 GB es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es especifico del modelo base Solstice 62M y no existe un equivalente directo documentado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Spiderweb LoRA | 2,5M (adaptador) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado; se recomienda reducir la fuerza del LoRA si se sobrepasa.
- Las telaranas se dibujan sobre el sujeto como un patron en su superficie, por lo que sujetos lisos y redondos (manzanas, calaveras) pueden aparecer "envueltos" de forma poco natural.
- En prompts sin el disparador, el modelo base ya dibuja algunas telaranas; el LoRA principalmente hace que las telaranas de esquina llenen la esquina y mantiene la seda blanca.
- El efecto se vuelve denso a partir de fuerza 1,0 y puede saturar el sujeto por encima de 1,25.
- Algunos sprites de telaranas generados por texto que salieron como discos rellenos fueron descartados del entrenamiento, lo que puede limitar la variedad de formas de telarana.
- El text encoder por defecto esta restringido (gated); es necesario usar el text encoder Prism 60M para evitar la descarga restringida.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones cuantitativas de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el text encoder tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-spiderweb-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=spiderweb
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub de thalimind: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
