# zenlm/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 Base 35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation). La ficha que nos ocupa es el paquete cuantizado a 3 bits para Apple Silicon (formato MLX) del modelo base, publicado bajo licencia Apache 2.0. El modelo está orientado a generación de texto, razonamiento y programación agéntica (etiquetas `agentic-coding` y `mcp` en la model card).

La configuración MoE de tipo Qwen4 especifica 40 capas, 8 expertos enrutados por token de un total de 256, `ple_layer_ids = [2]` y una ventana de posiciones de 1.048.576. El paquete MLX asigna 3 bits a 586 módulos indexados y 8 bits a 76, todos con grupos de 64. El índice de tensores mapea 2.271 nombres de tensor en 5 shards (24.487.391.175 bytes), más pesos de recurrencia adicionales (24.549.787 bytes).

El interés actual de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo MoE de 35B de parámetros totales en equipos Apple Silicon con memoria unificada, mediante una distribución en 3 bits optimizada para MLX. La model card advierte explícitamente de que no acompaña ningún informe de benchmarks a estos pesos y de que la correspondencia con el paquete BF16 de referencia no está establecida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (Mixture of Experts, 40 capas, 8 expertos enrutados de 256, `ple_layer_ids = [2]`) |
| Parámetros totales | 35B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | A3B, aproximadamente 3B activos por token (según nomenclatura) |
| Longitud de contexto | 1.048.576 posiciones (límite de posiciones de la configuración Qwen4 MoE) |
| Tipos de cuantización | 3 bits (586 módulos) y 8 bits (76 módulos), grupos de 64 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para MLX (5 shards, 24.487.391.175 bytes) + pesos de recurrencia (24.549.787 bytes); 6 archivos, 24.511.940.962 bytes en total |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de disposición tipo Qwen4 con 40 capas. En cada token se activan 8 expertos de un total de 256 enrutados, lo que sitúa el modelo en la categoría de MoE disperso con ratio de activación bajo (aproximadamente 3B activos sobre 35B totales). El campo `ple_layer_ids = [2]` de la configuración indica la inclusión de Position-Learnable Embeddings en la capa 2, un mecanismo habitual en familias Qwen para proporcionar información de posición adicional. La configuración declara 1.048.576 posiciones de contexto. También se distribuyen pesos de recurrencia separados (`zen7_loop_weights.safetensors`), lo que sugiere un componente recursivo o de reutilización de pesos en el grafo de capas.

No se dispone en la información proporcionada de datos sobre el volumen total de tokens de entrenamiento, la composición del dataset, ni la existencia de fases de ajuste (SFT, RLHF, DPO). La model card señala que esta exportación MLX identifica la release `v20261215-nullspace-v2f-r3`, mientras que el paquete BF16 de referencia identifica `v20261219-v2g-enso-v2-hardortho-a085`, y advierte de que los registros disponibles no establecen que este paquete MLX derive de esa revisión BF16. La "certificación en formatos emparejados" (paired-format certification) figura como no verificada.

## Capacidades

- Generación de texto y conversación multi-turno (`pipeline_tag: text-generation`, `conversational` en los tags).
- Razonamiento y programación agéntica: los tags `agentic-coding` y `mcp` indican soporte para flujos de trabajo con agentes y el Model Context Protocol.
- Soporte multilingüe declarado para inglés y chino, con etiqueta genérica `multilingual`.
- Capacidad de manejar contextos extensos: la configuración admite hasta 1.048.576 posiciones, aunque la propia model card advierte de que ese límite no garantiza la calidad de recuperación sobre tal longitud.
- Ejecución local optimizada para Apple Silicon vía el formato MLX y la cuantización mixta (3 bits / 8 bits).
- Capacidad de tool calling / function calling: no confirmada explícitamente en la model card, aunque la orientación hacia `mcp` y `agentic-coding` sugiere integración con herramientas.
- Modo `thinking`: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en esta ficha (modelo de texto).

## Casos de uso

- **Copiloto de programación local en macOS**: el modelo puede ejecutarse completamente en local sobre Apple Silicon gracias al formato MLX y la cuantización 3 bits, ofreciendo asistencia de código sin enviar datos a la nube, lo que es adecuado para repositorios sensibles o entornos con requisitos de privacidad.
- **Agentes basados en MCP**: los tags `mcp` y `agentic-coding` indican que el modelo está pensado para orquestar herramientas externas mediante el Model Context Protocol; puede usarse como motor de decisión en un agente que invoque funciones y encadene llamadas.
- **Análisis de documentos largos en chino e inglés**: la ventana declarada de 1.048.576 posiciones permite introducir libros, contratos o bases de código completas; se recomienda validar empíricamente la degradación de calidad en contextos cercanos al límite.
- **Asistente de desarrollo integrado en CI/CD**: con soporte de razonamiento de varios pasos, puede revisar pull requests, resumir cambios o generar pruebas, integrándose en pipelines como paso previo al merge.
- **Chat multilingüe angloparlante/sinohablante**: el soporte declarado de inglés y chino encaja en aplicaciones de soporte o atención al cliente en mercados bilingües, aprovechando la ventana de contexto larga para conservar el historial de conversación.
- **Investigación sobre cuantización MoE**: este paquete de 3 bits / 8 bits con grupos de 64 es un caso útil para estudiar el impacto de cuantización mixta en modelos con 256 expertos, comparando calidad frente al paquete BF16.
- **Prototipado offline de agentes**: al poder ejecutarse en un MacBook sin conexión, es útil para desarrollar y depurar prompts de agentes en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No benchmark report for this package accompanies the weights".

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: la model card advierte de que no se debe inferir el tamaño de pesos ni la VRAM del recuento de parámetros sin verificar. El repositorio declara 24.511.940.962 bytes (~22,8 GiB) en 6 archivos para los pesos cuantizados; a ello deben sumarse la memoria de activación (KV cache) que depende del contexto elegido. Como referencia, el contexto máximo de 1.048.576 posiciones exigiría una cantidad de KV cache muy elevada.
- **Hardware recomendado**: equipos Apple Silicon con memoria unificada suficiente para almacenar ~23 GiB de pesos más overhead. Un Mac Studio o MacBook Pro con 32 GiB podría ser el mínimo práctico; 64 GiB o más son recomendables para contextos largos y margen de operación.
- **GPU recomendadas**: este paquete está específicamente orientado a Apple Silicon con MLX. Para GPUs NVIDIA (A100, H100, RTX 4090), sería más apropiado el paquete BF16 u otras cuantizaciones compatibles con vLLM/llama.cpp, no disponibles en la información proporcionada.
- **Despliegue**: la librería declarada es `mlx`. No se menciona soporte para vLLM, Ollama o TGI en esta ficha. La descarga y verificación se indica mediante `hf download` y comprobación de SHA256SUMS.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Zen 7 Base 35B-A3B (MLX 3-bit) | 35B totales / ~3B activos | 1.048.576 | Apache 2.0 | MLX + safetensors | Sin benchmarks publicados |
| Zen 7 Base 35B-A3B (BF16) | 35B totales / ~3B activos | No disponible en esta ficha | Apache 2.0 | BF16 | Sin benchmarks publicados |
| Alternativas MoE open source | No disponible | No disponible | — | — | — |

No se dispone en la información proporcionada de resultados comparativos frente a modelos similares (por ejemplo, otros MoE de 30–40B con activación ~3B) que permitan una tabla cuantitativa. La comparativa queda limitada al propio modelo en sus variantes BF16 y cuantizada.

## Limitaciones y advertencias

- **Sin benchmarks**: la model card indica explícitamente que no acompaña ningún informe de benchmarks; no es posible valorar calidad frente a otros modelos sin evaluación propia.
- **Correspondencia no verificada**: la release de este paquete MLX (`v20261215-nullspace-v2f-r3`) no coincide con la del paquete BF16 (`v20261219-v2g-enso-v2-hardortho-a085`), y los registros disponibles no establecen que este MLX derive de esa revisión. La "paired-format certification" figura como no verificada.
- **Contexto vs. recuperación**: la ventana de 1.048.576 posiciones es un límite de posición, no una garantía de calidad; la model card advierte que el límite por sí solo no establece la calidad de recuperación en esa longitud.
- **Riesgo de alucinación**: como todo LLM de gran tamaño, no se descarta; sin datos de evaluación no se puede cuantificar.
- **Idiomas**: soporte declarado de inglés y chino; el rendimiento en castellano u otros idiomas no está documentado.
- **Licencia Apache 2.0**: permite uso comercial con atribuciones; consultar NOTICE incluido en el repositorio.
- **Verificación de integridad**: se recomienda comprobar SHA256SUMS tras la descarga para garantizar la integridad de los 6 archivos (24.511.940.962 bytes).
- **Recuento de parámetros sin verificar**: la model card advierte de que el recuento no está verificado y de que no debe inferirse el tamaño de pesos ni VRAM a partir de él.
- **Dependencia de hardware específico**: este paquete MLX está orientado a Apple Silicon; su uso en otras plataformas no está respaldado por la librería declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Paquete BF16 de referencia: https://huggingface.co/zenlm/zen7-35b-a3b
- Manifest de empaquetado: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/blob/main/zen7_mlx_manifest.json
- Índice de tensores: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/blob/main/model.safetensors.index.json
- Configuración: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/blob/main/config.json
- Pesos de recurrencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/blob/main/extras/zen7_loop_weights.safetensors
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
