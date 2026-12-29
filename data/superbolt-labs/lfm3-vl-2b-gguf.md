# superbolt-labs/LFM3-VL-2B-GGUF

## Resumen

LFM3-VL-2B es un modelo de lenguaje y vision (vision-language) de la familia Liquid Foundation Model 3 desarrollada por LiquidAI, con aproximadamente 1.728 millones de parametros (1,73 mil millones) y un proyector multimodal que permite procesar imagenes junto con texto. Esta ficha corresponde a la version cuantizada en GGUF publicada por superbolt-labs, orientada a su ejecucion en llama.cpp y en entornos con recursos limitados, incluyendo GPU de consumo.

El paquete no es una mera cuantizacion: superbolt-labs distribuye una escalera de cuantizaciones con cuantizacion dinamica guiada por sensibilidad, una matriz de importancia calibrada sobre cinco dominios disjuntos y verificacion de divergencia KL en precision FP64 contra la referencia BF16. Ademas incluye el proyector multimodal en BF16 sin perdida y cabezas de borrador (draft heads) DSpark para decodificacion especulativa, lo que eleva el throughput en GPU.

Su relevancia actual es practica: permite desplegar un modelo multimodal de 2B con ventana de contexto nominal de hasta 128K tokens (125K como tope nativo de peticion unica) en hardware modesto, con tasas de generacion de decenas de tokens por segundo en un GB10 y licencia heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; segun los metadatos del GGUF combina capas de atencion completa GQA con capas convolucionales/lineales y de ventana deslizante (window 256): 6 capas de atencion completa GQA (13 conv/linear + 5 sliding w=256) |
| Parametros totales | 1.728.801.600 (aprox. 1,73B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | Tope nativo de 125K tokens por peticion; la configuracion de ejemplo usa `-c 131072`. La capacidad total de KV agrupada permite >3M tokens entre flujos concurrentes (hasta 3,46M con Q2) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M; proyector en BF16; borradores DSpark en Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Other (heredada del modelo base LiquidAI/LFM3-VL-2B; consultar terminos) |
| Formato de pesos | GGUF (safetensors no incluido; la积液 publicacion es solo GGUF) |

## Arquitectura y entrenamiento

Segun la informacion disponible, el modelo base es LiquidAI/LFM3-VL-2B y el GGUF generado emplea una arquitectura hibrida con seis capas de atencion completa por GQA y una mezcla de capas convolucionales/lineales y de atencion deslizante con ventana 256. El coste de KV cache es de 6,38 KiB por token en Q8_0, 12,00 KiB/token en BF16 y 3,38 KiB/token en Q4_0.

No se detallan datos de pretraining (tokenses, composicion del dataset, uso de RLHF o DPO). Si se documenta el proceso de cuantizacion: cuantizacion dinamica SuperBolt guiada por sensibilidad, matriz de importancia calibrada sobre cinco dominios disjuntos y verificacion con divergencia KL en FP64 frente a BF16. La calidad de la cuantizacion se mide con KLD medio y porcentaje Top-1% (por ejemplo, Q8_0 con KLD 0,0022 y 97,93% Top-1%, mientras que Q4_K_XL obtiene KLD 0,0418 y 91,57% Top-1%). El paquete incluye un proyector multimodal BF16 (362 MiB), cabezas DSpark Q8_0 (340 MiB) y BF16 (633 MiB), ademas de la matriz de importancia y los recibos SHA256.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagenes via proyector mmproj).
- Procesamiento de imagenes junto con texto, con proyector a precision completa BF16.
- Decodificacion especulativa compatible con llama.cpp usando las cabezas DSpark.
- Ventana de contexto larga (hasta 125K tokens por peticion).
- Ejecucion mediante llama.cpp con servidor HTTP compatible con API de OpenAI-like (endpoints_compatible).
- Compatibilidad con `--jinja` para plantillas de chat.
- Prompt caching y "al menos" gestion de KV cache configurable (q8_0, q4_0).
- Capacidad de tool calling / function calling: no disponible en la informacion.
- Modo "think" y capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: cargar el modelo con Q4_K_XL (~1,82 GiB) y ejecutar chat multimodal interactivo en GPU de consumo o incluso CPU, obteniendo tasas de generacion de ~73,5 tok/s en GB10.
- Asistente multimodal ligero embebido en aplicaciones de escritorio o moviles de gama alta, donde un modelo de 2B con plus de proyector BF16 cabe en menos de 3 GiB.
- Analisis e indexacion de imagenes para catalogos y archivos: procesar documentos escaneados o capturas con OCR visual y resumir resultados en castellano o el idioma solicitado.
- Generacion de descripciones y alt-text accesibles: usar el modelo para producir descripciones a partir de imagenes en pipelines de CMS.
- Clerk y moderacion multimodal: clasificar imagenes con texto adjunto en entornos de foros o aplicaciones de mensajeria con requisitos de recursos bajos.
- Evaluacion y prototipado en investigacion: emplear las cabezas DSpark y la cuantizacion verificada por KLD para comparar configuraciones de cuantizacion y decodificacion especulativa sin necesitar un A100.
- Servicios de bajo coste en edge servers (por ejemplo, GB10) con multiples peticiones concurrentes, aprovechando la capacidad de KV agregada de millones de tokens.

## Benchmarks y rendimiento

La informacion disponible incluye metricas de fidelidad de cuantizacion (KLD y Top-1%) y rendimiento medido en GB10, no benchmarks estandar de tareas (como MMLU o HumanEval), para los que no hay datos publicados en la informacion proporcionada.

| GGUF | Tamano | KLD medio | Top-1% | GB10 `tg128` | GB10 spec (`draft-dspark`) |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 2,32 GiB | 0,0022 | 97,93% | 59,3 tok/s | 74,5 tok/s |
| Q6_K_XL | 2,06 GiB | 0,0050 | 96,80% | 65,7 tok/s | — |
| Q5_K_XL | 1,94 GiB | 0,0123 | 95,21% | 69,8 tok/s | — |
| Q4_K_XL | 1,82 GiB | 0,0418 | 91,57% | 73,5 tok/s | 89,7 tok/s |
| IQ4_XS | 1,74 GiB | 0,0578 | 89,85% | 77,5 tok/s | 81,6 tok/s |
| Q3_K_XL | 1,60 GiB | 0,1326 | 84,58% | 75,0 tok/s | 90,3 tok/s |
| IQ3_XXS | 1,50 GiB | 0,2285 | 79,63% | 77,3 tok/s | — |
| Q2_K_XL | 1,48 GiB | 0,3493 | 75,25% | 82,6 tok/s | — |
| IQ2_M | 1,44 GiB | 0,4079 | 73,48% | 75,3 tok/s | — |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el rango de pesos cuantizados va de 1,44 GiB (IQ2_M) a 2,32 GiB (Q8_0); a ello se suma el proyector mmproj BF16 (362 MiB) y, opcionalmente, el borrador DSpark Q8_0 (340 MiB) o BF16 (633 MiB). Con KV cache Q8_0, la configuracion de ejemplo permite 4,9G disponibles de KV en un entorno de 8G y 20,2G en uno de 24G.
- GPUs recomendadas: no hay recomendaciones explicitas; las mediciones que se citan se hicieron en GB10. Por tamano, cabe en cualquier GPU con al menos 4-6 GiB de VRAM libre; para contextos muy largos se recomienda GPU con 24 GiB o mas.
- GPU de consumo: si, cabe en GPUs consumer de 8 GiB y superiores, y en algunas integradas/modulares con >6-8 GiB unificados.
- Opciones de despliegue: llama.cpp (llama-server), con soporte para `--mmproj`, `-md` (draft DSpark), `-ngl`, `-fa`, `-ctk q8_0 -ctv q8_0` y `--jinja`. No se mencionan otras integraciones (Ollama, vLLM, TGI).
- Latencia y throughput estimados: en GB10, `tg128` entre 59,3 y 82,6 tok/s segun cuantizacion; con decodificacion especulativa DSpark se alcanza hasta 90,3 tok/s en Q3_K_XL y 89,7 tok/s en Q4_K_XL. Prefill `pp2048` no documentado.

## Comparativa con modelos similares

No hay datos de comparativa directa en la informacion proporcionada. Como referencia estructural, el propio paquete se compara contra su modelo base LiquidAI/LFM3-VL-2B (BF16), mostrando la fidelidad KL de cada cuantizacion; no se ofrecen tablas frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones bajas (Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M) muestran degradaciones apreciables: KLD de 0,13 a 0,41 y Top-1% de 84,6% a 73,5%. Para tareas sensibles a la calidad, preferir Q5_K_XL o superior.
- La licencia es "other" heredada del modelo base LiquidAI/LFM3-VL-2B; es necesario revisar los terminos del modelo base antes de uso comercial. No se detallan restricciones en la informacion.
- El tope nativo de contexto por peticion es de 125K tokens; las cifras superiores de KV se refieren a capacidad agregada entre flujos, no a una sola peticion.
- Modelo de 2B: capacidad de razonamiento complejo y conocimiento enciclopedico acotadas frente a modelos mayores; riesgo de alucinacion no cuantificado pero esperable en entornos de produccion.
- No se documentan idiomas soportados; el rendimiento en espanol o idiomas distintos del ingles no esta verificado.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.
- El repositorio es de un tercero (superbolt-labs) y las cifras de rendimiento proceden de sus propias mediciones en GB10; no hay verificacion independiente publicada.
- Las imagenes de la model card (graficas de calidad y rendimiento) aportan datos en formato visual no transcrito aqui.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/superbolt-labs/LFM3-VL-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/lfm3-vl-2b-6b32c7efd2dbbf86941de864
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
