# zenlm/zen7-35b-a3b

## Resumen

Zen 7 Base 35B-A3B (BF16) es un checkpoint de mezcla de expertos (MoE) de la familia Zen 7, desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. Se presenta como el checkpoint canónico en precisión de 16 bits (BF16) de la familia, pensado para ajuste fino primario, investigación y cuantización descendente desde cero. El modelo se construye sobre el modelo base Qwen/Qwen4-35B-A3B y está orientado a tareas de generación de texto, razonamiento, código agéntico e integración con protocolos MCP.

La arquitectura es una MoE híbrida de 40 capas con 256 expertos enrutados y 8 activos por token, con una longitud máxima de contexto declarada de 1.048.576 posiciones en el `config.json`. El repositorio de pesos ocupa 159,1 GB y los metadatos del Hub reportan 56.823.261.843 parámetros totales, aunque la model card declara 35B totales y 3B activos por token; esta discrepancia se documenta tal cual, sin resolverla.

Su relevancia actual radica en la combinación de licencia Apache-2.0, pesos abiertos en BF16 verificables con SHA256SUMS, soporte multilingüe (inglés, chino y multilingüe) y ediciones cuantizadas publicadas aparte (NVFP4, MLX 4-bit y GGUF ternario) para despliegues que no pueden cargar el checkpoint BF16 completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parámetros totales | 56.823.261.843 según metadatos del Hub; 35B declarados en la model card (dato discrepante) |
| Parámetros activos | 3B por token (según la model card) |
| Longitud de contexto | 1.048.576 posiciones máximas (`config.json`) |
| Tipos de cuantización | BF16 nativo; ediciones separadas NVFP4, MLX 4-bit y GGUF ternario |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (1.466 tensores en 33 shards, 113.646.722.552 bytes) + pesos de recurrencia complementarios (`extras/zen7_loop_weights.safetensors`, 24.549.824 bytes) |

## Arquitectura y entrenamiento

Zen 7 Base 35B-A3B emplea una arquitectura MoE híbrida con 40 capas, 256 expertos enrutados de los cuales 8 se activan por token, y un máximo de 1.048.576 posiciones de contexto. La configuración incluye el campo `ple_layer_ids = [2]` y un archivo complementario de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`), lo que indica un componente recurrente o de bucle adicional al bloque transformador estándar. Los pesos principales se distribuyen en 1.466 tensores repartidos en 33 shards de safetensors, más el archivo complementario, sumando 113.671.272.376 bytes en 34 archivos verificados mediante SHA256SUMS.

El modelo deriva del checkpoint base Qwen/Qwen4-35B-A3B. La model card no documenta número de tokens de entrenamiento, composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Como material de diagnóstico y validación, el autor enlaza benchmarks propios (HIP-0311 SEI v1.0 y RSI Bench), un explorador de diagnósticos denominado Satori Witness Explorer con diagnósticos de Cl(4,1) y Cayley-Dickson, y demostraciones formales verificadas por máquina; ninguno de esos resultados se reproduce numéricamente en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento y codificación agéntica (etiquetas de la model card: `agentic-coding`).
- Integración con MCP (Model Context Protocol), según las etiquetas del repositorio.
- Soporte de entrada de imagen y texto (`image-text-to-text` en las etiquetas del Hub), lo que implica capacidad multimodal de entrada; el detalle de resolución o codificador visual no está disponible.
- Compatibilidad con capacitores de endpoints (`endpoints_compatible`).
- Capacidad descrita en la model card como "freehand" (etiqueta del autor, sin definición técnica disponible).
- No se documenta de forma explícita soporte de tool calling, function calling, modo de razonamiento extendido ni audio; se consideran no disponibles.

## Casos de uso

- Asistencia de programación agéntica en IDE: el modelo está etiquetado como `agentic-coding` y soporta MCP, por lo que puede integrarse como backend de un agente que edita archivos, ejecuta comandos y planifica pasos múltiples en un bucle de herramienta.
- Atención al cliente multilingüe: con 1.048.576 posiciones de contexto y soporte de inglés, chino y multilingüe, permite mantener historiales muy largos y documentos de referencia completos dentro de la misma ventana sin truncar.
- Análisis de documentos extensos con imagen y texto: la etiqueta `image-text-to-text` habilita flujos de extracción de información de PDF escaneados o capturas junto con texto, útil en revisión documental y compliance.
- Base para ajuste fino específico de dominio: al ser el checkpoint BF16 canónico de la familia, es el punto de partida recomendado por el autor para fine-tuning y posterior cuantización a NVFP4, MLX 4-bit o GGUF según el destino de despliegue.
- Despliegue en estaciones Apple Silicon: la edición MLX 4-bit publicada aparte permite ejecutar el modelo en hardware Apple con cuantización de 4 bits, caso en el que el BF16 completo no sería viable.
- Despliegue en GPU con VRAM limitada: la edición NVFP4 y la GGUF ternaria permiten servir el modelo en entornos donde los 159,1 GB del repositorio BF16 no caben, manteniendo el mismo tokenizador y arquitectura.
- Investigación y reproducibilidad: los pesos se acompañan de SHA256SUMS y de un procedimiento de descarga con revisión fijada, lo que facilita auditorías y reproducción de experimentos en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a zenlm.io/benchmarks para HIP-0311 SEI v1.0 y RSI Bench, pero no incluye cifras en el repositorio ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos principales suman 113.646.722.552 bytes (unos 105,8 GiB) más 24.549.824 bytes de pesos de recurrencia; con activaciones y caché KV para contexto largo, el requisito supera ampliamente una GPU de 80 GB, por lo que el BF16 completo exige múltiples aceleradores o carga por offload.
- Para contexto de 1.048.576 posiciones, la caché KV escala linealmente con la longitud y con el número de capas y cabezas; no se dispone de valores concretos de memoria por token.
- GPU recomendadas: no disponibles de forma explícita en la información proporcionada; por tamaño de pesos, el BF16 requiere agregados multi-GPU de clase数据中心 (por ejemplo, varios A100/H100 de 80 GB) o soluciones de offload a CPU/NVMe.
- Consumer GPU: el BF16 no cabe en RTX 4090 (24 GB). Las ediciones cuantizadas (NVFP4, MLX 4-bit, GGUF ternario) están publicadas precisamente para reducir el espacio; no se especifican requisitos exactos de VRAM para cada una.
- Opciones de despliegue: Hanzo Engine (`hanzo-engine serve -m zenlm/zen7-35b-a3b --port 36900`) y vLLM (`vllm serve zenlm/zen7-35b-a3b --dtype bfloat16 --trust-remote-code`). El soporte en llama.cpp, Ollama o TGI no se documenta para el checkpoint BF16; la edición GGUF ternaria se distribuye como repositorio separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zenlm/zen7-35b-a3b | 56.823.261.843 según Hub / 3B activos según model card (35B declarados) | 1.048.576 | Apache-2.0 | Hugging Face, BF16 + ediciones NVFP4, MLX 4-bit y GGUF | Derivado de Qwen/Qwen4-35B-A3B; etiquetas `agentic-coding`, `mcp`, `image-text-to-text` |
| Qwen/Qwen4-35B-A3B | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face (referenciado como modelo base) | Es el checkpoint base del que deriva Zen 7 |
| zenlm/zen7-35b-a3b-nvfp4 | No disponible | No disponible | Apache-2.0 (según la familia) | Hugging Face | Edición cuantizada NVFP4 para serving |
| zenlm/zen7-35b-a3b-mlx-4bit | No disponible | No disponible | Apache-2.0 (según la familia) | Hugging Face | Edición MLX 4-bit para Apple Silicon |
| zenlm/zen7-mini-35b-a3b-GGUF | No disponible | No disponible | Apache-2.0 (según la familia) | Hugging Face | Edición GGUF ternaria |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoría, ya que los benchmarks no están publicados en la información disponible.

## Limitaciones y advertencias

- Discrepancia entre los parámetros reportados por el Hub (56.823.261.843) y los declarados en la model card (35B totales, 3B activos); conviene verificar el conteo real antes de dimensionar hardware.
- La model card no detalla el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación.
- No hay resultados de benchmarks numéricos publicados en el repositorio; las referencias a zenlm.io/benchmarks y al Satori Witness Explorer no permiten comparación directa sin consultar esos sitios.
- Los idiomas documentados son inglés, chino y "multilingüe" sin listado cerrado; el rendimiento en castellano no está verificado.
- El contexto máximo de 1.048.576 posiciones es el valor de `config.json`; no se documenta si el modelo mantiene calidad en toda esa ventana ni el coste de memoria asociado.
- El repositorio BF16 ocupa 159,1 GB en total, lo que impide su carga en GPU de consumo y en muchos entornos de servidor de una sola tarjeta.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones de terceros recogidas en NOTICE, incluida la derivación de Qwen/Qwen4-35B-A3B.
- Se recomienda fijar una revisión concreta (`--revision <full-commit-sha>`) y verificar SHA256SUMS para evitar cambios silenciosos en el repositorio.
- Algunas capacidades están indicadas solo por etiquetas (`freehand`, `mcp`, `endpoints_compatible`) sin definición técnica en la model card; no deben asumirse como garantizadas en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b
- Edición NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edición MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edición GGUF ternaria: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks (HIP-0311 SEI v1.0 y RSI Bench): https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Demostraciones formales: https://proofs.hanzo.ai
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/SHA256SUMS
- Sitio Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
