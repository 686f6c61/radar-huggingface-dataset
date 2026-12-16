# ThalisAI/solstice-birthday-party-lora

## Resumen

Solstice Birthday Party LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Su proposito es anadir elementos tematicos de fiesta de cumpleanos —una tarta pequena con velas encendidas y globos de colores con cuerdas— alrededor del sujeto descrito en el prompt, sin alterar la forma ni los colores del sujeto original. Se activa anteponiendo la expresion `birthday party` al caption.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en formato safetensors (fp32 y bf16). Esta disenado especificamente para los pesos d62-1211 de Solstice 62M, un modelo de difusion de 62 millones de parametros orientado a sprites pixel art de 32x32. La relevancia de este tipo de LoRA reside en que permite personalizar un modelo generativo pequeno y ligero sin reentrenarlo, manteniendo el consumo de memoria bajo (1,0-1,4 GB de VRAM con el codificador de texto Prism 60M).

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de generacion de assets. El repositorio fue creado el 16 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 2,5 M (adaptador LoRA); modelo base: 62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (archivos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`birthday-party.safetensors`, `birthday-party.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP, asi como sobre las capas de pixel del modelo base Solstice 62M. El modelo base es un modelo de difusion text-to-image de 62 millones de parametros especializado en sprites pixel art de 32x32. El entrenamiento del LoRA uso AdamW con tasa de aprendizaje 2e-4, batch de 16, 1.500 pasos y mirroring activado; cada batch incluia al 50% el conjunto prior (sprites planos sin el trigger) para preservar el comportamiento del modelo base cuando no se usa la palabra clave.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, redibujados por un modelo de imagenes (Krea 2 con un LoRA de pixel art propio) mediante image-to-image a fuerza 0,9, con prompts que describian una fiesta de cumpleanos, y posteriormente reescalados a 32x32. El LoRA se entreno sobre el sprite redibujado de cada par usando el caption plano (con palabras de color) precedido del trigger. Un 10% de los pares se reservo para validacion. La perdida de validacion en los pares retenidos bajo de 0,3176 (modelo base) a 0,2088 a los 750 pasos y 0,2016 a los 1.500 pasos; se eligio el checkpoint de 750 pasos por criterio visual, ya que el de 1.500 anade mas tartas pero satura el tile. En sprites retenidos sin trigger, la perdida del LoRA es un 2,1% superior a la del modelo base. El muestreo para las imagenes de ejemplo uso 30 pasos Heun, guidance 4,0 y seeds 42 y 43.

## Capacidades

- Generacion de imagenes text-to-image de sprites pixel art de 32x32 con tematica de fiesta de cumpleanos.
- Activacion mediante trigger textual: anteponer `birthday party` al caption.
- Anade una tarta blanca con velas de colores y globos azules, amarillos y rojos con cuerdas finas alrededor del sujeto.
- Funciona con cualquier tipo de sujeto: objetos, animales y personas reciben los mismos elementos festivos.
- Preserva la forma y los colores del sujeto descrito en el caption.
- Ajuste de intensidad (strength): a 0,5 aparece un solo globo o vela; a 0,75-1,0 la mayoria de sujetos reciben tarta y globos; a 1,25 se anade una segunda tarta y mas globos, saturando el tile.
- Compatible con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte; reducir strength si sobrepasa).
- Sin trigger, el resultado se mantiene cercano al modelo base.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agentes (es un modelo text-to-image, no un LLM).

## Casos de uso

- Generacion de assets festivos para videojuegos: usar el LoRA para producir sprites de 32x32 con tarta y globos para eventos de cumpleanos dentro de un juego, integrándolo en el pipeline de generacion con `generate.py` y el checkpoint d62-1211.
- Creacion de tarjetas de felicitacion pixel art: generar sprites personalizados (animales, objetos, personajes) con tematica de cumpleanos para tarjetas o stickers, aprovechando que el sujeto conserva su forma y colores.
- Prototipado rapido de contenido tematico: producir variaciones de un mismo sujeto con y sin el trigger para comparar resultados antes de decidir si se necesita un LoRA dedicado, gracias a que el modelo base permanece cercano sin el trigger.
- Automatizacion de contenido para redes o merchandising: generar lotes de sprites festivos con seeds fijas y strength 0,75-1,0 para mantener consistencia visual en una coleccion.
- Integracion en ComfyUI para artistas: cargar el LoRA en el nodo de Pixel Art Nodes y combinarlo con otros LoRA de Solstice 62M para estilos tematicos compuestos.
- Experimentacion en investigacion de adaptadores: usar este LoRA como caso de estudio de entrenamiento con conjunto prior al 50% para preservar el comportamiento base, replicando la receta (rango 16, AdamW 2e-4, 1.500 pasos) en otros temas.
- Generacion en entornos con VRAM limitada: ejecutar el modelo base con el codificador de texto Prism 60M (`--text-encoder prism-60m`) para mantenerse en 1,0-1,4 GB de GPU y generar sprites festivos en equipos consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos proporcionados son las perdidas de validacion durante el entrenamiento:

| Metrica | Modelo base | LoRA 750 pasos | LoRA 1.500 pasos |
|---|---|---|---|
| Perdida de validacion (pares retenidos con trigger) | 0,3176 | 0,2088 | 0,2016 |
| Perdida en sprites retenidos sin trigger | referencia | +2,1% sobre base | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU usando el codificador de texto Prism 60M (`--text-encoder prism-60m`); el codificador por defecto es gated y no se detalla su requisito de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente dado el bajo consumo; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, con el codificador Prism 60M y el modelo base de 62M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles. El muestreo de ejemplo uso 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Solstice 62M es la alternativa directa (sin el efecto festivo), y los demas LoRA de la misma familia (listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) comparten arquitectura y licencia, pero no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Birthday Party LoRA | 2,5 M (adaptador) | no aplica | perdida val. 0,2088 (750 pasos) | Apache 2.0 | Hugging Face |
| Solstice 62M (base) | 62 M | no aplica | perdida val. 0,3176 | no disponible en la ficha | Hugging Face |
| Otros LoRA de Solstice 62M | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- A strength 1,25 el tile de 32x32 se satura: aparecen una segunda tarta y mas globos que recargan la composicion. Se recomienda mantenerse en 1,0 para un sprite limpio.
- En los modelos Turbo el efecto puede ser mas intenso de lo esperado; es necesario reducir el strength si sobrepasa.
- El sujeto se dibuja ligeramente mas pequeno para hacer sitio a la tarta y los globos, lo que puede afectar a la composicion en captions con sujetos grandes.
- Sin el trigger, la perdida en sprites retenidos es un 2,1% superior a la del modelo base, por lo que puede haber una ligera deriva respecto al comportamiento original.
- Riesgo de sesgos: no se documentan sesgos especificos, pero al entrenarse sobre sprites redibujados por un modelo de imagenes (Krea 2) puede heredar sesgos de ese generador.
- Riesgo de alucinacion: como modelo de difusion, puede generar elementos festivos no solicitados o deformar el sujeto a strengths altos; las notas de validacion se limitan a seeds 42 y 43.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto por defecto tienen condiciones propias (el codificador por defecto es gated) que deben verificarse por separado.
- El repositorio no registra descargas ni likes, y el tamano del repo aparece como 0.0 GB en la metadata, lo que sugiere que los archivos pueden no estar disponibles o la metadata estar incompleta.
- No se especifican idiomas soportados para los captions; los ejemplos estan en ingles.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-birthday-party-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA de Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
