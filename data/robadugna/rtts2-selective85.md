# robadugna/rtts2-selective85

## Resumen

rtts2-selective85 es un checkpoint de síntesis de voz (text-to-speech) derivado de IndexTTS-2, desarrollado por el usuario robadugna. Se trata de un fine-tune orientado al amárico (con vocabulario adicional en oromo y tigriña) que, mediante una fusión selectiva de pesos, recupera la calidad de clonación de voz en inglés sin sacrificar el rendimiento en amárico. El modelo parte de un fine-tune previo sobre IndexTTS-2 cuyo vocabulario se amplió de 12.001 a 28.001 filas de texto para incorporar la escritura ge'ez.

El problema que resuelve es concreto: el fine-tune original en amárico clonaba voces peor que el modelo base en inglés, y sustituir su backbone por el original arreglaba el inglés pero destruía el amárico, ya que los embeddings ge'ez no tenían correspondencia en el backbone base (similitud coseno de solo 0,20-0,31 con el mejor token existente). La solución es una fusión por canales ponderada por importancia: solo el 20 % de las coordenadas del backbone se desplazan hacia el modelo base, dejando intactas las coordenadas críticas para el amárico.

El resultado es un checkpoint único de 3,6 GB que mantiene las tablas de texto de 28k, el codificador de hablante y el codificador de emoción idénticos al fine-tune, con un backbone parcialmente revertido al estado base. Es relevante para quienes necesitan TTS zero-shot con clonación de voz en lenguas etíopes sin renunciar a la calidad en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer GPT (backbone de IndexTTS-2) con tokenizador SentencePiece BPE |
| Parámetros totales | no disponible (checkpoint de 3,6 GB; backbone de 24 bloques × 1280 canales) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en formato PyTorch .pth) |
| Idiomas soportados | am (amárico), en (inglés), om (oromo), ti (tigriña) |
| Licencia | indextts2-license (licencia upstream de IndexTTS-2, con restricciones) |
| Formato de pesos | PyTorch (.pth) + tokenizador SentencePiece (.model) + config.yaml |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de IndexTTS-2, un sistema TTS zero-shot con clonación de voz que emplea un backbone transformer GPT, un codificador de hablante, un codificador de emoción (vector de 8 dimensiones) y módulos auxiliares como `s2mel.pth`, `feat1.pt`, `feat2.pt`, `wav2vec2bert_stats.pt` y un componente Qwen de 0,6B. El checkpoint incluido contiene únicamente los pesos de inferencia del GPT (`gpt_selective85.pth`), que deben colocarse junto a los modelos auxiliares del IndexTTS-2 original.

El entrenamiento parte de un fine-tune en amárico/tigriña/oromo de IndexTTS-2 cuyo vocabulario se extendió de 12.001 a 28.001 filas, añadiendo la escritura ge'ez al final (ids ≥ 12001). La innovación técnica es la fusión selectiva: se ejecutaron las 8 líneas amáricas del guion del autor a través del GPT fine-tuneado y se registró la activación media absoluta de cada canal oculto por bloque (24 × 1280). A cada canal se le asignó un coeficiente de mezcla λ = 0 para el 85 % de canales con mayor actividad amárica, rampa hasta 1 para el resto, y el backbone se reconstruyó como W = W_finetune + λ · (W_stock − W_finetune). El resto de componentes (tablas de texto de 28k, `mel_head`, `mel_embedding`, `final_norm`, codificador de hablante, codificador de emoción) permanece byte-idéntico al fine-tune original. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Síntesis de voz zero-shot con clonación de voz a partir de audio de referencia.
- Generación de habla en amárico, inglés, oromo y tigriña (el amárico es la lengua principal del fine-tune; oromo y tigriña aparecen como vocabulario adicional).
- Control de emoción mediante un vector de 8 dimensiones (interfaz fiable según la model card).
- Clonación de hablante con similitud medida por SECS (0,859 en inglés y 0,843 en amárico frente a la referencia).
- Soporte de escritura ge'ez mediante tokenizador BPE de 28.000 tokens.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje, sino un sistema TTS).

## Casos de uso

- Doblaje y localización de contenido audiovisual al amárico: el modelo permite clonar la voz de un actor a partir de una muestra de referencia y generar diálogos en amárico manteniendo el timbre, gracias a su codificador de hablante y al vocabulario ge'ez preservado.
- Producción de audiolibros en lenguas etíopes: con una sola muestra de voz de referencia se pueden generar capítulos completos en amárico, oromo o tigriña sin necesidad de un hablante nativo en estudio.
- Asistentes de voz para atención al ciudadano en Etiopía: el modelo puede integrarse en sistemas de IVR o asistentes conversacionales que requieran respuestas habladas en amárico con una voz consistente y natural.
- Generación de voces para vídeos educativos bilingües amárico/inglés: al conservar la calidad en inglés (SECS 0,859, equivalente al modelo base), permite producir material didáctico en ambos idiomas con el mismo checkpoint.
- Prototipado de personajes con carga emocional: el control mediante vector de 8 dimensiones permite ajustar arousal y valencia para escenas de ficción sonora, aunque la emoción derivada del audio de referencia es débil.
- Investigación en fusión de modelos (model merging): el checkpoint y la metodología documentada sirven como caso de estudio reproducible de fusión selectiva por canales ponderada por activación, aplicable a otros fine-tunes con vocabulario extendido.
- Pruebas de accesibilidad: generación de avisos y contenido hablado en amárico para aplicaciones de lectura en voz alta dirigidas a personas con discapacidad visual.

## Benchmarks y rendimiento

Los datos disponibles provienen de la verificación realizada por el autor, no de benchmarks estándar de TTS:

| Métrica | Fine-tune original | Modelo fusionado | Modelo base (stock) |
|---|---|---|---|
| SECS inglés (similitud de hablante) | 0,810 | 0,859 | 0,858 |
| SECS amárico | 0,808 | 0,843 | no disponible |
| Densidad silábica amárico (núcleos) | 15 | 16 | no disponible |
| Tasa de habla amárico (sílabas/s) | 2,12 | 3,22 | no disponible |
| Rango de arousal emocional (SER) | 0,186 | 0,293 | no disponible |
| Valencia media (SER) | 0,224 | 0,144 | no disponible |
| Carga de pesos con strict=True | — | sí (665 claves) | — |

El autor señala una advertencia metodológica: SECS clasificó este checkpoint como el peor entre los candidatos en inglés, mientras que la escucha a ciegas del autor lo situó primero tanto en inglés como en amárico. Las métricas de similitud de hablante no miden naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint GPT pesa 3,6 GB y requiere además los modelos auxiliares de IndexTTS-2 (`s2mel.pth`, `feat1.pt`, `feat2.pt`, `wav2vec2bert_stats.pt`, `qwen0.6bemo4-merge/`).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga con PyTorch y la configuración `config.yaml` incluida; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo TTS de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Clonación zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rtts2-selective85 | TTS derivado de IndexTTS-2 | am, en, om, ti | Sí | indextts2-license | Hugging Face |
| IndexTeam/IndexTTS-2 | TTS base | no disponible en la información | Sí | indextts2-license | Hugging Face |
| Fine-tune amárico previo (padre) | TTS fine-tune | am, ti, om | Sí (peor en inglés) | derivada de IndexTTS-2 | no disponible |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS (XTTS, Bark, F5-TTS, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La cobertura del amárico es la del fine-tune original, no una capacidad nueva: si el fine-tune base pronuncia mal algo, este checkpoint también lo hará.
- La emoción derivada del audio de referencia es débil, como en todas las versiones de IndexTTS-2; la interfaz de vector de 8 dimensiones es el control fiable.
- Los valores de valencia del chequeo SER bajaron tras la fusión (media 0,224 → 0,144); no está claro si se debe al timbre o al afecto, por lo que conviene escuchar el resultado en escenas emocionales.
- Entrenado y evaluado con el material fílmico de un solo hablante: no es un TTS general de amárico.
- La licencia indextts2-license impone restricciones que se heredan en este derivado; es necesario revisar el LICENSE.txt upstream antes de cualquier uso comercial.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de pronunciación incorrecta o prosodia antinatural en texto fuera del dominio de entrenamiento.
- El autor advierte que SECS no debe usarse como único criterio de evaluación, dado que contradice la valoración por escucha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robadugna/rtts2-selective85
- Modelo base IndexTTS-2: https://huggingface.co/IndexTeam/IndexTTS-2
- Licencia upstream: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE.txt
