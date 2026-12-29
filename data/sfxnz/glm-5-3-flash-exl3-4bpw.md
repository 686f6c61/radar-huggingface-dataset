# sfxnz/GLM-5.3-Flash-EXL3-4bpw

## Resumen
GLM-5.3-Flash-EXL3-4bpw es una cuantizacion en 4 bits del modelo zai-org/GLM-5.3-Flash-BF16, publicado por el usuario sfxnz en Hugging Face. El pack aplica EXL3 a 4,00 bpw con el libro de codigos `mcg` sobre los expertos enrutados (rutas MoE), mientras que el resto de tensores se conserva byte a byte en el formato original BF16 y F32. El objetivo es reducir el peso de 598,5 GiB (BF16) a unos 175,7 GiB en 120 shards, permitiendo ejecutar el modelo en dos DGX Spark conectados por cable directo.

El modelo base emplea una arquitectura MoE de tipo total de unos 87.811 millones de parametros segun los metadatos del Hub, con soporte de vision, modo thinking y prediccion multi-token (MTP). Es relevante porque muestra una via practica de inferencia local de un MoE grande en hardware consumer/prosumer de dos nodos, con resultados verificados de long-context (hasta 1.048.576 tokens) y prefill. La cuantizacion esta orientada exclusivamente al cargador TensorFold 1.2.2 en su rama CUDA GLM, por lo que no es un GGUF portable generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas densas iniciales (capas 0 a 2), 43 capas de expertos enrutados (3 a 44) y capa MTP (45); torre de vision |
| Parametros totales | 87.811.119.966 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (configuracion de la receta); KV pool residente de 2.056 paginas (~1,05M tokens) por rango |
| Tipos de cuantizacion | EXL3 4,00 bpw (`mcg` codebook) en expertos enrutados; BF16/F32 en el resto; empaquetado opcional a 8 bits de lineales densos y head en carga (TensorFold) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el pack menciona componentes MIT y Apache-2.0) |
| Formato de pesos | Safetensors (120 shards), libreria `tensorfold`, layout EXL3 para TensorFold 1.2.2 |

## Arquitectura y entrenamiento
GLM-5.3-Flash es un modelo MoE con 45 capas numeradas segun la documentacion del pack: capas 0 a 2 densas, capas 3 a 44 con 288 expertos enrutados por capa, y una capa 45 de MTP (prediccion multi-token) con expertos enrutados tambien cuantizados. Cada experto enrutado tiene `gate_proj`, `up_proj` y `down_proj`, lo que da 43 x 288 x 3 = 37.152 proyecciones EXL3. Los tensores no expertos (embedding, LM head, atencion, capas densas, expertos compartidos, routers, normas, MTP no experto y torre de vision) se copian sin cambios desde el modelo base.

Sobre el entrenamiento del modelo base no se proporciona informacion en esta ficha (tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica del pack es la cuantizacion selectiva: solo los expertos enrutados se cuantizan a 4 bits con libros de codigos `mcg` y almacenamiento `trellis` en I16 con `suh`/`svh` F16, mientras el resto permanece en precision completa. Ademas, TensorFold 1.2.2 puede empaquetar lineales densos y head a 8 bits al cargar (`TF_GLM_DENSE_BITS=8`, `TF_GLM_HEAD_BITS=8`), ajuste activado por defecto en la receta por mediciones dentro del ruido respecto a BF16. El pack usa `bits` como entero JSON 4 porque TensorFold rechaza `4.0`.

## Capacidades
- Generacion de texto y conversacion multi-turno con ventana de hasta 1.048.576 tokens segun configuracion.
- Razonamiento con modo thinking activado por defecto en la receta.
- Prediccion multi-token (MTP) con borradores habilitados.
- Vision: pipeline `image-text-to-text` con torre de vision incluida en BF16.
- Capacidad MoE con expertos enrutados y expertos compartidos.
- Recuperacion en contexto largo: pruebas de agujas superadas a 250K y 500K tokens, y 10/10 en `smoke.py`; una aguja a 37% de profundidad fue encontrada en un prompt de 1.045.624 tokens.
- No se documenta tool calling ni function calling en la informacion disponible.

## Casos de uso
- Analisis de documentos extensos: el modelo puede procesar prompts de hasta ~1M tokens, adecuado para revisiones legales, auditorias de codigo o analisis de repositorios completos, con KV pool de 2.056 paginas por rango.
- Razonamiento multimodal: mediante la torre de vision y el pipeline image-text-to-text, se pueden enviar imagenes junto al texto para tareas de descripcion, extraccion de informacion o Q&A sobre capturas y diagramas.
- Inferencia local en dos DGX Spark: la receta `./run.sh` levanta una API compatible con OpenAI en el primer nodo, util para laboratorios que quieran ejecutar un MoE grande sin depender de la nube.
- Pruebas de long-context a escala: las pruebas de agujas a 250K y 500K y el soak de 4 x 500K concurrentes permiten validar pipelines de RAG de contexto extremo.
- Servicios conversacionales con thinking: el modo thinking activado y MTP habilitado encajan en asistentes conversacionales con requisitos de razonamiento y respuestas tolerantes a latencia (TTFT corto de 134,8 ms).
- Experimentacion con cuantizacion MoE: investigadores pueden reconstruir el pack a partir de fuentes MIT con exllamav3 v1.6.6 y reproducir los resultados `evidence/`.
- Evaluacion de arquitecturas con MTP: utiles para medir el impacto de la prediccion multi-token en decodificacion especulativa en entornos locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las metricas aportadas son de despliegue y no de calidad de modelo:

| Metrica | Valor |
|---|---|
| Arranque en caliente | 37,9 s (`loaded in`) / 43 s (`ready_s`) |
| KV pool residente | 5.984-7.809 paginas FP8 fragmentadas (3,06M-4,00M tokens) |
| TTFT corto | 134,8 ms |
| Prefill frio 4K / 32K / 162K / 262K | 1.463,5 / 1.622,6 / 1.614,7 / 1.613,8 tok/s |
| Soak concurrente 4 x 500K | PASS 4/4 estricto, `max waiting 0`, TTFT 1,6-6,1 s |
| Agujas en contexto largo | PASS 250K 1/1, 500K 1/1, `smoke.py` 10/10 |
| Aguja a 37% de profundidad en 1.045.624 tokens | encontrada |

El decode esta pendiente de una ejecucion verificada no greedy a T=0,7-1,0 con thinking activado.

## Requisitos de hardware
- VRAM/modelo en dos nodos: 86,41 GiB por rango con TP=2 en BF16 denso; 82,87 GiB por rango con densos y head empaquetados a 8 bits.
- Configuracion minima: dos DGX Spark unidos por cable directo; el pack esta disenado para GB10 (`dgx-spark`, `gb10`).
- No cabe en GPU consumer individual: el peso del pack son 175,6 GiB en 120 shards.
- Despliegue: receta TensorFold 1.2.2 con API estilo OpenAI en `http://<head>:8000/v1`, modelo `glm-5.3-flash`. Otros cargadores no estan probados.
- Por defecto: 8 peticiones concurrentes, una peticion de hasta 1.048.576 tokens, vision, thinking y borradores MTP activados.
- No se dispone de datos de throughput de decodificacion verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento/calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zai-org/GLM-5.3-Flash-BF16 | 87,8B | no disponible en esta ficha | BF16 de referencia | no disponible | Hugging Face, revision `f9fed3bb` |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw | 87,8B (4 bpw en expertos) | hasta 1.048.576 | metricas de despliegue; calidad no medida | MIT | Hugging Face |
| sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | no disponible | no disponible | Hugging Face, citado en la model card como alternativa para vLLM |

No hay suficientes datos publicados para comparar calidad frente a otros modelos de la misma categoria.

## Limitaciones y advertencias
- Solo el cargador TensorFold 1.2.2 en su rama CUDA GLM ha cargado este layout; otros cargadores no estan probados.
- La salida de exllamav3 estandar difiere de este pack, por lo que no debe asumirse compatibilidad.
- El campo `bits` debe ser entero 4; TensorFold rechaza `4.0`.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).
- El decode verificado esta pendiente; los numeros de generacion no estan confirmados.
- No se especifican idiomas soportados ni politicas de sesgo.
- El pack menciona componentes MIT y Apache-2.0; la licencia del modelo base no se detalla en la informacion proporcionada, conviene verificar antes de uso comercial.
- El uso esta muy ligado a infraestructura concreta (2 x DGX Spark, GB10) y a una receta versionada; no es una distribucion portable.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sfxnz/GLM-5.3-Flash-EXL3-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Receta de despliegue: https://github.com/sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark
- Repositorio de recetas: https://github.com/sfxnz/spark-recipes
- Sparkline: https://github.com/sfxnz/sparkline
- Fit Explorer (Space): https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- TensorFold: https://github.com/ashhart/TensorFold
- Alternativa vLLM citada: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Perfil X del autor: https://x.com/sfxnz
