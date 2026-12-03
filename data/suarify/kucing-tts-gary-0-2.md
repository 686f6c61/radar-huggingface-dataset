# Suarify/kucing-tts-gary-0.2

## Resumen

Gary 0.2 es un modelo compacto de síntesis de voz (text-to-speech) para malayo, desarrollado por Suarify dentro del proyecto Kucing TTS. El modelo genera audio a 24 kHz a partir de texto en malayo y está diseñado para ejecutarse en entornos con recursos muy limitados: sus 3,65 millones de parámetros y un fichero ONNX cuantizado de 8,06 MB lo sitúan en la categoría de TTS ultraligero, apto para CPU e incluso para navegador mediante WebAssembly.

La particularidad del modelo es su origen vocal: la voz objetivo se clonó a partir del vector de voz Eleanor de Kitten TTS 2 (licencia Apache-2.0) mediante conversión de voz con Chatterbox, y el decodificador es una cabeza source-filter Paradee entrenada sobre esas muestras de referencia en malayo. El front-end textual es un sistema G2P propio del proyecto. Según el autor, no se redistribuye ningún peso, código ni vector de voz de Kitten TTS; solo se usó audio sintetizado como referencia de timbre.

La versión 0.2 no modifica los pesos respecto a 0.1: el cambio consiste en un grafo compatible con WebGPU (sin operaciones en float64 y con límites de slice int64 acotados), lo que habilita la inferencia en navegador. Su relevancia actual radica en demostrar que un TTS de calidad aceptable para una lengua de recursos medios como el malayo puede caber en menos de 10 MB y ejecutarse a velocidad muy superior al tiempo real en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador neural con cabeza source-filter Paradee; front-end G2P para malayo |
| Parametros totales | 3,65 M (≈4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | int8 en pesos con constantes fp16 (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del fichero de pesos | 8,06 MB (repo total ≈8,7 MB) |
| Fecha de creacion | 2026-11-29 |
| Descargas en Hugging Face | 39 |

## Arquitectura y entrenamiento

El modelo combina un front-end de conversión grafema-fonema (G2P) específico para malayo con un decodificador neural cuya salida pasa por una cabeza source-filter Paradee. Esta familia de cabezas modela la señal de voz separando una fuente de excitación (pulsos glotales) de un filtro que representa el tracto vocal, lo que permite generar audio inteligible con muy pocos parámetros en comparación con los vocoders neuronales convencionales.

El entrenamiento se realizó sobre audio profesor en malayo clonado con Chatterbox a partir del vector de voz Eleanor de Kitten TTS 2 (`voices_en.npz["eleanor"][64]`). El autor declara explícitamente que no se incluyen pesos, código ni vectores de voz de Kitten TTS en el paquete, y que la licencia Apache-2.0 de Kitten TTS ampara la construcción sobre él con atribución, sin implicar respaldo de sus autores. No se detalla en la model card el número de horas de audio de entrenamiento, la composición del corpus ni si hubo etapas de ajuste fino adicionales.

La innovación técnica destacable es la eficiencia extrema: el grafo ONNX se ha validado para WebGPU eliminando operaciones en float64 y acotando los índices int64 en las operaciones de slice, lo que permite ejecutar el modelo en navegador mediante WebAssembly y WebGPU sin degradar los pesos.

## Capacidades

- Síntesis de voz en malayo a partir de texto plano, con salida float32 a 24 kHz.
- Clonación de timbre: reproduce la voz Eleanor de Kitten TTS 2 mediante audio profesor generado con Chatterbox.
- Ejecución en CPU: aproximadamente 24 veces más rápido que el tiempo real en un solo hilo con ONNX Runtime.
- Ejecución en navegador: aproximadamente 4,4 veces más rápido que el tiempo real mediante WebAssembly y WebGPU.
- API de inferencia sencilla en Python (`Gary("onnx/model_quantized.onnx")` o `Gary.from_pretrained(...)`) y script de línea de comandos (`infer.py`).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones móviles en malayo: el tamaño de 8 MB permite empaquetar el modelo dentro de la propia aplicación sin depender de servicios en la nube, y la velocidad de 24x en CPU garantiza respuestas casi instantáneas.
- Asistentes de voz para kioscos o dispositivos empotrados: al ejecutarse en un solo hilo de CPU con ONNX Runtime, puede desplegarse en hardware de bajo coste (Raspberry Pi y similares) para leer información al usuario en malayo.
- Accesibilidad web: integración mediante WebGPU/WASM en un navegador para leer contenido de páginas en malayo a usuarios con discapacidad visual, sin enviar texto a servidores externos y preservando la privacidad.
- Prototipado rápido de productos de voz en malayo: el repo incluye G2P, configuración y código de inferencia (≈8,7 MB en total), lo que permite tener un pipeline funcional en minutos para validar ideas antes de invertir en un TTS mayor.
- Generación de avisos pregrabados para sistemas de megafonía o telefonía: la salida a 24 kHz es suficiente para mensajes hablados y el coste computacional permite generar lotes grandes de frases en una sola máquina.
- Investigación en TTS de bajos recursos: sirve como línea base reproducible para lenguas con pocos datos, ya que el autor publica el CER medido con Whisper large-v3 sobre 40 frases retenidas y el método de destilación desde un modelo profesor clonado.
- Demostraciones interactivas en Spaces: el propio autor mantiene un Gradio Space que ilustra el despliegue del modelo en la infraestructura de Hugging Face.

## Benchmarks y rendimiento

Evaluación del autor con Whisper large-v3 sobre 40 frases en malayo retenidas (nunca usadas en entrenamiento). La métrica es CER (tasa de error de caracteres), no WER; el propio autor advierte que la transcripción de Whisper es un proxy imperfecto de la percepción humana.

| Metrica | Gary 0.2 (estudiante) | Profesor (referencia) |
|---|---|---|
| CER medio | 8,43 % | 11,64 % |
| CER mediana | 4,0 % | 4,85 % |

| Escenario de ejecucion | Velocidad relativa |
|---|---|
| ONNX Runtime, 1 hilo de CPU | ≈24x tiempo real |
| Navegador (WASM/WebGPU) | ≈4,4x tiempo real |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquier configuración; el fichero de pesos es de 8,06 MB y la huella en memoria es mínima.
- GPU recomendadas: no requiere GPU; funciona en CPU de un solo hilo. Cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada, incluidos navegadores.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), WebAssembly/WebGPU en navegador, el paquete Python `kucing` con la clase `Gary`, y el script `infer.py` incluido en el repo.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en navegador, según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gary 0.2 (Suarify) | 3,65 M | Malayo | ONNX int8 | Apache-2.0 | TTS ultraligero, ejecutable en navegador |
| Kitten TTS 2 (Eleanor) | No disponible | Inglés | No disponible | Apache-2.0 | Fuente del timbre de referencia; no se redistribuye |
| Piper (voces malayas) | No disponible | Malayo (entre otras) | ONNX | MIT (mayoritariamente) | TTS ligero para CPU, ecosistema más amplio |
| Coqui XTTS v2 | ≈467 M | Multilingüe | PyTorch | Coqui Public Model License | Clonación de voz de alta calidad, mucho más pesado |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo soporta malayo; no se ha validado para otros idiomas y el front-end G2P es específico de esa lengua.
- El CER medio del 8,43 % implica errores de pronunciación o inteligibilidad en una parte no trivial de las frases; la mediana del 4 % indica que la mayoría de frases son correctas, pero la cola de errores es relevante para producción.
- La evaluación se hizo con Whisper large-v3 como proxy, no con oyentes humanos; el rendimiento percibido puede diferir.
- Riesgo de alucinación acústica y artefactos en entradas atípicas (nombres propios, siglas, números, préstamos no cubiertos por el G2P) no cuantificado en la model card.
- La voz se clonó a partir de un vector de voz de Kitten TTS 2; aunque el autor declara que no se redistribuyen activos de Kitten, la licencia Apache-2.0 no concede derechos sobre marcas ni implica respaldo, y el uso comercial del timbre clonado debería revisarse jurídicamente.
- El modelo no es un producto oficial de Kitten TTS ni está afiliado a sus autores.
- El repo tiene un tamaño de 0,0 GB reportado por Hugging Face y solo 39 descargas, lo que sugiere un ecosistema de validación externa muy limitado.
- No se documentan sesgos demográficos ni de género en la voz generada; al derivar de un único vector de voz, la diversidad de timbres es nula.
- La versión 0.2 solo cambia el grafo para WebGPU; los pesos son idénticos a 0.1, por lo que los resultados de calidad no varían entre ambas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-0.2
- Demo Gradio Space: https://huggingface.co/spaces/Suarify/kucing-tts-gary-0.2
- Kitten TTS (referencia del timbre, Apache-2.0): no disponible en la información proporcionada
- Paper o blog técnico del modelo: no disponible en la información proporcionada
- Repositorio de código del proyecto Kucing: no disponible en la información proporcionada
