# tuckercoffey/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario tuckercoffey bajo licencia Apache 2.0. El modelo base es un image-text-to-text de aproximadamente 27.850 millones de parametros (unos 30B nominales) con arquitectura transformer y atencion global en 13 capas, disenado para tareas conversacionales y de razonamiento multimodal.

La aportacion principal de esta publicacion no es el modelo en si, sino el proceso de cuantizacion: una mezcla de precisones (NVFP4 en Blackwell para atencion y capas criticas, Q8_0-imatrix para el resto, reparacion de normas a bf16(w+1)) combinada con un motor DFlash-2 de decodificacion especulativa parcheado en llama.cpp. El objetivo declarado es ejecutar el modelo completo, con vision y contexto muy largo, en una unica GPU de 16 GB (RTX 5080) alcanzando velocidades de decodificacion superiores a 250 tok/s en tareas de codigo.

Es relevante ahora porque demuestra que es posible servir modelos de ~30B multimodales con contexto de hasta 1M tokens en hardware de consumo de gama alta, algo que las cuantizaciones 4-bit estandar no permiten al no dejar espacio para el drafter especulativo, la cache KV y el codificador de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atencion global; decodificacion especulativa DFlash-2 en llama.cpp |
| Parametros totales | 27.854.794.531 (segun metadatos del Hub; denominacion comercial 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (edicion ColdBrew-1M); 256K+DFlash en ediciones Espresso/Lungo; NIAH verificado a 129K tokens en Espresso |
| Tipos de cuantizacion | NVFP4 (Blackwell), Q8_0, Q5_K, Q4_K, Q3_K, Q4_K_XL (Unsloth), imatrix Q8_0 v2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 58,8 GB con multiples ediciones |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text con 52 capas de atencion, de las cuales 13 son de atencion global (capas 3, 7..51 segun la receta de cuantizacion). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica de esta publicacion reside en la cuantizacion y el runtime. Se emplea un esquema de "tensor splicing" entre precisones: NVFP4 sin doble cuantizacion en las 52 capas de atencion, en `output.weight` y en un subconjunto de capas `ffn_down` criticas (top-15 en Espresso, 34/52 en Lungo); Q8_0-imatrix-v2 en el resto de FFN; y `token_embd` en Q8_0 sin perdida alojado en host (0 VRAM de GPU). Las 313 normas se reparan a `bf16(w+1)` exacto. Ademas, se incluye un drafter DFlash-2 en NVFP4 (1,51 GiB) con `selector` comprimido a Q8_0 y `conv_proj` a Q4_K, y un parche C++ (`patches/coffeyroast_v2_llama_cpp.patch`) para el motor llama.cpp que habilita la decodificacion especulativa DFlash-2. La matriz de importancia imatrix Q8_0 cubre las 52 capas (416/416 tensores) y se calibro con la plantilla Jinja exacta del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja propia (tokens `<|start|>`, `to=self`, etiquetas think).
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think).
- Generacion de codigo con tasa declarada de 12/12 en un conjunto de 12 tareas con tests unitarios reales.
- Contexto largo: hasta 256K con DFlash y hasta 1M tokens en la edicion ColdBrew-1M, con recuperacion tipo NIAH verificada.
- Decodificacion especulativa DFlash-2 con hasta 7,02 tokens por paso.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre GPU de 16 GB: la edicion Espresso alcanza 259,5 tok/s con 12/12 en tareas de codigo, adecuada para autocompletado y generacion en IDE sin depender de la nube.
- Analisis de documentos e imagenes en escritorio: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o PDFs renderizados manteniendo el contexto en la misma GPU.
- Procesamiento de repositorios completos: con contexto de 256K a 1M tokens, el modelo puede ingerir archivos extensos o historiales de conversacion largos en una sola pasada, util para revision de codigo y resumen de documentacion tecnica.
- Agentes conversacionales multi-turno: la ventana de contexto larga y el modo de razonamiento permiten mantener estado de tareas complejas sin truncar el historial.
- Despliegue en estaciones de trabajo con RTX 5080: la edicion Lungo prioriza calidad (PPL 3,185, KLD 0,175) para tareas sensibles a la precision como generacion de informes tecnicos.
- Servicio de inferencia en hardware AMD ROCm o Apple Silicon: la edicion Universal-Espresso, sin NVFP4, esta pensada para plataformas no Blackwell con 259,7 tok/s declarados.
- Recuperacion de informacion en contextos masivos: la edicion ColdBrew-1M permite consultas tipo passkey sobre ventanas de un millon de tokens en 16 GB de VRAM.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en una RTX 5080 de 16 GB con Windows WDDM.

| Edicion | Pesos GPU (+host) | Codigo (12 tareas) | Velocidad codigo | Media 5 tareas (t=0,2) | Media 5 tareas (t=1,0) | KLD vs Q8_0 | VRAM viva (64K + vision) |
|---|---|---|---|---|---|---|---|
| Meta INT4-Q4_K (sin DFlash) | 13,90 GiB (+0,70) | no disponible | ~51,7 t/s | 47,9 t/s | 47,9 t/s | 0,131 | 15.490 MiB |
| Unsloth UD-Q4_K_XL (sin DFlash) | 13,90 GiB (+0,70) | 12/12 (100%) | 53,3 t/s | 53,0 t/s | 53,0 t/s | 0,131 | 15.432 MiB |
| Unsloth NVFP4 (sin DFlash) | 13,89 GiB (+1,33) | no disponible | ~48,7 t/s | 48,7 t/s | 48,7 t/s | 0,127 | 15.433 MiB |
| CoffeyRoast NVFP4-Espresso | 11,58 GiB (+1,33) | 12/12 (100%) | 259,5 t/s | 184,1 t/s | 125,5 t/s (pico 158) | 0,183 | 15.378 MiB |
| CoffeyRoast NVFP4-Lungo | 11,88 GiB (+1,33) | 12/12 (100%) | 219,2 t/s | 145,5 t/s | 118,5 t/s (pico JSON 178,5) | 0,175 (PPL 3,185) | 15.525 MiB |
| CoffeyRoast Universal-Espresso | 11,66 GiB (+1,33) | 12/12 (100%) | 259,7 t/s | 130,2 t/s (pico 180,4) | 120,8 t/s (pico JSON 184,5) | 0,193 | 15.342 MiB |
| CoffeyRoast ColdBrew-1M | 11,08 GiB (+1,33) | 12/12 (100%) | 62,9 t/s | no disponible | no disponible | 0,246 | 15.749 MiB a 1M ctx |

Pico de decodificacion declarado: 266,84 tok/s (7,02 tok/paso, 5,16x respecto a la linea base) en tareas TS/React. Coincidencia de prefijo `@32`: 37,2% en Universal-Espresso frente al 23,6% de Meta INT4. NIAH verificado a 129K tokens en Espresso y a 1M tokens en ColdBrew-1M.

## Requisitos de hardware

- VRAM: entre 11,08 y 11,88 GiB de pesos en GPU segun edicion, mas 1,33 GiB de embeddings en host; el uso total en ejecucion se situa entre 15.342 y 15.749 MiB con contexto de 64K y vision.
- GPU recomendadas: RTX 5080 de 16 GB para las ediciones NVFP4 (Blackwell); RTX 30/40, AMD ROCm y Apple Silicon para Universal-Espresso; el autor indica que con 24-32 GB (RTX 3090, 4090, 5090) conviene usar UD-Q4_K_XL o NVFP4 estandar con el parche DFlash-2.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con la configuracion adecuada.
- Opciones de despliegue: llama.cpp (con el parche C++ incluido para DFlash-2), formato GGUF compatible con endpoints; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 259,5-259,7 tok/s en codigo (Espresso y Universal-Espresso), 219,2 tok/s en Lungo, 62,9 tok/s en ColdBrew-1M; 2.069 t/s de prefilling en Lungo con NIAH a 36K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoffeyRoast Blackwell-NVFP4-Espresso | ~27,85B | 256K+DFlash | 259,5 t/s, 12/12 | Apache 2.0 | GGUF en Hugging Face |
| CoffeyRoast Universal-Espresso | ~27,85B | 256K+DFlash | 259,7 t/s, 12/12 | Apache 2.0 | GGUF en Hugging Face |
| Unsloth UD-Q4_K_XL (base Muse-Glimmer-1.5-30B) | ~27,85B | no disponible | 53,3 t/s, 12/12 | Apache 2.0 | GGUF en Hugging Face |
| Meta INT4-Q4_K (base Muse-Glimmer-1.5-30B) | ~27,85B | no disponible | ~51,7 t/s | Apache 2.0 | GGUF en Hugging Face |
| Unsloth NVFP4 (base Muse-Glimmer-1.5-30B) | ~27,85B | no disponible | ~48,7 t/s | Apache 2.0 | GGUF en Hugging Face |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de rendimiento y calidad (KLD, PPL, tasas de exito) son mediciones del autor en una configuracion concreta (RTX 5080, Windows WDDM) y no han sido verificados de forma independiente.
- Las ediciones NVFP4 requieren GPU Blackwell (serie RTX 50); en otras arquitecturas deben usarse las ediciones Universal o ColdBrew.
- Las ediciones con mayor velocidad (Espresso) presentan peor KLD (0,183) frente a Lungo (0,175) y a las cuantizaciones estandar (0,127-0,131); ColdBrew-1M tiene el KLD mas alto (0,246).
- El funcionamiento completo depende de un parche C++ especifico de llama.cpp; sin el, no se obtiene la decodificacion especulativa DFlash-2 ni las velocidades declaradas.
- La ventana de 1M tokens en ColdBrew-1M deja apenas margen de VRAM (15.749 MiB de 16 GB), por lo que cualquier carga adicional puede provocar fallos.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el parche y las recetas de cuantizacion son contribuciones del autor sin garantia de mantenimiento.
- El modelo base es de meta-models; la ficha no documenta su proceso de entrenamiento ni sus limitaciones originales.

## Enlaces

- Hugging Face: https://huggingface.co/tuckercoffey/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Parche del motor: `patches/coffeyroast_v2_llama_cpp.patch` (incluido en el repositorio)
