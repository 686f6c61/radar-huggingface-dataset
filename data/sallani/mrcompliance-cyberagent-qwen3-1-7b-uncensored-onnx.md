# sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX

## Resumen

MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX es la version cuantizada y exportada a ONNX del modelo de lenguaje especializado en ciberseguridad del mismo nombre, desarrollado por Dr. Sabri Allani (ENSI, Universite de la Manouba) bajo el proyecto MrCompliance. El modelo parte de Qwen3-1.7B de Alibaba Cloud y de la variante abliterated de huihui-ai, sobre la que se ha realizado un fine-tune orientado a modelado de amenazas, MITRE ATT&CK y razonamiento agentico en dominios de seguridad ofensiva y defensiva.

La relevancia de esta variante concreta reside en su formato: los pesos estan exportados a ONNX en dos variantes (q4f16 y q4) para su ejecucion en navegador mediante Transformers.js, con aceleracion WebGPU y fallback a WASM. Esto permite desplegar un SLM de ciberseguridad de 1.7B parametros completamente en el cliente, sin backend, lo que resulta util para herramientas interactivas de modelado de rutas de ataque.

El modelo tiene 1.7B parametros, ventana de contexto heredada de Qwen3 (no confirmada en la informacion disponible para esta variante), soporta frances e ingles, y se distribuye bajo licencia Apache-2.0. La etiqueta "uncensored" indica que se ha eliminado la direccion de rechazo mediante abliteration, lo que implica consideraciones de seguridad importantes para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a ONNX |
| Parametros totales | 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (1.59 GB, WebGPU), q4 (2.32 GB, WASM) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx, model_q4.onnx_data) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 1.7B parametros. Sobre el checkpoint base Qwen3-1.7B de Alibaba Cloud se aplico primero una ablacion de la direccion de rechazo (abliteration) por parte de huihui-ai, y posteriormente un fine-tune especifico de ciberseguridad por parte de sallani, orientado a modelado de amenazas, mapeo a MITRE ATT&CK y comportamiento agentico. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el fine-tune.

La innovacion tecnica de esta variante es el pipeline de exportacion a ONNX para Transformers.js, con dos grafos: uno en q4f16 de archivo unico pensado para WebGPU y otro en q4 con datos externos para WASM. El autor confirma que ambos grafos cargan y ejecutan un forward pass en onnxruntime, aunque no se completo una evaluacion completa con Transformers.js en CPU de Node (aproximadamente 5 minutos por caso, no representativo de WebGPU).

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento especializado en ciberseguridad: modelado de amenazas y rutas de ataque.
- Mapeo y referencia a tecnicas de MITRE ATT&CK.
- Comportamiento agentico y razonamiento multi-paso (segun los tags del modelo).
- Soporte de tool calling / function calling (indicado en la model card principal, no verificable en esta variante).
- Modo "uncensored" mediante abliteration: respuestas sin la direccion de rechazo del modelo base.
- Ejecucion en navegador via WebGPU (q4f16) o WASM (q4).

## Casos de uso

- Modelado de rutas de ataque en el navegador: la demo Attack Path Studio ejecuta el modelo en WebGPU para generar y razonar sobre cadenas de ataque sin enviar datos a un servidor, lo que es adecuado para entornos con requisitos de privacidad.
- Formacion y concienciacion en ciberseguridad: un asistente interactivo que explica tecnicas de MITRE ATT&CK y su mitigacion, ejecutable localmente en el navegador del alumno.
- Analisis de amenazas asistido en herramientas SOC: el modelo puede integrarse como componente cliente para resumir o clasificar indicadores, aprovechando su fine-tune en el dominio.
- Prototipado rapido de agentes de seguridad: su soporte agentico y de tool calling permite construir flujos multi-paso de reconocimiento y correlacion en entornos de laboratorio.
- Red teaming controlado y ejercicios de mesa: el caracter "uncensored" permite explorar escenarios ofensivos en entornos autorizados sin que el modelo rechace la peticion.
- Despliegue edge sin backend: al ejecutarse en WebGPU o WASM, encaja en aplicaciones web estaticas o extensiones donde no se dispone de infraestructura GPU.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio de como la eliminacion de la direccion de rechazo afecta al comportamiento en dominios sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.6 GB para q4f16 y 2.3 GB para q4 (tamano de los pesos; el consumo real depende del runtime).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante q4f16; la variante q4 funciona como fallback en WASM sobre CPU.
- Cabe en GPU consumer: si, al tratarse de un modelo de 1.7B cuantizado a 4 bits; puede ejecutarse en navegadores con WebGPU en GPUs integradas y dedicadas modernas.
- Opciones de despliegue: Transformers.js (WebGPU o WASM) es el objetivo principal; al ser ONNX, tambien podria ejecutarse con onnxruntime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles; el autor indica que la evaluacion en CPU de Node fue de aproximadamente 5 minutos por caso y no representativa de WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX | 1.7B | no disponible | Apache-2.0 | ONNX, Transformers.js (WebGPU/WASM) |
| Qwen3-1.7B (base) | 1.7B | no disponible | Apache-2.0 | safetensors, GGUF, multiples runtimes |
| Huihui-Qwen3-1.7B-abliterated-v2 | 1.7B | no disponible | Apache-2.0 | safetensors |
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored (original) | 1.7B | no disponible | Apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): ha eliminado la direccion de rechazo, por lo que puede generar contenido ofensivo o peligroso. Requiere controles de uso y supervision humana en produccion.
- Riesgo de alucinacion inherente a un modelo de 1.7B; las referencias a tecnicas de MITRE ATT&CK deben verificarse.
- Idiomas limitados a frances e ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no confirmada para esta variante; no asumir la ventana completa de Qwen3 sin verificacion.
- La evaluacion en Transformers.js no se completo en CPU; el rendimiento real en WebGPU no esta cuantificado.
- Aunque la licencia es Apache-2.0, el uso en ciberseguridad ofensiva puede estar sujeto a normativa local; el autor no ofrece garantias.
- MITRE ATT&CK es marca registrada de The MITRE Corporation; el proyecto no esta afiliado ni respaldado por MITRE.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX
- Modelo base (original): https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored
- Checkpoint abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
- Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Demo Attack Path Studio: https://huggingface.co/spaces/sallani/mrcompliance-cyberagent-demo
