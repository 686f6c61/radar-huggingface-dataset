# pitcany/VibeVoice-Large

## Resumen

VibeVoice-Large es un modelo de síntesis de voz (text-to-speech) orientado a la generación de audio conversacional expresivo y de larga duración, como pódcast o diálogos con múltiples hablantes. Lo desarrolla Microsoft Research y esta copia concreta del repositorio la redistribuye el usuario pitcany bajo licencia MIT, a partir de los pesos originales publicados en ModelScope. El modelo resuelve tres problemas clásicos de los sistemas TTS tradicionales: la escalabilidad a secuencias muy largas, la consistencia de la identidad de cada hablante y la naturalidad en los turnos de conversación.

La innovación central es el uso de tokenizadores de voz continuos (acústico y semántico) que operan a una tasa de trama ultrabaja de 7,5 Hz, lo que reduce drásticamente el coste computacional de procesar secuencias largas sin sacrificar fidelidad. Sobre esa representación, VibeVoice emplea un esquema de difusión de siguiente token: un LLM (Qwen2.5 en esta versión) interpreta el contexto textual y el flujo del diálogo, y una cabeza de difusión genera los detalles acústicos de alta fidelidad. El modelo puede sintetizar hasta 45 minutos de audio con hasta 4 hablantes distintos en esta variante Large, con una longitud de contexto de 32K tokens.

Con 9.343 millones de parámetros y pesos en formato safetensors (18,7 GB de repositorio), VibeVoice-Large se posiciona como una alternativa open source para investigación en generación de diálogo hablado realista, aunque su uso está declarado como limitado a fines de investigación y solo cubre inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen2.5) + tokenizadores acústico y semántico + cabeza de difusión DDPM |
| Parametros totales | 9.343.355.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VibeVoice combina un modelo de lenguaje transformer (Qwen2.5 en esta release) con dos tokenizadores de voz continuos y una cabeza de difusión. El tokenizador acústico se basa en una variante de σ-VAE propuesta en LatentLM, con estructura encoder-decoder simétrica en espejo de 7 etapas de bloques transformer modificados, y logra un submuestreo de 3200x sobre audio de entrada a 24 kHz; sus componentes de encoder y decoder tienen unos 340M de parámetros cada uno. El tokenizador semántico replica la arquitectura del acústico (sin los componentes VAE) y se entrena con una tarea proxy de ASR. Ambos operan a 7,5 Hz, lo que permite representar secuencias de audio muy largas con pocos tokens.

La cabeza de difusión es un módulo ligero de 4 capas y unos 600M de parámetros, condicionado por los estados ocultos del LLM, que predice las características acústicas del VAE mediante un proceso DDPM. En inferencia usa Classifier-Free Guidance (CFG) y DPM-Solver (y variantes). El entrenamiento se divide en dos etapas: primero se preentrenan por separado los tokenizadores acústico y semántico, y después se congelan y solo se entrenan el LLM y la cabeza de difusión, con una estrategia de curriculum que aumenta la longitud de secuencia de 4K a 16K y finalmente a 32K tokens. No se especifica el tokenizador de texto, aunque el LLM base (Qwen2.5) emplea el suyo propio.

## Capacidades

- Generación de voz expresiva a partir de texto, con énfasis en audio conversacional y de formato largo.
- Síntesis de hasta 45 minutos de audio continuo en esta variante Large (la variante 1.5B llega a unos 90 minutos).
- Soporte de hasta 4 hablantes distintos en una misma conversación, con consistencia de identidad entre turnos.
- Turn-taking natural en diálogos multi-hablante.
- Generación de pódcast y contenido de audio conversacional a partir de un guion.
- Capacidades multilingües limitadas a inglés y chino.
- No soporta tool calling, function calling ni razonamiento multi-paso orientado a agentes: es un modelo de TTS, no un asistente.
- No genera ambiencia, Foley ni música; es exclusivamente voz.

## Casos de uso

- Producción de pódcast automatizados: a partir de un guion con marcas de hablante, el modelo genera episodios de hasta 45 minutos con hasta 4 voces consistentes, lo que reduce el coste de grabación y edición.
- Audiolibros y narración multi-personaje: la consistencia de hablante entre turnos permite narrar diálogos con voces diferenciadas sin re-grabar segmentos.
- Prototipado de asistentes de voz conversacionales: útil para generar datasets de audio de diálogo realista con los que entrenar o evaluar sistemas de reconocimiento y diálogo.
- Investigación en TTS: el esquema de tokenizadores a 7,5 Hz y la cabeza de difusión sirven como base para experimentos sobre eficiencia en secuencias largas y calidad acústica.
- Generación de material de accesibilidad: conversión de guiones y documentos a audio hablado en inglés o chino para lectura asistida.
- Doblaje y localización de contenido conversacional entre inglés y chino: el modelo cubre ambos idiomas y puede generar versiones habladas de guiones traducidos.
- Evaluación de sistemas de diálogo: creación de audio sintético controlado con múltiples hablantes para pruebas de robustez de pipelines de ASR y diarización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9.343 millones de parámetros en precisión completa (fp16/bf16) se requieren del orden de 18-19 GB solo para los pesos, más el coste de la cabeza de difusión y del proceso de decodificación.
- GPU recomendadas: no disponible en la documentación; por tamaño, una A100 40 GB, H100 o L40S son opciones razonables para fp16.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en fp16, aunque no está confirmado; en cuantizaciones menores podría caber en GPUs de 16 GB, pero no se documentan tipos de cuantización.
- Opciones de despliegue: la librería indicada es `vibevoice`; las instrucciones de instalación y uso remiten al README del repositorio de GitHub de Microsoft. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Duración de generación | Hablantes | Idiomas | Licencia |
|---|---|---|---|---|---|---|
| VibeVoice-Large (esta ficha) | 9,34B | 32K | ~45 min | hasta 4 | en, zh | MIT |
| VibeVoice-1.5B | 1,5B | 64K | ~90 min | no disponible | en, zh | MIT |
| VibeVoice-0.5B-Streaming | 0,5B | no disponible | no disponible | no disponible | en, zh | MIT |

No se dispone de datos de benchmarks ni de comparativas con otros modelos TTS de la misma categoría en la información proporcionada. La alternativa más directa documentada es la propia familia VibeVoice, que ofrece variantes de menor tamaño con mayor contexto y mayor duración de generación.

## Limitaciones y advertencias

- Uso declarado limitado a fines de investigación; el autor original restringe el uso a la exploración de generación de diálogo hablado realista descrita en el informe técnico.
- Solo entrenado en inglés y chino; las salidas en otros idiomas no están soportadas y pueden resultar ininteligibles u ofensivas.
- Riesgo alto de deepfakes y desinformación: la calidad de la voz sintética permite suplantaciones e fraude; el usuario debe verificar la fiabilidad de las transcripciones y no usar el contenido de forma engañosa.
- Usos prohibidos explícitamente: suplantación de voz sin consentimiento registrado, desinformación o suplantación de personas reales, conversión de voz en tiempo real o de baja latencia y generación de ambiencia, Foley o música.
- Hereda los sesgos, errores y omisiones del modelo base (Qwen2.5).
- Puede producir salidas inesperadas, sesgadas o inexactas pese a las optimizaciones.
- No es un modelo de propósito general: no soporta razonamiento, código, matemáticas ni tool calling.
- Esta copia es una redistribución no oficial de los pesos de Microsoft; conviene verificar la procedencia y el estado de la licencia antes de usarla en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una copia reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pitcany/VibeVoice-Large
- Repositorio original en ModelScope: https://www.modelscope.cn/models/microsoft/VibeVoice-Large
- Informe técnico: https://arxiv.org/abs/2508.19205
- Paper LatentLM (base del tokenizador acústico): https://arxiv.org/pdf/2412.08635
- Página del proyecto: https://microsoft.github.io/VibeVoice
- Código: https://github.com/microsoft/VibeVoice
- Variante VibeVoice-1.5B: https://huggingface.co/microsoft/VibeVoice-1.5B
