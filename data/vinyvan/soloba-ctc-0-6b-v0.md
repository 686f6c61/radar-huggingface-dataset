# VinyVan/soloba-ctc-0.6b-v0

## Resumen

`soloba-ctc-0.6b-v0` es un modelo de reconocimiento automático del habla (ASR) para bambara (`bm`), una lengua mandé hablada principalmente en Mali. Lo publica el usuario VinyVan en Hugging Face como parte de la serie Soloba-CTC-600M y se basa en un ajuste fino del modelo `nvidia/parakeet-ctc-0.6b`, desarrollado originalmente por NVIDIA.

El modelo emplea una arquitectura FastConformer con decodificador convolucional y pérdida CTC, con una longitud de contexto de tan solo 0,6B de parámetros. Se ha entrenado con el toolkit NVIDIA NeMo sobre los corpus `RobotsMali/kunkado` (subconjunto semi-etiquetado de unas 120 horas de habla bambara anotada automáticamente) y `RobotsMali/bam-asr-early`.

Su relevancia radica en que las herramientas ASR open source para lenguas africanas de bajos recursos son escasas y este modelo representa un esfuerzo de investigación en curso para cubrir el bambara, con métricas públicas de WER y CER en dos conjuntos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decoder convolucional con CTC |
| Parametros totales | 0,6B (600 millones aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio mono a 16 kHz; ventana no especificada) |
| Tipos de cuantizacion | No disponible (pesos en precision de entrenamiento) |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch / NeMo (`.nemo`), repositorio de 2,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder **FastConformer** (versión optimizada de Conformer con downsampling convolucional depthwise-separable de factor 8x) acoplado a un decodificador convolucional entrenado con pérdida CTC. El modelo se ajustó fino desde `nvidia/parakeet-ctc-0.6b` usando NVIDIA NeMo durante **183.086 pasos**, con tokenizador entrenado sobre las transcripciones del conjunto de entrenamiento de `RobotsMali/bam-asr-early` mediante el script `process_asr_text_tokenizer.py` de NeMo.

Los datos de ajuste son `RobotsMali/kunkado` (subconjunto semi-etiquetado, unas 120 horas de audio bambara con anotación automática) y `RobotsMali/bam-asr-early`. El modelo acepta audio mono en wav a 16 kHz y produce una hipótesis de texto plano; no genera puntuación ni mayúsculas de forma consistente, y no emite etiquetas de eventos acústicos presentes en Kunkado. El código de ajuste está publicado en el repositorio `RobotsMali-AI/bambara-asr`.

## Capacidades

- Reconocimiento automático del habla en bambara (`bm`).
- Transcripción de audio mono (wav) con remuestreo interno a 16 kHz.
- Decodificación CTC greedy (el modelo no incorpora corrección de puntuación ni mayúsculas estables).
- Manejo de habla con eventos acústicos anotados automáticamente en el dataset de entrenamiento (semi-supervisado), aunque no emite etiquetas para los mismos.
- No incluye tool calling, capacidades de agente, visión ni audio multimodal; es un ASR puro.

## Casos de uso

- **Transcripción de entrevistas y notas de campo en bambara**: el modelo procesa audio mono a 16 kHz y devuelve texto plano, útil para digitalizar entrevistas etnográficas o encuestas orales en Mali sin necesidad de ASR propietario.
- **Subtitleado automático de material audiovisual en bambara**: integrado en un pipeline que extrae audio, lo remuestrea a 16 kHz y llama al modelo, se pueden generar subtítulos aproximados para vídeos educativos o informativos en bambara.
- **Asistentes de voz para servicios públicos**: como base para prototipos de atención ciudadana en bambara (por ejemplo, buzones telefónicos), aceptando audio de usuario y derivando a un pipeline de traducción o clasificación posterior.
- **Generación de corpora para investigación lingüística**: permite transcribir grandes volúmenes de audio para construir datos adicionales de entrenamiento, aprovechando su coste bajo (0,6B parámetros) frente a modelos comerciales.
- **Evaluación de sistemas ASR para lenguas de bajos recursos**: sirve como línea base abierta con métricas públicas (WER y CER) para comparar con nuevos modelos en `RobotsMali/bam-asr-early` y `RobotsMali/nyana-eval`.
- **Integración en aplicaciones móviles offline**: al ser un modelo de 0,6B parámetros, puede ejecutarse en hardware modesto o en servidores locales, útil para despliegues sin conectividad fiable en zonas rurales.
- **Transcripción de llamadas y grabaciones de campo en entornos de desarrollo**: por su licencia CC-BY-4.0 y su base NeMo, se puede desplegar en clústeres internos con vLLM/Nemo para experimentar con ajuste fino adicional.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Benchmark | Decodificacion | WER (%) | CER (%) |
|---|---|---|---|
| Bam ASR Early (test, `RobotsMali/bam-asr-early`, language=bm) | CTC | 35,1769 | 19,2897 |
| Nyana Eval (test, `RobotsMali/nyana-eval`, language=bm) | CTC | 43,36 | 26,72 |

No se han publicado resultados de benchmarks en la información disponible para otras tareas o comparativas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: del orden de 1,5–3 GB en precisión de entrenamiento (fp32/fp16) para un modelo de 0,6B, sin contar buffers de audio; no hay datos de cuantizaciónes publicados.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM (T4, L4, A100, H100); funciona en GPU de consumo como RTX 3060, RTX 4090.
- **Cabe en consumer GPU**: sí, en RTX 3060/3070/4090 y equivalentes con 6 GB o más.
- **Opciones de despliegue**: NVIDIA NeMo (`nemo-toolkit['asr']`) es el camino oficial; no se ha publicado soporte de llama.cpp, Ollama, vLLM o TGI para este checkpoint.
- **Latencia y throughput**: no disponibles en la documentación del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `VinyVan/soloba-ctc-0.6b-v0` | 0,6B | No disponible | CC-BY-4.0 | Hugging Face (NeMo) |
| `nvidia/parakeet-ctc-0.6b` (base) | 0,6B | No disponible | No especificada en la información disponible | Hugging Face |
| Otros ASR para lenguas africanas de bajos recursos | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo en **investigación en curso**: el autor advierte de que no generaliza bien en todas las condiciones de habla y dialectos.
- WER y CER altos (35–43% WER en las evaluaciones publicadas) que limitan su uso en producción sin revisión humana.
- No produce puntuación ni mayúsculas de forma consistente.
- No emite etiquetas de eventos acústicos pese a que el dataset de ajuste las contiene.
- Limitado al bambara (`bm`); no cubre otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar términos del modelo base `nvidia/parakeet-ctc-0.6b` que no aparecen en la información disponible.
- Al ser un modelo ASR puro, no tiene tool calling, ni razonamiento multi-paso, ni capacidades multimodales; no debe esperarse de él ninguna de esas funciones.
- Riesgo de alucinación en transcripciones de audio ruidoso o fuera de dominio, dada la naturaleza probabilística del CTC.

## Enlaces

- Hugging Face: https://huggingface.co/VinyVan/soloba-ctc-0.6b-v0
- Modelo base: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- Dataset de ajuste: https://huggingface.co/datasets/RobotsMali/kunkado
- Dataset de ajuste: https://huggingface.co/datasets/RobotsMali/bam-asr-early
- Dataset de evaluacion: https://huggingface.co/datasets/RobotsMali/nyana-eval
- Repositorio de codigo de ajuste: https://github.com/RobotsMali-AI/bambara-asr
- Toolkit NeMo: https://github.com/NVIDIA/NeMo
- Documentacion FastConformer: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
