# zooai/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 Base 35B-A3B · MLX 8-bit es un paquete cuantizado a 8 bits en formato MLX del modelo Zen 7 Base, una arquitectura Mixture of Experts (MoE) desarrollada por Zen LM y Hanzo AI, distribuida en esta edición por Zoo Labs Foundation. El repositorio `zooai/zen7-35b-a3b-mlx-8bit` deriva por fine-tune del modelo canónico `zenlm/zen7-35b-a3b-mlx-8bit` y está orientado a inferencia en Apple Silicon, con etiquetas que apuntan a programación agéntica y MCP.

El modelo combina 40 capas con 256 expertos enrutados, de los que se activan 8 por token, y declara una longitud de contexto de 1.048.576 posiciones. Su licencia Apache-2.0 permite uso comercial y derivados. Es relevante ahora porque ofrece un MoE de gran contexto empaquetado para hardware de consumo de Apple (MLX) y porque su distribución abierta encaja en proyectos de investigación y despliegue federado.

No obstante, el propio autor advierte de que no acompaña ningún informe de benchmarks a estos pesos y de que la certificación de formato emparejado permanece sin verificar, por lo que las evaluaciones de rendimiento deben realizarse de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) híbrido, 40 capas, 8 expertos enrutados de 256 por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B-A3B (denominación del modelo; recuento no verificado) |
| Parametros activos | A3B según nomenclatura (activos no verificados) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el registro de empaquetado cita 76 tensores cuantizados actualizados y 16 tensores BF16 actualizados |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 12 shards de 59.009.432.378 bytes; pesos de recurrencia adicionales en `extras/zen7_loop_weights.safetensors` (24.549.787 bytes) |

## Arquitectura y entrenamiento

El modelo es un MoE híbrido de 40 capas con enrutamiento a 8 expertos de un total de 256 por token. El índice de tensores mapea 2.271 nombres de tensor repartidos en 12 shards de safetensors, y el paquete incluye unos pesos de recurrencia separados (`zen7_loop_weights.safetensors`), lo que sugiere un mecanismo de recurrencia o bucle en la arquitectura. La configuración también declara `ple_layer_ids = [2]`, un identificador de capa específico del diseño híbrido. La ventana de 1.048.576 posiciones se indica en la configuración, pero el autor matiza explícitamente que ese límite posicional por sí solo no garantiza la calidad de recuperación sobre esa longitud.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El registro de empaquetado identifica la versión `v20261218-v2g-enso-v2-hardortho-a085`, y el repositorio es un fine-tune del modelo canónico `zenlm/zen7-35b-a3b-mlx-8bit`. Tampoco se documentan innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno (`pipeline: text-generation`).
- Programación agéntica: la model card etiqueta el paquete como `agentic-coding`.
- Soporte de MCP (Model Context Protocol) según las etiquetas del repositorio.
- Multilingüe, con inglés y chino declarados y categoría `multilingual`.
- Contexto muy largo declarado (1.048.576 posiciones), aunque sin garantía de recuperación publicada.
- No se documentan capacidades de visión, audio ni un modo de razonamiento específico.
- No se confirma soporte explícito de tool calling o function calling más allá de la etiqueta MCP.

## Casos de uso

- Asistentes de programación en local sobre Apple Silicon: el paquete MLX 8-bit permite ejecutar un MoE de 35B-A3B en Mac con memoria unificada, integrándolo en editores o agentes de código mediante MLX.
- Agentes con MCP: al estar etiquetado con MCP, puede conectarse a servidores de herramientas externas para flujos multi-paso de automatización.
- Análisis de repositorios y documentación extensa: la ventana declarada de más de un millón de posiciones permite cargar codebases o corpus largos, aunque la calidad de recuperación debe validarse.
- Investigación federada en `zoo.network`: la edición Zoo Labs está pensada para investigación colectiva y evolución federada del modelo.
- Prototipado multilingüe inglés-chino: útil para aplicaciones bilingües que requieran generación y conversación en ambos idiomas.
- Evaluación comparativa de MoE cuantizados: sirve como referencia para medir el impacto de la cuantización 8-bit MLX frente a BF16 en tareas de código y texto.
- Despliegue en entornos sin GPU NVIDIA: al estar empaquetado para MLX, encaja en estaciones de trabajo Apple donde no hay CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no acompaña ningún informe de benchmarks a estos pesos.

## Requisitos de hardware

- VRAM/memoria estimada de inferencia: no disponible de forma fiable; el tamaño del repo es de 59,1 GB, pero el alcance del recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPUs recomendadas: no disponible; el paquete está orientado a Apple Silicon (MLX), no a GPU NVIDIA.
- Cabe en GPU de consumo: sí en equipos Apple con memoria unificada suficiente para cargar el repo de 59,1 GB más el contexto, según el propio tamaño del paquete; no se especifican modelos concretos de Mac.
- Opciones de despliegue: MLX (librería declarada); no se documenta vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos verificados en la información proporcionada; no se indican modelos alternativos ni métricas de rendimiento propias.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 Base 35B-A3B · MLX 8-bit | 35B-A3B (no verificado) | 1.048.576 | Apache-2.0 | Hugging Face (MLX, Apple Silicon) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin benchmarks publicados: el rendimiento real no está certificado por el autor.
- Certificación de formato emparejado sin verificar, según la model card.
- El límite de contexto de 1.048.576 posiciones no garantiza por sí solo la calidad de recuperación sobre esa longitud.
- Recuento de parámetros sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; aplican las precauciones habituales en modelos generativos.
- Sesgos conocidos: no disponible.
- Idiomas: solo inglés, chino y multilingüe genérico declarados; el soporte real de otros idiomas no está verificado.
- Licencia Apache-2.0: permite uso comercial y derivados con atribución; deben revisarse NOTICE y LICENSE del repositorio canónico.
- Dependencia de MLX y Apple Silicon: no es directamente portable a GPU NVIDIA sin conversión de formato.
- Verificación de integridad: el autor recomienda descargar en directorio limpio y comprobar contra SHA256SUMS.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen7-35b-a3b-mlx-8bit
- Modelo canónico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/LICENSE
- Attributions: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigación: https://zoo.network
- CEO: https://www.linkedin.com/in/antje-worring/
- CTO fundador: https://www.linkedin.com/in/zeekay/
