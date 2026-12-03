# shiqianyan/TangYuGe-S2-Pro-Int4

## Resumen

TangYuGe-S2-Pro-Int4 es la versión cuantizada a INT4 nativo del modelo de síntesis de voz TangYuGe-S2-Pro, un ajuste fino del modelo FishAudio S2 Pro especializado en la clonación de voz de un personaje concreto (唐语歌). Lo desarrolla el usuario shiqianyan y está orientado a la generación de voz en chino mandarín con un timbre de personaje de anime o galgame. El modelo resuelve el problema del elevado coste de memoria de los modelos TTS de alta calidad, reduciendo el peso del LLM a unos 3,2 GB en formato INT4 empaquetado.

La arquitectura subyacente es Fish Speech basada en dual autoregressive (dual_ar), con un LLM que genera tokens de audio y un códec DAC que los convierte en forma de onda a 44,1 kHz. La cuantización se realizó mediante una receta "Route B": un LoRA en precisión completa entrenado sobre la base INT4 de-cuantizada a bf16 (QAT), fusionado y reempaquetado con el empaquetador oficial en INT4 nativo con group size 128.

Es relevante porque demuestra un flujo de cuantización QAT aplicado a TTS de clonación de voz con pérdida mínima de calidad: mantiene una similitud de altavoz del 97,4 % respecto al modelo de referencia y mejora el CER hasta 0,0288, con un consumo de VRAM de aproximadamente 9,5 GB en inferencia. El modelo está pensado para investigación y uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fish Speech con dual autoregressive (dual_ar) y codec DAC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 nativo empaquetado (group size 128) para el LLM; codec en precision completa |
| Idiomas soportados | Chino (mandarin) |
| Licencia | Fish Audio Research License (investigacion y uso no comercial) |
| Formato de pesos | model.pth (INT4 empaquetado, ~3,2 GB) y codec.pth (precision completa, ~1,9 GB) |
| Frecuencia de salida | 44,1 kHz mono WAV |
| Tamano del repositorio | 8,3 GB |

## Arquitectura y entrenamiento

El modelo parte de FishAudio S2 Pro, un sistema de clonación de voz few-shot y text-to-speech construido sobre una arquitectura dual autoregressive: un LLM genera tokens de audio que un codec DAC (descrito en la model card como vocoder) transforma en audio a 44,1 kHz. El ajuste fino original (TangYuGe-S2-Pro) se realizó con un LoRA en precisión completa fusionado a escala 0,8 sobre la base S2 Pro.

La versión Int4 sigue la receta Route B: se parte de la base INT4 de-cuantizada a bf16, se entrena un LoRA en precisión completa durante 100 pasos sobre ella (entrenamiento consciente de cuantización, QAT), se fusiona y se reempaqueta con el empaquetador oficial en INT4 nativo con group size 128, usando el runtime ATen `_weight_int4pack_mm`. El codec se mantiene en precisión completa. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset, salvo la mención de 87 clips de risa validados automáticamente para el ajuste del modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en chino mandarín con salida a 44,1 kHz mono.
- Clonación de voz few-shot: el timbre se controla mediante audio de referencia de 10 a 30 segundos junto con su transcripción.
- Control de expresividad mediante etiquetas de texto: la etiqueta `[laughing]` provoca risa aspirada o ligera en lugar de leer literalmente las onomatopeyas.
- Gestión de silencios: el script de inferencia comprime por defecto los silencios internos de más de 0,8 s a 0,3 s, desactivable con `--no-trim`.
- Generación con parámetros de muestreo recomendados: `top_p=0.8`, `top_k=5`, `temperature=0.7`, `max_new_tokens=1200`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Producción de voz para personajes de videojuego o novela visual: el modelo está entrenado sobre el timbre de un personaje concreto y ofrece una similitud de altavoz de 0,7723, adecuada para doblaje de diálogos de un personaje de anime o galgame.
- Generación de audio para contenido narrativo o audiolibros en chino: con 44,1 kHz y un CER de 0,0288, la inteligibilidad es alta para narración de textos largos por lotes.
- Prototipado de asistentes conversacionales en chino: la ventana de referencia de 10 a 30 segundos permite fijar un timbre estable en conversaciones multi-turno generadas por segmentos.
- Doblaje automatizado de material audiovisual en mandarín: la clonación few-shot permite adaptar el timbre a un actor de referencia y generar las líneas de guion con la etiqueta `[laughing]` para reacciones expresivas.
- Investigación en cuantización de modelos TTS: el repositorio incluye evaluación comparativa entre versiones INT4, bf16 y precisión completa, útil como referencia para estudiar el impacto de QAT en TTS.
- Despliegue en entornos con VRAM limitada: con unos 9,5 GB de VRAM en inferencia (G4, frase única), cabe en GPU de consumo alto como la RTX 4090 y permite ejecutar TTS local sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluación sobre 19 frases fijas por 2 semillas aleatorias (38 clips), con similitud de voz ECAPA-TDNN, CER con Paraformer-large-zh, pDNSMOS overall y conteo de colas mudas de más de 3 s:

| Version | Similitud de voz | Retencion | Calidad (pDNSMOS) | CER | Descontrol | Silencios internos >=1 s |
|---|---|---|---|---|---|---|
| Int4 Route B empaquetado (este repo) | 0,7723 | 97,4 % | 3,6245 | 0,0288 | 0/38 | 0 |
| Int4 Route A empaquetado (version antigua) | 0,7685 | 96,9 % | 3,6162 | 0,0329 | 0/38 | 0 |
| Route B QAT fusionado, bf16 sin empaquetar | 0,7915 | 99,8 % | 3,6314 | 0,0561 | 0/38 | 8 |
| Int4 QAT fusionado, bf16 sin empaquetar | 0,7941 | 100,1 % | 3,6114 | 0,0567 | 0/38 | 4 |
| Precision completa (repo principal) | 0,7932 | no disponible | 3,7190 | 0,0403 | 0/38 | 4 |

Velocidad de generación medida: aproximadamente 32 tokens por segundo en G4 con cálculo en bf16.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 9,5 GB con frase única en G4 (3,2 GB de pesos del LLM INT4 + 1,9 GB de codec + caché de activaciones). La versión de precisión completa requiere unos 15,4 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (entorno de validación), A100, H100. Cabe en GPU de consumo de gama alta como la RTX 4090 (24 GB) con margen amplio.
- Entorno validado: Google Colab G4, Python 3.12, PyTorch 2.8.0 con CUDA 12.8 y Transformers 4.57.3.
- Despliegue: repositorio fish-speech de FishAudio con el script `scripts/inference.py` incluido, que gestiona automáticamente el requisito de nombre de directorio para activar el runtime INT4. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Limitación de carga: `from_pretrained` de Fish Speech exige que la ruta contenga `int4` en minúsculas y que el penúltimo componente separado por guiones empiece por `g` (por ejemplo `...-g128-int4`); el script crea un enlace simbólico temporal para cumplir el requisito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Similitud de voz | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TangYuGe-S2-Pro-Int4 | no disponible | no disponible | 0,7723 | 0,0288 | Fish Audio Research License (no comercial) | Hugging Face |
| TangYuGe-S2-Pro (precision completa) | no disponible | no disponible | 0,7932 | 0,0403 | Fish Audio Research License (no comercial) | Hugging Face |
| FishAudio S2 Pro (base) | no disponible | no disponible | no disponible | no disponible | Fish Audio Research License | Hugging Face |

No se dispone de datos de benchmarks de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo admite chino mandarín; el texto mixto chino-inglés no está validado.
- La similitud de voz empaquetada (0,7723) es inferior a la de precisión completa (0,7932); si prima la fidelidad del timbre, conviene usar la versión FP8 o de precisión completa.
- El modelo está ajustado a un timbre de personaje concreto: al clonar otras voces tiende a desplazarse hacia el timbre de TangYuGe. Para clonar otras voces hay que usar la base S2 Pro o reducir el escalado del LoRA a aproximadamente 0,5.
- La licencia Fish Audio Research License restringe el uso a investigación y fines no comerciales; es imprescindible revisarla antes de cualquier despliegue en producción.
- Los 87 clips de risa del entrenamiento fueron validados automáticamente y no revisados uno a uno por humanos; la calidad de las frases con risa puede ser irregular.
- Las frases extremadamente cortas pueden presentar problemas de generación (la información disponible está truncada en este punto).
- El modelo puede alucinar contenido en el audio generado, especialmente con textos ambiguos o referencias de audio mal transcritas; es obligatorio emparejar cada audio de referencia con su transcripción exacta.
- El requisito de nombre de directorio para cargar el INT4 es frágil y puede romper integraciones propias si no se replica la lógica del script incluido.
- Riesgo de uso indebido en clonación de voz sin consentimiento; no se documentan mecanismos de marca de agua ni de detección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-Int4
- Repositorio del modelo base: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Repositorio Fish Speech: https://github.com/fishaudio/fish-speech
- Licencia Fish Audio Research License: incluida en el repositorio como `LICENSE.md`
