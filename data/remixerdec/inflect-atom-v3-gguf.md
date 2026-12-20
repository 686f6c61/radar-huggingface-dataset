# remixerdec/Inflect-Atom-v3-GGUF

## Resumen
Inflect-Atom-v3-GGUF es la versión cuantizada en formato GGUF del modelo de síntesis de voz Inflect-Atom-v3, desarrollado originalmente por Owen Song y convertido por remixerdec para el runtime C++/GGML NanoVoice.cpp. Se trata de un modelo de text-to-speech (TTS) extremadamente compacto: su núcleo de síntesis tiene 157.190 parámetros, lo que lo sitúa en la categoría de modelos para edge AI y microcontroladores, con optimización explícita para el ESP32-S3.

La peculiaridad técnica del modelo es que no emplea un vocoder neuronal aprendido: la red predice pitch y envolventes armónicas y de ruido, y una etapa DSP determinista renderiza audio a 24 kHz. Esto elimina dependencias de Python, PyTorch, spaCy o eSpeak en inferencia y permite streaming en tiempo real sobre hardware muy limitado.

Es relevante porque demuestra que es posible obtener seis voces en inglés con calidad utilizable en menos de 1 MB de pesos (0,64 MB en F32, 0,24 MB en Q4_0 y 0,09 MB en Q2_K), algo inusual en el ecosistema TTS actual dominado por modelos de cientos de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta que predice pitch y envolventes armonicas/ruido, seguida de etapa DSP determinista para renderizado de audio |
| Parametros totales | 157.190 (157.202 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | F32 (sin perdida), Q4_0 calibrado (ruta de duracion en F16), Q2_K calibrado (encoder conv, decoder, pitch predictor y output heads en Q2_K; resto de ruta de duracion en Q4_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria ggml) |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces | 6 (cassidy, mark, hope, james y otras no listadas en el extracto) |
| Lexico de pronunciacion | lexicon.alx (ALX2), 8,25 MB, lectura bajo demanda |
| Runtime | NanoVoice.cpp (C++/GGML) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura en dos etapas. La primera es una red neuronal de 157.190 parámetros que, a partir de tokens de fonemas y embeddings de hablante, predice duración, pitch y envolventes armónicas y de ruido. Incluye un encoder convolucional, un decoder, un predictor de pitch, un predictor de duración y una GRU en la ruta de duración. La segunda etapa es un sintetizador DSP determinista que convierte esas predicciones en audio a 24 kHz sin vocoder neuronal.

El entrenamiento original corresponde al autor Owen Song (modelo base owensong/Inflect-Atom-v3); no se dispone en la información proporcionada de detalles sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. La conversión a GGUF preserva byte a byte los tensores PyTorch originales en el fichero F32; las versiones cuantizadas se derivan de él con quantize_atom.py aplicando calibración por capa (se eligen códigos y escalas para minimizar el error de salida de cada capa sobre entradas registradas). El runtime expande los pesos a F32 en carga.

## Capacidades
- Síntesis de voz en inglés con seis voces diferenciadas (cassidy, mark, hope, james y otras).
- Generación de audio a 24 kHz mediante etapa DSP determinista, sin vocoder neuronal.
- Inferencia en CPU y en microcontroladores (optimizado para ESP32-S3) con streaming en tiempo real.
- Ejecución sin dependencias de Python, PyTorch, spaCy ni eSpeak.
- Pronunciación guiada por léxico ALX2 (lexicon.alx) leído bajo demanda, sin cargarse en RAM.
- Salida reproducible: con los mismos tokens de fonema y ruido, el runtime coincide con las features y audio guardados de PyTorch.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio de entrada; es exclusivamente text-to-speech.

## Casos de uso
- Asistentes de voz en dispositivos IoT con ESP32-S3: el modelo cabe en 0,09-0,24 MB en cuantización Q2_K/Q4_0 y está optimizado para streaming en tiempo real, por lo que puede integrarse en firmware de dispositivos con RAM y flash muy limitados.
- Sistemas de aviso y megafonía embebida: permite generar mensajes hablados dinámicamente en inglés en dispositivos de bajo coste sin conexión a la nube, con seis voces para distinguir tipos de aviso.
- Juguetes y dispositivos educativos: síntesis local de frases en inglés con latencia baja y sin dependencias externas, evitando el envío de datos a servidores.
- Prototipado de interfaces de voz offline: útil para desarrolladores que necesitan un TTS funcional en entornos sin GPU ni Python, por ejemplo en pruebas de concepto sobre Raspberry Pi o placas embebidas.
- Aplicaciones de accesibilidad en hardware restringido: lectura de texto en inglés en dispositivos de asistencia con presupuesto de memoria mínimo.
- Generación de audio en pipelines C++: al integrarse con NanoVoice.cpp, puede embeberse en aplicaciones nativas que requieran TTS sin arrastrar un stack de Python/PyTorch.

## Benchmarks y rendimiento
Los datos disponibles comparan las cuantizaciones del GGUF frente a las muestras del modelo original en PyTorch, medidas sobre las seis muestras de voz del repositorio (incluyen diferencias de frontend y ruido):

| Fichero | Contenido | Tamano | Duraciones cambiadas | MCD | Mel80 L1 | F0 RMSE | F0 Corr |
|---|---|---:|---:|---:|---:|---:|---:|
| f32 | Conversion F32 sin perdida, seis voces | 0,64 MB | — | 0,82 dB | 0,402 | 5,28 Hz | 0,971 |
| q4_0 | Q4_0 calibrado, ruta de duracion en F16 | 0,24 MB | 0% | 0,93 dB | 0,461 | 8,58 Hz | 0,917 |
| q2_k | Q2_K calibrado, resto de ruta de duracion en Q4_0 | 0,09 MB | 26% | 1,67 dB | 0,802 | 10,74 Hz | 0,909 |

Las duraciones se midieron frente a F32 sobre 11.280 fonemas (50 frases por voz); un fonema dentro del redondeo de un límite de frame no cuenta como cambiado. No se han publicado resultados de benchmarks estándar (MOS, MMLU, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: menos de 1 MB para los pesos (0,64 MB en F32, 0,24 MB en Q4_0, 0,09 MB en Q2_K); el léxico ALX2 (8,25 MB) se lee bajo demanda y no se carga en RAM.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y microcontroladores. Cualquier GPU moderna puede ejecutarlo, pero no es su objetivo.
- Cabe en consumer GPU y en hardware muy inferior: optimizado para ESP32-S3, por lo que también funciona en Raspberry Pi, placas ARM y cualquier CPU.
- Opciones de despliegue: runtime NanoVoice.cpp (C++/GGML). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: el autor indica optimización para streaming en tiempo real en ESP32-S3; no se proporcionan cifras concretas de latencia o throughput.

## Comparativa con modelos similares
No se dispone en la información proporcionada de modelos comparables de la misma categoría (TTS para edge AI de menos de 1 MB). Como referencia cualitativa, los sistemas TTS neuronales habituales (por ejemplo, modelos basados en vocoder neuronal) manejan órdenes de magnitud más de parámetros y requieren GPU o CPU con más recursos; este modelo se distingue por su tamaño (157.190 parámetros) y por prescindir de vocoder neuronal. No se indican alternativas concretas con datos verificables en la información disponible.

## Limitaciones y advertencias
- Solo soporta inglés; no hay capacidades multilingües.
- La cuantización Q2_K modifica las duraciones en un 26% de los fonemas medidos y degrada MCD (1,67 dB) y F0 RMSE (10,74 Hz) respecto a F32; para máxima fidelidad debe usarse F32 o Q4_0.
- Las métricas de calidad se midieron sobre seis muestras de voz, por lo que la evaluación es limitada.
- No se dispone de datos sobre sesgos del modelo ni sobre evaluación de alucinación (concepto poco aplicable a TTS, pero no se documenta).
- La licencia Apache-2.0 permite uso comercial con atribución y avisos correspondientes; el modelo base es de Owen Song.
- El repositorio tiene tamaño 0,0 GB según metadatos del Hub y solo 258 descargas y 1 like en el momento de la consulta; es un proyecto poco adoptado y sin validación comunitaria extensa.
- Requiere el runtime NanoVoice.cpp para la inferencia; no es compatible con pipelines estándar de Hugging Face (inference: false en la model card).
- El léxico de pronunciación (lexicon.alx, 8,25 MB) es necesario para el frontend y es mucho mayor que los propios pesos del modelo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/remixerdec/Inflect-Atom-v3-GGUF
- Modelo base: https://huggingface.co/owensong/Inflect-Atom-v3
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Script de cuantización: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/quantize_atom.py
- Perfil del autor original: https://huggingface.co/owensong
- Canal de noticias del autor de la conversión: https://t.me/genaimon
