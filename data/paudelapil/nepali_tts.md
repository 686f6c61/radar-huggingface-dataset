# paudelapil/nepali_tts

## Resumen

`paudelapil/nepali_tts` es un modelo de síntesis de voz (text-to-speech) en nepalí, desarrollado por el usuario de Hugging Face paudelapil como un ajuste fino de `ai4bharat/vits_rasa_13`. Está orientado a la generación de audio a partir de texto en escritura devanagari, con soporte para 24 voces distintas y estilos de habla opcionales derivados del corpus Rasa. El modelo emplea la arquitectura VITS, una red generativa adversarial condicional con un codificador de texto basado en fonemas y un decodificador neuronal de audio.

Con 39,8 millones de parámetros y un tamaño de repositorio de 0,2 GB, el modelo está diseñado para ser ligero y ejecutable en CPU. Según la model card, produce audio a 24 kHz y funciona aproximadamente tres veces más rápido que el tiempo real en dos hilos de CPU. Su relevancia radica en que cubre una lengua con recursos limitados (nepalí) con una calidad de inteligibilidad medida mediante CER y UTMOS, y con una licencia permisiva CC-BY-4.0 que facilita su uso comercial y académico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech generativo adversarial condicional) |
| Parámetros totales | 39.757.776 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | nepalí (ne) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en VITS, una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un módulo de predicción de duraciones y un decodificador neuronal que genera la forma de onda. El autor partió del modelo `ai4bharat/vits_rasa_13` y lo ajustó durante 200.000 pasos sobre voz en nepalí. Durante el ajuste se reemplazó el frontend de fonemas por el de espeak-ng para nepalí (IPA, 56 símbolos), se añadió una tabla de 24 hablantes y se incorporó una entrada opcional de estilo de habla.

El entrenamiento utilizó los conjuntos de datos `ai4bharat/Rasa` y `ai4bharat/indicvoices_r`. Cada clip se condicionó con su embedding de emotion2vec+ centrado en la entrega normal de cada hablante, lo que permite aplicar estilos como `HAPPY`, `SAD`, `ANGER`, `FEAR`, `SURPRISE`, `DISGUST`, `CONV`, `NEWS`, `BOOK` o `WIKI` mediante un parámetro de intensidad. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre datos de voz.

## Capacidades

- Generación de voz en nepalí a partir de texto en devanagari, con salida de audio a 24 kHz.
- Soporte de 24 voces distintas: `rasa_Female`, `rasa_Male`, `ne_Male` y 21 voces `ivr_*` (7 femeninas y 14 masculinas) procedentes de IndicVoices-R.
- Estilos de habla opcionales mediante el parámetro `style` (estilos Rasa) y control de intensidad.
- Control de velocidad mediante `length_scale` y reproducibilidad mediante `seed`.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades de visión, audio de entrada ni razonamiento multi-paso.
- Capacidad multilingüe limitada al nepalí; los números, fechas y palabras en inglés deben escribirse en devanagari antes de la síntesis.

## Casos de uso

- Atención al cliente automatizada en nepalí: el modelo puede generar respuestas habladas para sistemas de IVR o asistentes virtuales, seleccionando entre 24 voces y estilos para adaptar el tono de la conversación.
- Audiolibros y contenido educativo: con la voz `rasa_Male` o `rasa_Female` y estilos como `BOOK` o `NEWS`, se puede narrar texto en devanagari de forma inteligible y con velocidad ajustable mediante `length_scale`.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que conviertan texto nepalí en audio en tiempo real, aprovechando el factor de tiempo real de 0,30–0,33 en CPU.
- Sistemas de megafonía y anuncios públicos: generación de avisos pregrabados en nepalí con voces masculinas o femeninas, usando `seed` para obtener salidas reproducibles.
- Investigación en TTS para lenguas de bajos recursos: el modelo sirve como punto de partida para ajustes finos en otras lenguas índicas o para estudiar el efecto de estilos emocionales en VITS.
- Generación de datos sintéticos para entrenamiento de ASR: el modelo puede producir audio nepalí etiquetado con 24 voces y estilos, útil para aumentar corpus de reconocimiento de voz.
- Prototipado de asistentes de voz en dispositivos con recursos limitados: al ejecutarse en dos hilos de CPU con 0,2 GB de pesos, es viable en entornos sin GPU.

## Benchmarks y rendimiento

La model card proporciona resultados de inteligibilidad (CER) y naturalidad (UTMOS22) sobre 50 frases en devanagari (47 de FLEURS Nepali no vistas en entrenamiento y 3 líneas de asistente). Los corchetes indican intervalos de confianza bootstrap del 95 %.

| Voz | CER, IndicConformer | CER, MMS-1b | UTMOS |
|---|---|---|---|
| `rasa_Female` | 2,7 % [2,0; 3,4] | 5,1 % [4,4; 6,0] | 3,28 |
| `ne_Male` | 2,6 % [2,0; 3,2] | 5,8 % [5,0; 6,6] | 2,91 |
| `rasa_Male` | 3,7 % [2,8; 4,8] | 6,2 % [5,2; 7,1] | 3,38 |
| 21 voces IndicVoices-R | 2,7–5,8 % | 6,8–14,0 % | 2,30–3,04 |
| Voz real: grabaciones FLEURS | 4,6 % [3,3; 6,1] | 6,1 % [5,1; 7,2] | 2,27 |
| `rasa_Female` con muestreo de duración de transformers | 28,8 % | 29,5 % | 2,68 |

El factor de tiempo real es de 0,30–0,33 en dos hilos de un Ryzen 7 7700; una frase de 39 caracteres tarda aproximadamente un segundo. Los evaluadores ASR fueron `ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large` (RNNT, greedy) y `facebook/mms-1b-all` con adaptador `npi`. La correlación de Spearman entre ambos evaluadores al ordenar las 24 voces es de 0,87.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 39,8 millones de parámetros y 0,2 GB de pesos, la huella en memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de VRAM (por ejemplo, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la model card muestra uso con `transformers` y un script propio `nepali_vits.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: factor de tiempo real de 0,30–0,33 en dos hilos de CPU Ryzen 7 7700; una frase de 39 caracteres tarda aproximadamente un segundo.
- Requisito adicional: espeak-ng en el PATH (versión 1.52 recomendada) y las dependencias `torch`, `transformers`, `phonemizer`, `safetensors`, `soundfile` y `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paudelapil/nepali_tts` | 39,8 M | no disponible (TTS) | CER 2,6–5,8 % (IndicConformer); UTMOS 2,30–3,38 | CC-BY-4.0 | Hugging Face |
| `ai4bharat/vits_rasa_13` (modelo base) | no disponible | no disponible (TTS) | no disponible | no disponible | Hugging Face |
| `facebook/mms-1b-all` (usado como evaluador ASR) | 1 B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de otros modelos TTS en nepalí en la información proporcionada. El modelo base `ai4bharat/vits_rasa_13` es el punto de partida del ajuste, pero no se han publicado métricas comparativas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero las voces `ivr_*` proceden de grabaciones más ruidosas y su calidad es inferior (la más débil, `ivr_S4258045700390584`, alcanza CER 5,8 % / 14,0 %).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir audio inteligible pero incorrecto si el texto de entrada contiene números, fechas o palabras en inglés; espeak-ng los maneja mal y deben escribirse en devanagari.
- Limitaciones de contexto o idioma: solo soporta nepalí; no hay soporte multilingüe. La longitud de contexto no está definida porque es un modelo TTS.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveat importante para producción: no usar el muestreo de duración integrado en `transformers`, ya que dispara el CER a 28,8 % / 29,5 %; usar el método `synthesize()` del script proporcionado. Es necesario tener espeak-ng 1.52 en el PATH; el loader avisa si la versión fonemiza de forma distinta.
- UTMOS está entrenado en inglés y penaliza las condiciones de grabación de FLEURS; úsese solo para comparar voces entre sí, no como MOS real.
- El CER de las grabaciones humanas de FLEURS es mayor que el de las voces principales, lo que indica que la métrica no permite concluir que el modelo supere a un humano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paudelapil/nepali_tts
- Modelo base: https://huggingface.co/ai4bharat/vits_rasa_13
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Evaluador ASR IndicConformer: https://huggingface.co/ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large
- Evaluador ASR MMS: https://huggingface.co/facebook/mms-1b-all
- Muestras de audio: https://huggingface.co/paudelapil/nepali_tts/tree/main/samples
- Resultados de evaluación: https://huggingface.co/paudelapil/nepali_tts/blob/main/eval/results.json
- Frases de evaluación: https://huggingface.co/paudelapil/nepali_tts/blob/main/eval/sentences.json
