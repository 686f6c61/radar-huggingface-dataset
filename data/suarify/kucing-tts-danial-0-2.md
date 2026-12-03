# Suarify/kucing-tts-danial-0.2

## Resumen

Danial es un modelo compacto de síntesis de voz (text-to-speech) para malayo, desarrollado por Suarify dentro del proyecto Kucing TTS. El modelo toma texto en malayo y genera audio en formato float32 a 24 kHz con una voz femenina concreta: la voz Eleanor de Kitten TTS 2, clonada al malayo mediante conversión de voz con Chatterbox. La arquitectura combina un front-end de texto (G2P, conversión grafema-fonema) específico del proyecto con un decodificador de tipo source-filter Paradee entrenado sobre los objetivos de voz clonados.

Su principal relevancia es el tamaño: 3,65 millones de parámetros (aproximadamente 4M), con un archivo ONNX cuantizado de 8,06 MB en int8, lo que permite inferencia en CPU a velocidades muy superiores al tiempo real (unas 24 veces en un solo hilo de CPU con ONNX Runtime) y también en navegador mediante WASM (unas 4,4 veces en tiempo real). Esto lo hace adecuado para despliegues en dispositivos con recursos muy limitados, aplicaciones web ligeras o entornos sin GPU.

El modelo se publica bajo licencia Apache 2.0. Es importante señalar que Danial es un modelo independiente de Suarify: no incluye pesos, código ni vectores de voz de Kitten TTS, y solo utiliza como referencia el audio sintetizado a partir del vector de voz Eleanor (licencia Apache 2.0) para la clonación. No está afiliado ni respaldado por los autores de Kitten TTS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee con front-end de texto G2P; grafo ONNX |
| Parámetros totales | 3,65M (≈4M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | int8 (pesos) con constantes fp16; archivo `onnx/model_quantized.onnx` de 8,06 MB |
| Idiomas soportados | malayo (ms) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (modelo cuantizado); repositorio total ≈8,7 MB incluyendo G2P, configuración y código de inferencia |

## Arquitectura y entrenamiento

Danial no es un transformer generativo de texto, sino un sistema TTS en dos etapas. El front-end de texto es el G2P del proyecto, que convierte el texto malayo en una representación fonética. El decodificador es una cabeza source-filter Paradee que transforma esa representación en audio a 24 kHz. La voz objetivo se obtuvo clonando la voz Eleanor de Kitten TTS 2 (vector `voices_en.npz["eleanor"][64]`) al malayo mediante conversión de voz con Chatterbox; el decodificador se entrenó sobre esos objetivos de audio clonados, es decir, sobre un "profesor" de audio malayo generado por Chatterbox.

El modelo no redistribuye pesos, código ni vectores de voz de Kitten TTS: solo se usó audio de referencia sintetizado a partir de su vector de voz Apache 2.0. La versión 0.2 mantiene los pesos de la 0.1 sin cambios y solo modifica el grafo para hacerlo compatible con WebGPU: elimina operaciones en float64 y acota los límites de los slices int64. No se dispone de información sobre el volumen exacto del dataset de entrenamiento, su composición ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS).

## Capacidades

- Síntesis de voz a partir de texto en malayo, con salida float32 a 24 kHz.
- Voz femenina única (clon de Eleanor de Kitten TTS 2 adaptada al malayo).
- Conversión grafema-fonema (G2P) específica para malayo como parte del pipeline.
- Inferencia en CPU muy rápida (aproximadamente 24 veces en tiempo real en un hilo con ONNX Runtime).
- Inferencia en navegador mediante WASM (aproximadamente 4,4 veces en tiempo real) y compatibilidad con WebGPU en la versión 0.2.
- Modelo muy ligero (8,06 MB cuantizado), apto para despliegue en dispositivos con poca memoria.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de contenido en aplicaciones móviles: el modelo puede integrarse en apps Android o iOS para leer noticias, artículos o mensajes en malayo, ya que sus 8 MB cuantizados y la inferencia en CPU a 24 veces tiempo real permiten funcionar sin GPU y con bajo consumo.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de texto en malayo en navegador o en dispositivos de bajo coste, usando la inferencia WASM en el cliente sin enviar datos a un servidor.
- Asistentes de voz embebidos: integración en dispositivos IoT o sistemas empotrados con recursos limitados para respuestas habladas en malayo, gracias al reducido tamaño del modelo y a la velocidad en CPU.
- Audiolibros y podcasts automatizados: generación por lotes de narración en malayo a partir de textos largos, con la ventaja de que el modelo puede ejecutarse en CPU y no requiere infraestructura GPU.
- Prototipado rápido de productos de voz: el modelo sirve para validar experiencias de voz en malayo antes de invertir en modelos TTS mayores, dado su tamaño mínimo y su licencia permisiva.
- Aplicaciones web interactivas: demos o herramientas en el navegador que conviertan texto en voz en tiempo real mediante WebAssembly o WebGPU, sin backend de inferencia.
- Sistemas de anuncios o notificaciones habladas: generación de mensajes cortos en malayo en aplicaciones de transporte, comercio o servicios públicos con latencia baja.

## Benchmarks y rendimiento

Resultados medidos con Whisper large-v3 sobre 40 frases malayas reservadas (no usadas en entrenamiento):

| Métrica | Danial (estudiante) | Profesor (referencia) |
|---|---|---|
| CER medio | 8,43% | 11,64% |
| CER mediana | 4,0% | 4,85% |

Notas: se reporta CER (tasa de error de caracteres), no WER; la transcripción con Whisper es un proxy imperfecto de la percepción humana.

Rendimiento de inferencia:

| Entorno | Velocidad |
|---|---|
| CPU, un hilo, ONNX Runtime | ~24x tiempo real |
| Navegador, WASM | ~4,4x tiempo real |

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo cuantizado ocupa 8,06 MB y puede ejecutarse en CPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede ejecutarlo, pero el diseño está orientado a CPU y navegador.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; también en navegador mediante WASM/WebGPU.
- Opciones de despliegue: ONNX Runtime (CPU), WebAssembly en navegador, WebGPU (versión 0.2), y el paquete Python `kucing` con `Danial("onnx/model_quantized.onnx")` o `Danial.from_pretrained("Suarify/kucing-tts-danial-0.2")`.
- Latencia y throughput: aproximadamente 24 veces en tiempo real en un hilo de CPU y 4,4 veces en navegador con WASM.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Danial (Kucing TTS 0.2) | 3,65M | malayo | ONNX int8 | Apache 2.0 | TTS ultraligero, CPU y navegador |
| Kitten TTS 2 (Eleanor) | no disponible | inglés | no disponible | Apache 2.0 | Fuente de la voz de referencia; no redistribuido |
| Chatterbox | no disponible | multilingüe | no disponible | no disponible | Usado como profesor para clonar la voz al malayo |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo malayo; no soporta otros idiomas.
- Voz única: no hay selección de hablante ni control de estilo o emoción documentado.
- El CER medido con Whisper (8,43% medio) es un proxy imperfecto; la calidad percibida por oyentes humanos puede diferir.
- Riesgo de errores de pronunciación en palabras malayas poco frecuentes, nombres propios, siglas o texto con mezcla de idiomas, debido al front-end G2P.
- No es un modelo de razonamiento ni de texto: no admite tool calling, agentes ni contexto conversacional.
- Licencia Apache 2.0 permite uso comercial, pero no otorga derechos sobre las marcas "Kitten TTS" ni los nombres de voces; el modelo no está afiliado ni respaldado por los autores de Kitten TTS.
- La versión 0.2 cambia solo el grafo (compatibilidad WebGPU); los pesos son idénticos a la 0.1, por lo que los resultados de calidad se mantienen.
- El repositorio es muy pequeño (≈8,7 MB) y tiene pocas descargas (40) y ningún "like" en el momento de la consulta; la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-0.2
- Demo en Gradio Space: https://huggingface.co/spaces/Suarify/kucing-tts-danial-0.2
- Kitten TTS (referencia de la voz, Apache 2.0): no disponible en la información proporcionada
- Chatterbox (herramienta de conversión de voz): no disponible en la información proporcionada
