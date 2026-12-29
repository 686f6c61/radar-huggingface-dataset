# wite-tech/clarvia-tts-tiny

## Resumen

clarvia-tts-tiny es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por wite-tech, con 4.536.907 parámetros (incluido el generador de forma de onda). Se trata de un fine-tune del modelo base n4ze3m/tiny-voca adaptado al turco, que incorpora un fonemizador específico (clarvia-phonemizer) capaz de normalizar en una sola pasada números, fechas, importes monetarios, direcciones, porcentajes, unidades y sufijos turcos pospuestos a cifras.

Su relevancia radica en el tamaño extremadamente reducido: 4,5 millones de parámetros y un archivo ONNX cuantizado a INT8 de 5,79 MB (4,89 MB comprimido con brotli). Esto permite ejecución en dispositivo (móvil, navegador o CPU de un solo hilo) a velocidades muy superiores al tiempo real: según el autor, 42,7× tiempo real en WASM de un hilo y 107×/221× en CPU de 1/4 hilos.

El modelo está pensado para asistentes de voz en turco que necesitan leer datos estructurados de forma natural (fechas, teléfonos, matrículas, importes), con 10 voces disponibles, salida a 24 kHz mono y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca: modelo acústico estilo FastSpeech2 con predictores de duración, tono (pitch), sonoridad (voicing) y energía, y generador de forma de onda source-filter entrenado con pérdidas adversariales |
| Parametros totales | 4.536.907 (incluye generador de forma de onda) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por fonemas; no aplica ventana de contexto) |
| Tipos de cuantizacion | FP32, FP16 e INT8 (variantes ONNX); pesos PyTorch en FP32 (safetensors) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_int8.onnx, model_fp16.onnx, model.onnx) y safetensors (model.safetensors, pesos PyTorch FP32) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño tiny-voca: un modelo acústico estilo FastSpeech2 con predictores de duración, pitch, voicing y energía, seguido de un generador de forma de onda source-filter entrenado con pérdidas adversariales. La entrada son 56 símbolos fonéticos con marcas de acento producidos por el fonemizador `clarvia-phonemizer`, y la salida es audio mono a 24 kHz. Aunque el modelo base es tiny-voca (en inglés), los pesos se entrenaron desde cero en turco, ya que el inventario de fonemas del inglés no se traslada al turco.

El entrenamiento se realizó durante 190.000 pasos en una única GPU, de los cuales los últimos 40.000 se hicieron sobre clips corregidos. Las tres variantes ONNX mantienen en FP32 las operaciones de Conv, ConvTranspose, LayerNormalization, vocoder y STFT (ConvInteger=0); las variantes reducidas sintetizan las matrices de STFT/cepstrum en grafo (-2,86 MB, 96,7 dB de SNR frente a constantes estáticas). No se detalla en la información disponible si hubo RLHF o DPO (en un modelo TTS, ese tipo de ajuste no es aplicable de forma estándar).

## Capacidades

- Síntesis de voz en turco a 24 kHz mono con 10 voces: `male_1`, `male_2`, `female_1`, `female_2` (voces de asistente) y `female_3`, `female_4`, `female_5`, `male_3`, `male_4`, `male_5` (voces sintéticas adicionales).
- Lectura normalizada de datos estructurados desde el contexto mediante el fonemizador: fechas (18.11.2026 → "on sekiz Kasım iki bin yirmi altı"), horas y rangos, importes en lira y kuruş, porcentajes, unidades (2,46 TL/kWh), números de teléfono, cuentas e instalaciones leídos por grupos, números de casa y plantas, abreviaturas, direcciones, correos electrónicos y direcciones web.
- Gestión de sufijos turcos tras cifras con armonía vocal (14:30'da → "on dört otuzda").
- Reglas de letras para turco: k y g palatales antes de vocal anterior, l clara y oscura, alargamiento de ğ, vocales con circunflejo y nasal velar.
- Reglas de acento: acento final por defecto, sufijos átonos y regla de Sezer para topónimos.
- Control de entrega en inferencia: parámetros `speed`, `pitch_shift` y `pitch_range`.
- Ejecución en dispositivo: fonemizador en Python puro sin dependencias, núcleo C++20 (74,7 KB en WebAssembly, 24,5 KB brotli, sin Pyodide), SwiftPM para iOS/macOS y JNI/CMake para Android.
- No dispone de capacidad de generación de texto, razonamiento, código ni visión: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para atención al cliente en turco: el modelo lee de forma natural fechas, horas e importes (por ejemplo, "Borcunuz 1.250,50 TL") sin un paso externo de normalización de texto, lo que simplifica el pipeline a un único fonemizador.
- Aplicaciones móviles de recordatorio de citas: genera avisos como "Randevunuz 18 Kasım saat 14:30'da" con la lectura correcta de fecha y hora y sufijo pospuesto, ejecutándose integrado en el dispositivo con un modelo de 5,79 MB.
- Sistemas de notificación de facturación y cobro: lectura de importes en lira y kuruş, porcentajes y unidades tarifarias; adecuado por su tamaño mínimo y velocidad, y por la normalización integrada de moneda.
- Lectura de identificadores en centralitas telefónicas: números de teléfono, cuentas y números de instalación leídos por grupos ("sıfır beş yüz elli beş, yüz yirmi üç..."), un requisito habitual en IVR.
- Asistente web en el navegador: con `onnxruntime-web` + WASM (24,5 KB brotli del fonemizador) y `model_int8.onnx` (4,89 MB brotli), la descarga total en la primera visita es de unos 6,9 MB brotli, viable para un widget de voz sin instalar nada.
- Lectura de direcciones y ubicaciones en navegación o reparto: normaliza abreviaturas y números de portal ("Cumhuriyet Cad. No: 12/4" → "Cumhuriyet Caddesi numara on iki bölü dört"), útil en aplicaciones de transporte o logística.
- Accesibilidad en dispositivos con pocos recursos: al correr a 107× tiempo real en un hilo de CPU, permite leer en voz alta contenidos en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a FP32 y velocidad (medidas sobre 50 frases en turco × 4 voces = 200 clips por modelo, con `onnxruntime-web@1.20.1` WASM SIMD 1 hilo y `onnxruntime` en CPU):

| Variante | Archivo | Tamano bruto | Brotli -11 | Velocidad WASM 1T | CPU 1T / 4T | WER Whisper vs FP32 | Similitud exacta vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| INT8 (recomendada) | `onnx/model_int8.onnx` | 5,79 MB (-72,9%) | 4,89 MB | 42,7× RT (+18,7%) | 107× / 221× | 0,64% (CER 0,17%) | 95,0% |
| FP16 | `onnx/model_fp16.onnx` | 9,52 MB (-55,5%) | 8,07 MB | 36,3× RT | 97× / 211× | 0,29% (CER 0,06%) | 98,0% |
| FP32 (base) | `onnx/model.onnx` | 21,38 MB | 17,21 MB | 36,0× RT | 97× / 212× | 0,00% | 100,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; al tratarse de un modelo TTS, las métricas relevantes son las anteriores.

## Requisitos de hardware

- VRAM en GPU: no requiere. Los tamaños de archivo (5,79 MB en INT8, 9,52 MB en FP16, 21,38 MB en FP32) permiten ejecución íntegra en memoria de cualquier entorno.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU, móvil y navegador. Cualquier GPU puede ejecutarlo, pero no se reportan ventajas.
- GPU de consumidor: cabe de sobra en cualquier GPU y también en CPU sin aceleración.
- Despliegue: `onnxruntime` (Python), `onnxruntime-web` (navegador, WASM SIMD), SwiftPM (iOS/macOS), Android JNI/CMake; pesos PyTorch (`model.safetensors`) para fine-tuning o inferencia con el módulo `tiny_voca`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: 42,7× tiempo real en WASM de 1 hilo; 107×/221× en CPU de 1/4 hilos; 36,0–36,3× tiempos reales en WASM para FP16 y FP32.

## Comparativa con modelos similares

La información disponible no incluye comparativas publicadas con otros modelos TTS. Los puntos de referencia disponibles son las variantes del propio modelo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clarvia-tts-tiny (este) | 4.536.907 | no disponible (entrada por fonemas) | 42,7× RT (WASM 1T), WER 0,64% vs FP32 en INT8 | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| tiny-voca (base) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (n4ze3m/tiny-voca) |
| Otros modelos TTS en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de turco: sólo se reporta idioma `tr`; no es multilingüe y el inventario de fonemas está adaptado al turco.
- Riesgo de errores en la normalización de texto: las reglas de lectura de números, fechas, dinero y direcciones cubren casos frecuentes de asistente telefónico, pero pueden fallar en formatos atípicos (por ejemplo, abreviaturas poco comunes o identificadores muy largos).
- Riesgo de alucinación en sentido estricto no aplica (no genera texto libre), pero sí pueden producirse artefactos acústicos en fonemas o contextos raros, no documentados en la información disponible.
- Sesgos de voz: las 10 voces son sintéticas o de asistente; no hay información sobre diversidad de acentos ni sobre su rendimiento en variantes regionales del turco.
- Tamaño reducido: con 4,5M de parámetros, la naturalidad y prosodia estarán por debajo de modelos TTS grandes; el propio autor indica que FP16 mantiene un WER del 0,29% frente a FP32 y que INT8 baja a 0,64%, asumiendo una pérdida mínima medible.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; debe revisarse si se desean sublicenciar pesos derivados, sin restricciones adicionales conocidas en la información disponible.
- Dependencias de ejecución: la inferencia requiere el fonemizador `clarvia-phonemizer` (Python puro, WASM, SwiftPM o JNI) y el runtime ONNX adecuado a la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wite-tech/clarvia-tts-tiny
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Fonemizador: https://huggingface.co/wite-tech/clarvia-phonemizer
