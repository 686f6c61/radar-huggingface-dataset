# zooai/zen7-35b-a3b

## Resumen

Zen 7 Base 35B-A3B (BF16) es un punto de control de tipo Mixture-of-Experts (MoE) de la familia Zen 7, publicado por zooai como edición Zoo Labs Foundation derivada del modelo maestro `zenlm/zen7-35b-a3b` (finetune del mismo). El modelo combina 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que permite servir una capacidad de nivel 35B con el coste computacional de inferencia de un 3B activo en cada paso.

Se distribuye en precisión 16-bit BF16 y está pensado explícitamente como checkpoint canónico para fine-tuning primario, investigación y cuantización downstream (no como versión optimizada para producción). Su contexto declarado alcanza 1.048.576 posiciones según la configuración, lo que lo sitúa en la categoría de contexto largo extremo junto a una arquitectura híbrida MoE con 40 capas, 256 expertos enrutados y 8 activos por token.

Es relevante ahora porque la licencia Apache 2.0 y la disponibilidad de ediciones cuantizadas hermanas (NVFP4, MLX 4-bit y GGUF ternario) facilitan tanto la experimentación abierta como el despliegue en hardware muy distinto, desde GPU de centro de datos hasta equipos Apple Silicon y entornos de baja huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE, 40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 56.823.261.843 segun metadatos del Hub; la model card declara 35B totales (3B activos) |
| Parametros activos | 3.000 millones aprox. por token (declarado en la model card) |
| Longitud de contexto | 1.048.576 posiciones maximas en `config.json` |
| Tipos de cuantizacion | BF16 (checkpoint principal); ediciones hermanas NVFP4, MLX 4-bit y GGUF ternario |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.466 tensores en 33 shards, 113.646.722.552 bytes; mas pesos de recurrencia en `extras/zen7_loop_weights.safetensors`, 24.549.824 bytes) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida de tipo Mixture-of-Experts con 40 capas y 256 expertos enrutados, de los cuales se activan 8 por token. Incluye una capa identificada como `ple_layer_ids = [2]` y un fichero complementario de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`), lo que sugiere mecanismos de bucle o recurrencia sobre la pila de capas. La longitud máxima de posiciones declarada en la configuración es de 1.048.576 tokens.

El repositorio aloja 1.466 tensores repartidos en 33 shards de safetensors, con un total verificado de 113.671.272.376 bytes entre pesos principales y pesos complementarios, e incluye un fichero `SHA256SUMS` para fijar la integridad de una revisión concreta. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otras optimizaciones por preferencias. Tampoco documenta la técnica de entrenamiento del enrutador ni el régimen de precisión durante el preentrenamiento: esa información es **no disponible**.

## Capacidades

- Generación de texto y conversación multi-turno (`pipeline_tag: text-generation`, tags `conversational` y `text-generation`).
- Codificación asistida por agentes (`agentic-coding`), orientada a flujos de trabajo de programación automática.
- Soporte de Model Context Protocol (MCP), lo que permite conectar el modelo a herramientas y fuentes de contexto externas.
- Compatibilidad con endpoints (`endpoints_compatible`), es decir, puede exponerse tras interfaces de inferencia estándar.
- Capacidad multimodal de entrada según el tag `image-text-to-text` de la ficha del Hub (la model card no desarrolla detalles de la torre de visión).
- Multilingüe limitado a inglés y chino según los metadatos; el resto de lenguas figura como `multilingual` sin listado explícito.
- Compatibilidad con decodificación recurrente mediante los pesos complementarios de bucle.
- Capacidad de fine-tuning posterior y cuantización, al ser un checkpoint BF16 canónico.
- No se documenta modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Fine-tuning primario de dominio: al ser el checkpoint BF16 canónico con licencia Apache 2.0, se usa como punto de partida para adaptar el modelo a un dominio vertical (legal, médico, financiero) con LoRA o ajuste completo antes de distribuir ediciones cuantizadas.
- Codificación en pipelines agénticos: los tags `agentic-coding` y `mcp` lo orientan a agentes que editan repositorios y llaman a herramientas vía MCP; los 3B activos por token mantienen el coste de generación acotado frente a un denso de 35B.
- Procesamiento de documentos largos: el contexto declarado de 1.048.576 posiciones permite cargar manuales técnicos, expedientes o corpus largos en una sola pasada sin troceado agresivo.
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con historial largo, gestionadas mediante endpoints compatibles con el stack estándar de inferencia.
- Cuantización y despliegue en hardware diverso: a partir de este BF16 se generan o comparan ediciones NVFP4 para centros de datos, MLX 4-bit para Apple Silicon y GGUF ternario para entornos de baja memoria.
- Investigación en arquitecturas MoE híbridas: la combinación de 256 expertos, capa PLE y pesos de recurrencia complementarios permite estudiar enrutamiento y bucles de capas de forma reproducible, con integridad verificable mediante SHA256SUMS.
- Auditoría y reproducibilidad: con `--revision <full-commit-sha>` y `SHA256SUMS` se puede fijar una instantánea exacta para experimentos que deban ser reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), `zenlm.io/witness` y `proofs.hanzo.ai` como fuentes de métricas, diagnósticos y pruebas formales, pero los valores numéricos no aparecen en la ficha proporcionada. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint pesa 113,67 GB entre pesos principales y complementarios, por lo que la inferencia en BF16 requiere aproximadamente 114 GB o más de memoria de acelerador, contando espacio para el contexto KV.
- GPU recomendadas para BF16: nodos con GPU de 80 GB o más (H100, H200, A100 80 GB) en configuraciones multi-GPU o tensor-parallel, dado el tamaño del shardado (33 shards).
- Ediciones cuantizadas para consumidores: la model card remite a NVFP4 (servidores NVIDIA con soporte FP4), MLX 4-bit (Apple Silicon) y GGUF ternario; el detalle de tamaño en disco de estas ediciones es no disponible en la información proporcionada.
- Despliegue: se documentan `hanzo-engine serve -m zooai/zen7-35b-a3b --port 36900` (Hanzo Engine) y `vllm serve zooai/zen7-35b-a3b --dtype bfloat16 --trust-remote-code` (vLLM); no se mencionan llama.cpp, Ollama ni TGI para esta edición BF16 concreta.
- Latencia y throughput estimados: no disponibles; no se publican cifras de tokens por segundo ni de latencia por petición.
- Almacenamiento: el repositorio ocupa 113,7 GB, por lo que conviene planificar disco en consecuencia antes de descargar la instantánea completa.

## Comparativa con modelos similares

La información disponible no incluye modelos comparables de la misma categoría (MoE de ~35B totales con ~3B activos). Se identifican las ediciones hermanas de la misma familia, que comparten arquitectura y difieren en cuantización:

| Modelo | Arquitectura | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| zooai/zen7-35b-a3b | Hybrid MoE BF16 | 35B / 3B (35.682.326.184 más pesos de bucle) | 1.048.576 | Apache 2.0 | Checkpoint canónico para fine-tuning |
| zenlm/zen7-35b-a3b-nvfp4 | Hybrid MoE NVFP4 | 35B / 3B (misma familia) | 1.048.576 | no disponible en la información proporcionada | Edición de servicio en FP4 |
| zenlm/zen7-35b-a3b-mlx-4bit | Hybrid MoE MLX 4-bit | 35B / 3B (misma familia) | 1.048.576 | no disponible en la información proporcionada | Orientada a Apple Silicon |
| zenlm/zen7-mini-35b-a3b-GGUF | Hybrid MoE GGUF ternario | 35B / 3B (misma familia) | 1.048.576 | no disponible en la información proporcionada | Orientada a baja huella de memoria |

Comparación con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- Discrepancia de parámetros: los metadatos del Hub declaran 56.823.261.843 parámetros, la model card declara 35B totales y el recuento de tensores más el tamaño del repositorio apuntan a una cifra intermedia; conviene verificar el tamaño real en memoria antes de dimensionar el hardware.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de tasa de alucinación.
- Idiomas: solo inglés y chino están confirmados; el tag `multilingual` no lista lenguas adicionales, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto largo: declarar 1.048.576 posiciones no implica degradación nula; no se publican resultados de recuperación en agujas largas.
- Capacidad `image-text-to-text` declarada en etiquetas del Hub, pero la model card no describe la torre de visión ni los requisitos para usarla.
- Etiqueta `trust-remote-code` en el comando de vLLM: implica ejecutar código del repositorio, lo que exige revisar la implementación antes de desplegar en producción.
- Pesos de recurrencia en `extras/` son obligatorios para el comportamiento completo; desplegar solo los shards principales puede producir resultados incorrectos.
- Licencia Apache 2.0: permisiva para uso comercial, pero se recomienda revisar el fichero NOTICE por atribuciones a terceros.
- Sin benchmarks numéricos verificables en la ficha: no se recomienda desplegar sin evaluación propia en la tarea objetivo.

## Enlaces

- Hugging Face (edición Zoo): https://huggingface.co/zooai/zen7-35b-a3b
- Modelo base canónico: https://huggingface.co/zenlm/zen7-35b-a3b
- Edición NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edición MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edición GGUF ternario: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Índice de safetensors: https://huggingface.co/zooai/zen7-35b-a3b/blob/main/model.safetensors.index.json
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/LICENSE
- Avisos y atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Diagnósticos Satori Witness: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red federada: https://zoo.network
