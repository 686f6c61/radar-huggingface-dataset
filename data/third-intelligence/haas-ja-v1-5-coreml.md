# third-intelligence/Haas-ja-v1.5-CoreML

## Resumen

Haas-ja-v1.5-CoreML es la conversión a Core ML de Haas-ja-v1.5, un modelo de reconocimiento automático de voz (ASR) en japonés desarrollado por third-intelligence. Su objetivo es ejecutar transcripción de voz completamente en dispositivo (on-device) en macOS 15+ e iOS 18+, aprovechando Apple GPU, Neural Engine y CPU a través del paquete Swift `HaasCoreML`.

El repositorio distribuye dos builds cuantizados del modelo base: FP16 (1,3 GB) y INT8 (684 MB). Según la model card, ambos mantienen un CER strict del 5,12 % en el benchmark asr-ja-bench v2.0, prácticamente idéntico al 5,11 % del modelo original, con velocidades de 332x y 319x RTFx respectivamente sobre un Apple M5 Max. Cada carpeta incluye encoder, red de hablante para enrolamiento en dispositivo (`speaker.mlpackage`), decoder (`decoder.bin`) y tokenizador.

Es relevante porque demuestra que un modelo ASR japonés puede cuantizarse a INT8 sin degradación medible de precisión y ejecutarse íntegramente en hardware Apple, habilitando dictado y transcripción sin conexión ni envío de audio a servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; builds Core ML con encoder, red de hablante y decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (1,3 GB) e INT8 (684 MB) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .bin), con tokenizador incluido |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Haas-ja-v1.5 ni su proceso de entrenamiento (datos, número de tokens, RLHF/DPO u otras técnicas). Lo que sí se documenta es la estructura de las builds Core ML: cada carpeta contiene un encoder, una red de hablante para enrolamiento en dispositivo (`speaker.mlpackage`), un decoder (`decoder.bin`) y el tokenizador, lo que indica un diseño encoder-decoder con capacidad de identificación de hablante.

Las builds se obtuvieron a partir de Haas-ja-v1.5 mediante la herramienta `ondevice.coreml.convert`. La cuantización INT8 reduce el tamaño de 1,3 GB a 684 MB manteniendo el CER strict en 5,12 %, lo que sugiere que la conversión y cuantización fueron calibradas con cuidado. El modelo soporta decodificación en streaming con ventanas de 0,8 s.

## Capacidades

- Reconocimiento automático de voz en japonés, en modo offline.
- Streaming de transcripción con ventana de 0,8 s.
- Estilos de salida configurables (`--mode intended` y otros).
- Modo de enfoque (focus mode) y vocabulario personalizado.
- Enrolamiento de hablante en dispositivo mediante la red `speaker.mlpackage`.
- Ejecución en Apple GPU (`cpuAndGPU`), Neural Engine (`cpuAndNeuralEngine`) y CPU.
- Integración con el paquete Swift `HaasCoreML` para macOS 15+ e iOS 18+.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado en macOS: integración en una app de escritorio mediante el paquete Swift `HaasCoreML`, usando la build FP16 en Mac con `cpuAndGPU` para transcripción offline con CER strict del 5,12 %.
- Transcripción en iPhone e iPad: la build INT8 (684 MB) está pensada para `cpuAndNeuralEngine`, permitiendo dictado y notas de voz sin conexión y sin enviar audio a la nube.
- Reuniones y notas de voz en japonés: el modo streaming con ventanas de 0,8 s permite transcripción casi en tiempo real durante grabaciones largas.
- Vocabulario personalizado para dominios técnicos: el soporte de custom vocabulary permite adaptar el reconocimiento a nombres propios, jerga o terminología de un sector concreto.
- Identificación de hablante en dispositivo: la red `speaker.mlpackage` permite enrolar y distinguir hablantes localmente, útil en aplicaciones de diarización o control de acceso por voz.
- Aplicaciones de accesibilidad: transcripción de voz a texto en japonés para usuarios con discapacidad auditiva o motriz, ejecutándose localmente en dispositivos Apple sin dependencia de red.
- Pipelines de subtitulado offline: procesamiento por lotes de audio con la CLI `haas-coreml` en Mac, aprovechando el throughput de 332x RTFx en FP16.

## Benchmarks y rendimiento

| Build | Precision | Tamano | CER strict (asr-ja-bench v2.0) | RTFx (Apple M5 Max) | Dispositivo recomendado |
|---|---|---:|---:|---:|---|
| Haas-ja-v1.5-fp16 | FP16 | 1,3 GB | 5,12 % | 332 | Mac (`cpuAndGPU`) |
| Haas-ja-v1.5-int8 | INT8 | 684 MB | 5,12 % | 319 | iPhone, iPad (`cpuAndNeuralEngine`) |
| Haas-ja-v1.5 (original) | no disponible | no disponible | 5,11 % | no disponible | no disponible |

El RTFx se midió sobre un Apple M5 Max procesando una locución cada vez. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 1,3 GB para la build FP16 y 684 MB para la build INT8 (tamaño total del repo: 2,0 GB).
- Plataformas soportadas: macOS 15+ e iOS 18+.
- Aceleradores: Apple GPU (`cpuAndGPU`), Neural Engine (`cpuAndNeuralEngine`) y CPU.
- La build INT8 está recomendada para iPhone e iPad; la FP16 para Mac.
- No se especifican requisitos de VRAM ni modelos concretos de chip más allá del Apple M5 Max usado en las mediciones de RTFx.
- Despliegue: paquete Swift `HaasCoreML` y CLI `haas-coreml` del repositorio Haas-ASR; descarga de pesos con `hf download`.
- Throughput medido: 332x RTFx (FP16) y 319x RTFx (INT8) en Apple M5 Max, una locución a la vez. No se documenta latencia absoluta ni throughput en otros chips.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia interna es el propio modelo base Haas-ja-v1.5, con un CER strict de 5,11 % frente al 5,12 % de las builds Core ML.

| Modelo | Precision | Tamano | CER strict | Licencia | Plataforma |
|---|---|---:|---:|---|---|
| Haas-ja-v1.5-CoreML (FP16) | FP16 | 1,3 GB | 5,12 % | Apache 2.0 | Apple (Core ML) |
| Haas-ja-v1.5-CoreML (INT8) | INT8 | 684 MB | 5,12 % | Apache 2.0 | Apple (Core ML) |
| Haas-ja-v1.5 (original) | no disponible | no disponible | 5,11 % | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües documentadas.
- El CER strict del 5,12 % implica una tasa de error no despreciable en transcripción literal; para producción conviene evaluar con el estilo de salida y el vocabulario personalizado adecuados.
- Las builds Core ML están restringidas a macOS 15+ e iOS 18+ y a hardware Apple; no son portables a otros sistemas.
- Los datos de rendimiento (RTFx) proceden de un único chip (Apple M5 Max) y de una locución cada vez; el comportamiento en otros dispositivos o con audio concurrente no está documentado.
- No se documentan sesgos, datos de entrenamiento ni evaluación fuera de asr-ja-bench v2.0, por lo que el riesgo de alucinación o degradación en dominios específicos no puede acotarse.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- No se detalla la arquitectura interna ni el número de parámetros, lo que dificulta estimar requisitos de cómputo más allá de las mediciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/third-intelligence/Haas-ja-v1.5-CoreML
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Dataset de evaluación asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Repositorio Haas-ASR (Core ML): https://github.com/third-intelligence/Haas-ASR/tree/main/ondevice/coreml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
