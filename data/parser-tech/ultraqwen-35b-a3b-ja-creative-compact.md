# parser-tech/UltraQwen-35B-A3B-JA-Creative-Compact

## Resumen

UltraQwen-35B-A3B-JA-Creative-Compact es un modelo de generación de texto en japonés e inglés derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario parser-tech. Se trata de una versión podada y cuantizada en formato Q2_0 de la variante Creative, orientada a escritura creativa y conversación en japonés, con soporte para ejecución híbrida entre VRAM y RAM del sistema en GPUs de gama media como la RTX 3060 de 12 GB.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 40 capas; en esta variante se han reducido los expertos por capa de 256 a 192, seleccionando 8 expertos por token. El archivo principal ocupa 19,79 GB (18,43 GiB) y el repositorio completo 39,6 GB. Los pesos completos en el Hub suman 47.459.759.232 parámetros, aunque el tamaño efectivo tras el podado y la cuantización es menor.

Es relevante porque demuestra una estrategia de despliegue de un modelo MoE de gran escala en hardware de consumo mediante podado selectivo de expertos, cuantización agresiva (Q2_0 en tablas de embeddings n-gram y expertos, Q5_K en proyecciones) y offloading de pesos a RAM. No obstante, el propio autor advierte de un aumento de perplejidad respecto a la variante Lite, lo que limita su uso en tareas que requieran precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 capas, derivada de Qwen4-35B-A3B |
| Parametros totales | 47.459.759.232 (metadatos del Hub; tamaño efectivo reducido tras podado y cuantización) |
| Parametros activos | 8 expertos por token de 192 por capa (valor exacto de parámetros activos no disponible) |
| Longitud de contexto | 65.536 tokens (configuración de ejemplo con `-c 65536`) |
| Tipos de cuantizacion | Q2_0 (embeddings n-gram y expertos), Q5_K (entrada/salida y algunas proyecciones), KV cache q4_0 en el ejemplo |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (formato de bloque cuantizado propietario de UltraQwen v1) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE de 40 capas, heredado de Qwen/Qwen4-35B-A3B a través de la variante Creative de parser-tech. En esta versión Compact se ha aplicado un podado de expertos: de 256 expertos por capa se conservan 192, y se seleccionan 8 por token en la inferencia. La selección de expertos se realizó con 4.096 tokens que incluían japonés y código, y los índices originales de los expertos conservados se documentan en `kept_experts.json`. El autor advierte de que un cambio de dominio o de idioma podría dejar fuera expertos relevantes.

La cuantización combina Q2_0 para las tablas de embeddings n-gram (convertidas desde BF16 original) y para los expertos, y Q5_K para entrada/salida y algunas proyecciones. Las proyecciones gate y up de los expertos y las matrices Q, K y V de la atención se agrupan. Se ha eliminado la capa MTP de predicción anticipada, por lo que no se puede usar `draft-mtp`. No se ha realizado entrenamiento adicional: el modelo hereda la corrección de japonés, el LoRA Heretic integrado y la plantilla de conversación creativa de las variantes anteriores. No hay datos disponibles sobre el número de tokens de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto en japonés e inglés, con orientación a escritura creativa y conversación.
- Conversación multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y generación de código (heredados del modelo base Qwen4, aunque el podado puede degradar estas capacidades).
- Soporte de modo de razonamiento configurable mediante parámetros de llama.cpp (`--reasoning`, `--reasoning-effort`).
- Capacidades multilingües limitadas a japonés e inglés.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se menciona soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Escritura creativa en japonés: el modelo está ajustado mediante plantilla de conversación creativa y LoRA Heretic, lo que lo hace adecuado para generación de narrativa, diálogos y ficción en japonés con contexto largo de 65K tokens.
- Asistente conversacional en japonés en hardware de consumo: con 19,79 GB de pesos y offloading a RAM, puede ejecutarse en una RTX 3060 de 12 GB con 64 GB de RAM del sistema mediante llama-server, adecuado para prototipos y uso personal.
- Traducción y adaptación japonés-inglés: al soportar ambos idiomas, puede emplearse en tareas de reescritura y adaptación de textos entre ambos idiomas, aunque con las reservas de precisión del autor.
- Generación de código en japonés: el podado se realizó con tokens que incluían código, por lo que conserva cierta capacidad de generación de código con comentarios o instrucciones en japonés, aunque se recomienda validar con la variante Lite para tareas críticas.
- Experimentación con podado de MoE: el modelo sirve como caso de estudio reproducible para investigar el impacto del podado de expertos en modelos MoE, con scripts de conversión (`to_gguf.py`) y ficheros de índices de expertos incluidos.
- Despliegue en entornos con RAM abundante y VRAM limitada: la configuración de llama-server con `--cpu-moe`, `--moe-cache-mib 2048` y offloading de embeddings a CPU permite servir el modelo en equipos con 12 GB de VRAM y 64 GB de RAM.
- Evaluación comparativa de cuantización: al ofrecer la misma versión en GGUF y safetensors con 822 tensores cuantizados, permite comparar el rendimiento de ambas rutas de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta una prueba de perplejidad en predicción de siguiente token en japonés con KV cache Q8:

| Metrica | Lite | Compact |
|---|---|---|
| Perplejidad (prueba general) | 14,97 | 15,72 |
| Perplejidad (diálogo) | 13,50 | 14,94 |

Un valor más bajo indica mejor predicción. El aumento de perplejidad refleja la pérdida de calidad por el podado y la cuantización.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 19,79 GB (18,43 GiB); no cabe completo en 12 GB de VRAM, por lo que requiere offloading de expertos y embeddings a RAM del sistema.
- Configuración verificada por el autor: RTX 3060 de 12 GB con 64 GB de RAM del sistema, usando llama.cpp b13171 con CUDA.
- GPU recomendadas: RTX 3060 12 GB (verificada), y GPUs con más VRAM (RTX 4090, A100, H100) podrían cargar más pesos en VRAM y reducir la dependencia de RAM, aunque no se han publicado pruebas en esas GPUs.
- Opciones de despliegue: llama.cpp (llama-server) para GGUF; la ruta safetensors requiere el lector propietario de UltraQwen v1 (no es compatible con AutoModel de Transformers). El autor menciona una aplicación de escritorio UltraQwen (UltraQwen.exe) no incluida en la distribución.
- Latencia y throughput: no disponibles.
- Configuración de ejemplo: `-c 65536 -ngl 99 --cpu-moe --moe-cache-mib 2048 --moe-cache-cpu-share 0 -ot per_layer_token_embd=CPU -fa on -ctk q4_0 -ctv q4_0 -b 512 -ub 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UltraQwen-35B-A3B-JA-Creative-Compact | 47,46B totales (podado y cuantizado) | 65.536 | Perplejidad 15,72 (general), 14,94 (diálogo) | Apache 2.0 | GGUF y safetensors en HF |
| UltraQwen-35B-A3B-JA-Creative (Lite) | No disponible en detalle | No disponible | Perplejidad 14,97 (general), 13,50 (diálogo) | Apache 2.0 | Variante previa del mismo autor |
| Qwen/Qwen4-35B-A3B | No disponible en detalle | No disponible | No disponible | No disponible | Modelo base en HF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El podado de expertos se realizó con 4.096 tokens de japonés y código; en otros dominios o idiomas pueden faltar expertos relevantes y degradarse el rendimiento.
- El autor advierte de posibles expresiones sexuales o violentas, errores factuales, mezcla de caracteres simplificados y violaciones de instrucciones de idioma o formato.
- La perplejidad empeora respecto a la variante Lite (de 14,97 a 15,72 en general y de 13,50 a 14,94 en diálogo), por lo que no se recomienda para tareas que requieran alta precisión sin comparar con Lite o Creative.
- La capa MTP se ha eliminado, por lo que no se puede usar decodificación especulativa con `draft-mtp`.
- El formato safetensors es un formato de bloque cuantizado propietario que no se carga directamente con AutoModel de Transformers; requiere el lector específico de UltraQwen v1.
- La aplicación de escritorio, el lector propietario, la corrección de japonés, la ayuda de respuestas y la búsqueda de documentos no están incluidas en la distribución del modelo y no funcionan en el servidor por sí solas.
- El modelo tiene el tag `not-for-all-audiences`, lo que indica contenido potencialmente no apto para todo público.
- El modelo no ha recibido entrenamiento adicional tras el podado y la cuantización; hereda los sesgos y limitaciones de las variantes anteriores.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones de `NOTICE.md`, `NOTICE` y `NOTICE-Heretic.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative-Compact
- Modelo base Creative: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Descarga GGUF: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative-Compact/resolve/main/UltraQwen-Creative-Compact.gguf
- Descarga safetensors: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative-Compact/resolve/main/UltraQwen-Creative-Compact.safetensors
