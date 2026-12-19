# zxcAsD01/MossImage-Qwen0.8b-Adapter

## Resumen

MossImage-Qwen0.8b-Adapter es un adaptador multimodal de solo pesos publicado por el usuario zxcAsD01 que permite sustituir el codificador nativo de 9B de la familia MOSS-Image por el modelo Qwen/Qwen3.5-0.8B, reduciendo drasticamente el consumo de VRAM del pipeline de generacion de imagenes. El adaptador toma 8 capas ocultas internas de 1024 dimensiones del backbone Qwen3.5-0.8B, las normaliza y concatena en una secuencia de 8192 dimensiones, y las proyecta mediante proyecciones dedicadas de texto y vision al espacio de condicionamiento de 4096 dimensiones que esperan los modelos OpenMOSS-Team/MOSS-Image-SFT y OpenMOSS-Team/MOSS-Image-Base.

El modelo resuelve un cuello de botella de memoria: el codificador nativo Qwen3.5-9B consume aproximadamente 17,0 GiB en bf16, mientras que el par Qwen3.5-0.8B mas adaptador ocupa unos 2,2 GiB, lo que permite ejecutar el pipeline completo (codificador + DiT de 5B + VAE) en GPUs de 16 a 24 GB sin offload a CPU. El adaptador tiene 67,12 millones de parametros (128 MB en bfloat16), mantiene la misma interfaz de prompt_embeds y prompt_attention_mask que el codificador nativo y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador multimodal de secuencia sobre Qwen/Qwen3.5-0.8B (concatenacion de 8 capas ocultas de 1024D y proyecciones texto/vision a 4096D) |
| Parametros totales | 67.117.056 (adaptador); el backbone Qwen3.5-0.8B se distribuye por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone Qwen3.5-0.8B) |
| Tipos de cuantizacion | bfloat16 (unico formato publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 128 MB) |

## Arquitectura y entrenamiento

El adaptador actua como un puente de representaciones entre dos espacios latentes. Extrae 8 capas ocultas de 1024 dimensiones del modelo Qwen/Qwen3.5-0.8B (version Chat/Instruct con ViT nativo; la model card advierte explicitamente de no usar la variante Base), las normaliza y las concatena dando lugar a una secuencia de forma [B, S, 8192]. A continuacion, dos proyecciones lineales dedicadas, text_proj y vision_proj, ambas de 8192 a 4096, mapean cada token al espacio de condicionamiento de 4096 dimensiones que requieren los modelos MOSS-Image. El enrutado entre proyeccion de texto y de vision es automatico y se activa cuando el token coincide con image_token_id = 248056.

El adaptador reutiliza el tokenizador y la plantilla de chat de Qwen3.5 (con enable_thinking=True) y expone la misma interfaz prompt_embeds / prompt_attention_mask que el codificador nativo de 9B, por lo que es intercambiable sin cambios en el pipeline de difusion. La model card no detalla el proceso de entrenamiento del adaptador: no se indica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a imagen (text-to-image) condicionada por prompts en lenguaje natural, incluido renderizado de texto multilingue (la model card muestra ejemplos con caracteres chinos como "星海站").
- Generacion de imagenes con disenos espaciales descritos en JSON.
- Image-to-image con una o varias imagenes de referencia (fusion multi-referencia y redibujado estilizado).
- Edicion de imagenes guiada por texto (cambio de atributos como pelo, accesorios o ambiente).
- Enrutado dual de modalidad texto/vision mediante proyecciones separadas.
- Compatibilidad directa con la interfaz de condicionamiento de MOSS-Image (prompt_embeds, prompt_attention_mask).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking propio del adaptador; hereda lo que ofrezca el backbone Qwen3.5-0.8B.

## Casos de uso

- Generacion de imagenes fotorrealistas en GPUs de consumo: al reducir el pipeline completo a unos 15,7 GiB residentes, se puede ejecutar MOSS-Image con el DiT de 5B en tarjetas de 16 a 24 GB sin offload a CPU.
- Renderizado de rotulos y texto en imagenes (por ejemplo, carteles en chino): el adaptador mantiene una similitud coseno media de 0,9671 a 0,9686 en tareas de text-to-image respecto al codificador nativo de 9B.
- Redibujado estilizado de una imagen de referencia: en la tarea T3 la latencia de codificacion baja de 364,8 ms a 79,9 ms (4,56x mas rapido) con una similitud coseno media de 0,9602.
- Edicion de atributos sobre fotografia (pelo, accesorios, ambiente): en la tarea T5 la codificacion pasa de 131,1 ms a 73,6 ms con similitud coseno media de 0,9711.
- Servicios de generacion de imagenes con presupuesto de VRAM ajustado: el adaptador permite desplegar el pipeline en instancias de 16 GB donde el codificador de 9B no cabria.
- Prototipado rapido de pipelines MOSS-Image: la carga en frio del codificador baja de 1,5-2,0 s a 0,2-0,4 s, lo que acelera iteraciones de desarrollo.
- Fusion multi-referencia de estilo y personaje: soportada mediante vision_proj, aunque con menor fidelidad geometrica que el codificador nativo (correlacion estructural de 0,442 en la tarea T4).

## Benchmarks y rendimiento

Mediciones de la model card sobre NVIDIA RTX PRO 6000 Blackwell Server Edition, bf16 eager sin compilar, 50 pasos con CFG, resolucion 1152x864, guidance_scale=3.0 y uncond_skip_layers=[22]:

| Metrica | Qwen3.5-9B nativo | Qwen3.5-0.8B + Adapter | Comparacion |
|---|---|---|---|
| VRAM del codificador (bf16) | ~17,0 GiB | ~2,2 GiB | -87% (ahorra ~14,8 GiB) |
| VRAM residente del pipeline completo | ~30,5 GiB | ~15,7 GiB | Cabe en GPUs de 16-24 GB sin offload |
| Carga en frio del codificador | ~1,5-2,0 s | ~0,2-0,4 s | ~4-5x mas rapido |
| Latencia de codificacion solo texto (73-76 tok) | 48,6-53,0 ms | 23,3-27,9 ms | 1,75x-2,28x mas rapido |
| Latencia de codificacion multimodal (142-244 tok) | 119,3-364,8 ms | 48,2-108,6 ms | 1,16x-4,56x mas rapido |
| Generacion 50 pasos con DiT 5B | 29,4-31,8 s/img | 29,4-32,8 s/img | Paridad (mismo backbone DiT) |

Resultados por tarea (1152x864, 50 pasos):

| Tarea | Categoria | Long. sec. | Codificacion (9B -> 0.8B) | Gen. 50 pasos (9B / 0.8B) | Cos. medio | Corr. estructural / PSNR |
|---|---|---|---|---|---|---|
| T1 | Text-to-image (calle nocturna fotorrealista) | 73 | 48,6 ms -> 27,9 ms (1,75x) | 29,8 s / 29,4 s | 0,9671 | 0,849 / 17,61 dB |
| T2 | Text-to-image (anime + texto chino) | 76 | 53,0 ms -> 23,3 ms (2,28x) | 29,4 s / 29,4 s | 0,9686 | 0,587 / 12,77 dB |
| T3 | Image-to-image (redibujado con una referencia) | 209 | 364,8 ms -> 79,9 ms (4,56x) | 31,3 s / 31,6 s | 0,9602 | 0,795 / 13,99 dB |
| T4 | Image-to-image (dos referencias: estilo y personaje) | 244 | 119,3 ms -> 48,2 ms (2,48x) | 31,8 s / 31,5 s | 0,9585 | 0,442 / 13,07 dB |
| T5 | Edicion de imagen (pelo, horquilla, noche invernal) | 142 | 131,1 ms -> 73,6 ms (1,78x) | 30,8 s / 31,2 s | 0,9711 | 0,501 / 12,30 dB |
| T6 | Edicion de imagen (noche lluviosa -> dia de primavera) | 206 | 125,9 ms -> 108,6 ms (1,16x) | 31,4 s / 32,8 s | 0,9341 | 0,719 / 13,51 dB |

Segun la model card, el adaptador iguala al codificador nativo en text-to-image puro y redibujado estilizado con una referencia, pero el codificador de 9B conserva mejor la geometria fina en edicion fotografica con bloqueo de pixeles (T6) y en composiciones espaciales multi-referencia complejas (T4).

## Requisitos de hardware

- VRAM del adaptador: unos 2,2 GiB en bf16 junto con el backbone Qwen3.5-0.8B.
- VRAM del pipeline completo (codificador + DiT de 5B + VAE): aproximadamente 15,7 GiB residentes, frente a unos 30,5 GiB con el codificador de 9B.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada en las mediciones); el pipeline cabe sin offload en GPUs de 16 a 24 GB, lo que incluye tarjetas de consumo de esa gama.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB de VRAM, siempre que se use el adaptador en lugar del codificador nativo.
- Opciones de despliegue: la model card no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es como componente del pipeline de difusion MOSS-Image con PyTorch y safetensors.
- Latencia y throughput: codificacion de 23,3-108,6 ms segun longitud de secuencia; generacion de 29,4-32,8 s por imagen a 1152x864 y 50 pasos en RTX PRO 6000 Blackwell (1,54-1,73 it/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM codificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (codificador nativo de MOSS-Image) | 9B | No disponible | ~17,0 GiB | No disponible en la informacion | Requerido por MOSS-Image |
| Qwen3.5-0.8B + MossImage Adapter (este modelo) | 0,8B + 67,12M | No disponible | ~2,2 GiB | Apache 2.0 | Hugging Face (zxcAsD01) |
| Qwen/Qwen3.5-0.8B sin adaptador | 0,8B | No disponible | No disponible | No disponible en la informacion | Hugging Face (Qwen) |

La comparativa se limita a las variantes del propio codificador de MOSS-Image, ya que la informacion disponible no incluye otros adaptadores equivalentes para esta familia de pipelines.

## Limitaciones y advertencias

- El adaptador solo funciona con la version Chat/Instruct de Qwen/Qwen3.5-0.8B; la model card advierte de no usar la variante Base.
- En edicion fotografica con bloqueo estricto de pixeles (T6) la similitud coseno media cae a 0,9341 y el PSNR a 13,51 dB, por debajo del codificador nativo.
- En fusion multi-referencia compleja (T4) la correlacion estructural es de 0,442, notablemente inferior a la del codificador de 9B.
- El repositorio contiene solo pesos, configuracion y documentacion: no incluye scripts de codigo fuente, por lo que la integracion debe implementarse a partir de la interfaz documentada.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de un adaptador de condicionamiento, el riesgo de alucinacion recae en el backbone y en el DiT.
- No se especifican los idiomas soportados; los ejemplos de la model card incluyen texto en ingles y chino.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero las condiciones de los modelos base y del pipeline MOSS-Image deben verificarse por separado.
- El recuento de parametros de la plataforma no esta verificado; el dato de 67.117.056 parametros procede de la model card.
- El modelo tiene un uso muy reducido (58 descargas, 0 likes) y una unica publicacion, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/zxcAsD01/MossImage-Qwen0.8b-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pipeline objetivo: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pipeline objetivo (variante Base): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
