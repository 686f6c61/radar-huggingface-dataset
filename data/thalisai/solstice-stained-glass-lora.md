# ThalisAI/solstice-stained-glass-lora

## Resumen

Solstice Stained Glass LoRA es un adaptador de estilo de bajo rango (LoRA) para el modelo generativo de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier sujeto descrito en texto en un sprite de estilo de vidriera emplomada: el sujeto se trocea en paneles planos de color saturado separados por lineas oscuras de plomo de 1 pixel. Es un adaptador, no un modelo autonomo, y requiere cargar los pesos base de Solstice 62M.

El adaptador tiene 2,5 millones de parametros con rango 16, se distribuye en safetensors (fp32 y bf16) y se activa anteponiendo el disparador `stained glass` al captio. La relevancia radica en que permite obtener un estilo artistico nuevo sobre un modelo base de 62 millones de parametros que, segun la model card, no genera vidrieras a partir de las palabras por si solo, lo que demuestra un flujo de extension de estilos mediante LoRA con un coste de entrenamiento y almacenamiento reducido.

Se publica bajo licencia Apache 2.0 y esta pensado para pipelines de generacion de sprites pixel art, con integracion en ComfyUI a traves del nodo de LoRA de Pixel Art Nodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un transformer de difusion/flow de generacion de imagenes (`solstice-62m-pixel-art`) |
| Parametros totales | 2,5M de parametros del adaptador (rango 16); el modelo base tiene 62M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en fp32 y bf16 |
| Idiomas soportados | no disponible (prompts en texto; la model card muestra ejemplos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stained-glass.safetensors` en fp32, `stained-glass.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador aplica rango 16 sobre todas las capas lineales de atencion y MLP asi como sobre las capas de pixel del modelo base Solstice 62M (release d62-1211, variante Regular; funciona tambien sobre las variantes Turbo, donde el efecto puede ser mas intenso). El entrenamiento utilizo un optimizador AdamW con tasa de aprendizaje 2e-4, tamano de lote 16 y 1.500 pasos, con data augmentation por espejo activada.

Los datos proceden de 253 sujetos generados por el propio modelo base a partir de captios planos, a los que un script aplico el estilo: se fusiono el sombreado en regiones de color plano, se subdividieron las regiones grandes en paneles, se convirtieron los bordes y el contorno exterior en lineas oscuras de plomo y se relleno cada panel con una version mas brillante y saturada de su color. Se retuvieron 238 pares, de los que 24 quedaron como validacion. Cada lote mezclaba al 50% el conjunto objetivo (sprites de vidriera con el disparador) y un conjunto previo de 238 sprites planos sin el disparador para preservar el comportamiento del modelo base. La perdida de validacion en los pares retenidos descendio desde 0,1716 del modelo base hasta un valor que la informacion proporcionada corta en "0". La version del adaptador es d62-1211 (2026-12-15).

## Capacidades

- Generacion de imagenes a partir de texto en estilo vidriera emplomada (paneles planos de color saturado con lineas de plomo de 1 px).
- Aplicacion de estilo mediante disparador textual: anteponer `stained glass` al captio.
- Conservacion del fondo transparente; solo el sujeto se dibuja como vidrio.
- Extraccion de colores del captio: paneles mas brillantes y saturados derivados del color del sujeto; blancos y grises se vuelven vidrio claro.
- Control de intensidad del estilo entre 0,5 y 1,0 (valores recomendados 0,75-1,0).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- Sin datos sobre tool calling, agentes ni capacidades multilingues verificadas.

## Casos de uso

- Generacion de sprites pixel art tematicos: usar el LoRA con captios descriptivos simples y el disparador produce sujetos como manzanas, peces, cangrejos o teteras en estilo vidriera listos para tilesets de videojuegos 2D, gracias a que mantiene el fondo transparente.
- Creacion de assets decorativos para fondos de interfaz o ventanas en videojuegos: los sprites generados pueden incrustarse sobre fondos claros por los paneles claros y las lineas de plomo finas, ahorrando el trabajo manual de retoque.
- Prototipado rapido de estilos graficos: probar la estetica de vidriera sobre un catalogo de sujetos antes de produce arte final, usando los rangos de intensidad 0,5-1,0 para controlar el grado de fragmentacion.
- Extension de un pipeline de difusion existente con LoRA: se carga junto a los pesos de Solstice 62M en un flujo de ComfyUI con Pixel Art Nodes, permitiendo cambiar de estilo sin reentrenar el modelo base.
- Investigacion sobre adaptadores de bajo rango en modelos pequenos de texto a imagen: el repositorio documenta el recipe completo (rango, lr, pasos, conjunto previo) y publica `train-config.json`, sirviendo como referencia reproducible con su atlas de LoRA y embeddings asociado.
- Generacion artistica sobre hardware modesto: segun la model card, con el text encoder Prism 60M opcional la inferencia cabe en 1,0-1,4 GB de memoria GPU, lo que permite ejecutar demos de estilo en GPUs de consumo.
- Testeo de robustez de prerrequisitos: modelo util para evaluar la sensibilidad del modelo base a disparadores y estilos nuevos en entornos de investigacion, con splits de validacion documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion en los 24 pares retenidos, que baja de 0,1716 (modelo base) a un valor truncado en "0" en la model card proporcionada. No hay datos de FID, CLIP score, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de memoria GPU segun la model card, usando el text encoder opcional Prism 60M (`--text-encoder prism-60m`) en lugar del text encoder por defecto, que esta gated.
- El adaptador en si ocupa 2,5M de parametros (safetensors fp32 y bf16), un impacto marginal sobre el modelo base de 62M.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la informacion disponible.
- Al ajustarse a 1,0-1,4 GB de VRAM, cabe en GPUs de consumo; la model card no enumera modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Stained Glass LoRA | LoRA de estilo sobre Solstice 62M | 2,5M (rank 16) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Solstice 62M (base) | Text-to-image | 62M | no disponible | no indicada en la ficha | Hugging Face, release d62-1211 |
| LoRAs de la coleccion Solstice | LoRA de estilo | 2,5M segun formato del release | no disponible | no indicada | Hugging Face (filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) |

No se dispone de otras alternativas comparables documentadas en la informacion proporcionada (modelos de estilo vidriera para pixel art); el resto de campos de rendimiento comparativo son no disponibles.

## Limitaciones y advertencias

- El adaptador solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras versiones no documentadas.
- El modelo base no dibuja vidrieras solo con las palabras `stained glass`: sin el LoRA, el estilo apenas aparece en unos pocos sujetos.
- Figuras pequenas y caras se rompen en paneles: se pierde definicion en caras y manos.
- Los sujetos marrones derivan a rojo-naranja (gato, bota, silla), y la silla puede mostrar un panel morado.
- Las lineas de plomo son oscuras y finas, similares al color de un fondo oscuro: los paneles se leen mejor sobre fondo claro.
- La model card recomienda usar el LoRA entre 0,75 y 1,0; en las variantes Turbo el efecto puede intensificarse y superar la intencion, requiriendo bajar la fuerza.
- El text encoder por defecto esta gated; omitir esa descarga exige usar el text encoder Prism 60M.
- Riesgo de alucinacion no evaluado; no hay datos de sesgos ni de idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y del text encoder.
- El dato de descargas y likes es cero en la fecha de la ficha; no hay evidencia de comunidad ni de validacion externa.
- No hay datos de cuantizacion (int4/int8/GGUF) disponibles para reducir aun mas el footprint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-stained-glass-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=stained-glass
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- GitHub del autor: https://github.com/thalismind
- Nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Otros LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Text encoder opcional Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
