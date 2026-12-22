# wryworks/GLiDE-0.4B-Android-ONNX

## Resumen

GLiDE-0.4B-Android-ONNX es una conversión cuantizada a 4 bits en formato ONNX del modelo de decisión fastino/GLiDE-0.4B, realizada por WryWorks Labs y no publicada oficialmente por Fastino. El modelo original responde preguntas de opción múltiple en una sola pasada y devuelve una probabilidad para cada opción, por lo que se encuadra en la categoría de modelos de decisión y clasificación de texto, no en la de generación libre.

La relevancia de esta versión concreta está en el despliegue: se distribuye como un único archivo de 294 MB (más un tokenizador de 2 MB) que se ejecuta en la CPU de un teléfono Android con ONNX Runtime. En un Samsung Galaxy S10 5G (Snapdragon 855, Android 12) con 4 hilos, mide 0,68 s por pregunta (mediana de 185 tokens), carga en 1,2 s y consume 528 MB en ejecución con un pico de 771 MB. Mantiene el 97,1 % de las respuestas principales idénticas al original en fp32 sobre 969 prompts en PC y el 98,8 % sobre 160 prompts en teléfono.

El modelo base es un encoder de 0,4B parámetros derivado de Ettin-encoder-400m (Johns Hopkins University CLSP, licencia MIT), distribuido bajo Fastino Community License. Está orientado a inglés y a decisiones cotidianas: listas de tareas, reglas de planificación, menús y elecciones diarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base: Ettin-encoder-400m), exportado a ONNX y cuantizado con GPTQ |
| Parametros totales | 0,4B (modelo base GLiDE-0.4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits simétrico en bloques de 32 para capas lineales y tabla de palabras; capas QKV de atención en 8 bits; readout final en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Fastino Community License (license: other, license_name: fastino-community) |
| Formato de pesos | ONNX (294 MB) + tokenizador (2 MB); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder de 0,4B parámetros construido sobre Ettin-encoder-400m. Esta versión no ha sido reentrenada: WryWorks cargó los pesos originales en el modelo ModernBERT estándar, verificó las probabilidades contra las publicadas por Fastino (diferencia máxima de 0,0044), exportó a ONNX y aplicó cuantización GPTQ con 320 prompts de ajuste que no forman parte del conjunto de test. Las capas QKV de atención conservan 8 bits y el resto de capas lineales usan 4 bits simétricos en bloques de 32, disposición para la que ONNX Runtime tiene sus kernels más rápidos en teléfono. La tabla de palabras queda en 4 bits y el readout final en precisión completa.

En una simulación que redondeaba solo las capas lineales sobre los mismos 969 prompts, la coincidencia de respuesta principal con fp32 fue del 94,7 % con 4 bits plano, del 96,0 % con GPTQ de 4 bits y del 97,3 % con GPTQ de 4 bits más QKV en 8 bits. No se menciona en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Respuesta a preguntas de opción múltiple en una sola pasada, devolviendo una probabilidad por opción mediante softmax sobre las puntuaciones de salida.
- Clasificación de texto (pipeline declarado: text-classification).
- Salida de 255 puntuaciones; solo las primeras corresponden a las opciones de la pregunta.
- Sensibilidad al objetivo: con un objetivo explícito en el prompt acertó 57 de 60 veces; sin él, 8 de 60 (10 elecciones de juego de cartas, cada una con las opciones en 6 órdenes).
- Ejecución en dispositivo (on-device) en CPU de Android con ONNX Runtime, sin conexión a red.
- No se documentan capacidades de generación libre de texto, código, matemáticas, visión, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistentes de decisión en aplicaciones Android sin conexión: el modelo evalúa opciones y devuelve probabilidades por alternativa en 0,68 s por pregunta en un Snapdragon 855, lo que permite integrarlo en flujos de UI que necesitan respuesta inmediata sin llamadas a servidor.
- Gestión de listas de tareas y priorización: con prompts del tipo "¿qué hago primero?" y opciones generadas por la app, el modelo ordena alternativas; el prompt wrapper de `decide.py` debe replicarse exactamente.
- Reglas de planificación y menús: clasificación de elecciones cotidianas (menús, horarios, selección de opciones) en inglés, ámbito para el que se construyó el conjunto de evaluación de 969 prompts.
- Automatización de decisiones en juegos y simuladores: el ejemplo de la model card muestra elecciones de cartas con probabilidades por opción (por ejemplo, 0,97 para una opción frente a 0,028 y 0,002 para las demás), útil para agentes de juego con reglas fijas.
- Filtrado y enrutado previo en pipelines móviles: usar las probabilidades para descartar opciones con confianza baja antes de escalar a un modelo mayor en servidor, aprovechando que el modelo cabe en 528 MB de memoria en ejecución.
- Evaluación de preferencias en formularios y encuestas: puntuar alternativas discretas en inglés con una pasada por pregunta, sin necesidad de generar texto.
- Prototipado de modelos de decisión en investigación: el repositorio incluye `decide.py` como ejemplo completo reproducible con `onnxruntime`, `tokenizers` y `numpy`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia de respuesta principal con fp32 (PC, 969 prompts) | 97,1 % |
| Coincidencia de respuesta principal con fp32 (telefono, 160 prompts) | 98,8 % |
| Precision frente a respuestas de referencia (original fp32) | 78,3 % |
| Precision frente a respuestas de referencia (esta version) | 78,8 % |
| Acierto con objetivo en el prompt | 57 de 60 |
| Acierto sin objetivo en el prompt | 8 de 60 |
| Latencia por pregunta (Galaxy S10 5G, 4 hilos) | 0,68 s (mediana de 185 tokens) |
| Tiempo de carga | 1,2 s |
| Memoria en ejecucion / pico | 528 MB / 771 MB |

Simulación de redondeo sobre los mismos 969 prompts:

| Redondeo | Coincidencia con fp32 |
|---|---|
| 4 bits plano | 94,7 % |
| GPTQ 4 bits | 96,0 % |
| GPTQ 4 bits con QKV en 8 bits | 97,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 528 MB en ejecución y 771 MB de pico en un Galaxy S10 5G; el archivo de modelo ocupa 294 MB más 2 MB de tokenizador.
- GPU recomendadas: no se documentan; el caso de uso principal es CPU de teléfono Android con ONNX Runtime 1.32.0 y 4 hilos.
- Cabe en GPU de consumo: no hay datos de despliegue en GPU en la información disponible; por tamaño (0,4B en 4 bits) es viable en cualquier GPU con unos pocos GB de memoria, pero no se aportan cifras verificadas.
- Opciones de despliegue: ONNX Runtime en Android (`com.microsoft.onnxruntime:onnxruntime-android`), ONNX Runtime en escritorio con Python (`onnxruntime`, `tokenizers`, `numpy`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,68 s por pregunta en Snapdragon 855; no se publica throughput agregado.
- Nota de telemetría: el paquete Android de ONNX Runtime informa de uso a Microsoft por defecto; se desactiva con `ORT_DISABLE_TELEMETRY=1` antes de cargar y eliminando el proveedor `ai.onnxruntime.TelemetryInitializer` del manifiesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.4B-Android-ONNX (esta version) | 0,4B, 4 bits | No disponible | ONNX | Fastino Community | Hugging Face, 29 descargas |
| fastino/GLiDE-0.4B (original) | 0,4B, fp32 | No disponible | Pesos originales | Fastino Community | Hugging Face |
| Ettin-encoder-400m | 0,4B | No disponible | Pesos originales | MIT | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión de opción múltiple) no está disponible en la información proporcionada. Frente al original, esta versión reduce el tamaño a 294 MB y habilita ejecución en CPU de teléfono a costa de una pérdida del 2,9 % de coincidencia de respuesta principal en PC.

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado únicamente con `en`; no hay datos de rendimiento en castellano ni en otros idiomas.
- No es un modelo generativo: devuelve 255 puntuaciones y solo las primeras corresponden a las opciones; no produce texto libre.
- El prompt wrapper de `decide.py` debe usarse exactamente como está escrito; cambios en el formato degradan los resultados.
- Dependencia fuerte del objetivo: sin un objetivo explícito en el prompt, el acierto cae de 57/60 a 8/60 en el experimento de la model card.
- Respuestas ajustadas: cuando la diferencia entre la primera y la segunda opción es pequeña, debe tratarse como empate.
- Riesgo de alucinación y sesgo: no se documentan análisis de sesgo ni tasas de error fuera del conjunto de evaluación propio de WryWorks (969 prompts escritos por el propio conversor).
- Restricción de licencia: Fastino Community License; las organizaciones con ingresos anuales superiores a 10 millones de dólares necesitan un acuerdo propio con Fastino para uso comercial en producción, y los productos comerciales deben mostrar "Built with Fastino GLiDE".
- No apto para decisiones médicas, legales, financieras o de seguridad, según la propia model card.
- Telemetría activada por defecto en ONNX Runtime para Android; requiere configuración explícita para desactivarla.
- Conversión no oficial: WryWorks Labs no está afiliado a Fastino; la precisión de 78,8 % se midió contra respuestas escritas por el propio conversor, no contra un benchmark público independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX
- Modelo base: https://huggingface.co/fastino/GLiDE-0.4B
- Paper original: https://arxiv.org/abs/2611.26509
- Ejemplo de uso: `decide.py` incluido en el repositorio del modelo
- Licencia: archivo `LICENSE` en el repositorio del modelo (Fastino Community License)
- Licencia del modelo base Ettin-encoder-400m: `licenses/Ettin-encoder-400m-LICENSE` (MIT)
