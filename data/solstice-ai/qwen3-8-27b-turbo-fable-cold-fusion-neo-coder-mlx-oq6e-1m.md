# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e-1M

## Resumen
Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e-1M es una cuantización de 6 bits en formato MLX (oQ6e, mixed-precision calibrada con importance matrix) del modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, un merge de la familia Qwen 3.8 de 27B orientado a razonamiento, código y agentes. Lo publica Solstice-AI, que añade el escalado YaRN a 1.048.576 tokens y el empaquetado para Apple Silicon; el modelo base y el merge GAIN son obra de DavidAU.

El checkpoint ocupa 23,7 GB en safetensors y declara 27.781.427.952 parámetros, con licencia Apache 2.0 y soporte declarado de inglés y chino. Su propuesta diferencial es doble: por un lado, una ventana de contexto de un millón de tokens mediante YaRN con factor 4.0 sobre una longitud original de 262.144 posiciones; por otro, un perfil "uncensored" derivado de Project Heretic que elimina los vectores de rechazo del alineamiento original.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: cuantizaciones mixtas de alta fidelidad para hardware de consumo, contextos de un millón de tokens en modelos de menos de 30B y variantes sin censura para desarrollo de sistemas y seguridad. No obstante, las cifras de rendimiento que publica la model card proceden del autor y no están verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen 3.8: 75% de capas con atención lineal GDN (Gated Delta Recurrent Network) y 25% con GQA global; cabeza MTP de predicción multi-token |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) mediante YaRN, factor 4.0 sobre 262.144 posiciones originales |
| Tipos de cuantizacion | MLX oQ6e (6 bits mixto, calibrado con importance matrix); la model card menciona además variantes de 4 y 8 bits en las evaluaciones ARC |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repositorio de 23,7 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer híbrido de la familia Qwen 3.8 en el que el 75% de las capas usan atención lineal GDN con complejidad de memoria O(1) y el 25% restante emplea atención global con Grouped-Query Attention. Sobre esa base, DavidAU aplica un merge de pesos denominado GAIN (Guided Activation Interleaved Normalization), que combina checkpoints de razonamiento sin degradación declarada, y después una ablación de alineamiento de Project Heretic que elimina los vectores de rechazo. Solstice-AI añade la cuantización oQ6e calibrada por capas con una importance matrix (oq_imatrix_report.json) y el escalado YaRN a un millón de tokens.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esa información no está disponible en la documentación proporcionada. Sí se documentan dos innovaciones técnicas: la cabeza de predicción multi-token (MTP) con drafting especulativo de doble flujo, que según el autor aporta entre 1,72x y 2,20x de aceleración en Apple Silicon, y el escalado YaRN con beta_fast 32.0 y beta_slow 1.0. La cuantización declara retener el 99,4% de la fidelidad FP16.

## Capacidades
- Generación de texto y razonamiento encadenado (chain of thought) con etiquetas think, según la model card.
- Generación y depuración de código, con orientación explícita a SWE-bench y SWE-bench Pro.
- Razonamiento matemático y abstracto, con resultados declarados en ARC-C y ARC-E.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la model card no detalla la arquitectura de visión.
- Tool calling y function calling para integración en agentes.
- Razonamiento multi-paso y flujos de trabajo de largo horizonte sobre múltiples ficheros.
- Control de ordenador y autonomía en entornos de escritorio y móvil (OSWorld, AndroidWorld según el autor).
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Modo sin censura: ausencia declarada de vectores de rechazo en el alineamiento.
- Contexto largo de hasta un millón de tokens para recuperación y análisis de documentación extensa.

## Casos de uso
- Refactorización de repositorios completos: con un millón de tokens de contexto se puede cargar un árbol de código amplio y varios ficheros relacionados en una sola pasada, lo que permite cambios coherentes entre módulos sin trocear el contexto.
- Agente de ingeniería de software en CI/CD: el soporte de tool calling y su orientación a SWE-bench lo hacen apto para pipelines que abren pull requests, ejecutan tests y aplican correcciones automáticas.
- Análisis de documentación técnica extensa: manuales, especificaciones y normativas de cientos de miles de tokens caben en la ventana, lo que facilita la extracción de requisitos y la comparación entre versiones.
- Desarrollo de herramientas de seguridad ofensiva y análisis de sistemas: la variante Heretic elimina los rechazos, lo que resulta útil en auditorías de seguridad y pruebas de penetración autorizadas donde un modelo alineado bloquea peticiones legítimas.
- Asistente de código local en Mac: con 23,7 GB de pesos cabe en equipos Apple Silicon de 32 a 48 GB de memoria unificada, lo que permite un asistente privado sin conexión mediante MLX-LM o el runtime Anvil.
- Automatización de tareas de escritorio: los resultados declarados en OSWorld y AndroidWorld apuntan a uso en agentes que controlan interfaces gráficas para pruebas de regresión o tareas repetitivas.
- Atención al cliente técnica multi-turno: la ventana larga permite mantener historiales extensos y documentación de producto en el mismo contexto, aunque el soporte multilingüe se limita a inglés y chino.

## Benchmarks y rendimiento
Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se evaluaron, según la card, con el arnés de Claude Code a temperatura 1.0 y top_p 0.95.

| Suite | Enfoque | Modelo | Claude Opus 4.6 Max | Margen declarado |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuración de repositorios completos | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de ordenador | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomía en móvil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones complejas | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multi-fichero de largo horizonte | 70,7% | 68,2% | +2,5% |
| ARC-C | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710-720 | nivel frontera |
| ARC-E | Razonamiento de sentido común | 882 | ~870 | por encima |

No se han publicado resultados independientes de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 23,7 GB para los pesos en oQ6e; el autor indica que funciona en MacBook de 32 a 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) es el objetivo nativo por el formato MLX y los shaders Metal. En CUDA no hay ruta directa sin conversión previa.
- ¿Cabe en GPU de consumo? En Apple Silicon de 32 GB o más, sí. En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) el margen es muy ajustado o insuficiente para el modelo completo más el contexto largo; no hay datos del autor al respecto.
- Opciones de despliegue: MLX-LM y el runtime Anvil (Metal) son las vías documentadas. vLLM, llama.cpp, Ollama y TGI no se mencionan en la model card y requerirían conversión de formato.
- Latencia y throughput: no disponibles de forma absoluta. El autor declara una aceleración de 1,72x a 2,20x gracias a la cabeza MTP en Apple Silicon, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion (este) | 27,78B | 1.048.576 | Apache 2.0 | MLX safetensors | Variante sin censura, cuantización oQ6e, orientada a Apple Silicon |
| Modelo base DavidAU (NM-DAU) | 27,78B (estimado) | 262.144 originales | Apache 2.0 | safetensors | Sin cuantización MLX ni escalado YaRN a 1M |
| Qwen 3.8 27B estándar | no disponible | no disponible | no disponible | no disponible | Referencia de la familia; sin datos verificados en esta información |

No se dispone de datos verificados de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias
- Las cifras de benchmarks proceden del autor y comparan contra Claude Opus 4.6 Max con un arnés propio; no hay validación independiente.
- La ablación de alineamiento (Project Heretic) elimina los rechazos, lo que incrementa el riesgo de contenido dañino, sesgado o ilegal si no se aplican filtros externos.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en contextos de un millón de tokens donde la recuperación puede degradarse.
- El soporte multilingüe declarado se limita a inglés y chino; el rendimiento en castellano no está documentado.
- El formato MLX restringe el despliegue a Apple Silicon; en CUDA o CPU requiere conversión y no hay recetas oficiales.
- El contexto de un millón de tokens se obtiene por extrapolación YaRN, no por entrenamiento nativo; la calidad en el extremo de la ventana puede ser inferior a la de contextos cortos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los merges intermedios deben verificarse por si añaden restricciones adicionales.
- El pipeline declarado es image-text-to-text, pero la model card no detalla el codificador de visión ni sus límites; conviene validar las capacidades multimodales antes de usarlas en producción.
- El repositorio tiene pocas descargas y likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Autor del modelo base: https://huggingface.co/DavidAU
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- Documentación de MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
