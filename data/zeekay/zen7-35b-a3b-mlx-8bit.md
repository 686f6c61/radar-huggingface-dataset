# zeekay/zen7-35b-a3b-mlx-8bit

## Resumen
Zen 7 Base 35B-A3B · MLX 8-bit es un empaquetado en 8 bits pensado para Apple Silicon de un modelo MoE híbrido de 35B de parámetros totales y 3B activos por token. Lo publica zeekay (Zach Kelling) como edición personal de investigación derivada del repositorio canónico `zenlm/zen7-35b-a3b-mlx-8bit`, del que este es un fine-tune según los metadatos de Hugging Face. Los créditos apuntan a Zen LM, Hanzo AI y Zoo Labs Foundation.

El modelo está orientado a generación de texto conversacional, código agéntico y uso mediante MCP (Model Context Protocol), con soporte declarado de inglés, chino y multilingüe. Su interés práctico radica en que ofrece un MoE de 40 capas con ventana configurada de 1.048.576 posiciones en un formato MLX 8-bit que puede ejecutarse en hardware de Apple con memoria unificada, aunque el autor no acompaña ningún informe de benchmarks del paquete.

El repositorio ocupa 59,1 GB y contiene 13 ficheros verificables mediante SHA256SUMS. La model card detalla la configuración y el procedimiento de verificación de ficheros, pero no publica métricas de rendimiento ni resultados comparativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Qwen4 MoE, según tag `qwen4_moe`), 40 capas, 8 expertos enrutados de 256 por token, `ple_layer_ids = [2]` |
| Parámetros totales | 35B en el nombre del modelo (recuento oficial no verificado por el autor) |
| Parámetros activos | 3B (A3B en la nomenclatura) |
| Longitud de contexto | 1.048.576 posiciones configuradas (el límite posicional no garantiza calidad de recuperación en esa longitud) |
| Tipos de cuantización | 8-bit MLX (76 tensores cuantizados actualizados), más 16 tensores BF16 actualizados |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors, 12 shards (59.009.432.378 bytes), índice con 2.271 tensores; pesos de recurrencia adicionales en `extras/zen7_loop_weights.safetensors` (24.549.787 bytes) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de mezcla de expertos (MoE) híbrida de 40 capas. En cada token se enrutan 8 expertos de un total de 256, lo que explica la relación 35B totales / 3B activos. La configuración incluye `ple_layer_ids = [2]`, es decir, una capa de embeddings posicionales a nivel de capa en la posición 2, y un límite de 1.048.576 posiciones en la ventana de contexto. El autor advierte explícitamente que ese límite posicional no demuestra por sí solo una calidad de recuperación real a esa longitud.

El paquete corresponde a la release `v20261218-v2g-enso-v2-hardortho-a085` y se describe como un fork de investigación personal derivado del repositorio canónico `zenlm/zen7-35b-a3b-mlx-8bit`. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card indica que la certificación de formato emparejado (paired-format) permanece sin verificar.

## Capacidades
- Generación de texto y conversación multi-turno con pipeline `text-generation`.
- Programación agéntica: el modelo declara explícitamente orientación a `agentic-coding`.
- Soporte de integración con MCP (Model Context Protocol) por tags del repositorio.
- Capacidades multilingües limitadas a los idiomas declarados (inglés, chino y etiqueta genérica multilingüe).
- Capacidad de funcionamiento en Apple Silicon mediante MLX.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Asistentes de código en local sobre Mac: el modelo encaja en el flujo de MLX en Apple Silicon y puede invocarse desde editores y CLI para completar, explicar y refactorizar código en máquinas sin GPU NVIDIA.
- Agentes de automatización con MCP: los tags `mcp` y `agentic-coding` sugieren integración con herramientas conectadas vía Model Context Protocol, útil para orquestar acciones multi-paso contra servicios locales.
- Procesamiento de documentos extensos en inglés o chino: la configuración admite hasta 1.048.576 posiciones, con la advertencia de que la calidad de recuperación no está verificada a esas longitudes.
- Aplicaciones conversacionales multilingües (español no declarado): funciona bien en pares inglés-chino; para otros idiomas requiere evaluación previa del usuario.
- Prototipado de investigación con arquitecturas MoE: al estar etiquetado como `zeekay-edition` y fork personal, es adecuado para experimentos reproductibles sobre enrutamiento de expertos en entornos de memoria unificada.
- Inferencia con verificación criptográfica de pesos: el repositorio ofrece SHA256SUMS, lo que permite pipelines de despliegue que comprueben integridad de pesos antes de servir el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No benchmark report for this package accompanies the weights."

## Requisitos de hardware
- Inferencia en Apple Silicon: el paquete está en formato MLX 8-bit y ocupa 59,1 GB en disco; se requiere un Mac con memoria unificada suficiente para cargar los 12 shards (por encima de 64 GB de RAM unificada recomendados, si bien la VRAM exacta no está documentada por el autor).
- Compatibilidad con GPU NVIDIA: no aplica directamente, pues los pesos están en MLX y no en formatos GGUF o safetensors estándar para CUDA.
- Opciones de despliegue: librería `mlx` (la única indicada en los metadatos); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: no se han facilitado datos comparativos ni benchmarks que permitan contrastar este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: la model card no los documenta.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad, veracidad o tasas de alucinación.
- Longitud de contexto: la ventana configurada de 1.048.576 posiciones no implica calidad de recuperación demostrada; el autor lo advierte de forma expresa.
- Idiomas: cobertura declarada en inglés, chino y multilingüe genérico; no hay declaración explícita de calidad en español ni de otros idiomas.
- Certificación de formato emparejado: pendiente de verificar según la model card.
- Recuento de parámetros sin verificar: el propio repositorio advierte que el alcance del recuento no está validado.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar NOTICE y las atribuciones asociadas a Zen LM, Hanzo AI y Zoo Labs Foundation.
- Repositorio derivado: al tratarse de un fork personal de investigación, la trazabilidad y el mantenimiento dependen del autor individual.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zeekay/zen7-35b-a3b-mlx-8bit
- Repositorio canónico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/LICENSE
- Attributions: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del autor: https://zeekay.io y https://blog.zeekay.io
