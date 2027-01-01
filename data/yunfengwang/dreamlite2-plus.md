# yunfengwang/DreamLite2-Plus

## Resumen

DreamLite2-Plus es un modelo de difusion de tipo Hybrid DiT de aproximadamente 0,39B parametros, desarrollado por el usuario yunfengwang como un fine-tune de ByteDance/DreamLite2. Resuelve dos tareas de forma unificada: generacion texto-a-imagen (T2I) y edicion de imagen unica o multiple, incorporando mejoras sustanciales en tipografia bilingue (chino e ingles), fidelidad compositiva (conteo, espacial y atributos) y adherencia a instrucciones de edicion.

Su relevancia actual reside en dos checkpoints publicados: uno de alta calidad a 20 pasos con CFG, y otro "mobile" de 6 pasos CFG-free refinado con DMD2 que permite inferencia a 1024px en menos de 5 segundos en Macs con Apple Silicon M1 o superiores, y 0,244 segundos en NVIDIA L20. Licencia Apache 2.0, disponible en safetensors para la libreria diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid DiT (diffusion transformer hibrido) |
| Parametros totales | ~0,39B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en safetensors) |
| Idiomas soportados | no disponible aplicado a texto; tipografia bilingue chino + ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

DreamLite2-Plus es un upgrade sobre ByteDance/DreamLite2 de ~0,39B parametros con arquitectura Hybrid DiT, orientada a generacion y edicion de imagenes. Se distribuye en dos variantes: `DreamLite2-Plus-base`, de 20 pasos con CFG (T2I 7,5; edicion 4,0+1,5), y `DreamLite2-Plus-mobile-6step`, de 6 pasos CFG-free (escala 1,0) y refinado con DMD2.

El entrenamiento se realizo en fases sucesivas que la model card denomina Iter 1, Iter 2, Iter 2B, Stage 3A (OPD) y Stage 3B (DMD2). Los benchmarks se evaluaron sobre 26 prompts held-out (8 de tipografia EN/ZH, 8 de GenEval de conteo, espacial y atributo, 4 esteticos y 6 de edicion por instruccion), estrictamente disjuntos de las frases de entrenamiento. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion texto-a-imagen (T2I) de alta fidelidad a 1024px.
- Edicion de imagen unica y multiple guiada por instrucciones en lenguaje natural.
- Tipografia bilingue chino + ingles: renderizado de caracteres legibles, incluida tipografia China a 0,39B.
- Fidelidad compositiva: conteo de objetos, relaciones espaciales y diferenciacion de atributos y colores.
- Modo rapido CFG-free de 6 pasos via DMD2, con buena calidad visual en menos de 5 segundos en Apple Silicon.
- Modo de alta calidad de 20 pasos con CFG para maxima adherencia y preservacion.
- Compatible con Apple Silicon (M1+ / M5) y GPU NVIDIA.
- Integracion via diffusers y CLI `uvx dreamlite2-plus` (generate, edit, bench).

## Casos de uso

- Generacion de carteles con tipografia bilingue: la mejora en OCR (0,5034 frente a 0,3924 en base) permite crear carteles con texto chino e ingles legible, adecuado para senaletica comercial y mockups.
- Edicion de producto para e-commerce: el modelo permite anadir, eliminar o sustituir elementos ("add a sleeping ginger tabby cat") preservando la iluminacion y el contexto, con Edit Preservation 8.833/10.
- Iteracion de素材 creativo en escritorio con Mac: la variante mobile-6step ejecuta inferencias a 1024px en menos de 5 segundos en Apple Silicon, habilitando bucles creativos locales sin GPU dedicada.
- Prototipado de assets en pipelines de CI/CD: el CLI `uvx dreamlite2-plus` permite invocar generacion y edicion desde scripts para automatizar bancos de imagenes o variaciones de diseno.
- Generacion controlada por conteo y espacialidad: GenEval perfecto (1.000, 8/8) en count/spatial/attribute permite escenas con numero exacto de objetos ("four crisp red apples"), util en ilustraciones tecnicas y educativas.
- Edicion multi-imagen con instrucciones complejas: soporta instrucciones de reemplazo de texto y edicion multi-paso con adherencia 9.000/10, util para retoque publicitario y edicion documental dentro de una app.

## Benchmarks y rendimiento

| Metrica | DreamLite2 mobile (4-step) | DreamLite2-Plus-mobile-6step | Delta |
|---|---:|---:|---:|
| OCR Character Accuracy (EN+ZH) | 0,2992 | 0,4780 | +0,1788 (+59,8%) |
| OCR Hit Rate (≥85% acc) | 0,125 | 0,250 | +0,125 (+100,0%) |
| GenEval Pass Rate (Count/Spatial/Attr) | 1,000 | 1,000 | — |
| Edit Adherence (1–10) | 8,833 | 9,000 | +0,167 |
| Edit Overall (1–10) | 8,611 | 8,667 | +0,056 |
| Latencia mediana (1024px, L20) | 0,186 s | 0,244 s | +0,058 s |

| Metrica | DreamLite2-base (20-step) | DreamLite2-Plus-base (20-step) | Delta |
|---|---:|---:|---:|
| OCR Character Accuracy (EN+ZH) | 0,3924 | 0,5034 | +0,1110 (+28,3%) |
| OCR Hit Rate (≥85% acc) | 0,250 | 0,375 | +0,125 (+50,0%) |
| GenEval Pass Rate (Count/Spatial/Attr) | 0,875 | 1,000 | +0,125 (8/8) |
| T2I Aesthetics (1–10) | 9,425 | 9,425 | 0,000 |
| Edit Adherence (1–10) | 8,833 | 9,000 | +0,167 |
| Edit Preservation (1–10) | 8,833 | 8,833 | 0,000 |
| Edit Overall (1–10) | 8,611 | 8,611 | 0,000 |
| Latencia mediana (1024px, L20) | 0,886 s | 0,884 s | -0,002 s |

Evaluacion realizada con RapidOCR y un juez Qwen2.5-VL-7B sobre 26 prompts held-out.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~0,39B parametros en bf16 el peso del transformer ronda ~0,8 GB, y el repo completo ocupa 3,9 GB. En la practica cabe con holgura en GPUs consumer de 8 GB o menos.
- GPU recomendadas: NVIDIA L20 (latencia de 0,244 s en mobile-6step y 0,884 s en base a 1024px). Cualquier GPU NVIDIA moderna con >= 8 GB deberia poder ejecutarlo, aunque no se publican numeros para 4090 u otras.
- Apple Silicon: objetivo declarado del modo mobile (M1+ / M5), con < 5 s a 1024px.
- Opciones de despliegue: libreria `diffusers` (formato safetensors) y CLI `uvx dreamlite2-plus` con subcomandos `generate`, `edit` y `bench`. No se mencionan vLLM, llama.cpp u Ollama (no aplican a un diffusion model).
- Latencia y throughput: medianas medidas en L20 a 1024px: 0,244 s (mobile-6step) y 0,884 s (base-20step).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| DreamLite2-Plus (este) | ~0,39B | 1024px | OCR 0,5034; GenEval 1,000 (base) | Apache-2.0 | Hugging Face |
| ByteDance/DreamLite2 | ~0,39B | 1024px | OCR 0,3924; GenEval 0,875 (base) | Apache-2.0 (segun tags del upstream) | Hugging Face |
| DreamLite2-mobile (oficial) | ~0,39B | 1024px | OCR 0,2992; 4 pasos | Apache-2.0 (segun tags del upstream) | Hugging Face |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria (diffusion transformers de ~0,4B para T2I y edicion unificada).

## Limitaciones y advertencias

- Riesgo de alucinacion tipografica: aunque mejorado, el OCR Hit Rate a ≥85% de precision es solo 0,250 en mobile y 0,375 en base; textos largos o complejos pueden seguir degradandose.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo entrenado con datos no documentados, pueden heredarse sesgos del upstream.
- Idioma: el soporte documentado se centra en chino e ingles; el comportamiento en otros idiomas no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base ByteDance/DreamLite2 impone sus propias condiciones, que deben revisarse antes de produccion.
- Evaluacion limitada: los benchmarks se basan en 26 prompts held-out con un juez Qwen2.5-VL-7B y RapidOCR, lo que no sustituye una evaluacion exhaustiva.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: version v0.2.0, creada el 2026-12-31; considerar madurez y soporte comunitario limitados.
- No se publican datos de cuantizacion ni de despliegue en vLLM/TGI/llama.cpp (no aplican a diffusion).

## Enlaces

- Hugging Face: https://huggingface.co/yunfengwang/DreamLite2-Plus
- Modelo base: https://huggingface.co/ByteDance/DreamLite2
- Documentacion interna referenciada en la model card: README_zh.md, TECHNICAL_REPORT.md y carpeta `benchmarks/` dentro del repositorio del modelo.
- No se proporcionan otros enlaces (papers, blogs, demos) en la informacion disponible.
