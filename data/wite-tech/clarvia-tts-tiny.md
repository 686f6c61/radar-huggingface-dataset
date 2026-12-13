# wite-tech/clarvia-tts-tiny

## Resumen

clarvia-tts-tiny es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por wite-tech. Se trata de un ajuste fino del modelo base n4ze3m/tiny-voca, un sistema TTS compacto de tipo FastSpeech2 con generador de forma de onda, que ha sido reentrenado desde cero sobre voz turca e incorpora un fonemizador específico para turco. Con 4.536.907 parámetros (incluyendo el generador de forma de onda), es lo bastante pequeño para ejecutarse en un teléfono o en una pestaña del navegador, a unas 25 veces el tiempo real en un solo hilo de CPU.

La relevancia del modelo reside en su fonemizador, que asume la normalización de texto que habitualmente se delega a un paso separado: lee números, fechas, importes monetarios, direcciones, identificadores y sufijos turcos con armonía vocálica, de modo que frases como "Randevunuz 18.11.2026 saat 14:30'da" se pronuncian correctamente sin preprocesado adicional. El modelo se distribuye en formato ONNX (float32, 21 MB) y safetensors (18 MB), con licencia Apache 2.0, lo que facilita su integración en aplicaciones de producción y su uso comercial.

Se publicó en noviembre de 2026 y se actualizó en diciembre del mismo año, con unas 597 descargas y 8 "me gusta" en Hugging Face. Está pensado para asistentes de voz en turco, sistemas de atención telefónica y aplicaciones de accesibilidad que necesiten leer datos estructurados en voz alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca: modelo acústico estilo FastSpeech2 con predictores de duración, tono, sonoridad y energía, más un generador de forma de onda fuente-filtro entrenado con pérdidas adversarias |
| Parámetros totales | 4.536.907 (incluye el generador de forma de onda) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantización | no disponible (pesos publicados en float32; no se documentan otras cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, 21 MB, float32) y safetensors (`model.safetensors`, 18 MB, float32) |
| Frecuencia de muestreo | 24 kHz mono |
| Entrada | 56 símbolos fonéticos con marcas de acento, procedentes de `clarvia_phonemizer` |
| Voces | 10 voces (male_1 a male_5, female_1 a female_5) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca: un modelo acústico de estilo FastSpeech2 con predictores de duración, tono, sonoridad y energía, acoplado a un generador de forma de onda fuente-filtro entrenado con pérdidas adversarias. Se trata de un sistema no autoregresivo, lo que permite una inferencia rápida y determinista. La entrada es una secuencia de 56 símbolos fonéticos con marcas de acento generada por el fonemizador `clarvia_phonemizer`, y la salida es audio mono a 24 kHz.

El entrenamiento se realizó desde cero sobre turco (el inventario fonético del inglés del modelo base no es transferible), manteniendo la arquitectura y la receta de entrenamiento de tiny-voca. Se entrenó durante 190.000 pasos en una sola GPU, de los cuales los últimos 40.000 se hicieron sobre clips corregidos. Los datos consisten en unas 190 horas de voz turca sintética: 41 horas de pocket-tts-turkish en las cuatro voces de asistente (frases generales de Mozilla Common Voice Turkish, CC0, y plantillas de atención al cliente con nombres, números, fechas y direcciones inventados) y 150 horas de Trendyol-TTS en las seis voces diseñadas. Cada clip se alineó forzosamente con sus fonemas mediante `facebook/wav2vec2-lv-60-espeak-cv-ft` y solo se conservaron los 154.000 clips con alineación fiable; los clips con errores de pronunciación del profesor o en la primera palabra de la frase se detectaron con Whisper y se reemplazaron o descartaron antes del ajuste fino final.

## Capacidades

- Síntesis de voz en turco a 24 kHz mono, con 10 voces (5 masculinas y 5 femeninas).
- Lectura contextual de números, fechas, horas, rangos, importes en liras y kuruş, porcentajes, unidades, ordinales, números de casa y pisos, abreviaturas, direcciones de correo y web.
- Manejo de sufijos turcos tras números con armonía vocálica (por ejemplo, "14:30'da" se lee "on dört otuzda").
- Reglas fonéticas turcas: k y g palatales ante vocales anteriores, l clara y oscura, alargamiento de la ğ, vocales con circunflejo y nasal velar.
- Reglas de acentuación: acento final por defecto, sufijos átonos, regla de Sezer para topónimos y lista de excepciones para préstamos y marcas.
- Control en inferencia de velocidad (`speed`), desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`).
- Lectura de identificadores en grupos (teléfonos, números de cuenta y de instalación).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en turco para aplicaciones móviles: el modelo cabe en un teléfono y se ejecuta a unas 25 veces el tiempo real en un solo hilo de CPU, por lo que puede sintetizar respuestas sin conexión a un servidor.
- Atención al cliente telefónica automatizada: el fonemizador lee correctamente números de teléfono, números de cuenta, fechas de cita e importes, lo que evita errores de pronunciación en mensajes como "Borcunuz 1.250,50 TL".
- Lectura de facturas y recibos: convierte importes en liras y kuruş, fechas de vencimiento y direcciones en voz alta con la pronunciación turca correcta, útil en aplicaciones de banca y servicios públicos.
- Sistemas de cita y recordatorios: lee fechas, horas y rangos ("18.11.2026 saat 14:30'da") con sufijos y armonía vocálica, adecuado para recordatorios automáticos en clínicas o administraciones.
- Accesibilidad web: al ejecutarse en ONNX Runtime Web y con un fonemizador en Python puro compatible con Pyodide, puede integrarse en una pestaña del navegador para leer contenido en turco sin instalación.
- Sistemas de megafonía y avisos en comercios o transporte: las 10 voces y los controles de velocidad y tono permiten generar avisos pregrabados con distinta entonación y ritmo.
- Prototipado de investigación en TTS de bajo recurso: al publicarse los pesos en safetensors con los nombres de tensor de tiny-voca y la configuración en `config.json`, sirve como base para ajuste fino en turco u otras lenguas con pocos recursos.

## Benchmarks y rendimiento

La model card menciona una evaluación mediante tasa de error de palabras (WER), pero el texto proporcionado se interrumpe en ese punto y no incluye cifras. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el archivo ONNX float32 ocupa 21 MB y el de safetensors 18 MB, por lo que el modelo completo cabe en menos de 100 MB de memoria en ejecución.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no es necesario para obtener buen rendimiento.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime-web para navegador), PyTorch con la clase `TinyVoca` de tiny-voca, y Python puro para el fonemizador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 25 veces el tiempo real en un solo hilo de CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| clarvia-tts-tiny | 4,5 M | Turco | no aplica | Apache 2.0 | ONNX, safetensors | Hugging Face |
| n4ze3m/tiny-voca (base) | no disponible | Inglés | no aplica | no disponible | no disponible | Hugging Face |
| pocket-tts-turkish | no disponible | Turco | no aplica | no disponible | no disponible | Fuente de datos citada en la model card |
| Trendyol-TTS | no disponible | Turco | no aplica | no disponible | no disponible | Fuente de datos citada en la model card |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo soporta turco; no es multilingüe.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni soporta agentes.
- El entrenamiento se realizó sobre voz sintética (pocket-tts-turkish y Trendyol-TTS), lo que puede introducir artefactos o sesgos acústicos propios de los generadores utilizados.
- El modelo base tiny-voca no está documentado en cuanto a licencia en la información disponible; aunque clarvia-tts-tiny se publica con Apache 2.0, conviene verificar la compatibilidad de licencias si se redistribuye o se modifica.
- No se documentan cuantizaciones distintas de float32, lo que limita optimizaciones de tamaño adicionales.
- No se han publicado cifras de benchmarks (WER u otras) en la información disponible, por lo que no es posible evaluar su calidad objetiva frente a alternativas.
- El fonemizador depende de listas de excepciones y topónimos en texto plano; palabras fuera de esas listas pueden pronunciarse de forma incorrecta.
- Al ser un modelo pequeño, la naturalidad y la expresividad pueden ser inferiores a las de sistemas TTS de mayor tamaño.
- No se documentan sesgos demográficos ni de otro tipo; la evaluación de sesgos queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wite-tech/clarvia-tts-tiny
- Fonemizador: https://huggingface.co/wite-tech/clarvia-phonemizer
- Modelo base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Mozilla Common Voice Turkish (CC0): no disponible en la información proporcionada
- Repositorio de tiny-voca (código): no disponible en la información proporcionada
- Paper o blog de tiny-voca: no disponible en la información proporcionada
