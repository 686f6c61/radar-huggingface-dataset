# Riksrevisjonen/nb-whisper-large-mlx-fp32

## Resumen

NB-Whisper Large MLX en float32 es una conversión de formato del modelo `NbAiLab/nb-whisper-large`, un sistema de reconocimiento automático del habla (ASR) especializado en noruego y desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket) dentro del proyecto NoSTram. La conversión a formato MLX la firma Riksrevisjonen (la Oficina del Auditor General de Noruega), que no tiene vínculo con NB AI-Lab, y su objetivo es acelerar la inferencia en hardware Apple Silicon mediante el framework MLX de Apple.

El modelo subyacente es un Whisper large-v3 afinado: un encoder-decoder transformer de 1,55 mil millones de parámetros con `d_model` de 1280, 32 capas de encoder y 32 de decoder, 20 cabezas de atención, FFN de 5120 y 128 bins mel. Trabaja con ventanas de audio de 30 segundos, un contexto de texto de 448 tokens y un vocabulario multilingüe de 51.866 tokens. Fue afinado sobre aproximadamente 66.000 horas de habla noruega procedente de NST, el Parlamento (Stortinget), subtítulos de NRK y audiolibros de NLN.

La relevancia de esta ficha concreta es práctica: permite ejecutar un ASR de calidad estado del arte para noruego en Macs sin depender de CUDA ni de GPUs dedicadas. El checkpoint se distribuye en float32 (12,3 GB de repositorio), lo que exige desactivar la conversión automática a fp16 en las herramientas de inferencia. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), base large-v3 |
| Parametros totales | 1,55 mil millones (1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio de entrada; 448 tokens de texto de salida |
| Tipos de cuantizacion | float32 (esta version); el formato MLX admite otras precisiones, pero no se documentan en la informacion disponible |
| Idiomas soportados | noruego (Bokmål `nb`/`no`, Nynorsk `nn`) e ingles (`en`); vocabulario multilingüe de 51.866 tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (repositorio de 12,3 GB), derivado de safetensors del modelo base |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3 sin modificaciones: encoder-decoder transformer con atención multi-cabeza estándar, 128 bins mel como representación de entrada y una ventana fija de 30 segundos de audio. El decoder genera texto autorregresivamente con un contexto máximo de 448 tokens y un vocabulario multilingüe de 51.866 entradas. No hay innovaciones arquitectónicas propias en esta conversión; el cambio respecto al original es exclusivamente el formato de pesos para MLX.

El entrenamiento procede del modelo base `NbAiLab/nb-whisper-large`, que parte de `openai/whisper-large-v3` y se afina sobre unas 66.000 horas de habla noruega: corpus NST, sesiones del Stortinget, subtítulos de NRK y audiolibros de NLN. La model card no detalla la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el paper asociado (arXiv:2402.01917) es la referencia para esos detalles. Esta conversión no reentrena ni modifica los pesos, solo los serializa en MLX, y el autor de la conversión indica que el proceso se hizo con `mlx-beamwhisper`, cuyo conversor adapta el de `mlx-examples` de Apple.

## Capacidades

- Transcripción de voz a texto en noruego Bokmål, Nynorsk e inglés, con detección automática de idioma si no se especifica.
- Manejo de audio en ventanas de 30 segundos, con segmentación interna para grabaciones más largas.
- Decodificación greedy mediante `mlx-whisper` y decodificación por beam search mediante `mlx-beamwhisper` (por ejemplo, `beam_size=3`), que según la model card mejora la precisión en noruego, especialmente en audio largo.
- Ejecución en Apple Silicon a través del framework MLX, sin necesidad de CUDA.
- Interfaz de línea de comandos y API de Python para integración en pipelines.
- No incluye tool calling, capacidades de agente, visión ni audio más allá de la transcripción; es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y actas administrativas: el modelo procesa audio de hasta 30 segundos por ventana y segmenta grabaciones largas, lo que encaja con la digitalización de reuniones del sector público noruego, ámbito natural de la entidad que publica la conversión.
- Subtitulado de contenido audiovisual en noruego: útil para generar subtítulos de vídeo en Bokmål o Nynorsk, con beam search para reducir errores en pasajes largos y monótonos.
- Archivística y patrimonio documental: la Biblioteca Nacional de Noruega entrenó el modelo base con audiolibros y emisiones de NRK, por lo que es adecuado para transcribir fondos sonoros históricos noruegos.
- Prototipado local en Mac: desarrolladores que trabajan en portátiles Apple pueden probar un ASR de 1,55B parámetros sin GPU dedicada, usando `mlx-whisper` o `mlx-beamwhisper` con `fp16=False`.
- Investigación en lingüística computacional: permite generar transcripciones de corpus orales noruegos para análisis posteriores, con la ventaja de ejecutarse en estaciones de trabajo macOS.
- Accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en entornos noruegos, integrada en aplicaciones nativas de macOS.
- Evaluación comparativa de decodificación: al ofrecer tanto greedy como beam search sobre el mismo checkpoint, sirve para medir la ganancia de precisión del beam search en noruego en un entorno controlado.

## Benchmarks y rendimiento

La model card cita un único dato del modelo base: la tasa de error de palabras (WER) en noruego Bokmål es de 6,6, frente a 10,4 de `whisper-large`. No se publican resultados desglosados por benchmark en la información disponible.

| Metrica | nb-whisper-large | whisper-large |
|---|---|---|
| WER Bokmål | 6,6 | 10,4 |

No se han publicado resultados de benchmarks adicionales (Nynorsk, inglés, CER, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: al estar en float32, los pesos ocupan aproximadamente 6,2 GB (1,55B × 4 bytes), más overhead de activaciones y del decoder; el repositorio completo pesa 12,3 GB, por lo que conviene reservar al menos 8-10 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No está pensado para GPUs NVIDIA ni CUDA.
- Cabe en equipos de consumo: sí, en Macs con 16 GB de memoria unificada o más; en modelos con 8 GB puede ser ajustado y requerir gestión cuidadosa de memoria.
- Despliegue: `mlx-whisper` (decodificación greedy) y `mlx-beamwhisper` (beam search), ambos con interfaz Python y CLI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del chip Apple y del uso de beam search, que añade tiempo de procesamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| nb-whisper-large-mlx-fp32 (esta ficha) | 1,55B | 30 s | no, nb, nn, en | Apache 2.0 | MLX fp32 |
| NbAiLab/nb-whisper-large | 1,55B | 30 s | no, nb, nn, en | Apache 2.0 | safetensors |
| openai/whisper-large-v3 | 1,55B | 30 s | multilingüe (99 idiomas) | Apache 2.0 | safetensors |
| openai/whisper-large | 1,55B | 30 s | multilingüe | Apache 2.0 | safetensors |

La diferencia clave frente a whisper-large-v3 es el afinado específico para noruego, que reduce el WER de 10,4 a 6,6 en Bokmål según la model card. Frente al modelo base de NB AI-Lab, esta versión solo cambia el formato a MLX para Apple Silicon; no altera pesos ni precisión efectiva. No se dispone de datos comparativos de latencia ni de WER en Nynorsk o inglés en la información proporcionada.

## Limitaciones y advertencias

- Los modelos Whisper pueden alucinar contenido o perder fragmentos de la transcripción; la model card lo advierte explícitamente.
- Los sesgos del modelo base se heredan sin cambios; el despliegue en producción exige una evaluación de riesgos y el cumplimiento de la normativa de IA aplicable.
- Cobertura lingüística limitada a noruego (Bokmål y Nynorsk) e inglés; no es un modelo ASR general multilingüe como whisper-large-v3.
- Al estar en float32, es necesario pasar `fp16=False` en las herramientas de inferencia; usar la configuración por defecto puede producir errores o resultados incorrectos.
- El autor de la conversión no está afiliado a NB AI-Lab; para soporte o dudas sobre el modelo original, la referencia es el repositorio de la Biblioteca Nacional de Noruega.
- El rendimiento en Nynorsk e inglés no se documenta con métricas en la información disponible, por lo que no debe asumirse la misma calidad que en Bokmål.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo recae en quien despliega el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksrevisjonen/nb-whisper-large-mlx-fp32
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-large
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Paper: https://arxiv.org/abs/2402.01917
- Repositorio del proyecto nb-whisper: https://github.com/NbAiLab/nb-whisper
- Herramienta de conversión y beam search: https://github.com/benediktgoodman/mlx-beamwhisper
- Ejemplos de MLX de Apple: https://github.com/ml-explore/mlx-examples
- Licencia del modelo base: https://huggingface.co/NbAiLab/nb-whisper-large/blob/main/LICENSE
