# Suarify/kucing-tts-arif-0.2

## Resumen

Arif 0.2 es un modelo compacto de síntesis de voz (text-to-speech) para malayo, desarrollado por Suarify dentro del proyecto Kucing TTS. Se trata de un modelo independiente que clona la voz "Eleanor" del modelo Kitten TTS 2 en malayo mediante conversión de voz con Chatterbox, y cuyo decodificador es una cabeza source-filter Paradee entrenada sobre esos objetivos de voz. El front end de texto para malayo es el G2P propio del proyecto.

Con solo 3,65 millones de parámetros (aproximadamente 4M), el modelo está pensado para inferencia extremadamente ligera: el archivo `onnx/model_quantized.onnx` ocupa 8,06 MB con pesos int8 y constantes fp16, y el repositorio completo ronda los 8,7 MB incluyendo G2P, configuración y código de inferencia. Esta escala lo hace apto para despliegue en CPU, navegador (WASM) e incluso entornos con recursos muy limitados.

Su relevancia actual radica en la combinación de tamaño mínimo, licencia Apache-2.0 y velocidad de inferencia (~24x tiempo real en un hilo de CPU con ONNX Runtime, ~4,4x en navegador con WASM), lo que lo convierte en una opción práctica para TTS en malayo en aplicaciones embebidas o de borde, un idioma con relativamente pocos recursos abiertos de síntesis de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee (cabeza de síntesis) con front end G2P para malayo; grafo ONNX |
| Parámetros totales | 3,65M (≈4M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | int8 (pesos) con constantes fp16 en `onnx/model_quantized.onnx` |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador source-filter Paradee que genera audio a partir de representaciones derivadas del texto, con un front end G2P específico para malayo que convierte texto a fonemas. La voz objetivo se obtuvo clonando el vector de voz "Eleanor" de Kitten TTS 2 (`voices_en.npz["eleanor"][64]`) en malayo mediante conversión de voz con Chatterbox; el decodificador se entrenó sobre ese audio profesor clonado en malayo. Según la model card, no se incluyen pesos, código ni vectores de voz de Kitten TTS en el paquete: solo se usó audio de referencia sintetizado a partir de su vector de voz Apache-2.0.

La versión 0.2 introduce un grafo seguro para WebGPU: elimina operaciones en float64 y acota los límites de slice int64, manteniendo los pesos sin cambios respecto a 0.1. El modelo produce audio float32 a 24 kHz. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables típicamente a TTS, pero no confirmado).

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto de entrada, con salida float32 a 24 kHz.
- Conversión de texto a fonemas mediante G2P propio del proyecto para malayo.
- Clonación de timbre de voz: reproduce el timbre "Eleanor" de Kitten TTS 2 adaptado al malayo.
- Inferencia en CPU con ONNX Runtime (~24x tiempo real en un hilo).
- Inferencia en navegador vía WASM (~4,4x tiempo real) y compatibilidad con WebGPU en la versión 0.2.
- API Python sencilla (`kucing.Arif`) y script de inferencia (`infer.py`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones móviles o de escritorio en malayo: el modelo puede sintetizar frases como "Selamat pagi, apa khabar?" con una huella de 8 MB, adecuada para apps con presupuesto de almacenamiento mínimo.
- Asistentes de voz embebidos en dispositivos de borde: al ejecutarse a ~24x tiempo real en un solo hilo de CPU, permite generar respuestas habladas en tiempo real sin GPU.
- Síntesis de voz en el navegador: con WASM (~4,4x tiempo real) y el grafo WebGPU-safe de la versión 0.2, se puede integrar en aplicaciones web sin backend de inferencia.
- Accesibilidad para contenido en malayo: conversión de artículos, notificaciones o mensajes a audio para usuarios con discapacidad visual, aprovechando la licencia Apache-2.0 para uso comercial.
- Prototipado rápido de productos de voz: el tamaño reducido del repositorio (~8,7 MB) y la API simple permiten integrar TTS en demos y pruebas de concepto con coste de infraestructura mínimo.
- Generación de avisos y anuncios automatizados: lectura de textos cortos en sistemas de megafonía, transporte o atención telefónica básica donde se requiere una voz consistente en malayo.

## Benchmarks y rendimiento

Medido con Whisper large-v3 sobre 40 frases en malayo reservadas (no usadas en entrenamiento):

| Métrica | Arif 0.2 (estudiante) | Referencia profesor |
|---|---|---|
| CER medio | 8,43% | 11,64% |
| CER mediana | 4,0% | 4,85% |
| Velocidad CPU (1 hilo, ONNX Runtime) | ~24x tiempo real | no disponible |
| Velocidad navegador (WASM) | ~4,4x tiempo real | no disponible |

Nota: se trata de CER (character error rate), no WER, y la transcripción con Whisper es un proxy imperfecto de la percepción humana. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo int8 de 8,06 MB requiere un consumo de memoria despreciable (por debajo de 100 MB incluyendo runtime).
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime; no se especifican modelos concretos. Para WebGPU, navegadores con soporte WebGPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada; también en navegador.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), WASM en navegador, WebGPU; API Python `kucing.Arif` y script `infer.py`.
- Latencia y throughput: ~24x tiempo real en un hilo de CPU y ~4,4x en navegador con WASM, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arif 0.2 (Suarify) | 3,65M | Malayo | Apache-2.0 | ONNX | TTS compacto, ~8 MB, CPU/navegador |
| Kitten TTS 2 (Eleanor) | no disponible | Inglés | Apache-2.0 | no disponible | Fuente del vector de voz de referencia; no se redistribuyen sus pesos |
| Alternativas TTS en malayo | no disponible | Malayo | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos TTS de malayo en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta malayo (ms); no se documentan otros idiomas.
- Calidad medida con Whisper large-v3 como proxy (CER 8,43% medio), no con evaluación humana; la percepción real puede diferir.
- Riesgo de errores de pronunciación en palabras no cubiertas por el G2P de malayo o en préstamos lingüísticos.
- No es un producto oficial de Kitten TTS ni está afiliado o respaldado por sus autores; "Kitten TTS" y los nombres de voces se usan solo como atribución factual.
- Aunque la licencia es Apache-2.0, el uso de la identidad de voz "Eleanor" puede estar sujeto a consideraciones de atribución y marcas; revisar antes de uso comercial de la voz.
- Sin datos publicados sobre sesgos, alucinación (no aplica en el sentido de generación de texto) ni robustez ante entradas ruidosas o fuera de dominio.
- El repositorio indica tamaño 0.0 GB en la información de Hugging Face, en contraste con los ~8,7 MB descritos en la model card; verificar el contenido real antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-arif-0.2
- Demo Gradio: https://huggingface.co/spaces/Suarify/kucing-tts-arif-0.2
