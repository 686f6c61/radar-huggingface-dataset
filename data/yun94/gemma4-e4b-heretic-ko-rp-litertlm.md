# yun94/gemma4-e4b-heretic-ko-rp-litertlm

## Resumen

`gemma4-e4b-heretic-ko-rp-litertlm` es un derivado del modelo `google/gemma-4-E4B-it` de Google, publicado por el usuario yun94 en Hugging Face. Combina tres procesos secuenciales: una abliteración direccional mediante la herramienta `heretic` (checkpoint `Pareto[1]`, `Trial 62`) para eliminar el vector de rechazo, un ajuste fino QLoRA de 4 bits sobre un corpus de rol multirrondo en coreano, y una cuantización INT4 weight-only empaquetada en un único bundle LiteRT-LM 1.9.0 para inferencia en dispositivo.

El modelo está orientado a la generación de rol conversacional multirrondo en coreano, con un estilo narrativo muy pautado (narración en tercera persona, diálogos entre comillas dobles y pensamientos entre comillas simples). No está pensado para uso generalista ni para producción sensible: la propia model card lo etiqueta como `not-for-all-audiences` por la combinación de abliteración y datos creativos para adultos.

La relevancia es doble: por un lado, demuestra un pipeline completo de derivación (abliteración, LoRA, merge, cuantización y empaquetado) sobre un modelo de Google; por otro, ejemplifica el formato `.litertlm` de LiteRT-LM para despliegue on-device en Android y escritorio, con un bundle de 3,6 GB que cabe en dispositivos con 8 GB de RAM o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, base `google/gemma-4-E4B-it`); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre "E4B" sugiere ~4B efectivos, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | `cache_length = 4096` tokens (KV cache maximo en LiteRT-LM); `prefill_length = 256` |
| Tipos de cuantizacion | INT4 weight-only (`dynamic_wi4_afp32`); pesos INT4, activaciones FP32 |
| Idiomas soportados | Coreano (entrenamiento RP); capacidades multilingues heredadas del base no documentadas |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | LiteRT-LM 1.9.0 (`.litertlm`, 3,6 GB / 3.784.540.160 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer de la familia Gemma 4 de Google (el sufijo "E4B" sugiere un modelo de aproximadamente 4B parámetros efectivos, aunque la model card no detalla la arquitectura interna ni el número exacto de parámetros). Sobre esa base se aplicó primero una abliteración direccional con la herramienta `heretic`, que elimina el vector de rechazo mediante búsqueda tipo Pareto; el checkpoint elegido (`Pareto[1]`, `Trial 62`) reporta 3 rechazos de 100 (aproximadamente 97 % de eliminación) con una divergencia KL de 0,0176 respecto al modelo original, lo que indica una preservación alta de las capacidades lingüísticas del base.

Después se realizó un ajuste fino QLoRA de 4 bits sobre un dataset propio de 550 conversaciones multirrondo en coreano (`ko_rp_final_550.jsonl`, 3 a 6 turnos por conversación), con `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, 3 épocas, `learning_rate=1e-4`, batch efectivo de 8 (batch 1 × acumulación 8) y `max_seq_length=2048`. El entrenamiento consumió 1,834e+06 tokens en 207 pasos (3946 s, 19,06 s/paso), con `train_loss=1.332`, entropía 1.107 y precisión media por token del 71,01 %. El adaptador se fusionó con `merge_and_unload()` en `bfloat16` sobre el modelo base ya abliterado. Finalmente, `litert-torch` / `ai-edge-quantizer` / `litert-lm-builder` aplicaron cuantización INT4 dinámica con externalización de los embeddings (embedder y per-layer embedder separados) para reducir la huella de memoria en inferencia.

## Capacidades

- Generación de texto conversacional multirrondo en coreano, con foco en escenas de rol narrativo.
- Estilo pautado: narración en tercera persona (`~했다`, `~였다`, `~한다`), diálogos entre comillas dobles y pensamientos internos entre comillas simples.
- Abliteración aplicada: rechaza aproximadamente el 3 % de las peticiones que el modelo base rechazaría (3 de 100 según la evaluación con `heretic`).
- Inferencia on-device mediante el runtime LiteRT-LM 1.9.0 (Android y escritorio).
- Plantilla de chat canónica de Gemma 4 embebida (`use_jinja_template=True`).
- Modo "thinking" del modelo base: la model card indica explícitamente que no se utiliza.
- Soporte de tool calling, agentes, visión, audio o matemáticas: no documentado en la información disponible.

## Casos de uso

- Rol conversacional en coreano en aplicaciones móviles: el bundle `.litertlm` de 3,6 GB se carga directamente en el runtime LiteRT-LM de Android, lo que permite experiencias de rol sin conexión y sin enviar conversaciones a un servidor. Adecuado por el tamaño contenido y la cuantización INT4.
- Prototipado de personajes narrativos: el corpus de entrenamiento fija un estilo (narración en tercera persona, diálogos y pensamientos con comillas), de modo que el modelo mantiene la coherencia de formato a lo largo de varios turnos si se respeta la convención en el prompt de sistema.
- Investigación sobre abliteración: el checkpoint `Pareto[1]` con 3/100 rechazos y KL 0,0176 sirve como referencia reproducible para estudiar el equilibrio entre eliminación de rechazo y degradación del modelo base.
- Evaluación de pipelines de derivación: el flujo completo (abliteración, QLoRA, merge, cuantización INT4, empaquetado LiteRT-LM) es un ejemplo documentado de extremo a extremo para quien quiera replicarlo con otros modelos.
- Demostración de inferencia local en escritorio: el CLI `litert-lm run` permite probar el modelo con un único comando, útil para validar latencia y calidad antes de integrarlo en una aplicación.
- Generación de ficción interactiva para adultos: el modelo está etiquetado como `not-for-all-audiences` y la abliteración permite contenido sensible; solo apto en entornos con control de acceso y verificación de edad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas del proceso de entrenamiento y de la abliteración:

| Metrica | Valor |
|---|---|
| Rechazos tras abliteracion (`heretic`) | 3 / 100 |
| Divergencia KL respecto al base | 0,0176 |
| `train_loss` (QLoRA) | 1,332 |
| Entropia | 1,107 |
| Precision media por token | 71,01 % |
| Tokens de entrenamiento | 1,834e+06 |
| Duracion del entrenamiento | 3946 s (19,06 s/paso, 207 pasos) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle ocupa 3,6 GB, pero la carga de los embeddings externalizados (`embedder` 326 MiB + `per_layer_embedder` 1,32 GiB) eleva el consumo real a 4-5 GB o más según la model card.
- GPU recomendadas: no documentadas. El formato LiteRT-LM está pensado para CPU/NPU en Android y escritorio; no se especifican GPUs de datacenter (A100, H100, RTX 4090) en la información disponible.
- En GPU de consumo: no confirmado; el runtime objetivo es LiteRT-LM, no vLLM ni llama.cpp.
- Opciones de despliegue: LiteRT-LM 1.9.0 (Android y escritorio) mediante el CLI `litert-lm run` o carga directa del `.litertlm`. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Solo se documentan `prefill_length=256` y `cache_length=4096` como parámetros de configuración del runtime.
- Recomendación móvil del autor: mínimo 8 GB de RAM, preferiblemente 12 GB o más en Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `yun94/gemma4-e4b-heretic-ko-rp-litertlm` | no disponible (~4B efectivos por nombre) | 4096 tokens (KV cache) | LiteRT-LM INT4 | Gemma Terms of Use | Abliterado + QLoRA coreano + on-device |
| `google/gemma-4-E4B-it` | no disponible (~4B efectivos por nombre) | no disponible | safetensors (presumible) | Gemma Terms of Use | Modelo base oficial, con rechazo intacto y sin ajuste RP |
| Derivados `heretic` de Gemma | variable | variable | safetensors / GGUF | Gemma Terms of Use | Solo abliteración, sin ajuste de estilo ni empaquetado on-device |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Contenido para adultos y sensible: la combinación de abliteración y dataset RP creativo puede generar salidas sexuales, violentas o de otro tipo no apto para todos los públicos (`not-for-all-audiences`). Requiere control de acceso y verificación de edad si se despliega.
- Sesgos: no documentados por el autor; al derivar de Gemma 4 y entrenarse con 550 conversaciones en coreano, es probable que herede sesgos del base y del corpus, pero no hay evaluación disponible.
- Alucinación: no se han publicado evaluaciones de factualidad; el ajuste fino sobre rol creativo puede aumentar la propensión a inventar detalles narrativos.
- Contexto limitado: `cache_length=4096` tokens, muy por debajo de los modelos de contexto largo actuales; las conversaciones multirrondo largas se truncarán.
- Idioma: el ajuste fino es exclusivamente en coreano; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior al del base.
- Licencia: se rige por Gemma Terms of Use, con las restricciones de uso comercial y de redistribución que impone Google; no es una licencia open source permisiva.
- Producción: el autor no documenta latencia, throughput ni pruebas de robustez; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- Formato: al estar empaquetado solo como `.litertlm`, no se puede cargar directamente en vLLM, TGI, llama.cpp u Ollama sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yun94/gemma4-e4b-heretic-ko-rp-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma Terms of Use: no disponible en la información proporcionada
- Repositorio de `heretic`: no disponible en la información proporcionada
- Documentación de LiteRT-LM: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
