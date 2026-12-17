# sonbyobyo/iltero-stt-models

## Resumen

iltero-stt-models es un repositorio de pesos ONNX cuantizados para reconocimiento automatico del habla (ASR) en coreano, publicado por el usuario sonbyobyo. No se trata de un modelo entrenado desde cero, sino de una exportacion y cuantizacion del modelo SungBeom/whisper-small-ko (a su vez derivado de openai/whisper-small) para su ejecucion en el navegador mediante transformers.js y ONNX Runtime WASM.

El repositorio esta disenado para la aplicacion web "일터로" (https://first-work-interview.vercel.app/), donde el reconocimiento de voz se ejecuta localmente en el navegador del usuario sin enviar audio a ningun servidor. Incluye el modelo whisper-small-ko en formato ONNX con cuantizacion dinamica QUInt8 y los binarios divididos en partes de 48 MiB o menos para permitir descargas paralelas y verificacion SHA-256.

Su relevancia es principalmente practica: demuestra un flujo de despliegue de ASR en cliente (edge) para coreano, con licencia Apache 2.0 y sin dependencia de infraestructura de servidor. El modelo base whisper-small tiene 244 millones de parametros y una ventana de contexto de audio de 30 segundos, aunque el autor no documenta estos datos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 244 M (heredados de openai/whisper-small; no declarado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | QUInt8 dinamica (ONNX Runtime, operadores MatMul y Gemm) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17): encoder_model.onnx, decoder_model_merged.onnx, divididos en partes de <=48 MiB |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper-small, una arquitectura encoder-decoder de tipo transformer disenada para transcripcion de audio a texto. El checkpoint original es openai/whisper-small (licencia MIT), sobre el que SungBeom/whisper-small-ko fue ajustado para coreano utilizando corpus de voz de AI-Hub. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; solo indica que el modelo upstream se entreno con corpus de voz coreana de AI-Hub.

Las modificaciones introducidas por sonbyobyo consisten en la exportacion de los pesos PyTorch a ONNX (opset 17), la cuantizacion dinamica QUInt8 de los operadores MatMul y Gemm para ejecucion WASM en navegador, y la division de los binarios en fragmentos de 48 MiB o menos con verificacion SHA-256. La model card menciona tambien un segundo modelo opcional, whisper-turbo-ko-dysarthria, derivado de PL-HFT/whisper-large-v3-turbo-ko-dysarthria, con el mismo proceso de exportacion y cuantizacion, aunque se describe como "optional / if uploaded later".

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en coreano.
- Ejecucion local en navegador mediante transformers.js y ONNX Runtime WASM, sin subida de audio a servidores.
- Cuantizacion QUInt8 para reducir el tamano y el coste computacional en cliente.
- Descarga paralela de pesos divididos en fragmentos de <=48 MiB con verificacion SHA-256.
- Modelo opcional whisper-turbo-ko-dysarthria orientado a habla con disartria (segun la model card, pendiente de subida).
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Entrevistas de trabajo asistidas en navegador: la aplicacion "일터로" usa el modelo para transcribir respuestas del usuario en tiempo real sin enviar audio a un servidor, lo que reduce riesgos de privacidad y costes de infraestructura.
- Transcripcion de voz en aplicaciones web coreanas: cualquier SPA puede integrar transformers.js con estos pesos ONNX para convertir voz en texto localmente, aprovechando la cuantizacion QUInt8 para cargar en dispositivos modestos.
- Accesibilidad para usuarios con discapacidad motora o del habla: el modelo opcional whisper-turbo-ko-dysarthria esta orientado a habla con disartria, lo que permite dictado para personas con alteraciones del habla.
- Formularios y busquedas por voz en cliente: el modelo puede alimentar campos de texto mediante dictado en navegador, evitando latencia de red y cumplimiento de RGPD al no salir el audio del dispositivo.
- Prototipado de ASR coreano sin GPU: al ejecutarse en WASM, permite a desarrolladores probar transcripcion coreana en portatiles sin GPU dedicada ni servidor.
- Educacion y practica de idiomas: transcripcion de pronunciacion coreana en aplicaciones de aprendizaje, con retroalimentacion inmediata en el navegador.
- Archivado offline de notas de voz: procesamiento por lotes en cliente de grabaciones coreanas sin conexion a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal (ejecucion en navegador via WASM); en inferencia GPU con el modelo sin cuantizar serian necesarios aproximadamente 1-2 GB de VRAM para whisper-small en fp16.
- GPU recomendadas: no documentadas por el autor; el modelo esta pensado para CPU/WASM en navegador.
- Compatibilidad con GPU de consumo: el modelo cuantizado QUInt8 esta disenado para ejecutarse en CPU del cliente; no se documenta soporte GPU especifico.
- Opciones de despliegue: transformers.js con ONNX Runtime Web (WASM); el formato ONNX tambien permite despliegue con ONNX Runtime en servidor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| iltero-stt-models (este) | 244 M (whisper-small) | no disponible | Coreano | Apache 2.0 | ONNX QUInt8 |
| SungBeom/whisper-small-ko | 244 M | no disponible | Coreano | no disponible en la informacion | PyTorch |
| openai/whisper-small | 244 M | 30 s de audio | Multilingue | MIT | PyTorch / safetensors |
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria | no disponible | no disponible | Coreano (disartria) | MIT + terminos AI-Hub | PyTorch (segun model card) |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en coreano; no se garantiza un rendimiento correcto en otros idiomas.
- La cuantizacion QUInt8 puede degradar ligeramente la precision de transcripcion respecto al modelo en fp32/fp16; no se han publicado metricas comparativas (WER) en la informacion disponible.
- El modelo upstream se entreno con corpus de AI-Hub, por lo que pueden aplicar terminos de uso adicionales de AI-Hub aunque la licencia del repositorio sea Apache 2.0.
- No se documentan sesgos conocidos ni tasas de alucinacion; Whisper en general puede generar texto inventado en silencios o audio ruidoso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no ha publicado evaluaciones ni guia de uso detallada.
- El segundo modelo (whisper-turbo-ko-dysarthria) se describe como opcional y puede no estar subido, por lo que no debe asumirse su disponibilidad.
- La ejecucion en navegador depende de WASM y de la descarga de fragmentos de hasta 48 MiB; en conexiones lentas o dispositivos con poca memoria el rendimiento puede verse afectado.
- La model card no especifica la revision exacta de openai/whisper-small ni detalles del proceso de cuantizacion mas alla de los operadores afectados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sonbyobyo/iltero-stt-models
- Modelo upstream: https://huggingface.co/SungBeom/whisper-small-ko
- Modelo base original: https://huggingface.co/openai/whisper-small
- Modelo opcional de disartria: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria
- Aplicacion que lo utiliza: https://first-work-interview.vercel.app/
