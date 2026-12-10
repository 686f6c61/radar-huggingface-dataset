# PrinceAlhassanNasamu/tekyerema-tts-kus

## Resumen

Tɛkyerɛma TTS Kusaal es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, afinado desde `facebook/mms-tts-kus` por Prince Nasamu Alhassan dentro del proyecto Tɛkyerɛma, orientado a lenguas ghanesas con pocos recursos. Su propósito es dotar de voz sintética al kusaal, una lengua gur hablada principalmente en el norte de Ghana y en Burkina Faso, que carece de sistemas TTS comerciales viables. El modelo es relevante porque documenta con mediciones reproducibles los problemas típicos del TTS de bajos recursos: tokenizadores a nivel de carácter, vocabularios incompletos y dominio de entrenamiento restringido.

La versión 3 (18 de octubre de 2026) se entrenó durante 28.601 pasos sobre 4.252 fragmentos del Antiguo Testamento (10,5 horas de audio) con filtros de velocidad de habla y de bordes limpios. El vocabulario se amplió para incluir `.`, `ɔ`, `ɛ` y `ʋ`, de modo que la ortografía kusaal y los finales de frase se pronuncian en lugar de descartarse. La voz resultante es masculina.

Con 83 millones de parámetros, el modelo cabe en cualquier GPU de consumo y se distribuye en safetensors con la librería transformers. Su licencia CC BY-NC 4.0 restringe el uso comercial, lo que limita su adopción en productos, pero lo hace adecuado para investigación lingüística, accesibilidad y preservación de lenguas minorizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parámetros totales | 83.013.750 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS a nivel de carácter; sin ventana de contexto declarada) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; admite conversión a fp16/bf16 con herramientas estándar) |
| Idiomas soportados | kusaal (kus) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | no disponible en la información proporcionada |
| Vocabulario del tokenizador | 35 caracteres (sin dígitos ni letras mayúsculas A-Z) |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | facebook/mms-tts-kus |

## Arquitectura y entrenamiento

VITS es un modelo generativo end-to-end que combina un codificador de texto, un predictor de duraciones, un normalizing flow y un decodificador vocacional adversarial, entrenado con pérdidas de reconstrucción, adversariales y de alineamiento monotónico. El tokenizador de MMS-VITS es de nivel de carácter, lo que implica que cualquier símbolo ausente del vocabulario se descarta de forma silenciosa, sin error ni hueco audible. Esta característica, heredada del modelo base, condiciona todo el comportamiento del sistema.

El afinamiento partió de `facebook/mms-tts-kus` y se ejecutó durante 28.601 pasos sobre 4.252 clips del Antiguo Testamento en kusaal (10,5 horas), aplicando filtros de tasa de habla y de bordes limpios. La versión anterior (20.000 pasos) se entrenó sobre el corpus `kusaal_scripture` y se conserva en la revisión `583e3cd12fe559c5f173ffa58ee60d13261eecdb`. El autor documenta que VITS entrena su predictor de duraciones más lentamente que su modelo acústico, lo que producía truncamientos de frase en la versión de 6.000 pasos, y que ampliar el entrenamiento resolvió el síntoma. No se menciona RLHF, DPO ni datos sintéticos en el proceso.

## Capacidades

- Síntesis de voz en kusaal a partir de texto, con salida de forma de onda a través de `VitsModel`.
- Pronunciación de los caracteres propios del kusaal `ɔ`, `ɛ` y `ʋ`, además del punto como final de frase, gracias a la ampliación del vocabulario en la versión 3.
- Voz masculina única; no se documentan variantes de hablante ni control de estilo.
- Lectura de texto no perteneciente a las escrituras: un hablante nativo confirmó que maneja correctamente texto general, aunque el registro suene a lectura.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo de pensamiento, visión, audio de entrada ni comprensión de lenguaje.
- Capacidad multilingüe limitada al kusaal; no se declaran otros idiomas.
- Integración con la librería transformers mediante `AutoTokenizer` y `VitsModel`.

## Casos de uso

- Preservación lingüística y documentación: generar audio de textos kusaal para archivos sonoros y materiales de revitalización, aprovechando que el modelo pronuncia grafemas propios como `ɔ`, `ɛ` y `ʋ` que otros sistemas descartan.
- Accesibilidad para hablantes con dificultades de lectura: convertir avisos, comunicados y textos comunitarios en audio kusaal, con la advertencia de aplicar `lower()` y verbalización de números antes de la síntesis.
- Lectura de contenidos de Wikipedia en kusaal: el propio autor evalúa el modelo sobre 40 líneas de Wikipedia kusaal no vistas durante el entrenamiento, lo que lo hace adecuado para prototipos de lectura automática de artículos.
- Investigación en TTS de bajos recursos: servir como caso de estudio reproducible de los fallos de tokenizadores a nivel de carácter, con scripts de medición de truncamiento y cobertura disponibles en el repositorio del proyecto.
- Interfaces de voz para agentes comunitarios: el autor documenta su uso en el runtime `tekyerema-distill-agent-v2` para comandos hablados, siempre que se aplique el pipeline de normalización (`verbalize_numbers`, `sayable_segments`) y el enrutado de palabras no pronunciables a otra voz.
- Educación y alfabetización: generar material de práctica auditiva para aprendices de kusaal, aceptando el registro de lectura propio de los datos de escritura.
- Pruebas de calidad de TTS en lenguas gur: emplear las métricas CER y SI-SDR publicadas como referencia para comparar futuros sistemas.

## Benchmarks y rendimiento

El autor publica una evaluación de ida y vuelta sobre 40 líneas de Wikipedia kusaal no vistas, sintetizadas y transcritas por un reconocedor de kusaal:

| Métrica | Voz anterior | facebook/mms-tts-kus | v3 |
|---|---|---|---|
| CER (menor es mejor) | 0,472 | 0,457 | 0,381 |
| Claridad SI-SDR | 17,8 dB | 23,6 dB | 21,5 dB |
| Velocidad | 12,6 car/s | 13,0 car/s | 11,0 car/s |

Medición de truncamiento a 20.000 pasos, comparando duración sintetizada frente a duración humana:

| Dominio | Ratio duración sintetizada / humana |
|---|---|
| Escrituras | 0,89 |
| Comandos de agente | 0,54 |

Cobertura de caracteres sobre 6.945 comandos reales de agente (corpus `tekyerema-distill-agent-v2`):

| Voz | Texto crudo | Tras `.lower()` | Tras `.lower()` + verbalización de números |
|---|---|---|---|
| tekyerema-tts-eng | 6,8% | 1,2% | 0,00% |
| tekyerema-tts-twi | 10,4% | 5,5% | 0,01% |
| tekyerema-tts-hau | 12,0% | 6,8% | 0,00% |
| tekyerema-tts-kus | 12,6% | 8,0% | 1,72% |
| tekyerema-tts-ewe | 12,8% | 7,6% | 0,00% |

Descomposición de caracteres descartados en 1.411 comandos kusaal: 50,9% dígitos, 36,3% letras mayúsculas y 12,8% caracteres genuinamente no pronunciables. Tras `lower()` y verbalización, el residuo del 1,72% corresponde a `c` y puntuación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 83 millones de parámetros; aproximadamente 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti, GTX 1650, RTX 2060, RTX 3050, RTX 4060 y superiores; también funciona en CPU para síntesis por lotes.
- Opciones de despliegue: transformers con PyTorch (ruta documentada por el autor), exportación a ONNX y conversión a otros runtimes de inferencia; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; la velocidad de habla medida es de 11,0 caracteres por segundo en la salida de audio, no un dato de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| tekyerema-tts-kus (v3) | 83 M | no disponible | kusaal | CC BY-NC 4.0 | CER 0,381; SI-SDR 21,5 dB |
| facebook/mms-tts-kus | 83 M (aprox.) | no disponible | kusaal | no disponible en la información proporcionada | CER 0,457; SI-SDR 23,6 dB |
| tekyerema-tts-eng | no disponible | no disponible | inglés | no disponible | 0,00% de caracteres descartados tras normalización |
| tekyerema-tts-twi | no disponible | no disponible | twi | no disponible | 0,01% de caracteres descartados tras normalización |

La comparación con otros sistemas TTS multilingües comerciales no está disponible en la información proporcionada. Frente a su modelo base, la versión 3 mejora el CER en 0,076 puntos y reduce la tasa de caracteres descartados tras normalización, a costa de una caída de 2,1 dB en SI-SDR y de una velocidad de habla más lenta.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier producto o servicio de pago requiere autorización expresa del autor.
- Registro de lectura: los únicos datos de voz disponibles son escrituras, por lo que la voz lee en lugar de conversar; el registro no se generaliza aunque la cobertura de fonemas sí lo haga.
- Tokenizador de nivel de carácter con 35 entradas: cualquier carácter fuera del vocabulario se descarta en silencio, sin error ni hueco audible.
- Ausencia total de letras mayúsculas `A`-`Z` y de dígitos en el vocabulario: es obligatorio aplicar `text.lower()` y verbalizar los números antes de la síntesis; sin ello se pierde el 12,6% de los caracteres en comandos reales.
- Residuo del 1,72% tras normalización: el carácter `c` no existe en el vocabulario, por lo que «cedis» se pronuncia «edis», un fallo crítico en confirmaciones de pago.
- Riesgo de truncamiento de frase: el predictor de duraciones puede acortar oraciones; a 20.000 pasos la duración era 0,54 veces la humana en comandos de agente.
- Sesgo de dominio: el modelo se entrenó exclusivamente con texto bíblico, lo que puede introducir un estilo arcaizante o prosodia inadecuada en otros contextos.
- Una sola voz masculina; sin control de hablante, emoción ni velocidad.
- Sin evaluación independiente más allá de las métricas del autor y de la opinión de un hablante nativo; el reconocedor empleado en la evaluación de ida y vuelta no se especifica.
- Idiomas soportados limitados al kusaal; no debe usarse con texto en otras lenguas sin enrutado previo a otra voz.
- Fecha de creación del repositorio posterior a la de actualización declarada en los metadatos, lo que conviene verificar antes de fijar una revisión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-kus
- Modelo base: https://huggingface.co/facebook/mms-tts-kus
- Revisión de la voz anterior: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-kus/tree/583e3cd12fe559c5f173ffa58ee60d13261eecdb
- Repositorio del proyecto Tɛkyerɛma (scripts `TTS/measure_truncation.py`, `TTS/speak_mixed.py`, `overnight/exp003_tts_coverage.py`, `overnight/exp003b_tts_fix.py`, `AGENT/agent_core.py`): no disponible la URL exacta en la información proporcionada
- Paper de VITS: no disponible en la información proporcionada
- Paper de MMS (Massively Multilingual Speech): no disponible en la información proporcionada
