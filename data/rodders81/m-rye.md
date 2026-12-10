# rodders81/m-rye

## Resumen

m-rye es un adaptador LoRA de tipo DreamBooth para el modelo de difusion text-to-image Krea 2, publicado por el usuario rodders81 en Hugging Face. El adaptador ensena al modelo base un concepto visual concreto, invocado mediante el token de activacion `M@ryE`, y esta entrenado sobre los pesos de Krea-2-Raw, aunque los ejemplos de la model card se generan sobre Krea-2-Turbo con 8 pasos de inferencia y guidance_scale a 0.0.

Se trata, por tanto, de un artefacto de personalizacion y no de un modelo fundacional: su utilidad depende enteramente del modelo base Krea 2 y de la libreria diffusers. El repositorio ocupa 0,8 GB, un tamano coherente con un LoRA de rango bajo sobre un transformer de difusion, y se distribuye bajo licencia Apache 2.0. No se especifican idiomas soportados ni se han publicado resultados de benchmarks.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de flujo de trabajo DreamBooth-LoRA sobre la familia Krea 2 y documenta el uso del token trigger y de la API de diffusers para cargar pesos LoRA sobre un pipeline preentrenado. Cualquier evaluacion de calidad del concepto aprendido requiere inspeccionar las muestras incluidas en el repositorio, ya que no hay metricas objetivas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre el transformer de difusion Krea 2 |
| Parametros totales | no disponible (repo de 0,8 GB, incluye pesos del adaptador y muestras) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; el ejemplo oficial usa bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA compatibles con diffusers (load_lora_weights); no se detalla safetensors de forma explicita |
| Modelo base | krea/Krea-2-Raw (entrenamiento); ejemplos sobre krea/Krea-2-Turbo |
| Token de activacion | `M@ryE` |
| Libreria | diffusers |
| Pasos de inferencia en ejemplos | 8 (sobre Krea 2 Turbo) |
| Guidance scale en ejemplos | 0.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre las capas del transformer de difusion de Krea 2, siguiendo el paradigma DreamBooth: se congela el modelo base y se optimizan unicamente las matrices de bajo rango para asociar el token `M@ryE` a un concepto visual concreto. La model card indica que el entrenamiento se realizo sobre Krea-2-Raw, mientras que la inferencia de ejemplo se ejecuta sobre Krea-2-Turbo, lo que sugiere que el adaptador es compatible con ambas variantes del modelo base.

No se publican detalles sobre el numero de imagenes de entrenamiento, el numero de pasos, el rango del LoRA, la tasa de aprendizaje ni la composicion del dataset. Tampoco se documenta el uso de tecnicas adicionales como regularizacion por clase, captions automaticos o aumentacion de datos. La unica innovacion tecnica reseñable es la propia eleccion del pipeline: el uso de Krea 2 Turbo con 8 pasos y guidance_scale 0.0 permite generar muestras rapidas, lo que sugiere que el LoRA esta pensado para iteracion rapida mas que para maxima fidelidad.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el token `M@ryE`, que activa el concepto aprendido.
- Personalizacion de un concepto visual concreto sobre el modelo base Krea 2, sin reentrenar el modelo completo.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers y con la API `load_lora_weights`.
- Funcionamiento en modo Turbo (8 pasos, guidance_scale 0.0), adecuado para prototipado rapido.
- Composicion del concepto en escenas variadas segun los prompts de ejemplo: sobre mesa de madera en interior, sobre hierba en exterior y en primer plano sobre fondo liso.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multimodales de entrada; es exclusivamente generacion de imagen a partir de texto.
- Capacidades multilingues: no documentadas; los prompts de ejemplo estan en ingles.

## Casos de uso

- Prototipado de conceptos visuales: usar el token `M@ryE` en prompts para generar variaciones del concepto sobre Krea 2 Turbo en 8 pasos, lo que permite iterar rapidamente sobre direcciones creativas antes de comprometerse con un entrenamiento mayor.
- Prueba de integracion de LoRA en diffusers: sirve como caso de referencia para validar el flujo `Krea2Pipeline.from_pretrained(...)` seguido de `load_lora_weights(...)` en un entorno de desarrollo.
- Generacion de imagenes de catalogo o mockups: los prompts de ejemplo (objeto sobre mesa de madera, sobre hierba, primer plano sobre fondo liso) encajan con la produccion de imagenes de producto en distintos contextos.
- Experimentacion academica con DreamBooth: util como ejemplo reproducible de personalizacion de un modelo de difusion reciente para estudiar el efecto del token trigger y del numero de pasos.
- Creacion de contenido editorial: generar ilustraciones o fotografia conceptual con un estilo o sujeto consistente invocando el mismo token en prompts distintos.
- Evaluacion comparativa de adaptadores: al compartir modelo base con otros LoRA de la comunidad, permite comparar la fidelidad del concepto y la estabilidad del pipeline bajo las mismas condiciones de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye tres imagenes de muestra generadas con Krea 2 Turbo a 8 pasos y guidance_scale 0.0, sin metricas cuantitativas de fidelidad, CLIP score, FID ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador LoRA en si ocupa una fraccion del repo de 0,8 GB; el grueso de los requisitos proviene del modelo base Krea 2, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. El ejemplo oficial usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU con soporte bfloat16 (Ampere o superior, p. ej. A100, H100, RTX 30/40).
- Cabe en GPU de consumo: no confirmado; depende del modelo base Krea 2, no del LoRA.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles. Los ejemplos usan 8 pasos de inferencia, lo que reduce el coste frente a configuraciones de 20-50 pasos, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

No se dispone de informacion sobre otros adaptadores LoRA para Krea 2 ni sobre sus metricas, por lo que la comparativa cuantitativa no esta disponible. A continuacion se indican los datos estructurales conocidos frente a la categoria generica de LoRA DreamBooth para difusion:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rodders81/m-rye | no disponible (LoRA sobre Krea 2) | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA DreamBooth para Krea 2 | no disponible | no aplica | no disponible | variable | no disponible |
| LoRA DreamBooth para SDXL (referencia de categoria) | tipicamente decenas de MB | no aplica | variable segun adaptador | variable | amplia en Hugging Face |

La comparacion con alternativas concretas no puede realizarse con rigor porque no se han identificado adaptadores equivalentes para Krea 2 en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con el modelo base Krea 2; no es utilizable con otras familias de difusion sin reentrenamiento.
- No se documenta el dataset de entrenamiento, por lo que no puede evaluarse el sesgo del concepto aprendido ni el riesgo de sobreajuste a las imagenes de entrenamiento.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir composiciones incoherentes, especialmente con prompts alejados de los ejemplos de la model card.
- El uso de guidance_scale 0.0 en los ejemplos limita el control sobre la adherencia al prompt; no se documenta el comportamiento con otros valores.
- No hay informacion sobre el rendimiento con prompts en castellano ni sobre sesgos culturales o de representacion.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base Krea 2 puede estar sujeto a sus propias condiciones, que no se detallan aqui.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia de los metadatos.
- No se especifican requisitos de VRAM ni tiempos de inferencia, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rodders81/m-rye
- Modelo base (entrenamiento): https://huggingface.co/krea/Krea-2-Raw
- Modelo base usado en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
