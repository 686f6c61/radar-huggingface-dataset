# YushiWang2025/FAME

## Resumen

FAME (checkpoint-111000) es un modelo completo de audio-lenguaje para reconocimiento de voz dirigido a un hablante objetivo (*target-speaker ASR*). Desarrollado por el usuario YushiWang2025, resuelve el problema de transcribir únicamente la voz de un hablante de referencia dentro de una mezcla de audio con múltiples voces y ruido. Combina un codificador de audio WavLM-large (microsoft/wavlm-large) con un decodificador de texto Qwen3-ASR-1.7B (Qwen/Qwen3-ASR-1.7B), unificados mediante un proyector con factor de apilamiento de 4.

El modelo se publica como un checkpoint autocontenido: incluye configuración, índice de pesos, procesador y código custom local, sin necesidad de descargar los modelos base por separado. Cuenta con 2.353.488.576 parámetros totales y un repositorio de 9,8 GB. Está orientado a inferencia condicionada por *enrollment*: recibe simultáneamente un audio de mezcla y un audio de referencia del hablante objetivo.

Es relevante para desarrolladores que necesitan diarización implícita o transcripción selectiva en entornos con solapamiento de voces, sin depender de pipelines ASR genéricos. La evaluación histórica reportada por el autor indica un WER agregado del 4,64 % y una tasa de error de hablante del 0,45 % sobre 43.100 consultas objetivo, entrenado con LibriSpeech train-clean-100/360 y aumentación de ruido DNS5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-lenguaje híbrida: codificador WavLM-large (enrollment-prefix) + proyector (frame stacking factor 4) + decodificador de texto Qwen3-ASR-1.7B |
| Parametros totales | 2.353.488.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye sin cuantizar; WavLM/proyector en FP32, Qwen en BF16) |
| Idiomas soportados | en (inglés; único idioma evaluado) |
| Licencia | Componentes mixtos: WavLM encoder bajo CC BY-SA 3.0; proyector, código de inferencia, pesos de texto Qwen y tokenizador bajo Apache-2.0 |
| Formato de pesos | safetensors (estado unificado con `audio_encoder.*`, `projector.*`, `language_model.*`) |

## Arquitectura y entrenamiento

FAME es un modelo de audio-lenguaje que procesa dos entradas de audio de forma independiente antes de la atención del transformer: la mezcla y el *enrollment* del hablante objetivo. El audio se convierte a mono y se remuestrea a 16 kHz. El *enrollment* utiliza los primeros cuatro segundos o relleno de ceros a la derecha, con su propia normalización; la mezcla se normaliza de forma independiente antes del padding por lote. El codificador WavLM-large extrae representaciones del *enrollment* (prefijo), un proyector con factor de apilamiento de 4 las alinea, y el decodificador de texto Qwen3-ASR-1.7B genera la transcripción reutilizando sus métodos originales de generación (prompt, recuento de tokens de audio, máscaras, manejo de EOS y penalización de repetición por defecto).

El checkpoint-111000 se entrenó con LibriSpeech train-clean-100 y train-clean-360 junto con aumentación de ruido DNS5. No se menciona uso de RLHF ni DPO en la información disponible. El estado unificado conserva WavLM y el proyector en FP32 y Qwen en BF16, sin cuantización, sin *parameter tying* ni modificación de los valores de pesos retenidos; la torre de audio de Qwen no utilizada está ausente. La protección estricta de módulos FP32 preserva WavLM y el proyector al cargar con valores por defecto BF16. El modelo no incluye adaptadores: los pesos contienen todos los parámetros necesarios.

## Capacidades

- Reconocimiento de voz dirigido a un hablante objetivo (*target-speaker ASR*) condicionado por *enrollment*.
- Procesamiento de mezclas de audio con múltiples hablantes y ruido de fondo.
- Entrada dual: audio de mezcla y audio de referencia del hablante, con soporte de *enrollment* compartido o por muestra en lotes.
- Acepta rutas de fichero o arrays de forma de onda (con `sampling_rate`, por defecto 16000).
- Generación de texto mediante el decodificador Qwen3-ASR-1.7B con métodos de generación originales.
- Soporte de serialización estándar `save_pretrained` / `from_pretrained` de modelo y procesador.
- Interfaz CLI offline (`fame --model ... --audio ... --enrollment ...`) y procesamiento por manifiesto JSONL con lotes.
- Integración con `AutoModel` y `AutoModelForCausalLM` de Transformers mediante `trust_remote_code=True`.
- No establecido en esta release: streaming, segmentación automática de ficheros largos, marcas de tiempo, comportamiento ante objetivo ausente, colocación multi-dispositivo, integración en pipeline ASR genérico y servicio con vLLM.

## Casos de uso

- Transcripción selectiva en reuniones: dado un audio de reunión con varios participantes y una muestra de voz del ponente de interés, el modelo transcribe únicamente sus intervenciones, evitando la necesidad de un pipeline separado de diarización más ASR.
- Atención al cliente con grabaciones: en centros de contacto donde se registran llamadas con solapamiento de voces o ruido, se puede aislar y transcribir la voz del agente o del cliente usando un *enrollment* de referencia, mejorando la calidad de las transcripciones para análisis de calidad.
- Subtitulado de contenido con locutores conocidos: en producción audiovisual con locutores recurrentes, se usa una muestra de voz del locutor para generar subtítulos dirigidos, reduciendo errores por voces de fondo o música.
- Investigación en separación y reconocimiento de hablante: el modelo sirve como componente de referencia para experimentos de *target-speaker ASR*, con una tasa de error de hablante reportada del 0,45 % en la evaluación histórica.
- Procesamiento por lotes offline: mediante el CLI con manifiesto JSONL (`id`, `audio`, `enrollment`) y `--batch-size`, se pueden transcribir grandes volúmenes de pares mezcla/enrollment en entornos sin conectividad.
- Transcripción de entrevistas y grupos focales: con grabaciones multihablante, se aísla la voz del entrevistador o de un participante concreto para análisis cualitativo, usando el *enrollment* de una muestra limpia.
- Evaluación de robustez frente a ruido: al haberse entrenado con aumentación DNS5, es adecuado para escenarios con ruido de fondo donde un ASR genérico degradaría su precisión.

## Benchmarks y rendimiento

Los únicos datos reportados por el autor son históricos y corresponden a la evaluación de lectura de voz del checkpoint, no a un benchmark fresco de este empaquetado:

| Metrica | Valor | Condiciones |
|---|---|---|
| WER agregado | 4,64 % | Evaluación histórica de mezclas de voz leída, 43.100 consultas objetivo |
| Tasa de error de hablante (speaker error rate) | 0,45 % | Misma evaluación histórica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 9,8 GB en el repositorio; con pesos WavLM/proyector en FP32 y Qwen en BF16, se estima un uso de VRAM en el rango de 10-12 GB para carga completa, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPUs de 16 GB o superiores (RTX 4090, A100, H100). El ejemplo de la model card usa `cuda:0`.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y modelos con al menos 16 GB, aunque no confirmado por el autor.
- Opciones de despliegue: Transformers 4.57.6 con `trust_remote_code=True`, CLI `fame`, script `scripts/run_hf_inference.py` del repositorio GitHub, y el wrapper `TargetSpeakerASR.from_pretrained(path)` (requiere FAME 0.2.0 o superior). vLLM no está soportado según la release.
- Depuración en CPU: requiere `--device cpu --dtype float32`.
- Latencia y throughput: no disponible.
- Dependencias: Python 3.12, PyTorch 2.6, qwen-asr 0.0.6, Transformers 4.57.6.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (*target-speaker ASR*). A continuación se indican alternativas conceptuales, sin datos de rendimiento verificados:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FAME (checkpoint-111000) | 2,35 B | no disponible | Mixta (CC BY-SA 3.0 + Apache-2.0) | Hugging Face + GitHub |
| Qwen3-ASR-1.7B (modelo base del decodificador) | ~1,7 B | no disponible | Apache-2.0 (según componente) | Hugging Face |
| WavLM-large (modelo base del codificador) | ~0,3 B | no disponible | CC BY-SA 3.0 | Hugging Face |

No disponible para una comparativa de rendimiento frente a otros sistemas de *target-speaker ASR*.

## Limitaciones y advertencias

- Solo se ha evaluado en inglés; la precisión en otros idiomas no está establecida.
- Los resultados de WER 4,64 % y tasa de error de hablante 0,45 % son históricos y no constituyen un benchmark fresco de este empaquetado.
- No se ha establecido el comportamiento en streaming, segmentación automática de ficheros largos, marcas de tiempo ni ante objetivo ausente.
- No soporta integración en pipeline ASR genérico ni servicio con vLLM según la release.
- La colocación multi-dispositivo no está establecida.
- Licencia mixta: el codificador WavLM retiene CC BY-SA 3.0 con obligaciones de atribución y modificación (`LICENSE-ENCODER.txt`); el resto usa Apache-2.0. La licencia del código no sustituye las licencias de los componentes.
- Riesgo de alucinación inherente a los decodificadores de texto: no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponible.
- El uso comercial debe respetar las condiciones de CC BY-SA 3.0 del codificador, lo que puede condicionar la distribución de obras derivadas.
- Se requiere `trust_remote_code=True` y ejecución de código custom, lo que implica revisar el código antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YushiWang2025/FAME
- Repositorio de código y validación: https://github.com/wangyushi2025/FAME
- Modelo base del codificador: https://huggingface.co/microsoft/wavlm-large
- Modelo base del decodificador: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
