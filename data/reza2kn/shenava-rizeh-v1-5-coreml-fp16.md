# Reza2kn/Shenava-Rizeh-v1.5-CoreML-fp16

## Resumen

Shenava-Rizeh-v1.5-CoreML-fp16 es la exportación a Core ML del modelo de reconocimiento automático del habla (ASR) Shenava Rizeh v1.5, desarrollado por Reza2kn. Se trata de un modelo transducer (RNN-T) basado en arquitectura Zipformer2 con aproximadamente 60 millones de parámetros, especializado en transcripción de persa (farsi) y con soporte secundario de inglés. Esta versión concreta está empaquetada en formato Core ML con precisión fp16 y está pensada para ejecución local en dispositivos Apple (iOS 16 o superior y macOS 13 o superior), incluyendo CPU, GPU y Neural Engine.

El modelo es un fine-tune de `dkaraush/tinyasr` (en-fa) y se distribuye como tres grafos separados (encoder, decoder y joiner) que deben encadenarse mediante un bucle de decodificación RNN-T, a diferencia de la versión 1.0 del mismo proyecto, que era un modelo CTC de un solo archivo. La relevancia actual reside en que permite transcripción de voz persa completamente en el dispositivo, sin conexión a red, con un tamaño de repositorio de 0,3 GB y latencias del orden de decenas de milisegundos por ventana de 30 segundos en hardware Apple Silicon.

La ficha cubre las especificaciones del paquete Core ML, su pipeline de decodificación, los requisitos de preprocesado de audio y las limitaciones derivadas de su licencia GPL-3.0 y de su enfoque monolingüe hacia el persa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 RNN-T (transducer), exportado a Core ML ML Program |
| Parámetros totales | ~60 M (modelo base Shenava-Rizeh-v1.5) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (3000 frames fbank), padding exacto hasta 3000 frames |
| Tipos de cuantización | fp16 (encoder principal, con islas fp32 en reducciones, softmax y normalizaciones); int4 (bloques de 32, activaciones fp16) en paquete alternativo |
| Idiomas soportados | persa (fa) principal; inglés (en) presente en el vocabulario pero enmascarado en decodificación por defecto |
| Licencia | GPL-3.0 (heredada de tinyasr) |
| Formato de pesos | `.mlpackage` (Core ML); también disponibles `.tzf` int4, ONNX fp16 y sherpa-onnx fp32/int8 en repos hermanos |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer RNN-T con encoder Zipformer2 de unos 60 M de parámetros, fine-tuneado desde `dkaraush/tinyasr` para persa e inglés. La exportación Core ML divide el modelo en tres grafos: un encoder que recibe features fbank de 80 bins (1×3000×80) y devuelve 748 frames de 512 dimensiones ya proyectadas para el joiner; un decoder que consume los dos últimos tokens y produce un vector de 512; y un joiner que combina un frame del encoder con la salida del decoder y emite logits sobre un vocabulario de 2080 tokens.

La innovación técnica principal de este paquete es la estrategia de "islas fp32": una exportación puramente fp16 derivaba alrededor de un 12 % en Neural Engine y hacía que 3 de 8 clips decodificaran de forma distinta, por lo que se mantienen en fp32 las reducciones, el softmax y las normalizaciones. Con ello, todos los compute units coinciden con el modelo PyTorch fp32 dentro del 0,1 %. El padding se enmascara de forma exacta en la convolución de subsampling ConvNeXt, en los bordes de downsampling y en las escalas de borde de las convoluciones causales, de modo que un clip corto rellenado a 3000 frames produce la misma salida que sin padding. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en persa (farsi) con salida de texto token a token.
- Soporte de vocabulario inglés presente en el modelo, aunque la decodificación por defecto enmascara el bloque inglés (ids 32–1055) como mecanismo de selección de idioma.
- Decodificación greedy incluida en `run_coreml.py` y soporte de beam search (beam 4 sin LM, beam 16 con LM) para los resultados publicados.
- Fusión con modelo de lenguaje n-grama (KenLM, 4-grama) mediante el parche del motor tinyasr, con α = 0,2 y β = 1,5.
- Ejecución on-device en iOS 16+/macOS 13+ sobre CPU, GPU y Neural Engine.
- Manejo exacto de padding y audio de distinta duración hasta 30 s por ventana.
- No dispone de tool calling, capacidades de agente, visión ni audio generation; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de voz persa en aplicaciones iOS y macOS sin conexión: el paquete Core ML se integra directamente en apps nativas y ejecuta la inferencia en el dispositivo, lo que evita enviar audio a servidores y cumple con requisitos de privacidad.
- Dictado por voz en persa dentro de apps de productividad: con latencias de 71 ms por ventana de 30 s en GPU de M2, la respuesta es suficientemente rápida para dictado interactivo.
- Subtitulado y transcripción de reuniones o notas de voz: se trocea el audio en silencios detectados por VAD y se procesan ventanas de hasta 30 s, encadenando las salidas del transducer.
- Asistentes de voz locales en dispositivos Apple: el modelo puede alimentar un pipeline de comandos de voz en persa sin depender de la nube, usando el paquete int4 cuando el tamaño de la app sea prioritario.
- Investigación en ASR de bajos recursos: el repositorio incluye scripts de exportación (`export_coreml.py`, `cmq2.py`) y comprobaciones de paridad (`run_coreml.py`, `reference/`) que permiten reproducir y auditar el proceso de cuantización y exportación.
- Evaluación comparativa de motores ASR persas: el modelo participa en el espacio PersianASR-TrippleThreat, lo que facilita comparar su calidad frente a otros sistemas con y sin LM.
- Procesado por lotes en macOS para archivos de audio largos: dividiendo por silencios VAD y ejecutando en CPU o GPU según el compromiso latencia/consumo.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Uniform Triple Threat (benchmark completo, motor tinyasr + KenLM, beam 16) | 3.201 (puesto 4 en el ranking PersianASR-TrippleThreat) |
| Mismo motor sin LM | 3.692 |
| Error del grafo Core ML fp16 frente a fp32 (8 clips, M2) | 0,08 % |
| Tokens idénticos fp16 vs fp32 | 8/8 en todos los compute units |
| Latencia por ventana de 30 s en M2 (CPU / GPU / ALL) | 248 / 71 / 110 ms |
| Latencia paquete int4 en M2 (CPU / GPU / ALL) | 235 / 732 / 800 ms |
| Diferencia fp32 vs int4 en salidas del encoder | ~9 % (atribuible a la cuantización) |
| PyTorch int4 vs Core ML int4 (M2) | dentro del 0,08 % |
| TT del modelo PyTorch int4 vs fp32 (mitad reservada, sin LM, beam 4) | 4,45 vs 4,35 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder fp16 ocupa 144 MB en disco; el paquete int4, 67 MB. El decoder y el joiner suman 2,6 + 2,1 MB. La memoria en ejecución no se detalla en la información disponible.
- GPU recomendadas: hardware Apple con Neural Engine o GPU integrada (M1, M2 y posteriores); verificado en un Mac con M2.
- Cabe en dispositivos consumer: sí, está diseñado para iPhone, iPad y Mac con iOS 16+/macOS 13+ (fp16) o iOS 18+/macOS 15+ (int4).
- Opciones de despliegue: Core ML nativo en apps Apple; para otras plataformas existen los repos hermanos sherpa-onnx (fp32/int8) y ONNX fp16, además del formato `.tzf` int4 para el motor tinyasr en CPU/WASM.
- Latencia y throughput: 71 ms por ventana de 30 s en GPU de M2 con fp16; el paquete int4 es más lento en GPU/ANE por la descompresión de pesos y equivalente en CPU. Se recomienda fp16 con `.cpuAndGPU` o `.all` para velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Shenava-Rizeh-v1.5-CoreML-fp16 | ~60 M | 30 s por ventana | fa, en (enmascarado) | GPL-3.0 | Core ML |
| Shenava-Rizeh-v1.5 (base) | ~60 M | 30 s por ventana | fa, en | GPL-3.0 | `.tzf` int4, PyTorch |
| Shenava-Rizeh-v1.5-sherpa-onnx | ~60 M | 30 s por ventana | fa, en | GPL-3.0 | ONNX fp32/int8 |
| dkaraush/tinyasr (modelo origen) | no disponible | no disponible | en, fa | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR persas en la información proporcionada, más allá del ranking PersianASR-TrippleThreat donde este modelo ocupa el puesto 4.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o distribución debe cumplir las obligaciones copyleft de la GPL, incluida la publicación del código fuente derivado. Es un caveat importante para productos propietarios.
- No es un sustituto directo del archivo Core ML de la versión 1.0: v1.0 era CTC y v1.5 es transducer, por lo que la app debe implementar un bucle de decodificación RNN-T en lugar de un argmax CTC.
- El modelo está orientado al persa; el bloque inglés debe enmascararse en decodificación y el soporte de inglés no está pensado como uso principal.
- Ventana máxima de 30 s: para audio más largo es necesario trocear por silencios detectados con VAD.
- El paquete int4 introduce una diferencia de aproximadamente el 9 % en las salidas del encoder respecto a fp32, atribuible a la cuantización; puede degradar la calidad en casos límite.
- Una exportación puramente fp16 sin islas fp32 deriva en Neural Engine, por lo que no debe sustituirse la configuración de precisión sin verificar la paridad.
- No se detallan en la información disponible sesgos conocidos, tasas de alucinación ni evaluación de robustez ante acentos o ruido.
- El preprocesado de features debe coincidir exactamente (fbank Kaldi, 16 kHz, ventana 25 ms, shift 10 ms, 80 bins mel de 20 a 7600 Hz, `snip_edges = false`); cualquier desviación degrada la transcripción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-CoreML-fp16
- Modelo base Shenava-Rizeh-v1.5: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Versión sherpa-onnx: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-sherpa-onnx
- Versión ONNX fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-ONNX-fp16
- Ranking PersianASR-TrippleThreat: https://huggingface.co/spaces/Reza2kn/PersianASR-TrippleThreat
- Parche del motor tinyasr (fusión KenLM): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5/tree/main/engine
