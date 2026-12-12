# samuelolubukun/murivo-tts-21m-hausa

## Resumen

Murivo-TTS 21M Hausa es un motor de síntesis de voz (text-to-speech) ultraligero desarrollado por samuelolubukun, orientado específicamente al idioma hausa (norte de Nigeria y región del Sahel). El modelo combina un backbone acústico de tipo Diffusion Transformer (DiT) con flow-matching de aproximadamente 20,9 millones de parámetros con el vocoder neuronal Causal AudioVAE de VoxCPM2, lo que le permite sintetizar audio nativo a 48.000 Hz. El checkpoint publicado corresponde a la etapa 2 (conversacional, paso 1.800) del currículo de entrenamiento.

La relevancia del modelo reside en su tamaño reducido (fichero de pesos de unos 41,9 MB en FP16) y en su enfoque 100 % offline, lo que lo hace apto para despliegues en dispositivos con recursos limitados. Se inicializa a partir de los pesos preentrenados de la arquitectura Rápido DiT y se ha ajustado en dos fases: primero sobre narración de OpenBible en hausa y después sobre Nigerian Common Voice en hausa, con el backbone DiT congelado en la segunda fase para preservar la calidad de voz frente al ruido de micrófono.

El modelo está liberado bajo licencia Apache 2.0 y se distribuye en formato PyTorch (`.pt`). No se han publicado resultados de benchmarks independientes más allá de las evaluaciones internas del autor frente a Meta MMS-1B-all, que se recogen más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-Matching Diffusion Transformer (DiT) con solver ODE Euler; vocoder Causal AudioVAE de VoxCPM2 |
| Parámetros totales | ~20,9 M (backbone acústico) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (fichero publicado); no se documentan otras |
| Idiomas soportados | Hausa (ha) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), ~41,9 MB en FP16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de flow-matching sobre un Diffusion Transformer (DiT) ligero, inicializado desde los pesos preentrenados de Rápido DiT. La síntesis se resuelve mediante un solver ODE de Euler sobre el campo de flujo aprendido, y la señal acústica se convierte en audio a 48.000 Hz mediante el vocoder neuronal Causal AudioVAE de VoxCPM2. Los objetivos de alineación a nivel de carácter (duraciones) se extrajeron con el alineador forzado de Meta `facebook/mms-1b-all`, lo que permite mapear tonos, subpuntos y ortografía hausa a tramas acústicas.

El entrenamiento se organizó en dos etapas. La etapa 1 (Foundation) se entrenó durante 5.000 pasos sobre narración de OpenBible en hausa, con un calentamiento inicial en el que se congeló el backbone DiT para anclar la alineación texto-duración antes de descongelarlo para el entrenamiento conjunto; la pérdida final de flujo fue de 0,8415. La etapa 2 (Conversational) se ajustó durante 1.800 pasos sobre Nigerian Common Voice en hausa manteniendo congelado el backbone DiT y actualizando solo el predictor de duración y el codificador de texto, con una pérdida de duración final de 0,1661. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en hausa a 48.000 Hz nativos.
- Modelado de ortografía Boko y consonantes ganchudas del hausa (ɓ, ɗ, ƙ, ƴ), así como implosivas, eyectivas, oclusiva glotal y diptongos.
- Control de duración y ritmo conversacional gracias al predictor de duración ajustado en la etapa 2.
- Inferencia 100 % offline, sin dependencia de `espeak-ng` ni bibliotecas C del sistema.
- Ejecución en CPU/GPU estándar con dependencias mínimas (`torch`, `soundfile`, `numpy`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- **Lectura de contenido en hausa para accesibilidad:** convertir artículos, avisos o documentación a audio para usuarios con discapacidad visual o baja alfabetización, aprovechando la síntesis a 48 kHz y el tamaño reducido del modelo para despliegue local.
- **Asistentes de voz offline en dispositivos de gama baja:** integrar el modelo en aplicaciones móviles o de escritorio sin conexión, dado que el fichero de pesos (~41,9 MB) y las dependencias mínimas permiten empaquetarlo junto a la aplicación.
- **Locución automatizada de contenidos educativos:** generar narraciones en hausa para cursos, audiolibros o materiales de formación, usando el ajuste sobre OpenBible para textos formales y bien puntuados.
- **Sistemas de anuncios y avisos públicos:** producir mensajes hablados en hausa para altavoces comunitarios, transporte o servicios públicos, con inferencia rápida (hasta 12× tiempo real según el autor) que permite generar lotes de avisos en segundos.
- **Prototipado de interfaces conversacionales en hausa:** emplear el checkpoint conversacional (etapa 2) para experimentar con respuestas habladas de ritmo natural en asistentes de atención al cliente o chatbots de voz, aunque con las cautelas de calidad indicadas en limitaciones.
- **Investigación en TTS de bajos recursos:** servir como base ligera y reproducible para experimentos de fine-tuning, ablaciones de vocoder o comparación con modelos mayores en lenguas africanas de bajos recursos, gracias a la licencia Apache 2.0 y al pipeline documentado.

## Benchmarks y rendimiento

Evaluaciones internas del autor frente a Meta MMS-1B-all (adaptador `hau`) sobre 100 frases retenidas de Google FLEURS (`ha_ng`) y grabaciones de estudio de OpenBible Hausa:

| Suite de evaluación | Muestras | Precisión de carácter ↑ | WER Murivo ↓ | CER Murivo ↓ | WER humano nativo ↓ | Brecha con paridad humana | RTF ↑ |
|---|---|---|---|---|---|---|---|
| Google FLEURS (`ha_ng`) | 100 frases | 76,4 % | 65,4 % | 23,6 % | 25,0 % | +40,4 % | 12,0× tiempo real |
| FLEURS pico conversacional | subconjunto limpio | 88,5 % | 45,0 % | 11,5 % | 11,1 % | +33,9 % | 12,4× tiempo real |
| OpenBible Studio (retenido) | 15 retenidas | 75,4 % (hasta 94,2 %) | 55,7 % | 24,6 % (hasta 5,8 %) | 24,0 % | +31,7 % | 7,2× tiempo real |

El autor advierte que el WER se ve penalizado por desplazamientos de tokens de espacio en clíticos gramaticales del decodificador CTC de MMS (por ejemplo, `da ke yin` transcrito como `dakiyin`), mientras que la precisión de carácter en frases limpias de estudio alcanza el 94,2 % (CER del 5,8 %). No se han publicado comparaciones con otros modelos TTS en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explícita; con ~20,9 M de parámetros en FP16 (~41,9 MB de pesos) la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas:** cualquier GPU con soporte CUDA (por ejemplo, RTX 3060, RTX 4090, A100, H100); el modelo también está pensado para ejecución en CPU.
- **GPU consumer:** sí, cabe en todas las GPU consumer actuales e incluso en entornos integrados.
- **Despliegue:** inferencia vía PyTorch con `torch`, `soundfile` y `numpy`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son motores orientados a LLM, no a TTS).
- **Latencia y throughput:** según el autor, RTF de 12,0× a 12,4× tiempo real en FLEURS y 7,2× en OpenBible Studio; no se especifica el hardware empleado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia de muestreo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murivo-TTS 21M Hausa | ~20,9 M | 48 kHz | Hausa | Apache 2.0 | Hugging Face |
| Meta MMS-TTS (adaptador `hau`) | ~36 M (VITS) | 16 kHz | Hausa y otras | CC-BY-NC 4.0 | Hugging Face |
| VoxCPM2 (vocoder base) | no disponible | 48 kHz | multilingüe | no disponible | no disponible |

La comparación con MMS-TTS se basa en que el propio autor lo emplea como referencia de evaluación; no se dispone de cifras comparativas de otros modelos TTS en hausa en la información proporcionada. Los datos de parámetros y licencia de MMS-TTS corresponden a la familia MMS-TTS de Meta y deben verificarse en su model card.

## Limitaciones y advertencias

- **Idioma único:** solo soporta hausa; no hay capacidades multilingües documentadas.
- **Calidad variable:** el WER en FLEURS es del 65,4 % y la brecha con la paridad humana es de +40,4 %, por lo que la inteligibilidad en dominios conversacionales y ruidosos es limitada.
- **Artefactos de evaluación:** parte del WER se debe a errores del decodificador CTC de MMS en clíticos, pero esto no elimina el riesgo de errores de pronunciación reales.
- **Riesgo de alucinación acústica:** como todo modelo generativo de audio, puede producir prosodia o duraciones anómalas en textos fuera de distribución (por ejemplo, siglas, números o préstamos léxicos no vistos).
- **Checkpoint intermedio:** el estado publicado es la etapa 2 en el paso 1.800, no un modelo final; el autor no documenta una etapa de convergencia completa.
- **Sesgos de datos:** entrenado sobre OpenBible y Common Voice, lo que puede sesgar el estilo hacia registros religiosos y formales, con menor cobertura de habla espontánea o dialectos regionales.
- **Licencia:** Apache 2.0 permite uso comercial, pero el vocoder VoxCPM2 y los pesos de inicialización de Rápido DiT pueden tener condiciones propias que conviene verificar antes de producción.
- **Sin soporte de agentes ni tool calling:** no es un modelo de lenguaje; su uso se limita a síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/murivo-tts-21m-hausa
- Dataset OpenBible (multilingual-tts): https://huggingface.co/datasets/multilingual-tts/open-bible
- Dataset Nigerian Common Voice (benjaminogbonna): https://huggingface.co/datasets/benjaminogbonna/nigerian_common_voice_dataset
- Alineador forzado Meta MMS: https://huggingface.co/facebook/mms-1b-all
- Google FLEURS (referencia de evaluación): https://huggingface.co/datasets/google/fleurs
