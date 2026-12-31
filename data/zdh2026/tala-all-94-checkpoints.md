# zdh2026/TALA-All-94-Checkpoints

## Resumen

TALA-All-94-Checkpoints es un repositorio de investigación publicado por el usuario zdh2026 que agrupa 94 checkpoints verificados (88 almacenados en este repositorio y 6 en repositorios independientes) de la arquitectura TALA, una variante de atención con bucles (looped attention) que se compara frente a LT-MLA (Low-Rank Tensor Multi-Head Latent Attention). El paquete está orientado a la reproducibilidad científica: incluye revisiones fijadas (pinned revisions), ajustes de inferencia, sumas de comprobación SHA-256, scripts de entrenamiento y evaluación, y un cuaderno de Colab para ejecutar un checkpoint real en CPU.

El repositorio cubre los experimentos no relacionados con escalado del artículo arXiv:2611.39694v2: pares de preentrenamiento de 100B tokens (TALA frente a LT-MLA, 26 capas × 4 bucles), pares de SFT sobre UltraChat (100M posiciones adicionales, evaluados con RULER-13 a 4K), ablaciones de 450M (20B tokens), 36 checkpoints de paso único de 10B y 20B tokens (32 arquitecturas), 20 ablaciones de 3B (span de compartición, profundidad de recursión y compresión de KV) y 24 instantáneas de gates (diagnósticos de 10B).

Su relevancia es metodológica más que de producto: no es un modelo listo para producción, sino un conjunto de referencia para estudiar cómo la atención con bucles y la compartición de spans afectan al modelado de lenguaje y al rendimiento en tareas de contexto largo, con código y pesos abiertos bajo licencia Apache 2.0. El repositorio ocupa 135,1 GB y no registra descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención en bucle (looped attention, TALA) y controles LT-MLA; configuraciones de 12, 18 y 26 capas |
| Parámetros totales | Variable por checkpoint: 152M (ablación de 3B, 12 capas, 2 bucles), 450M (serie de 20B tokens), 1.2B (par de preentrenamiento de 100B tokens, 26 capas × 4 bucles) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma general; las evaluaciones SFT se realizan con RULER-13 a 4K |
| Tipos de cuantización | No disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con archivos de configuración e inferencia por checkpoint) |

## Arquitectura y entrenamiento

TALA es una arquitectura de atención con bucles: en lugar de apilar capas independientes, reutiliza un bloque de capas durante varios bucles (por ejemplo, 26 capas × 4 bucles en el par de 100B tokens), con un span de compartición configurable (B1024 / S256 en la configuración principal) y compresión de KV. El repositorio incluye el control LT-MLA con rango 240 para aislar el efecto de la atención en bucle frente a la atención latente de bajo rango. Las ablaciones de 3B varían el span de compartición, la profundidad de recursión y la compresión de KV; la serie de paso único (10B y 20B tokens) cubre 32 arquitecturas con 18 capas y una sola pasada.

El entrenamiento se documenta en dos fases principales: preentrenamiento sobre 100B tokens (par TALA vs. LT-MLA) y ajuste supervisado (SFT) con 100M posiciones adicionales sobre UltraChat, evaluado con RULER-13 a 4K. También se registran 24 instantáneas de gates en dos condiciones (12 por condición) para seguir el comportamiento de las compuertas a lo largo del entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni datos multimodales; el corpus de preentrenamiento no se detalla.

## Capacidades

- Modelado de lenguaje y generación de texto en inglés (verificado en el cuaderno de CPU con generación greedy y puntuación de frases).
- Evaluación de contexto largo mediante RULER-13 a 4K tras el SFT sobre UltraChat.
- Reproducción de entrenamiento desde el primer paso y verificación de reanudación (`resume_matches: true` en la demo de CPU).
- Diagnóstico de compuertas (gates) y comparación de configuraciones de arquitectura.
- Inferencia en CPU para checkpoints pequeños (152M parámetros, descarga de 606 MB).
- No se documentan tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en mecanismos de atención: comparar TALA frente a LT-MLA en igualdad de presupuesto de tokens (100B) para medir el efecto de la atención en bucle sobre la pérdida de modelado de lenguaje.
- Estudio de contexto largo: usar los pares SFT sobre UltraChat y evaluar con RULER-13 a 4K para analizar cómo la compartición de spans influye en la recuperación de información en ventanas extensas.
- Ablaciones controladas de arquitectura: reproducir las 20 ablaciones de 3B variando span de compartición, profundidad de recursión y compresión de KV para aislar cada factor.
- Análisis de dinámica de entrenamiento: seguir las 24 instantáneas de gates para estudiar la evolución de las compuertas en dos condiciones experimentales.
- Validación de pipelines de entrenamiento: ejecutar el cuaderno de Colab en CPU con el checkpoint de 152M para comprobar carga de pesos, generación greedy, puntuación y reanudación desde el primer paso.
- Docencia y formación: usar el paquete `tala-reproduction-94.zip` y los comandos `tala-models` para reproducir comparativas (por ejemplo, `tala-models compare table24`) con sumas SHA-256 verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a tablas y figuras del artículo (Tablas 2, 3, 5, 6, 15, 16–21 y 24; Figuras 2, 3, 6 y 8) y a evaluaciones RULER-13 a 4K, pero no incluye cifras concretas en el texto proporcionado. Tampoco se ofrecen medidas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el checkpoint de ablación de 152M (12 capas, 2 bucles) ocupa 606 MB en disco y se ejecuta en CPU; el paquete completo del repositorio suma 135,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Los checkpoints de 450M, 1,2B y las series de 10B/20B tokens son candidatos razonables para GPU únicas de gama alta, pero no se documentan requisitos.
- GPU de consumo: no se confirma compatibilidad; la única ruta verificada es CPU para el checkpoint de 152M.
- Opciones de despliegue: scripts propios del repositorio (`tala-models`, `tala_cpu.py`), cuaderno de Colab y entorno Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio temporal: unos 1,9 GB adicionales para la comprobación de entrenamiento en la demo de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TALA (este repositorio) | 152M a 1,2B según checkpoint | Evaluación a 4K (RULER-13) | Atención en bucle con compartición de spans | Apache 2.0 | Pesos y código abiertos, sin registro |
| LT-MLA (control del mismo autor) | 152M a 1,2B según checkpoint | Evaluación a 4K | Atención latente de bajo rango (rango 240 en el par de 100B) | Apache 2.0 | Repositorios independientes del mismo autor |
| Modelos de referencia tipo Transformer denso de 1,2B | ~1,2B | No disponible | Transformer estándar | Variable | No disponible en la información proporcionada |

La comparación con modelos comerciales o de otras familias no está respaldada por datos en la información disponible; el único contraste documentado es TALA frente al control LT-MLA en igualdad de condiciones de entrenamiento.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo afinado para producción: no hay pipeline declarado ni instrucciones de chat.
- Solo inglés; no se documenta soporte multilingüe.
- Ventana de contexto: solo consta la evaluación a 4K tras SFT; no se especifica la longitud máxima nativa.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenido es experimental y carece de garantías de calidad.
- Los 94 checkpoints no son intercambiables: cada uno corresponde a una configuración y un paso concretos; usar la revisión fijada y los ajustes de inferencia indicados.
- El repositorio pesa 135,1 GB; descargar un único checkpoint mediante `tala-models fetch MODEL_ID --download` evita bajar el conjunto completo.
- El paquete de reproducción `tala-reproduction-94.zip` no incluye pesos; la model card recomienda inspeccionar el código antes de instalarlo.
- No hay datos públicos de benchmarks, latencia ni requisitos de GPU en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints
- Artículo: https://arxiv.org/abs/2611.39694v2
- Índice de checkpoints: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/blob/main/INDEX.md
- Ajustes y comparativas: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/blob/main/SETTINGS.md
- Reproducción: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/blob/main/REPRODUCE.md
- CSV de ajustes: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/resolve/main/settings.csv
- Cuaderno de Colab: https://colab.research.google.com/github/ddshif/TALA/blob/main/examples/tala_cpu.ipynb
- Código del cuaderno: https://github.com/ddshif/TALA/blob/main/examples/tala_cpu.ipynb
- Script de demo en CPU: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/resolve/main/tala_cpu.py
- Paquete de reproducción: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/resolve/bc4878583799f7b489bc9dc521d0d8822c16c16f/tala-reproduction-94.zip
- Par de preentrenamiento de 100B tokens: https://huggingface.co/zdh2026/TALA-1.2B-100B/tree/741592cb8b69c2eaf8a0b3fb8dd71d3625a2cf17
- Serie de 450M: https://huggingface.co/zdh2026/TALA-450M-20B/tree/f974dc4e0d629809b512cd53d8767f08c1dcf75a
- Control LT-MLA de 450M: https://huggingface.co/zdh2026/LT-MLA-450M-20B/tree/be5f2fef7f742ec0a0150da2fb480946f084bc69
