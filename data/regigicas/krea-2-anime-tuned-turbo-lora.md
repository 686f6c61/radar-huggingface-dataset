# Regigicas/Krea-2-Anime-tuned-Turbo-LoRA

## Resumen

Krea 2 Anime-tuned Turbo LoRA es un adaptador de tipo LoRA para el modelo de difusion texto-a-imagen Krea 2 Turbo, publicado por el usuario Regigicas en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un reempaquetado del fine-tune completo de ricecake (Krea-2-Anime-tuned-Turbo), que a su vez parte de Krea 2 Turbo. El adaptador comprime la diferencia entre ambos checkpoints mediante descomposicion en valores singulares (SVD) aleatorizada, de modo que el resultado ocupa unos 0,95 GB en su variante recomendada (r128) en lugar de un segundo checkpoint de 13-26 GB.

El objetivo es aplicar un estilo anime a las generaciones de Krea 2 Turbo sin duplicar el peso del modelo base en disco ni en VRAM, y permitiendo ademas modular la intensidad del efecto o combinarlo con otros LoRA de Krea 2. Esta pensado para usarse en ComfyUI cargandolo con un nodo LoraLoaderModelOnly inmediatamente despues del UNETLoader. El muestreo no cambia respecto al modelo base: 8 pasos, CFG 1 y sampler euler con scheduler simple.

La relevancia practica es doble: por un lado demuestra una tecnica de destilacion de fine-tunes en LoRA mediante SVD de bajo rango que puede replicarse con otros pares base/ajuste; por otro, ofrece a la comunidad de ComfyUI una via ligera para obtener estetica anime con Krea 2 sin asumir el coste de almacenamiento de un checkpoint adicional. La licencia es la Krea 2 Community License, con acceso restringido mediante gate en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2 Turbo |
| Parametros totales | No disponible (adaptador; el modelo base no se detalla en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | Pesos del LoRA en bf16; el modelo base puede cargarse en bf16, fp8 o int8 (int8 no recomendado para extraer el delta) |
| Idiomas soportados | No disponible |
| Licencia | Krea 2 Community License (krea-2-community-license), con Acceptable Use Policy de Krea |
| Formato de pesos | safetensors (claves en formato ComfyUI: `diffusion_model.*.lora_up/lora_down.weight` sin alpha, escala 1, mas tensores `.diff`/`.diff_b` para capas 1D y `last.modulation.lin`) |

Variantes de archivo incluidas en el repositorio:

| Archivo | Tamano | Notas |
|---|---|---|
| `krea2_anime_tuned_turbo_lora_r128.safetensors` | 0,95 GB | Recomendado |
| `krea2_anime_tuned_turbo_lora_r64.safetensors` | 0,48 GB | Visualmente casi identico a r128 |
| `krea2_anime_tuned_turbo_lora_r256.safetensors` | 1,9 GB | Mas cercano en pesos, sin mejora visible |
| `extract_lora.py` | No disponible | Script de extraccion reutilizable para otros pares base/ajuste |
| `extraction_report.json` | No disponible | Error de reconstruccion y delta relativo por capa y rango |

## Arquitectura y entrenamiento

El adaptador no introduce una arquitectura nueva: es un LoRA aplicado sobre Krea 2 Turbo, un modelo de difusion texto-a-imagen. El procedimiento de extraccion parte de dos checkpoints en bf16 (el fine-tune de ricecake y el Krea 2 Turbo base de Comfy-Org/Krea-2). Para cada tensor se calcula el delta en fp32 en GPU entre el modelo ajustado y el base; ese delta representa un 2,1 % de la norma de los pesos base. Sobre cada matriz 2D `.weight` se aplica una SVD aleatorizada (`torch.svd_lowrank`, q = 288, 6 iteraciones) conservando los 64, 128 o 256 componentes principales, que se serializan como `lora_up = U·S` y `lora_down = Vᵀ` en bf16. Las capas 1D y `last.modulation.lin` se guardan como tensores `.diff`/`.diff_b` completos.

El entrenamiento original del fine-tune corresponde a ricecake y se realizo sobre aproximadamente 196.000 ilustraciones anime, segun su model card. Este repositorio no aporta datos de entrenamiento propios: solo reempaqueta el resultado. La innovacion tecnica destacable es la compresion del delta mediante SVD de bajo rango, que permite obtener una aproximacion visualmente cercana al fine-tune completo con una fraccion del tamano, y ademas hacerlo combinable y escalable en intensidad. Segun el autor, el rango 128 es el punto de equilibrio recomendado; el rango 256 apenas aporta mejora visible.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica anime sobre Krea 2 Turbo, manteniendo la composicion del modelo base y desplazando rostros, ojos y line art hacia el estilo anime.
- Modulacion de intensidad: `strength_model` 1.0 aproxima el fine-tune completo; 0.7 ofrece un punto intermedio mas suave.
- Combinacion con otros LoRA de Krea 2 (probado con un LoRA de referencia Identity Edit y con un LoRA de estilo retro-anime).
- Preservacion de estilos no anime: fotografias y acuarelas apenas cambian respecto al modelo base.
- Generacion de texto en imagen (probado con carteles que incluyen titulos y fechas).
- Escenas con multiples personajes y composiciones complejas (probado con dos personajes en un festival).
- Etiquetas estilo Danbooru: funciona con prompts de tags tipo `1girl, solo, long black hair...`.
- Sin coste adicional de tiempo por imagen respecto a Krea 2 Turbo segun el autor.

## Casos de uso

- Ilustracion de personajes para juegos gacha o moviles: el LoRA desplaza el render hacia line art limpio, cel shading y colores vivos, adecuado para arte oficial 2D de personajes, combinable con otros LoRA de identidad para mantener consistencia entre ilustraciones.
- Generacion por etiquetas estilo Danbooru: util para pipelines que construyen prompts a partir de tags y necesitan un modelo que responda bien a esa convencion, frecuente en datasets y flujos de anime.
- Escenas narrativas con varios personajes: composiciones como dos personajes interactuando en un entorno detallado (festival, calle nocturna) se benefician de la composicion del modelo base y del sesgo anime del adaptador.
- Carteles y material promocional con texto: la variante permite generar posters con titulos y fechas integrados, util para prototipado rapido de piezas graficas con estetica anime.
- Flujos mixtos foto/ilustracion: al preservar fotografias y acuarelas, puede usarse en pipelines que alternan estilos sin cambiar de checkpoint, reduciendo la gestion de modelos.
- Prototipado en ComfyUI con recursos limitados: al ocupar 0,95 GB (o 0,48 GB en r64) frente a 13-26 GB de un checkpoint completo, permite iterar estilos anime en equipos con poco espacio de disco o VRAM ajustada.
- Investigacion sobre destilacion de fine-tunes: el script `extract_lora.py` y el informe de extraccion sirven para replicar la tecnica con otros pares base/ajuste y estudiar el error de reconstruccion por capa y rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta comparaciones visuales cualitativas (misma prompt y semilla en todas las columnas, 1024 px, dos semillas por hoja) entre Krea 2 Turbo plano, los tres rangos a 1.0, r128 a 0.7 y el fine-tune completo, pero sin metricas numericas como FID, CLIP score o similitud perceptual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint de Krea 2 Turbo cargado (bf16, fp8 o int8). El LoRA anade solo 0,48-1,9 GB de pesos segun rango.
- GPU recomendadas: no disponible en la informacion. El autor probo en ComfyUI v0.47.3 sobre `krea2_turbo_int8_convrot.safetensors`.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 13-26 GB sugiere que las variantes fp8/int8 son las viables en GPUs de consumo, pero no se aportan datos concretos.
- Opciones de despliegue: ComfyUI (probado). No probado en diffusers; las claves estan en formato ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen en este formato).
- Latencia y throughput: el autor indica que no hay tiempo extra por imagen respecto a Krea 2 Turbo plano, pero no se aportan cifras.
- Nota: el LoRA no se probo sobre Krea 2 Raw ni en el sampler hibrido Raw + Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea 2 Anime-tuned Turbo LoRA (este) | LoRA sobre Krea 2 Turbo | 0,48-1,9 GB segun rango | No aplica | Cercano al fine-tune completo segun el autor | Krea 2 Community License (gated) | Hugging Face, gate de acceso |
| ricecake/Krea-2-Anime-tuned-Turbo | Fine-tune completo de Krea 2 Turbo | 13-26 GB | No aplica | Referencia de calidad del LoRA | No disponible en la informacion | Hugging Face |
| krea/Krea-2-Turbo | Modelo base texto-a-imagen | No disponible | No aplica | Base sin sesgo anime | Krea 2 Community License | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo oficial de Krea ni de ricecake; es un reempaquetado no oficial. Todo el merito del ajuste corresponde a ricecake.
- Licencia Krea 2 Community License con Acceptable Use Policy de Krea; el acceso esta restringido mediante gate en Hugging Face y requiere aceptar la licencia. Revisar las condiciones antes de uso comercial.
- No probado sobre Krea 2 Raw, en el sampler hibrido Raw + Turbo ni en diffusers; las claves estan en formato ComfyUI, por lo que la portabilidad a otros frameworks no esta garantizada.
- No usar los archivos int8 del modelo base para extraer o reutilizar el delta: el ruido de cuantizacion es del orden del delta del fine-tune.
- El LoRA modifica rostros, ojos y line art hacia anime; en fotografias y acuarelas el cambio es minimo, pero puede haber deriva de estilo no deseada en prompts ambiguos.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar texto ilegible, anatomia incorrecta o detalles incoherentes, especialmente en composiciones con varios personajes.
- Sesgos: no documentados en la informacion disponible; el dataset de ~196.000 ilustraciones anime puede arrastrar sesgos de representacion propios de ese corpus.
- Idiomas soportados: no disponible; el texto en imagen se probo con titulos en castellano, pero no hay evaluacion multilingue formal.
- El rango 256 no aporta mejora visible frente al 128, por lo que no compensa su mayor tamano salvo que se busque maxima fidelidad de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Regigicas/Krea-2-Anime-tuned-Turbo-LoRA
- Fine-tune original de ricecake: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Turbo
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Checkpoints de Krea 2 en Comfy-Org: https://huggingface.co/Comfy-Org/Krea-2
- Licencia Krea 2: https://krea.ai/krea-2-licensing
