# Suarify/kucing-tts-eda-0.2

## Resumen

Eda es un modelo compacto de síntesis de voz (text-to-speech) para malayo, desarrollado por Suarify dentro del proyecto Kucing TTS. Convierte texto en malayo en audio de 24 kHz mediante una arquitectura de decodificador source-filter Paradee, entrenada sobre objetivos de voz derivados de la voz Eleanor de Kitten TTS 2. El modelo resuelve el problema de disponibilidad de TTS ligero y desplegable en entornos con recursos limitados para una lengua de bajos recursos como el malayo.

La relevancia del modelo está en su tamaño: 3,65 millones de parámetros y un artefacto ONNX cuantizado de 8,06 MB, lo que permite inferencia en CPU a velocidades muy superiores al tiempo real (aproximadamente 24x en un hilo de CPU con ONNX Runtime) y también en navegador mediante WASM (aproximadamente 4,4x). Esto lo sitúa en la categoría de TTS embebible, no en la de modelos generativos de gran escala.

La versión 0.2 mantiene los pesos de la 0.1 e introduce un grafo compatible con WebGPU, eliminando operaciones en float64 y acotando los límites de slice int64. El modelo se distribuye con licencia Apache-2.0 y su front-end de texto es un G2P propio del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee (TTS); front-end G2P para malayo |
| Parametros totales | 3,65 M (aproximadamente 4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en pesos con constantes fp16 (artefacto `onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelo cuantizado de 8,06 MB); repo total de aproximadamente 8,7 MB con G2P, configuración y código de inferencia |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de decodificador source-filter Paradee, un esquema de síntesis que separa la fuente glotal del filtro vocal, entrenado sobre objetivos de audio en malayo clonados con Chatterbox a partir de la voz Eleanor de Kitten TTS 2. El front-end de texto es el G2P del propio proyecto, encargado de la conversión grafema-fonema para malayo. La salida es audio float32 a 24 kHz.

Según la model card, no se incluyen pesos, código ni vectores de voz de Kitten TTS: solo se usó audio de referencia sintetizado a partir del vector de voz pico-en Eleanor (Apache-2.0) como objetivo de entrenamiento. El decodificador se entrenó sobre audio docente en malayo clonado con Chatterbox, generado por el propio equipo. No se detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos no están disponibles.

## Capacidades

- Síntesis de voz a partir de texto en malayo, con salida float32 a 24 kHz.
- Conversión grafema-fonema integrada para malayo mediante el G2P del proyecto.
- Clonación de voz: la voz objetivo se deriva de la voz Eleanor de Kitten TTS 2, adaptada al malayo.
- Inferencia en CPU con ONNX Runtime, con un rendimiento aproximado de 24x tiempo real por hilo.
- Inferencia en navegador mediante WASM, con un rendimiento aproximado de 4,4x tiempo real.
- Compatibilidad con WebGPU en la versión 0.2 (grafo sin operaciones float64 y con límites de slice int64 acotados).
- No dispone de tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura de contenido en malayo: el modelo puede narrar artículos, noticias o documentación en malayo con una latencia muy baja en CPU, adecuado para pipelines de publicación automatizada.
- Asistencia por voz en aplicaciones móviles o de escritorio: con 8,06 MB de pesos cuantizados, puede integrarse en apps que necesiten TTS sin conexión y sin GPU.
- Accesibilidad: conversión de texto a voz para lectores de pantalla en malayo, ejecutándose localmente en el dispositivo del usuario y preservando la privacidad del contenido.
- Síntesis en el navegador: gracias al soporte WASM y WebGPU, puede ofrecer TTS en aplicaciones web sin enviar texto a un servidor, útil para interfaces de voz interactivas.
- Generación de audio para prototipos y demos: su velocidad de aproximadamente 24x tiempo real permite generar grandes lotes de audio de prueba en un solo hilo de CPU para validar productos de voz.
- Sistemas de respuesta por voz de bajo coste: en combinación con un modelo de lenguaje, puede actuar como capa de salida hablada en asistentes para malayo donde el presupuesto de cómputo es limitado.
- Investigación en TTS para lenguas de bajos recursos: sirve como referencia reproducible de un pipeline G2P más decodificador source-filter entrenado con datos sintéticos de clonación.

## Benchmarks y rendimiento

Evaluación con Whisper large-v3 sobre 40 frases en malayo reservadas (no usadas en entrenamiento):

| Metrica | Eda (estudiante) | Referencia docente |
|---|---|---|
| CER medio | 8,43 % | 11,64 % |
| CER mediana | 4,0 % | 4,85 % |

La model card advierte que se trata de CER (no WER) y que la transcripción de Whisper es un proxy imperfecto de la percepción humana. En cuanto a velocidad: aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime y aproximadamente 4,4x en navegador con WASM. No se han publicado resultados de benchmarks adicionales (por ejemplo, MOS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo está pensado para CPU. El artefacto ONNX cuantizado ocupa 8,06 MB, por lo que cabe holgadamente en cualquier GPU consumer si se desea acelerar.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime o WebGPU puede ejecutarlo, dado su tamaño reducido.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el caso de uso principal es CPU (un solo hilo) y navegador.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), WebAssembly en navegador, WebGPU (versión 0.2), y el paquete Python `kucing` con `Eda.from_pretrained(...)` o carga directa del archivo ONNX.
- Latencia y throughput: aproximadamente 24x tiempo real por hilo de CPU y aproximadamente 4,4x en WASM; no se dispone de cifras de latencia absoluta por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Eda (Kucing TTS 0.2) | 3,65 M | no aplica | malayo | Apache-2.0 | ONNX int8 | 8,06 MB; 24x tiempo real en CPU |
| Kitten TTS 2 (Eleanor) | no disponible | no aplica | ingles | Apache-2.0 | no disponible | Fuente de la voz de referencia; no se redistribuyen sus pesos |
| Alternativas TTS multilingues de gran escala | no disponible | no aplica | varios | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta malayo; no hay evidencia de calidad en otros idiomas.
- El CER medio de 8,43 % medido con Whisper indica errores de pronunciación o inteligibilidad en una parte de las frases; la mediana de 4,0 % sugiere que los errores se concentran en casos concretos.
- Riesgo de alucinación o artefactos acústicos inherente a los modelos TTS pequeños entrenados con datos sintéticos; no se documentan evaluaciones de naturalidad (MOS) ni de robustez ante texto fuera de dominio.
- La voz se deriva de la voz Eleanor de Kitten TTS 2; la model card aclara que no se redistribuyen pesos ni vectores de Kitten y que el modelo no está afiliado ni respaldado por los autores de Kitten TTS.
- La licencia Apache-2.0 permite uso comercial, pero no concede derechos sobre marcas ni implica endorsement; deben respetarse las atribuciones indicadas por el autor.
- El modelo se distribuye sin pipeline declarado en Hugging Face y con un repositorio de 0,0 GB según los metadatos, lo que puede indicar que los artefactos no están completamente indexados o disponibles en el repo; conviene verificar la integridad de los archivos antes de usarlo en producción.
- No hay información sobre sesgos lingüísticos, dialectos del malayo ni comportamiento ante números, siglas o préstamos del inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-eda-0.2
- Demo Gradio: https://huggingface.co/spaces/Suarify/kucing-tts-eda-0.2
- Kitten TTS (fuente de la voz de referencia, Apache-2.0): no disponible en la información proporcionada
- Paper o blog técnico del modelo: no disponible en la información proporcionada
- Repositorio de código del proyecto Kucing: no disponible en la información proporcionada
