# shiqianyan/TangYuGe-S2-Pro-Int4

## Resumen

TangYuGe-S2-Pro-Int4 es la versión cuantizada a INT4 nativo del modelo de síntesis de voz TangYuGe-S2-Pro, un ajuste fino del modelo FishAudio S2 Pro orientado a clonación de voz few-shot en chino mandarín. Lo desarrolla el usuario shiqianyan y está pensado para generar voces de personaje (estilo anime/galgame) con un consumo de VRAM reducido, lo que permite ejecutarlo en tarjetas gráficas de consumo. El modelo emplea una arquitectura dual_ar propia de Fish Speech, con un decodificador autorregresivo sobre tokens de códec y un vocoder DAC que produce audio a 44,1 kHz en mono.

La relevancia de esta versión radica en su proceso de cuantización: no es un simple post-training quantization, sino una receta QAT denominada Route B, en la que se entrena un LoRA de recuperación de 100 pasos sobre el modelo ya cuantizado y dequantizado a bf16, se fusiona y se vuelve a empaquetar en INT4 nativo con group size 128. El resultado es un `model.pth` de 2,96 GiB que, según la model card, mantiene el 97,4 % de la similitud de hablante del modelo completo y mejora el CER hasta 0,0288, con un consumo de VRAM de unos 9,5 GB frente a los 15,4 GB de la versión de precisión completa.

El contexto de uso es claramente no comercial: la licencia Fish Audio Research License restringe el uso a investigación y fines no comerciales, y el modelo solo soporta chino. Está orientado a creadores que necesitan voces de personaje con baja latencia y bajo consumo de memoria en entornos como Google Colab o GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fish Speech dual_ar (decodificador autorregresivo sobre tokens de códec + vocoder DAC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 nativo (group size 128, `_weight_int4pack_mm`); codec en precisión completa; existe versión FP8 y versión de precisión completa en la serie |
| Idiomas soportados | Chino (mandarín) |
| Licencia | Fish Audio Research License (investigación y uso no comercial) |
| Formato de pesos | `.pth` (PyTorch); `model.pth` 2,96 GiB + `codec.pth` 1,74 GiB; repo total 4,73 GiB |

## Arquitectura y entrenamiento

El modelo se basa en FishAudio S2 Pro, un sistema TTS de clonación de voz few-shot de la familia Fish Speech. La arquitectura combina un transformer autorregresivo que genera tokens de códec a partir del texto y de una referencia de audio, y un vocoder DAC que reconstruye la onda a 44,1 kHz. La etiqueta `dual_ar` indica un esquema de decodificación autorregresiva dual característico de Fish Speech. El modelo base TangYuGe-S2-Pro es un ajuste fino con `scale 0.8` sobre S2 Pro, orientado a una voz de personaje concreta (Tang Yuge), con datos de entrenamiento no detallados en la información disponible.

El proceso de cuantización es el elemento técnico diferencial. La receta Route B parte de la cuantización INT4 del modelo base, lo dequantiza a bf16 y entrena encima un LoRA de recuperación a escala 0.8 durante 100 pasos para compensar el desplazamiento de distribución introducido por la cuantización (QAT). Después fusiona el LoRA y vuelve a empaquetar los pesos en INT4 nativo mediante un fork del script oficial `quantize.py` con group size 128. El `codec.pth` se mantiene en precisión completa. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (TTS) en chino mandarín con salida WAV mono a 44,1 kHz.
- Clonación de voz few-shot a partir de una referencia de audio de 10 a 30 segundos, con su texto correspondiente.
- Control de expresividad básico mediante etiquetas en el texto, como `[laughing]` para provocar una risa.
- Gestión automática de pausas: por defecto comprime los silencios superiores a 0,8 segundos hasta 0,3 segundos (desactivable con `--no-trim`).
- Generación con parámetros de muestreo recomendados (`top_p=0.8`, `top_k=5`, `temperature=0.7`, `max_new_tokens=1200`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de síntesis de voz.
- No dispone de capacidades de visión, audio de entrada más allá de la referencia de clonación, ni modo thinking.

## Casos de uso

- Creación de voces para mods de videojuegos: el modelo genera diálogos de personaje en chino con una voz concreta y predecible, y su bajo consumo (unos 9,5 GB de VRAM) permite iterar en una GPU de consumo durante el desarrollo del mod.
- Doblaje de contenido de anime o galgame para proyectos de fansub: la clonación few-shot con una referencia de 25 segundos permite mantener la identidad vocal del personaje a lo largo de múltiples frases, con un CER bajo (0,0288) que reduce la necesidad de correcciones manuales.
- Bots de conversación con voz de personaje: integrado en un pipeline de TTS en tiempo real, el modelo produce unas 32 tokens por segundo en una RTX PRO 6000, suficiente para respuestas habladas de duración corta en un chatbot de rol.
- Generación de audiolibros o ficción sonora no comercial: la ventana de referencia de 10 a 30 segundos y la ausencia de silencios anómalos (0 casos de pausas de 1 segundo o más en la evaluación) facilitan la producción de pasajes largos con concatenación de frases.
- Investigación en cuantización de modelos de voz: el repositorio incluye la receta QAT completa, los scripts de inferencia y las métricas de evaluación, lo que lo convierte en un caso de estudio reproducible para comparar INT4 nativo frente a bf16 y FP8 en tareas de TTS.
- Prototipado en Google Colab o entornos con VRAM limitada: con 9,5 GB de consumo en una G4, es viable ejecutar el modelo en una GPU de 12-16 GB para pruebas de concepto de clonación de voz sin infraestructura dedicada.
- Evaluación comparativa de retención de hablante: sirve como referencia para medir cuánta similitud de voz se pierde al cuantizar (97,4 % de retención) frente a la versión FP8 (100,2 %) en un flujo de decisión de despliegue.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre 19 frases fijas con 2 semillas aleatorias (38 clips), con métricas de similitud de hablante (SpeechBrain ECAPA-TDNN), calidad (pDNSMOS overall), CER (Paraformer-large-zh), colas de silencio superiores a 3 segundos (descontrol) y pausas internas de 1 segundo o más.

| Version | Similitud | Retencion | Calidad | CER | Descontrol | Pausas >=1s |
|---|---|---|---|---|---|---|
| Este repo (INT4 nativo Route B, empaquetado) | 0,7723 | 97,4 % | 3,6245 | 0,0288 | 0/38 | 0 |
| INT4 nativo Route A (empaquetado) | 0,7685 | 96,9 % | 3,6162 | 0,0329 | 0/38 | 0 |
| Route B (pesos QAT fusionados, contenedor bf16, sin empaquetar) | 0,7915 | 99,8 % | 3,6314 | 0,0561 | 0/38 | 8 |
| INT4 (pesos QAT fusionados, contenedor bf16, sin empaquetar) | 0,7941 | 100,1 % | 3,6114 | 0,0567 | 0/38 | 4 |
| Precisión completa (repo principal) | 0,7932 | — | 3,7190 | 0,0403 | 0/38 | 4 |

Rendimiento de inferencia: aproximadamente 32 tokens por segundo en una RTX PRO 6000 Blackwell de 96 GB (Google Colab G4), con cómputo en bf16. No se han publicado resultados de benchmarks estándar de TTS (como MMLU, HumanEval o GSM8K, no aplicables) ni comparaciones con otros sistemas TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 9,5 GB para una frase individual en la configuración medida; la versión de precisión completa requiere unos 15,4 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (entorno de validación), A100 o H100 para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para el modelo INT4.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM; con 8 GB puede quedar justo para frases cortas, aunque no está confirmado en la información disponible.
- Opciones de despliegue: Fish Speech con `scripts/inference.py` (script incluido en el repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: aproximadamente 32 tokens por segundo en la GPU de validación; el throughput en otras GPU no está disponible.
- Requisito de entorno: Python 3.12, PyTorch 2.8.0 con CUDA 12.8 y Transformers 4.57.3 en el entorno validado.
- Atención al nombre del directorio: Fish Speech solo activa la ruta INT4 si el path contiene `int4` en minúsculas y cumple el patrón de segmentos separados por guiones (por ejemplo `...-g128-int4`); el script incluido crea un enlace simbólico temporal para resolverlo, pero el código propio debe replicar esta lógica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Similitud / CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TangYuGe-S2-Pro-Int4 (este) | no disponible | no disponible | 0,7723 / 0,0288 | Fish Audio Research License (no comercial) | Hugging Face, repo 4,73 GiB |
| TangYuGe-S2-Pro-FP8 | no disponible | no disponible | 100,2 % retención / no disponible | Fish Audio Research License | Hugging Face, `model.pth` 4,73 GiB |
| TangYuGe-S2-Pro (precisión completa) | no disponible | no disponible | 0,7932 / 0,0403 | Fish Audio Research License | Hugging Face, `model.pth` 16,06 GiB |
| FishAudio S2 Pro (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referencia del autor) |

La comparativa se limita a las variantes de la misma serie, ya que la información proporcionada no incluye datos de otros sistemas TTS comparables (como XTTS, CosyVoice o GPT-SoVITS). No se dispone de parámetros totales ni de longitud de contexto de ninguno de los modelos de la serie.

## Limitaciones y advertencias

- Solo soporta chino mandarín; no está entrenado para otros idiomas y la model card lo declara explícitamente inadecuado para texto no chino.
- Licencia Fish Audio Research License: restringe el uso a investigación y fines no comerciales; no es apta para doblaje comercial, producción remunerada ni servicios de pago sin autorización expresa.
- Riesgo de suplantación de identidad: la clonación de voz puede usarse para imitar a personas reales; el autor pide etiquetar el contenido como sintético y prohíbe el uso para hacerse pasar por personas reales.
- La cuantización INT4 reduce la similitud de hablante hasta el 97,4 % respecto al modelo completo; si se necesita máxima fidelidad de timbre, la versión FP8 o la de precisión completa son más adecuadas.
- El proceso de empaquetado nativo introduce diferencias numéricas frente a los pesos QAT sin empaquetar (similitud 0,7723 frente a 0,7915), por lo que los resultados pueden variar ligeramente entre configuraciones.
- El modelo está marcado con `inference: false` en la model card, lo que indica que la carga directa con la librería estándar no está garantizada sin el script y el tratamiento del nombre de directorio descritos.
- No hay datos publicados sobre sesgos del dataset de entrenamiento, tasa de alucinación en el texto sintetizado ni comportamiento en frases muy largas.
- El repositorio pesa 4,73 GiB y requiere descargar el modelo completo; no se ofrecen variantes GGUF ni formatos alternativos.
- La fecha de creación del repositorio (2026) y la ausencia de descargas y likes relevantes sugieren un proyecto reciente y poco validado por la comunidad; conviene verificar los archivos con `SHA256SUMS` antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-Int4
- Modelo base (precisión completa): https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Versión FP8: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-FP8
- Repositorio Fish Speech: https://github.com/fishaudio/fish-speech
