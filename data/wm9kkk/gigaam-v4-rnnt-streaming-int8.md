# wm9kkk/GigaAM-v4-RNNT-Streaming-INT8

## Resumen

GigaAM-v4-RNNT-Streaming-INT8 es una conversión comunitaria cuantizada del modelo de reconocimiento automático del habla GigaAM v4 de la organización ai-sage, publicada por el usuario wm9kkk. Se trata de un paquete empaquetado en formato ONNX con cuantización INT8 orientado a la inferencia en CPU, pensado específicamente para un proyecto de asistente de voz denominado Voice Assistent. El modelo se distribuye como un archivo ZIP que contiene el encoder en streaming, el decodificador RNN-T, la red conjunta, el detector de actividad de voz (VAD), el tokenizador SentencePiece y los parámetros de frontend (ventana de Hann y banco de filtros mel).

La relevancia de esta conversión radica en que permite desplegar un sistema de transcripción en streaming sin GPU y sin token de acceso a Hugging Face, lo que simplifica la integración en aplicaciones de escritorio o servidores modestos. El contexto de streaming declarado es de 160 ms, con entrada de audio mono a 16 kHz. El paquete completo ocupa 0,3 GB en el repositorio.

No obstante, conviene señalar que se trata de una conversión no oficial: el autor declara explícitamente que no se ha realizado una evaluación independiente del WER y que la cuantización puede alterar palabras individuales. Los parámetros totales y activos del modelo base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder en streaming + decodificador E2E + red conjunta) con VAD integrado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 ms de contexto de streaming |
| Tipos de cuantizacion | INT8 dinámico por canal en operaciones MatMul y Gemm del encoder; frontend, decodificador, red conjunta y VAD en punto flotante |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado en archivo ZIP) |

## Arquitectura y entrenamiento

El modelo base GigaAM v4 de ai-sage emplea una arquitectura RNN-T (Recurrent Neural Network Transducer) para reconocimiento automático del habla. La conversión comunitaria mantiene el encoder de streaming, el decodificador E2E y la red conjunta, y añade el módulo VAD oficial de GigaAM. La cuantización INT8 se aplica de forma dinámica por canal únicamente a las operaciones MatMul y Gemm del encoder de streaming, mientras que el frontend acústico (ventana de Hann y banco de filtros mel), el decodificador, la red conjunta y el VAD conservan precisión en punto flotante para preservar la calidad de la decodificación y la detección de actividad de voz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión se ha probado en Windows con CPU y ONNX Runtime 1.23.2. El paquete incluye el tokenizador SentencePiece y un manifiesto de estado de streaming, y requiere un runtime RNN-T que gestione el estado y la detección de puntos finales (endpointing).

## Capacidades

- Reconocimiento automático del habla en streaming con contexto de 160 ms.
- Transcripción de audio mono a 16 kHz.
- Detección de actividad de voz (VAD) integrada mediante el módulo oficial de GigaAM.
- Soporte multilingüe limitado a ruso e inglés.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Gestión de estado de streaming y endpointing a través de un runtime RNN-T compatible.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz en escritorio: el paquete está diseñado para el proyecto Voice Assistent, que lee el ZIP directamente y lo coloca en `data/models/stt/`; su naturaleza en streaming con 160 ms de contexto lo hace adecuado para dictado en tiempo real en CPU.
- Transcripción de reuniones en local: al ejecutarse en CPU con ONNX Runtime, puede desplegarse en portátiles o servidores sin GPU para transcribir audio en ruso o inglés sin enviar datos a la nube.
- Subtitulado en directo de baja latencia: el contexto de streaming de 160 ms y el endpointing permiten generar subtítulos con retardo reducido en aplicaciones de vídeo o conferencias.
- Integración en pipelines de atención al cliente: el VAD integrado permite segmentar llamadas y transcribir solo los tramos con voz, reduciendo el coste computacional en entornos de CPU.
- Procesamiento por lotes de audio en servidores modestos: la cuantización INT8 reduce el consumo de memoria y acelera la inferencia en CPU, lo que facilita el despliegue en infraestructura sin aceleradores.
- Prototipado e investigación en ASR: al ser un paquete autocontenido con tokenizador, manifiesto de estado y frontend incluidos, sirve como base reproducible para experimentar con decodificación RNN-T en streaming.
- Aplicaciones offline con requisito de privacidad: el modelo no requiere token de Hugging Face ni conexión a servicios externos una vez descargado, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha realizado una evaluación independiente del WER y que la cuantización puede cambiar palabras individuales. Tampoco se proporcionan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el repositorio ocupa 0,3 GB y la cuantización INT8 reduce el uso de memoria respecto al modelo en punto flotante.
- GPU recomendadas: no se especifican; el paquete está orientado a CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: no documentada; al ser un paquete ONNX orientado a CPU, no se indica soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime 1.23.2 (probado en Windows CPU); requiere un runtime RNN-T que gestione estado de streaming y endpointing. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GigaAM-v4-RNNT-Streaming-INT8 (este) | no disponible | 160 ms streaming | ru, en | MIT | ONNX INT8 (ZIP) | Conversión comunitaria, sin evaluación WER independiente |
| ai-sage/GigaAM-v4 (base) | no disponible | no disponible | ru, en | no disponible en la información | no disponible | Modelo original del que deriva esta conversión |
| Otras alternativas de ASR en streaming | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización INT8 puede alterar palabras individuales; el autor no ha realizado una evaluación independiente del WER.
- Solo se ha probado en Windows con CPU y ONNX Runtime 1.23.2; el comportamiento en otras plataformas o versiones de runtime no está verificado.
- Requiere un runtime RNN-T específico que gestione el estado de streaming y el endpointing; no es un modelo plug-and-play en frameworks genéricos de ASR.
- Cobertura lingüística limitada a ruso e inglés.
- El contexto de streaming es de 160 ms, lo que puede afectar a la precisión en comparación con modelos de contexto completo.
- Es una conversión comunitaria no oficial; la calidad y el mantenimiento dependen del autor wm9kkk.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo ASR existe riesgo de transcripciones erróneas en audio ruidoso o con acentos.
- La licencia MIT del paquete incluye la licencia original de GigaAM; conviene revisar las condiciones del modelo base ai-sage/GigaAM-v4 antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/wm9kkk/GigaAM-v4-RNNT-Streaming-INT8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio oficial GigaAM (VAD y exportador): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
- Paquete ZIP: https://huggingface.co/wm9kkk/GigaAM-v4-RNNT-Streaming-INT8/resolve/main/gigaam-v4-rnnt-int8.zip
