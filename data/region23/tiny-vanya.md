# region23/tiny-vanya

## Resumen

Tiny Vanya (en ruso, Малёк Ванёк) es un modelo de síntesis de voz (text-to-speech) de pequeno tamano desarrollado por el usuario region23, orientado especificamente al idioma ruso con soporte secundario de ingles. Con 36 millones de parametros y un peso de aproximadamente 150 MB por voz en float32, el modelo esta disenado para ejecutarse integramente en el dispositivo, sin necesidad de GPU ni conexion a internet, tanto en CPU de portatil como en servidores sin acelerador e incluso en iPhone o Mac mediante Core ML.

El modelo resuelve el problema de la sintesis de voz rusa de baja latencia y bajo coste computacional en entornos con recursos limitados. Ofrece dos voces predefinidas, una masculina (M1) y otra femenina (F1), y genera audio mono a 24 kHz. Su relevancia actual radica en la combinacion de un tamano muy reducido con una velocidad de inferencia notable (77x tiempo real en 4 hilos de CPU con ONNX Runtime, 93x con Core ML en un Mac mini M4 Pro) y una inteligibilidad alta segun la propia model card.

La arquitectura subyacente no se detalla en la informacion disponible, aunque la presencia de un checkpoint acustico y un vocoder separado en la ruta de PyTorch sugiere un diseno en dos etapas (modelo acustico mas vocoder neural). El modelo se distribuye con pesos en formato ONNX y Core ML, ademas de checkpoints PyTorch, y cuenta con una licencia OpenRAIL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo acustico mas vocoder segun los checkpoints PyTorch) |
| Parametros totales | 36 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta texto de cualquier longitud, procesado oracion por oracion) |
| Tipos de cuantizacion | No disponible (se mencionan pesos float32; en navegador 44 MB por voz) |
| Idiomas soportados | Ruso (principal), ingles (palabras y frases) |
| Licencia | OpenRAIL |
| Formato de pesos | ONNX, Core ML, PyTorch (.pt) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo mas alla de que se compone de un checkpoint acustico (`acoustic-m1.pt`) y un vocoder (`vocoder.pt`) en la ruta de PyTorch, lo que apunta a un pipeline clasico de TTS en dos fases: generacion de representacion acustica intermedia y sintesis de forma de onda mediante vocoder neural. El modelo produce audio mono a 24 kHz.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card si documenta innovaciones a nivel de preprocesado linguistico: restauracion automatica de la letra ё en aproximadamente 84.000 palabras, resolucion contextual del acento en 312 homografos comunes, expansion de numeros, horas y fechas al ruso, y lectura en ingles de palabras escritas en alfabeto latino. Tambien se describe un mecanismo de marcado opcional para forzar el acento (`+`), el foco de una pregunta (`^`) y el control de entonacion mediante puntuacion.

## Capacidades

- Sintesis de voz en ruso con dos voces: masculina (M1) y femenina (F1).
- Lectura de frases y palabras en ingles dentro de textos rusos, incluyendo siglas (que se deletrean con nombres de letras rusas salvo excepciones del diccionario ingles).
- Procesamiento de texto de cualquier longitud, dividido automaticamente en oraciones.
- Normalizacion de numeros, horas y fechas, que se deletrean en ruso.
- Restauracion automatica de ё y resolucion contextual del acento en homografos.
- Control de entonacion mediante puntuacion (interrogacion, exclamacion, pausas con coma, guion, dos puntos, puntos suspensivos).
- Marcado opcional para acento forzado (`+`) y foco de pregunta (`^`).
- Ajuste de velocidad (`--speed`), tono (`--pitch-shift`) y rango tonal (`--pitch-range`) en inferencia.
- Ejecucion offline en CPU, servidor sin GPU, iPhone y Mac mediante Core ML, y en navegador mediante ONNX.
- No se menciona soporte de tool calling, agentes ni otras capacidades multimodales.

## Casos de uso

- Lectura por voz en aplicaciones de accesibilidad: el modelo puede convertir texto en audio en tiempo real en el propio dispositivo, sin conexion, lo que lo hace adecuado para lectores de pantalla en moviles o portatiles con recursos limitados.
- Asistentes de voz locales para dispositivos del hogar: al ejecutarse en CPU a 77x tiempo real, permite respuestas habladas en ruso con baja latencia en hardware embebido o servidores sin GPU.
- Audiolibros y narracion de contenido: la capacidad de procesar texto de cualquier longitud oracion por oracion y el control de velocidad y tono permiten generar narraciones largas de forma automatizada.
- Educacion de idiomas: la lectura de palabras y frases en ingles dentro de textos rusos, junto con el control de velocidad, facilita materiales de aprendizaje bilingues.
- Sistemas de anuncios y avisos automatizados: la expansion de horas, fechas y numeros en ruso lo hace idoneo para locuciones de transporte, citas medicas o recordatorios.
- Prototipado rapido de interfaces de voz en navegador: la demo publica y los pesos ONNX ligeros (44 MB en navegador) permiten integrar TTS sin infraestructura de servidor.
- Aplicaciones iOS y macOS: la ruta Core ML permite incorporar sintesis de voz nativa en apps de Apple con aceleracion por hardware.

## Benchmarks y rendimiento

La model card proporciona metricas de velocidad e inteligibilidad, pero no benchmarks estandar comparativos (MMLU, HumanEval, GSM8K no aplican a un modelo TTS). Se recogen los datos disponibles:

| Metrica | Valor |
|---|---|
| Velocidad (ONNX Runtime, 4 hilos CPU) | 77x tiempo real |
| Velocidad (Core ML, Mac mini M4 Pro) | 93x tiempo real |
| Tasa de error de caracteres en ruso (Whisper) | ~0,3 % |
| Tasa de error de palabras en ingles (Whisper) | 2-3 % |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Parametros | 36 millones |
| Tamano por voz (float32) | ~150 MB |
| Tamano en navegador | 44 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU. En float32 ocupa aproximadamente 150 MB por voz, por lo que la memoria necesaria es minima.
- GPU recomendadas: no son necesarias. La model card no menciona requisitos de GPU.
- GPU de consumo: irrelevante para el caso de uso; el modelo cabe holgadamente en cualquier sistema, incluido un iPhone o un Mac.
- Opciones de despliegue: ONNX Runtime (CPU), Core ML (iPhone y Mac), PyTorch, y ejecucion en navegador mediante ONNX.
- Latencia y throughput: 77x tiempo real en 4 hilos de CPU con ONNX Runtime; 93x con Core ML en un Mac mini M4 Pro. El procesamiento es oracion por oracion, lo que permite streaming por frases.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos TTS rusos comparables (parametros, contexto, rendimiento, licencia) que permitan una comparacion rigurosa. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- Solo se documentan dos voces (M1 y F1); no hay clonacion de voz ni voces adicionales.
- El idioma principal es el ruso; el soporte de ingles se limita a palabras y frases, con una tasa de error de palabras del 2-3 %, superior a la del ruso.
- La resolucion automatica del acento cubre 312 homografos y la restauracion de ё unas 84.000 palabras; fuera de esos casos, el usuario debe marcar manualmente el acento o la ё, lo que puede producir lecturas incorrectas en texto no revisado.
- No se detalla la arquitectura ni el proceso de entrenamiento, lo que dificulta evaluar sesgos o procedencia de los datos.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede haber errores de pronunciacion en palabras desconocidas, nombres propios o siglas no cubiertas por el diccionario.
- La licencia OpenRAIL incluye restricciones de uso; conviene revisar sus clausulas antes de un despliegue comercial, especialmente en lo relativo a usos prohibidos.
- El modelo esta pensado para ejecucion en dispositivo; no se documentan garantias de calidad en entornos de alta concurrencia ni en produccion a gran escala.
- La fecha de creacion indicada (2026) y la version v0.4.12 sugieren un proyecto en desarrollo activo, con posible inestabilidad de API entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/region23/tiny-vanya
- Demo en navegador: https://makeitbeta.ru/tinyvanya/
- Repositorio de pesos (descarga via `hf download region23/tiny-vanya --revision v0.4.12`): https://huggingface.co/region23/tiny-vanya/tree/v0.4.12
- Wheel de Python: https://huggingface.co/region23/tiny-vanya/resolve/v0.4.12/code/tiny_vanya-0.4.12-py3-none-any.whl
