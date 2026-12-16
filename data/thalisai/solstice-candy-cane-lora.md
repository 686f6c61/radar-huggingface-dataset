# ThalisAI/solstice-candy-cane-lora

## Resumen

Solstice Candy Cane Stripes LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M, un modelo de difusion de pixel art de 62 millones de parametros desarrollado por ThalisAI (thalismind). El LoRA anade un estilo concreto: patrones de caramelo de menta y baston de caramelo (franjas diagonales rojas y blancas con brillo) sobre el sujeto del prompt, manteniendo su forma original.

El adaptador se activa anteponiendo la frase `candy cane stripes` a cualquier caption. Con una fuerza de 0.75 a 1.0, la mayoria de la superficie del sujeto queda cubierta por remolinos de menta; a 1.25 la cobertura es completa. Es un LoRA de rango 16 con 2.5 millones de parametros, entrenado sobre los propios sprites del modelo base redibujados por un modelo de imagen (Krea 2) con su LoRA de pixel art.

Su relevancia es practica: demuestra un flujo de trabajo reproducible para crear LoRAs de estilo sobre modelos de difusion pequenos (62M) con recursos muy limitados, y permite generar sprites tematicos navidenos de forma consistente sin reentrenar el modelo base. Se publica bajo licencia Apache 2.0 y en formato safetensors compatible con ComfyUI mediante nodos de pixel art.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2.5M (LoRA, rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el prompt de texto no tiene contexto en tokens documentado) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | no disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`candy-cane-stripes.safetensors` en fp32 y `candy-cane-stripes.bf16.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel, con rango 16. El modelo base Solstice 62M es un modelo de difusion de 62 millones de parametros especializado en pixel art a 32x32 pixeles (el script `generate.py` anade automaticamente el prefijo `pixel art, 32px, `).

El entrenamiento se realizo con AdamW a 2e-4, batch 16, 1.500 pasos y mirroring activado. Los datos consisten en sprites del propio modelo base redibujados por Krea 2 con el LoRA de pixel art del autor (image-to-image a fuerza 0.9), anadiendo el patron de baston de caramelo y remolino de menta, y releidos a 32x32. La mitad de cada batch es el conjunto previo (sprites planos sin el trigger), lo que preserva el comportamiento del modelo base cuando no se usa el trigger. Se valido con un 10% de pares retenidos; la perdida de validacion bajo de 0.1659 (modelo base) a 0.1517 en el paso 750, subiendo levemente a 0.1539 en el paso 1.500. Se eligio el checkpoint de 750 pasos por inspeccion visual.

## Capacidades

- Generacion de imagenes pixel art a 32x32 con estilo de baston de caramelo y remolino de menta.
- Aplicacion del estilo mediante trigger textual (`candy cane stripes`) antepuesto al caption.
- Control de intensidad del estilo mediante `--lora-strength` (0.5: franjas; 0.75-1.0: remolinos de menta; 1.25: cobertura completa).
- Preservacion de la forma del sujeto (objetos, animales y personas); la ropa y armaduras toman el patron, las caras permanecen planas.
- Remolinos en superficies redondas (manzanas, setas, calaveras, copas de arbol) y franjas diagonales en superficies alargadas (hojas de espada, patas de silla).
- Compatibilidad con los modelos Solstice 62M Regular y Turbo (en Turbo el efecto puede ser mas fuerte y requiere bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de sprites navidenos para videojuegos: el LoRA permite crear assets tematicos (setas, ranas, sillas, espadas) con patron de caramelo de menta de forma consistente a 32x32, sin entrenar un modelo nuevo.
- Prototipado rapido de variantes de estilo: con `--lora-strength` ajustable entre 0.5 y 1.25 se pueden generar varias intensidades del mismo patron para evaluar cual encaja en la direccion de arte.
- Produccion de assets para packs de temporada: la preservacion de formas y la coherencia de semillas permiten generar lotes de sprites con el mismo estilo para lanzamientos de Navidad.
- Integracion en pipelines de ComfyUI: los nodos de pixel art permiten encadenar el LoRA con otros nodos de postprocesado para automatizar la generacion de sprites en un flujo de trabajo de diseno.
- Experimentacion e investigacion en LoRAs de estilo: el flujo de entrenamiento documentado (redibujado con Krea 2, conjunto previo al 50%, validacion con 10% retenido) sirve como receta reproducible para adaptar modelos de difusion pequenos a estilos concretos.
- Generacion de iconos y decoraciones para interfaces retro: el estilo de menta puede usarse para iconos tematicos de 32x32 en apps o webs con estetica pixel art.
- Educacion y demos: al requerir solo 1.0-1.4 GB de VRAM con el text encoder Prism 60M, es adecuado para talleres y demostraciones en GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de perdida de validacion durante el entrenamiento: 0.1659 para el modelo base, 0.1517 en el paso 750 (minimo) y 0.1539 en el paso 1.500; en sprites retenidos sin trigger, la perdida del LoRA es un 1.9% superior a la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.0 a 1.4 GB de GPU con el text encoder Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es gated y no se documenta su consumo.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; no se documentan requisitos de GPU de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) gracias al modelo base de 62M y al LoRA de 2.5M de parametros.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de imagen).
- Latencia y throughput estimados: no disponibles. La model card indica 30 pasos Heun con guidance 4.0 para la generacion de las imagenes de muestra, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Candy Cane Stripes LoRA | 2.5M (LoRA) sobre 62M | LoRA de estilo para difusion text-to-image | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Solstice 62M (modelo base) | 62M | Modelo de difusion text-to-image pixel art | no disponible | no disponible en la informacion | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRAs de Solstice 62M | no disponible | LoRAs de estilo para el mismo base | no disponible | no disponible | Listado en Hugging Face con filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Krea 2 + Pixel Art LoRAs (usado en el entrenamiento) | no disponible | Modelo de imagen + LoRA de pixel art | no disponible | no disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA de estilo muy especifico: solo funciona con los pesos d62-1211 del modelo base Solstice 62M; no es portable a otros modelos.
- El trigger `candy cane stripes` sin el LoRA ya anade franjas rojas y blancas simples en el modelo base; el LoRA las convierte en remolinos de menta brillantes, por lo que hay que verificar que el efecto deseado no se confunda con el del base.
- Los sujetos marrones y verdes cambian mas, ya que el patron impone su propio rojo y blanco; los detalles pequenos (cola amarilla de pez, cabeza verde de rana, pico de pato) conservan su color.
- En los modelos Turbo el efecto puede ser mas fuerte y sobresalir; se recomienda reducir la fuerza.
- Riesgo de que el sujeto sea reemplazado por un caramelo redondo de menta en algunos casos; durante el entrenamiento se descartaron los redibujados con ese fallo, pero puede reaparecer en prompts nuevos.
- La model card solo valida con semillas 42 y 43 y con prompts en ingles; el comportamiento con otros idiomas o prompts no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el fichero pesa 0.0 GB en el listado (posible metadato incompleto); no hay evidencia de uso en produccion.
- El text encoder por defecto es gated, lo que puede complicar la reproducibilidad si no se usa la alternativa Prism 60M.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del text encoder (gated) por separado.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-candy-cane-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art de Krea 2 (usados en el entrenamiento): https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
