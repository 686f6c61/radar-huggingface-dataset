# VixoStudio/WinLLM-Beam-2.0-GGUF

## Resumen

WinLLM Beam 2.0 (GGUF) es una cuantización Q4_K_M del modelo WinLLM Beam 2.0, un ajuste fino mediante QLoRA de 4 bits sobre la base `huihui-ai/Huihui-Qwen3-8B-abliterated-v2`, derivada a su vez de Qwen3-8B. Lo publica VixoStudio dentro de su línea WinLLM, orientada a un asistente conversacional local con soporte principal de ruso e inglés.

El modelo arrastra 8.190.735.360 parámetros (8,19B) y se distribuye en un único archivo GGUF de 5.027.787.808 bytes (aproximadamente 5 GB). La model card declara una longitud de contexto de 40.960 tokens, aunque el entrenamiento se realizó con secuencia de 192 tokens y solo 60 pasos sobre 1.024 ejemplos, lo que da una idea del alcance real del ajuste: refuerza el estilo conversacional, no las capacidades de razonamiento de la base.

Su relevancia práctica es limitada pero clara: es un GGUF de 8B ejecutable en GPU de consumo con 8 GB de VRAM (cuantizado en Q4_K_M), hereda la licencia Apache-2.0 de Qwen3 y usa llama.cpp como runtime, por lo que encaja en LM Studio, Jan o despliegues propios con `llama-cli`. No obstante, la comunidad del repositorio es inexistente en el momento de la consulta (0 descargas, 0 likes), por lo que debe tratarse como un artefacto experimental más que como un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), sin datos adicionales en la model card |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens declarados en la model card (entrenamiento con secuencia de 192) |
| Tipos de cuantizacion | Q4_K_M (archivo `WinLLM-Beam-2.0-Q4_K_M.gguf`); se menciona un GGUF bf16 intermedio no publicado |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache-2.0 (heredada de la base) |
| Formato de pesos | GGUF |
| Biblioteca / runtime | llama.cpp |
| Modelo base | huihui-ai/Huihui-Qwen3-8B-abliterated-v2 |
| Plantilla de chat | ChatML sin modo de razonamiento (`qwen3_nothink`) |
| Tamano del repositorio | 5,0 GB (archivo de 5.027.787.808 bytes) |
| SHA-256 | 59f1ea5ea31c767d52a522639a56ac73ca48c359dabd81a3d49a854939411e51 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8,19B parámetros, en su variante "abliterated" v2 de huihui-ai, que elimina los mecanismos de rechazo del modelo original. Sobre esa base se aplicó un ajuste QLoRA de 4 bits con cuantización NF4 double-quant de bitsandbytes, LoRA de rango r=8 y alpha=16 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, con dropout de 0,05, optimizador `paged_adamw_8bit`, gradient checkpointing y cómputo en bf16.

El entrenamiento fue muy corto: 60 pasos, 1.024 ejemplos (0,469 épocas de un dataset de 5.474 ejemplos de diálogos en ruso e inglés denominado WinAi), secuencia de 192 tokens, batch 1 y acumulación de gradiente 8, con tasa de aprendizaje 1e-4 y planificador coseno. Se ejecutó en una NVIDIA RTX 5060 Laptop de 8 GB, con un tiempo total de 651,5 segundos (unos 10,9 segundos por paso) y un pico de VRAM reportado de 9,67 GiB usando memoria compartida de WDDM. Las métricas finales son train_loss de 1,7462 y eval_loss de 1,3383 sobre 32 ejemplos de validación.

No se documentan etapas de RLHF, DPO ni optimizaciones de inferencia como decodificación especulativa. Tampoco se publican detalles sobre la composición del dataset WinAi más allá del número de ejemplos y los idiomas.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés con plantilla ChatML.
- Conversación generalista con estilo ajustado al dataset WinAi.
- Razonamiento matemático y de sentido común heredado de Qwen3-8B, aunque el ajuste no lo refuerza y la model card advierte de errores en fórmulas y hechos.
- Formato de chat `qwen3_nothink` para desactivar el modo de razonamiento explícito, con la salvedad de que la base puede seguir emitiendo bloques de razonamiento (etiquetas think) pese a la plantilla.
- Sin mención a tool calling, function calling, capacidades multimodales (visión o audio) ni soporte de agentes en la documentación disponible.
- Uso previsto como asistente local en llama.cpp, LM Studio, Jan o integraciones propias de WinAi.

## Casos de uso

- Asistente conversacional local en ruso: el modelo se ejecuta con `llama-cli -m WinLLM-Beam-2.0-Q4_K_M.gguf -cnv --jinja -ngl 99 -c 4096` en un equipo con GPU de 8 GB, ofreciendo respuestas en ruso sin conexión a servicios externos.
- Chat de escritorio en LM Studio o Jan: al ser un GGUF Q4_K_M compatible con llama.cpp, se carga directamente en estas interfaces para conversaciones interactivas de uso personal.
- Pruebas de despliegue offline en entornos sin internet: el archivo único de 5 GB permite distribuir el modelo en equipos aislados como componente de un asistente interno.
- Experimentación con ajustes QLoRA de bajo coste: el repositorio documenta la receta completa (LoRA r=8, 60 pasos, seq 192) como referencia reproducible para entrenar adaptaciones conversacionales más modestas.
- Integración en la plataforma WinAi de VixoStudio: el modelo está pensado para "builds" personalizadas de WinAi, según indica la model card.
- Evaluación comparativa de la familia Qwen3 abliterated: sirve como punto de partida para medir el efecto de un SFT corto sobre la base en tareas de conversación en ruso frente a la versión sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento y evaluación de pérdida:

| Metrica | Valor |
|---|---|
| train_loss | 1,7462 |
| eval_loss | 1,3383 (32 ejemplos de validación) |
| Ejemplos de entrenamiento | 1.024 (0,469 épocas de 5.474) |
| Pasos | 60 |
| Secuencia de entrenamiento | 192 tokens |
| Tamaño de lote / acumulación | 1 / 8 |
| Tasa de aprendizaje | 1e-4 (coseno) |
| Pico de VRAM durante entrenamiento | 9,67 GiB (RTX 5060 Laptop 8 GB, WDDM shared) |
| Tiempo de entrenamiento | 651,5 s (~10,9 s/paso) |

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: en torno a 5-6 GB (el archivo pesa 5,03 GB más overhead de contexto KV); no hay cifras oficiales publicadas.
- El propio autor entrenó sobre una NVIDIA RTX 5060 Laptop de 8 GB, lo que confirma que la cuantización cabe en GPU de gama media-consumo de 8 GB.
- GPUs adecuadas en esta cuantización: RTX 3060/4060/5060 de 8 GB o superiores; RTX 4090, A100 y H100 ejecutan sin problema el modelo, aunque el artículo no reporta latencias.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Jan y builds personalizadas de WinAi; se cita el flag `--jinja` y `-ngl 99` para descargar todas las capas en GPU.
- Latencia y throughput estimados: no disponible.
- Contexto práctico recomendado: `-c 4096` según el ejemplo de la model card, aunque el modelo declara 40.960 tokens de ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WinLLM Beam 2.0 (GGUF, Q4_K_M) | 8,19B | 40.960 (declarado) | Apache-2.0 | GGUF en HF, llama.cpp / LM Studio / Jan |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 (según base Qwen3) | Apache-2.0 | Pesos en HF (formato de segun repositorio) |
| Qwen3-8B (original) | 8,19B | 40.960 (según Qwen3) | Apache-2.0 | HF, GGUF, vLLM, TGI, etc. |

No se dispone de resultados de benchmarks propios que permitan comparar el rendimiento de WinLLM Beam 2.0 frente a la base sin ajustar ni frente a otros modelos de su tamaño; la única evidencia es la eval_loss sobre 32 ejemplos. Otros modelos comparables de 8B con soporte de ruso no están documentados en la información disponible.

## Limitaciones y advertencias

- El ajuste es muy corto (60 pasos, 1.024 ejemplos, secuencia de 192 tokens), por lo que el estilo y la precisión factual pueden quedar por debajo de modelos SFT más maduros.
- La model card advierte explícitamente de errores en hechos y fórmulas matemáticas.
- Aunque la plantilla es `qwen3_nothink`, la base Qwen3-8B puede seguir emitiendo bloques de razonamiento (etiquetas think). En la evaluación de 128 tokens, las respuestas matemáticas se interrumpían dentro del razonamiento; se recomienda un system prompt específico de WinAi y/o limitar el razonamiento en llama.cpp.
- Al derivar de una variante "abliterated", el modelo no incorpora los filtros de rechazo originales de Qwen3, lo que aumenta el riesgo de generar contenido no deseado en producción.
- Sesgos conocidos: no documentados en la model card; son los heredados de Qwen3-8B y del dataset WinAi, cuya composición no se detalla.
- Idiomas: solo ruso e inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Licencia Apache-2.0 heredada, sin restricciones adicionales declaradas para uso comercial; los pesos absolutos heredan también los términos de la base.
- El GGUF bf16 intermedio mencionado (`dist/gguf-v3/WinLLM-Beam-2.0-bf16.gguf`) no se encuentra publicado en el repositorio; solo existe la cuantización Q4_K_M.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 2026-12-30, por lo que no hay evidencia comunitaria de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Beam-2.0-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Familia Qwen3: https://huggingface.co/Qwen (referencia general del fabricante; la model card no proporciona enlaces directos adicionales)
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
