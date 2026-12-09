# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M es un checkpoint derivado del modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, empaquetado y cuantizado por Solstice-AI. El modelo original es un merge de pesos de la familia Qwen 3.8 (arquitectura qwen3_5) realizado por DavidAU mediante la técnica GAIN (Guided Activation Interleaved Normalization), sobre el que Solstice-AI aplica cuantización OCP Microscaling MXFP4 y escalado YaRN para extender el contexto hasta 1.048.576 tokens. El checkpoint tiene 26.895.998.464 parámetros reales según safetensors y un repositorio de 19,8 GB.

El modelo se presenta como una alternativa orientada a código, razonamiento agéntico y contextos masivos, con soporte multimodal imagen-texto y cabezas de predicción multi-token (MTP) para decodificación especulativa. La model card declara resultados que superan a Claude Opus 4.6 Max en nueve disciplinas de evaluación, si bien estas cifras proceden exclusivamente del autor y no se han verificado de forma independiente.

Es relevante para desarrolladores que necesitan un modelo abierto con licencia Apache 2.0, contexto de un millón de tokens y capacidad de ejecución en vLLM sobre hardware diverso (AMD ROCm, Intel Gaudi, Tensor Cores), aunque debe tratarse con cautela por la naturaleza no auditada de sus benchmarks y por el carácter "uncensored" del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido qwen3_5: 75% de capas con atención lineal GDN (Gated Delta Recurrent Network) y 25% con GQA global; merge GAIN de pesos |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M), escalado YaRN con factor 4.0 sobre 262.144 tokens originales |
| Tipos de cuantizacion | MXFP4 (OCP Microscaling, bloques de escala de 8 bits sobre valores FP4); también se distribuyen pesos safetensors y GGUF; la model card menciona variantes de 8 bits y compressed-tensors |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (incluye mmproj-BF16.gguf para visión) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de la familia Qwen 3.8: aproximadamente el 75% de las capas emplean atención lineal GDN con complejidad de memoria O(1), mientras que el 25% restante usa atención global con Grouped-Query Attention. Esta combinación busca sostener contextos muy largos sin el coste cuadrático de la atención completa. Sobre el modelo base, DavidAU aplica un merge de pesos mediante GAIN, una técnica de normalización intercalada de activaciones guiadas que, según el autor, fusiona pesos de razonamiento sin degradación. Solstice-AI añade después la cuantización MXFP4 y el escalado YaRN hasta un millón de tokens.

El checkpoint incorpora además cabezas de predicción multi-token (MTP) de doble flujo para decodificación especulativa, con una aceleración declarada de entre 1,72x y 2,20x por paso forward. También se distribuye un proyector multimodal `mmproj-BF16.gguf` para entrada de imagen y vídeo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el ajuste "Heretic" se describe como una ablación de vectores de rechazo, no como un proceso de alineamiento supervisado documentado.

## Capacidades

- Generación de texto y razonamiento de cadena de pensamiento (la model card menciona etiquetas think para el modo de razonamiento).
- Generación y depuración de código, con orientación explícita a SWE-bench, LiveCodeBench y depuración de repositorios completos.
- Razonamiento matemático y científico, con resultados declarados en ARC-Challenge y ARC-Easy.
- Entrada multimodal imagen-texto: comprensión de esquemas arquitectónicos, capturas de interfaz de código y fotogramas de vídeo mediante el proyector mmproj.
- Soporte de tool calling y function calling, implícito en su uso agéntico declarado (OSWorld, AndroidWorld, CoWorkBench).
- Ejecución de agentes multi-paso y flujos de trabajo de horizonte largo sobre múltiples archivos.
- Capacidad multilingüe limitada a inglés y chino según los metadatos.
- Decodificación especulativa mediante cabezas MTP integradas.
- Modo "uncensored": eliminación declarada de vectores de rechazo corporativos.

## Casos de uso

- Refactorización y depuración de repositorios completos: con 1M tokens de contexto puede cargar un árbol de código extenso y razonar sobre dependencias cruzadas, lo que encaja con los resultados declarados en QwenSWEBench (79,0%).
- Agente de ingeniería de software en CI/CD: el soporte de tool calling y MTP permite integrarlo en pipelines que ejecutan pruebas, leen logs y proponen parches con latencia reducida.
- Automatización de control de sistemas operativos: los resultados declarados en OSWorld-Verified (84,3%) y AndroidWorld (81,9%) lo sitúan como candidato para agentes que operan interfaces gráficas.
- Análisis de documentación técnica multimodal: el proyector de visión permite interpretar diagramas de arquitectura, capturas de pantalla y fotogramas de vídeo junto al texto asociado.
- Asistencia a investigación científica: el rendimiento declarado en ARC-Challenge (735) sugiere utilidad en tareas de abstracción científica y razonamiento de sentido común.
- Procesamiento de corpus legales o financieros de gran volumen: la ventana de un millón de tokens evita fragmentar documentos largos y preserva el contexto global.
- Desarrollo en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable en vLLM sobre hardware propio, permite despliegue on-premise sin dependencia de APIs externas.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se evaluaron bajo el arnés de Claude Code con temperature=1.0 y top_p=0.95.

| Suite | Enfoque | Modelo (declarado) | Claude Opus 4.6 Max | Diferencia |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuración de repositorio completo | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de sistema operativo | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomía en SO móvil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones complejas | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multiarchivo de horizonte largo | 70,7% | 68,2% | +2,5% |
| ARC-C | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710–720 | Nivel frontier |
| ARC-E | Razonamiento de sentido común | 882 | ~870 | Superior |

No se han publicado resultados independientes de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en MXFP4: aproximadamente 14–16 GB para los pesos (26,9 mil millones de parámetros a ~4,25 bits efectivos), más overhead de caché KV que crece con el contexto; con 1M tokens la caché KV puede superar con holgura la VRAM de cualquier GPU consumer.
- VRAM estimada en 8 bits: en torno a 27–30 GB, apta para A100 40 GB, H100 o L40S.
- VRAM estimada en BF16: unos 54 GB, requiere A100 80 GB, H100 80 GB o múltiples GPU.
- GPU consumer: el checkpoint MXFP4 puede caber en una RTX 4090 (24 GB) o RTX 5090 con contextos moderados; la ventana completa de 1M tokens no es viable en consumer.
- Despliegue: vLLM es el runtime recomendado por el autor; también se ofrecen pesos GGUF para llama.cpp y Ollama, y el runtime propietario Anvil (TurboQuant) de Solstice-Labs.
- Aceleración MTP declarada: entre 1,72x y 2,20x de speedup por paso forward, sin cifras absolutas de throughput publicadas.
- Compatibilidad declarada con AMD ROCm, Intel Gaudi y Tensor Cores modernos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion (este) | 26,9B | 1M (YaRN) | Apache 2.0 | Cuantización MXFP4, MTP, visión, ajuste uncensored |
| Modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 26,9B (estimado) | 262.144 nativo | Apache 2.0 | Sin cuantización MXFP4 ni extensión YaRN a 1M |
| Claude Opus 4.6 Max | no disponible | no disponible | Propietaria | Referencia cerrada usada por el autor; sin pesos abiertos |
| Qwen3 estándar de tamaño similar | no disponible | no disponible | Apache 2.0 | Alternativa abierta de la misma familia, sin verificación en esta ficha |

No se dispone de datos verificados de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido replicados de forma independiente; las comparaciones con Claude Opus 4.6 Max deben tomarse con escepticismo.
- El ajuste "uncensored" mediante ablación de vectores de rechazo elimina salvaguardas: puede producir contenido sensible y no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de 27B, especialmente en contextos de un millón de tokens donde la recuperación de información puede degradarse.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- La ventana de 1M tokens depende de escalado YaRN con factor 4.0, lo que puede degradar la calidad en posiciones intermedias o en tareas de recuperación precisa.
- El formato MXFP4 requiere runtimes con soporte de microscaling; fuera de vLLM o Anvil puede no haber kernels optimizados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben revisarse por posibles obligaciones adicionales de la familia Qwen.
- El modelo es un merge de pesos y una cuantización posteriores, no un entrenamiento desde cero: los fallos del modelo base se heredan.
- El repositorio tiene 0 likes y 474 descargas, lo que indica adopción muy limitada y escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Runtime Anvil (TurboQuant): https://github.com/Solstice-Labs/anvil
- Perfil del autor original: https://huggingface.co/DavidAU
- Perfil del cuantizador: https://huggingface.co/Solstice-AI
