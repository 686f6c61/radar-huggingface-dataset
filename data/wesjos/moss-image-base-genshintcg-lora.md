# wesjos/MOSS-Image-Base-GenshinTCG-LoRA

## Resumen

MOSS-Image-Base-GenshinTCG-LoRA es un adaptador LoRA de estilo para el modelo de generacion de imagenes MOSS-Image-Base (OpenMOSS), un difusor de 5.100 millones de parametros en arquitectura DiT densa acoplado a un codificador de texto Qwen3.5-9B. El adaptador reproduce el estilo artistico de las ilustraciones de cartas del modo Genius Invokation TCG de *Genshin Impact*: ilustraciones de personajes con saturacion vivida, vestimenta y armas fantasticas ornamentadas, motivos de estrella de cuatro puntas, composicion tipo marco de carta y fondos fantasticos estilizados.

Lo publica el usuario wesjos en Hugging Face el 27 de diciembre de 2026, con licencia Apache-2.0 y 222 descargas en el momento de la consulta. Se activa con la palabra de disparo `genshintcg_style` al inicio del prompt y se distribuye en seis checkpoints del mismo entrenamiento (pasos 1750 a 3000, rango 32 y alfa 32, 149 MB cada uno), lo que permite elegir entre una desviacion ligera o fuerte respecto al modelo base.

Su relevancia practica es acotada pero clara: es un adaptador ligero (149 MB frente al peso completo del base) que aporta un estilo concreto muy demandado en flujos de ilustracion en ComfyUI sin necesidad de reentrenar ni alojar un modelo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre base DiT densa de 5,1B con text encoder Qwen3.5-9B |
| Parametros totales | No disponible para el adaptador; rango 32 y alfa 32. Base: 5,1B (DiT) + Qwen3.5-9B (text encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion de texto a imagen) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors (precisión del base en bf16 segun los ficheros de ComfyUI) |
| Idiomas soportados | zh, en (segun las etiquetas del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (diffusers / ComfyUI) |

Ficheros del adaptador:

| Fichero | Rango / alfa | Pasos | Tamano |
|---|---|---|---|
| `genshintcg_mossbase_r32.safetensors` | r32 / α32 | 3000 (final) | 149 MB |
| `genshintcg_mossbase_r32_step1750.safetensors` | r32 / α32 | 1750 | 149 MB |
| `genshintcg_mossbase_r32_step2000.safetensors` | r32 / α32 | 2000 | 149 MB |
| `genshintcg_mossbase_r32_step2250.safetensors` | r32 / α32 | 2250 | 149 MB |
| `genshintcg_mossbase_r32_step2500.safetensors` | r32 / α32 | 2500 | 149 MB |
| `genshintcg_mossbase_r32_step2750.safetensors` | r32 / α32 | 2750 | 149 MB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre OpenMOSS-Team/MOSS-Image-Base, descrito por el autor como un difusor DiT denso de 5,1B de parametros con un codificador de texto Qwen3.5-9B. El LoRA tiene rango 32 y alfa 32, se entrena sobre buckets de resolucion de 768 a 1024 pixeles y se guarda cada 250 pasos hasta los 3000 pasos finales.

El autor reporta una metrica propia de desviacion respecto al modelo base (diferencia absoluta media de pixeles RGB a 512x512, misma semilla, tres prompts de muestra del entrenamiento): paso 500 = 34,1; paso 1000 = 38,3; paso 1500 = 37,4; paso 2000 = 41,8; paso 2500 = 43,7; paso 3000 = 44,3. La desviacion crece de forma sostenida, de modo que los checkpoints tempranos aplican el estilo con mas suavidad y los tardios lo fuerzan mas. No se detalla el conjunto de datos empleado, el numero de imagenes ni la composicion del dataset, mas alla de que se entrenó con arte de videojuego disponible publicamente. No hay datos de RLHF/DPO (no aplica a un adaptador de difusion).

## Capacidades

- Generacion de imagenes de texto a imagen en el estilo de las cartas de Genius Invokation TCG de *Genshin Impact*: personajes, armas y vestimenta fantastica ornamentada.
- Transferencia de estilo controlada mediante la palabra de disparo `genshintcg_style`, que debe ir al principio del prompt.
- Soporte multi-checkpoint: seis pesos del mismo run permiten graduar la intensidad del estilo (1750-2750 y final en 3000).
- Ajuste de fuerza del LoRA en inferencia: el autor recomienda empezar en 1,0 y bajar a 0,8 si el resultado es demasiado marcado.
- Integracion en ComfyUI mediante los ficheros del modelo base (DiT bf16, text encoder Qwen3.5-9B bf16 y VAE).
- Prompts en chino e ingles (idiomas etiquetados en el repositorio).
- No se describen capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Ilustracion de cartas y piezas promocionales: concatenando `genshintcg_style` con la descripcion del personaje se obtienen ilustraciones con marco y motivos de estrella de cuatro puntas coherentes con el estilo objetivo, utiles para maquetas o prototipos de juego.
- Fondos de pantalla y arte para fan projects: el adaptador reproduce paletas saturadas y fondos fantasticos estilizados, adecuado para piezas personales o de investigacion.
- Prototipado rapido de direccion de arte: usar los checkpoints intermedios (1750-2250) para explorar variantes mas suaves del estilo antes de fijar una direccion visual.
- Generacion de avatares y retratos de personaje: la distribucion de entrenamiento en resoluciones 768x1024 y 1024x1024 encaja con formatos verticales y cuadrados de avatar.
- Flujos de trabajo en ComfyUI: al ser un safetensors de 149 MB sobre un base ya desplegado, se puede insertar como nodo LoRA en pipelines existentes sin anadir un segundo modelo pesado.
- Iteracion de prompts con control de intensidad: la serie de checkpoints permite comparar el mismo prompt con distintos grados de aplicacion del estilo y elegir el equilibrio entre fidelidad al base y fuerza del estilo.
- Estudio comparativo de adaptadores de estilo: la metrica de desviacion RGB publicada por el autor sirve como referencia reproducible para evaluar como escala la transferencia de estilo con el numero de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (FID, CLIP score, evaluacion humana u otras metricas estandar). El unico dato cuantitativo reportado es la desviacion del adaptador respecto al base:

| Checkpoint | Pasos | Desviacion RGB media (512², 3 prompts) |
|---|---|---|
| step500 | 500 | 34,1 |
| step1000 | 1000 | 38,3 |
| step1500 | 1500 | 37,4 |
| step2000 | 2000 | 41,8 |
| step2500 | 2500 | 43,7 |
| step3000 (final) | 3000 | 44,3 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. El adaptador suma 149 MB; el coste dominante lo marca el modelo base, que combina un DiT de 5,1B en bf16 (del orden de 10 GB de pesos) con un text encoder Qwen3.5-9B en bf16 (del orden de 18 GB), por lo que no es un despliegue de gama de consumo sin cuantizacion o descarga del text encoder.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, el base completo en bf16 requiere GPU de centro de datos (A100/H100 de 80 GB) o particionado; el LoRA en si no anade requisitos apreciables.
- Consumer GPU: el adaptador cabe en cualquier GPU, pero el modelo base no se indica como apto para GPU de consumo; no hay datos de ejecucion en RTX 4090 u otras.
- Opciones de despliegue: ComfyUI con los ficheros diffusers `moss-image-base-bf16.safetensors`, `moss-image-qwen3.5-9b-bf16.safetensors` y `moss-image-vae.safetensors`; libreria `diffusers` (el repositorio declara `library_name: diffusers`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un difusor).
- Parametros de inferencia recomendados: 50 pasos, guidance 3,0, shift 5 (valores por defecto oficiales de MOSS-Image), fuerza del LoRA 1,0 (0,8 si resulta excesivo), resolucion 768x1024 o 1024x1024.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros LoRA de estilo comparables ni de benchmarks para establecer una comparativa cuantitativa.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-Base-GenshinTCG-LoRA | LoRA de estilo sobre DiT | rango 32 (149 MB) sobre base 5,1B + Qwen3.5-9B | No disponible | Apache-2.0 | Hugging Face y ModelScope (base) |
| MOSS-Image-Base | Modelo base texto a imagen | 5,1B DiT + 9B text encoder | No disponible | No disponible en la informacion | Hugging Face y ModelScope |
| Alternativas de LoRA de estilo para otros difusores | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance de estilo muy concreto: el adaptador esta entrenado para un unico estilo (ilustraciones de cartas de Genius Invokation TCG); fuera de ese dominio puede degradar la fidelidad al modelo base.
- Dependencia del modelo base: el LoRA no es autonomo; requiere MOSS-Image-Base, su text encoder y su VAE, con un coste de recursos elevado para el conjunto.
- Desviacion creciente respecto al base: en el checkpoint final la diferencia RGB media alcanza 44,3 sobre 512², lo que implica cambios notables de composicion y color; si se busca un estilo sutil hay que usar checkpoints intermedios o bajar la fuerza a 0,8.
- Riesgo de sobreajuste a las resoluciones de entrenamiento (buckets de 768 a 1024): no hay datos sobre comportamiento fuera de ese rango.
- Entrenado con arte de videojuego disponible publicamente: el autor advierte de que *Genshin Impact* y sus recursos son marcas de miHoYo/HoYoverse y que no existe afiliacion ni respaldo oficial. Para uso comercial debe verificarse por cuenta propia la titularidad de los derechos; la licencia Apache-2.0 del repositorio no resuelve por si sola la cuestion del material de entrenamiento.
- Idiomas: solo se etiquetan zh y en; no hay informacion sobre calidad de prompts en castellano.
- Sin evaluaciones de sesgo, alucinacion visual ni calidad subjetiva publicadas; el unico indicador es la metrica de desviacion RGB del autor.
- Repositorio con 0 likes y 222 descargas en el momento de la consulta: ecosistema de terceros sin validacion de la comunidad.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/wesjos/MOSS-Image-Base-GenshinTCG-LoRA
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base en ModelScope: https://modelscope.cn/models/openmoss/MOSS-Image-Base
- Licencia del adaptador: https://huggingface.co/wesjos/MOSS-Image-Base-GenshinTCG-LoRA/blob/main/LICENSE
