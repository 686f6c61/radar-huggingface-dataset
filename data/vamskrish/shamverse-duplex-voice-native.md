# vamskrish/shamverse-duplex-voice-native

## Resumen

ShamVerse Counterpoint es un proyecto de investigación sobre voz nativa en modo dúplex, publicado por el usuario vamskrish en Hugging Face. El repositorio no contiene un modelo de lenguaje generativo, sino una cabecera causal de escucha supervisada de 113.762 parámetros que consume fotogramas alineados de micrófono y de referencia de reproducción de 20 ms y predice la actividad de habla del usuario y las interrupciones solapadas durante la reproducción.

El componente se entrena desde cero con mezclas construidas a partir de grabaciones reales de LibriSpeech (CC BY 4.0) combinadas con ruido y eco simulados, con cohortes de hablantes disjuntas entre entrenamiento, validación y prueba. La propuesta aborda la detección causal de barge-in, un problema relevante para sistemas conversacionales de voz full-duplex, aunque el propio autor advierte de que la simulación no valida calidad real en llamadas en vivo.

El repositorio incluye código de entrenamiento, inferencia acotada, verificación de artefactos, el checkpoint en safetensors, resultados de benchmark en JSON y manifiestos de datos. Según el tamaño declarado del repositorio (0,0 GB), los artefactos publicados son de pequeño tamaño y no hay pesos de un modelo de voz generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabecera causal de escucha con estado GRU acotado (predicción de actividad de habla e interrupciones) |
| Parámetros totales | 113.762 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana causal de fotogramas de 20 ms, estado GRU acotado) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (etiquetada como research-only en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La cabecera consume fotogramas alineados de 20 ms de micrófono y de referencia de reproducción y, mediante un estado GRU acotado que nunca observa fotogramas futuros, predice actividad de habla del usuario e interrupciones solapadas durante la reproducción. La causalidad está verificada empíricamente: error de prefijo futuro 0 y equivalencia por chunks con error máximo de 1,91e−6.

El Benchmark del 21 de diciembre de 2026 usó mezclas controladas de grabaciones reales de LibriSpeech con ruido y eco simulados, en cohortes de hablantes disjuntas: 350 actualizaciones del optimizador y conjuntos de 1.600/240/320 mezclas de entrenamiento, validación y prueba. En una GPU T4 de Kaggle se midieron F1 de solapamiento en test retenido del 84,84 % frente a una línea base energética ajustada en validación del 65,13 %, y F1 de actividad de habla del usuario del 87,48 %. Los episodios de falso disparo cayeron de 290/320 a 35/320, pero las detecciones de interrupción válidas en 320 ms bajaron de 215/217 a 180/217 (37 episodios positivos perdidos frente a 2 de la línea base), y la latencia mediana de detección subió de 40 ms a 80 ms (p95 de 120 ms a 280 ms). El cálculo del modelo exclusivamente fue de 0,303 ms/fotograma de mediana y 0,443 ms en p95.

## Capacidades

- Predicción de actividad de habla del usuario a partir de audio de micrófono y referencia de reproducción alineada.
- Detección causal de interrupciones solapadas (barge-in) durante la reproducción.
- Procesamiento en tiempo real por fotogramas de 20 ms con estado GRU acotado.
- Verificación de causalidad estricta (sin acceso a fotogramas futuros).
- Inferencia acotada y determinista con checkpoint finito (455.984 bytes, SHA-256 `26341556abf3f8157a96e1d73d01ba7f4cfd2b4aaa4d244dfda9acdfe7ec28d4`).
- No incluye generación de voz, cancelación de eco acústico, diálogo full-duplex en vivo, identificación de hablante ni despliegue en producción.

## Casos de uso

- Investigación de barge-in en sistemas de voz: la cabecera permite medir detección causal de interrupciones en mezclas controladas con LibriSpeech, útil para comparar umbrales y líneas base energéticas antes de pasar a grabaciones reales.
- Prototipado de agentes de voz full-duplex: se puede integrar como módulo de escucha en un bucle de referencia de 20 ms para estudiar transiciones entre reproducción y captura del usuario.
- Evaluación de pipelines de eco y ruido: al construir mezclas con eco y ruido simulados, sirve para analizar el impacto de estas condiciones en la precisión y el retardo de detección.
- Auditoría de causalidad en tiempo real: dado que la verificación de prefijo futuro es exacta, es adecuado para validar invariantes de sistemas de streaming con ventanas deslizantes.
- Docencia e investigación reproducible: el repositorio aporta notebook de Kaggle/Colab, manifiestos y resultados JSON para reproducir el benchmark en GPU de gama media (T4).
- Estudio de métricas de admisión de datos: los audits de AMI e ICSI documentan criterios de separación de participantes y soporte de solapamiento, aplicables al diseño de protocolos de datos para detección de turnos.

## Benchmarks y rendimiento

Resultados medidos en GPU T4 de Kaggle (mezclas controladas con LibriSpeech, ruido y eco simulados):

| Métrica | Modelo | Línea base energética ajustada en validación |
|---|---|---|
| F1 de solapamiento (test retenido) | 84,84 % | 65,13 % |
| F1 de actividad de habla del usuario | 87,48 % | No disponible |
| Episodios de falso disparo | 35/320 | 290/320 |
| Detecciones de interrupción válidas en 320 ms | 180/217 | 215/217 |
| Episodios positivos perdidos | 37 | 2 |
| Latencia mediana de detección (solo detecciones correctas) | 80 ms | 40 ms |
| Latencia p95 de detección (solo detecciones correctas) | 280 ms | 120 ms |
| Latencia de cálculo del modelo | 0,303 ms/fotograma (mediana), 0,443 ms (p95) | No disponible |
| Error de prefijo futuro causal | 0 | No aplica |
| Error máximo de equivalencia por chunks | 1,91e−6 | No aplica |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible; el componente no es un modelo de lenguaje ni de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el checkpoint ocupa 455.984 bytes y la cabecera tiene 113.762 parámetros, por lo que cabe en cualquier GPU y en CPU.
- GPU recomendadas: no hay una recomendación específica; los resultados se midieron en una GPU T4 de Kaggle y el cálculo del modelo es de 0,303 ms/fotograma de mediana.
- Cabe en GPU de consumo: sí, sin datos de límites concretos en la información disponible.
- Opciones de despliegue: inferencia acotada mediante `audio_inference.py` con librería pytorch; también notebook ejecutable en Kaggle/Colab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,303 ms/fotograma de mediana y 0,443 ms en p95 en cálculo del modelo; la latencia de detección con el pipeline simulado fue de 80 ms de mediana y 280 ms en p95.

## Comparativa con modelos similares

No disponible. La model card no cita modelos comparables de la misma categoría, y el componente es una cabecera de escucha causal de 113.762 parámetros sin publicación comparable en la información proporcionada.

## Limitaciones y advertencias

- Simulación controlada, no calidad real de dúplex: las grabaciones de LibriSpeech son reales, pero los solapamientos, el eco y el ruido están construidos; no se debe tratar la salida como control fiable de interrupciones en una llamada en vivo.
- El checkpoint es una cabecera experimental de escucha; no se establece generación de voz, cancelación de eco acústico, diálogo full-duplex en vivo, identificación de hablante ni despliegue en producción.
- No se publican grabaciones ni identidades de hablantes.
- El resultado piloto audiovisual de 240/240 no es un benchmark de voz.
- La puerta inicial de admisión de datos reales AMI (22 de diciembre de 2026) falló antes del entrenamiento: una grabación de validación carecía del soporte de solapamiento preregistrado; no se entrenó ni liberó modelo y no se relajaron umbrales ni ventanas.
- La auditoría de ICSI (22 de diciembre de 2026) concluyó que todas las reuniones pertenecen a un único componente conectado de participantes, por lo que no es posible una partición disjunta real bajo el contrato preregistrado; no se adquirió audio ni se lanzó entrenamiento en GPU.
- Licencia no disponible en los metadatos del repositorio; la model card lo etiqueta como research-only, lo que impide asumir uso comercial sin autorización expresa.
- En comparación con la línea base, el modelo reduce falsos disparos pero pierde detecciones de interrupción y aumenta la latencia de detección.
- Riesgo de sobreajuste a condiciones simuladas de eco y ruido; no hay datos sobre sesgos por idioma o hablante más allá de LibriSpeech en inglés.
- El repositorio declara un tamaño de 0,0 GB y 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-duplex-voice-native
- Notebook privado en Kaggle (versión 1): https://www.kaggle.com/code/vams2krish/shamverse-timbre-counterpoint-native-audio?scriptVersionId=385876172
- LibriSpeech (OpenSLR): https://openslr.org/12
- Pista relacionada Motion + Sound: https://huggingface.co/vamskrish/shamverse-motion-sound-native
- Pista relacionada Streaming AV Agent: https://huggingface.co/vamskrish/shamverse-streaming-av-native
- Archivos citados en la model card (sin URL directa en la información): `train_audio.py`, `ShamVerse_Native_Audio_Timbre_Counterpoint.ipynb`, `audio_inference.py`, `verify_artifacts.py`, `RELEASE-NOTES.md`, `counterpoint.safetensors`, `counterpoint-results.json`, `manifest.json`, `EXPERIMENT-V2.md`, `ARCHITECTURE-CORRECTION.pdf`, `architecture-correction.tex`, `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `run-reference.ipynb`, `reference-run.json`, `source-map.json`, `restore_source.py`, `COUNTERPOINT-AMI-ADMISSION-RESULTS.md`, `COUNTERPOINT-ICSI-ADMISSION-RESULTS.md`, `COUNTERPOINT-ICSI-ADMISSION-AGGREGATE.json`.
