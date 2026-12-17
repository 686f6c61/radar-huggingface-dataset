# UGREENDEV/RK182X-VLM-SmolVLM-500M-Instruct

## Resumen

RK182X-VLM-SmolVLM-500M-Instruct es una conversión RKNN cuantizada del modelo de visión-lenguaje HuggingFaceTB/SmolVLM-500M-Instruct, publicada por UGREENDEV. Su propósito no es competir en capacidad generalista, sino ofrecer un VLM compacto (500 M de parámetros en el modelo base) ejecutable sobre los aceleradores NPU de Rockchip RK1820 y RK1828, con cuantización w4a16 en visión y en el LLM.

El repositorio incluye una configuración concreta, `SmolVLM-500M-Instruct-512x512-w4a16-8-8192`, que fija resolución de visión de 512x512, cuantización w4a16, 8 núcleos NPU para visión y 8 para el LLM, y una longitud de contexto de 8192 tokens con KVCache en fp16. El runtime RKNN requerido es v1.1.0.

Su relevancia es de despliegue en el borde: permite inferencia imagen-texto en placas con NPU Rockchip sin GPU dedicada, a cambio de un modelo base pequeño y de una integración ligada a un runtime y a un hardware concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM derivado de SmolVLM-500M-Instruct (modelo base HuggingFaceTB/SmolVLM-500M-Instruct); arquitectura interna exacta no disponible en la informacion proporcionada |
| Parametros totales | 500 M (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (LLM), segun la configuracion publicada |
| Tipos de cuantizacion | w4a16 en vision y w4a16 en LLM; KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base; se aplican tambien los terminos del RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (tags: gguf, rknn); directorio de configuracion con `config.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada y convertida a RKNN de SmolVLM-500M-Instruct, un VLM de 500 M de parametros orientado a inferencia ligera. La conversion fija una configuracion concreta: entrada de vision a 512x512, cuantizacion w4a16 tanto en la torre de vision como en el LLM, 8 nucleos NPU para vision y 8 para el LLM, y ventana de contexto de 8192 tokens con KVCache en fp16. El runtime RKNN objetivo es v1.1.0 y las chips soportadas son RK1820 y RK1828.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se detallan innovaciones tecnicas de la conversion mas alla de la cuantizacion w4a16 y la asignacion de nucleos NPU.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Descripcion de imagenes y respuesta a preguntas visuales dentro de una ventana de 8192 tokens.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.
- Capacidades de audio, thinking mode o vision de alta resolucion: no disponibles; la vision esta fijada a 512x512.

## Casos de uso

- Inspeccion visual en el borde: el modelo puede describir o clasificar imagenes capturadas por una camara conectada a una placa RK1820/RK1828, ejecutando la inferencia en la NPU local sin enviar datos a la nube.
- Asistencia en tareas de lectura de etiquetas o documentos: con entrada 512x512 y 8192 tokens de contexto, puede responder preguntas sobre imagenes de etiquetas, recibos o carteles en un dispositivo empotrado.
- Automatizacion industrial ligera: verificacion visual de piezas o estados en linea de produccion, donde el bajo consumo de un VLM de 500 M cuantizado a w4a16 encaja con recursos limitados.
- Interfaces conversacionales con imagen: integracion en asistentes de kiosco o terminal que reciben una imagen del usuario y mantienen una conversacion multi-turno.
- Prototipado de producto con NPU Rockchip: validacion rapida de pipelines VLM en hardware RK1820/RK1828 antes de decidir un modelo mayor.
- Investigacion en cuantizacion y despliegue: punto de partida para medir calidad y latencia de w4a16 en vision y LLM sobre NPU Rockchip, verificando integridad de pesos con los `SHA256SUMS` incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1820 o RK1828; no es un modelo pensado para GPU convencional.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; comprobar la version en el dispositivo con `rknn-smi -v`.
- Nucleos NPU: 8 para vision y 8 para el LLM en la configuracion publicada.
- VRAM/memoria: no disponible; el repo ocupa 0.4 GB y los pesos estan cuantizados a w4a16, con KVCache en fp16 para 8192 tokens.
- GPU consumer (RTX 4090, etc.): no aplica a esta distribucion RKNN.
- Opciones de despliegue: runtime RKNN sobre las chips soportadas; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-VLM-SmolVLM-500M-Instruct (este) | 500 M (base) | 8192 tokens | RKNN, w4a16 | Apache 2.0 | Hugging Face, 85 descargas |
| HuggingFaceTB/SmolVLM-500M-Instruct | 500 M | no disponible en esta ficha | safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Otros VLM pequenos (p. ej. familia SmolVLM de mayor tamano) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a variantes de la misma familia; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo base de solo 500 M de parametros: capacidad de razonamiento y de comprension visual limitada frente a VLM de mayor tamano.
- Riesgo de alucinacion en descripciones y respuestas sobre imagenes, especialmente con entradas de baja calidad o texto pequeno a 512x512.
- Dependencia estricta del hardware: solo RK1820 y RK1828, con RKNN Runtime v1.1.0 y driver compatible; no funciona en GPU ni en CPU generica con esta distribucion.
- Los archivos de un directorio de configuracion deben usarse conjuntamente; mezclar versiones puede romper la inferencia.
- Licencia Apache 2.0 del modelo base, pero se aplican ademas los terminos de licencia del RKNN Toolkit y del RKNN Runtime, que deben revisarse antes de uso comercial.
- Idiomas soportados no documentados: no se garantiza cobertura multilingue.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes del despliegue.
- Repositorio con pocas descargas (85) y sin likes: madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-SmolVLM-500M-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Documentacion de configuracion incluida en el repo: `SmolVLM-500M-Instruct-512x512-w4a16-8-8192/README.md`
