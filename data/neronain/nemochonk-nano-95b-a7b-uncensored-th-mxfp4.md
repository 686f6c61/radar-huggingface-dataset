# neronain/NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4 es un ajuste fino (finetune) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario neronain. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, con capacidades de entrada de texto e imagen y salida de texto, especializado en tailandes e ingles.

La modificacion elimina el comportamiento de rechazo (refusal) presente en el modelo base y anade entrenamiento adicional para respuestas en tailandes. Mantiene el formato de pesos MXFP4 original de los expertos y ocupa 63,4 GB en disco. Destaca por incluir en el repositorio un instalador que despliega el modelo en una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) mediante una API compatible con OpenAI, con 512K tokens de contexto por peticion para cada una de 8 peticiones concurrentes.

La relevancia actual radica en que permite ejecutar un modelo MoE de 95B con contexto muy largo en hardware de escritorio de gama alta (DGX Spark), sin necesidad de infraestructura de datacenter, y con soporte multilingue especifico para tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) |
| Parametros totales | 95B |
| Parametros activos | ~7B por token |
| Longitud de contexto | 512K tokens por defecto, configurable hasta 1M |
| Tipos de cuantizacion | MXFP4 (expertos), formato original del modelo base |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MXFP4 |
| Pipeline | image-text-to-text |
| Tamano en disco | 63,4 GB |
| Entrada / salida | Texto e imagenes / texto |
| Hardware probado | 1x NVIDIA DGX Spark (GB10, 128 GB memoria unificada) |
| Motor de inferencia | NemoChonk-Engine v1.1 (incluido en build/) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, heredada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Los pesos de los expertos se mantienen en formato MXFP4 sin cambios respecto al modelo base.

El ajuste fino realizado por neronain elimina el comportamiento de rechazo (abliterated) y anade entrenamiento adicional en respuestas en tailandes. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO.

## Capacidades

- Generacion de texto en tailandes e ingles.
- Comprension de imagenes como entrada (pipeline image-text-to-text).
- Modo de razonamiento (thinking) configurable mediante `enable_thinking` en el chat template; el presupuesto maximo de tokens de razonamiento es configurable (por defecto 8192).
- Soporte de tool calling / function calling mediante el campo estandar `tools`.
- Capacidades agente y razonamiento multi-paso.
- Comportamiento sin filtro de contenido integrado (uncensored); responde a peticiones que el modelo base declina.
- Contexto muy largo: 512K tokens por peticion por defecto, hasta 1M.

## Casos de uso

- Atencion al cliente automatizada en tailandes e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 512K tokens, lo que permite incluir historicos extensos o documentos completos del cliente en una misma peticion.
- Asistencia en ciberseguridad autorizada: el modelo responde a solicitudes tecnicas que el modelo base rechaza (por ejemplo, explicar y mitigar inyeccion SQL), adecuado para investigacion y trabajo de seguridad en entornos controlados.
- Procesamiento de documentos largos con imagenes: al aceptar texto e imagenes, puede analizar documentos escaneados o capturas junto a texto extenso dentro de la misma ventana de contexto.
- Integracion en pipelines agenticos: el soporte de tool calling y razonamiento multi-paso permite usarlo en flujos automatizados con n8n, Continue u otras aplicaciones compatibles con la API de OpenAI.
- Despliegue local en DGX Spark: el instalador incluido permite servir el modelo en una sola maquina con 128 GB de memoria unificada y API compatible con OpenAI, con 8 peticiones concurrentes y hasta 512K tokens cada una.
- Traduccion y generacion de contenido bilingue tailandes-ingles: el entrenamiento adicional en tailandes lo hace adecuado para tareas de redaccion y traduccion en ese par de idiomas.
- Investigacion sobre modelos sin censura y comportamiento de rechazo: util para estudiar como cambia el comportamiento del modelo base tras la ablacion de rechazos.

## Benchmarks y rendimiento

La model card indica que se comparo el modelo base y este modelo en la misma DGX Spark, con la misma version del motor (v1.04) y la misma configuracion, pero la tabla de resultados no aparece en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 63,4 GB en disco en MXFP4; la model card indica que se necesitan 102 GB de memoria libre para cargarlo, pensado para la memoria unificada de 128 GB de la DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), unico hardware probado y soportado por el instalador incluido.
- Compatibilidad con consumer GPU: no disponible; el modelo no cabe en GPUs consumer convencionales con 24 GB (RTX 4090) dado su tamano de 63,4 GB y requisito de 102 GB de memoria.
- Opciones de despliegue: NemoChonk-Engine v1.1 incluido en `build/`, con API compatible con OpenAI y servidor Dockerizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible; la model card no ofrece cifras concretas. Se indica que la instalacion descarga unos 70 GB (64 GB del modelo y 6 GB del motor) y que los pasos posteriores tardan unos 3 minutos.
- Pool de memoria: 4.194.304 tokens compartidos entre peticiones (8 x 512K), con cache de prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4 | 95B totales, ~7B activos | 512K (hasta 1M) | mistral-5-ecosystem-open-weight-license | 1x DGX Spark (128 GB) | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, ~7B activos | no disponible en la informacion | mistral-5-ecosystem-open-weight-license | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de la misma categoria (mismo tamano o misma tarea) ni de resultados de rendimiento comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; no se documenta en la model card.
- Limitaciones de idioma: el modelo esta orientado exclusivamente a tailandes e ingles segun la model card; su rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: la licencia es mistral-5-ecosystem-open-weight-license; deben revisarse los terminos en LICENSE.md antes de cualquier uso comercial.
- Sin filtro de contenido: el modelo no tiene filtro de contenido integrado y responde a peticiones que el modelo base declina. La model card advierte de que debe mantenerse activada la API key y anadirse moderacion propia antes de exponerlo a terceros.
- Responsabilidad legal: el usuario es responsable del uso y debe cumplir la legislacion aplicable.
- Hardware: requiere una NVIDIA DGX Spark con Docker, 95 GB de disco libre y 102 GB de memoria libre; no es portable a GPUs consumer.
- Contexto y concurrencia: la longitud de contexto y el numero de peticiones concurrentes comparten un pool de memoria de 4.194.304 tokens; con contextos mas largos caben menos peticiones simultaneas.
- Motor propietario: la infraccion depende del NemoChonk-Engine v1.1 incluido en el repositorio; no se documenta compatibilidad con otros motores.

## Enlaces

- Hugging Face: https://huggingface.co/neronain/NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Instalador (get.sh): https://huggingface.co/neronain/NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4/resolve/main/build/get.sh
