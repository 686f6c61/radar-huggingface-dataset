# Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-Halogen-Loom

## Resumen

NemoChonk Nano 95B-A7B Preview — Halogen Loom (Stock) es una conversion de precision mixta del checkpoint oficial `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Quat3rnion. No es un checkpoint de Transformers ni un GGUF: esta empaquetado en el formato Loom 0.3.0 para su ejecucion en Halogen, un servidor de inferencia orientado a GPU AMD Strix Halo (gfx1151, APU con memoria unificada).

El modelo base es un Mixture-of-Experts multimodal con unos 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, con capacidad de entrada imagen-texto (pipeline `image-text-to-text`) y una ventana de contexto declarada de 1.048.576 tokens por carril. La conversion divide el paquete en 32 ficheros de parametros: 31 de texto con expertos MXFP4 coalescidos y pesos de texto en precision mixta (Q4_0/Q8_0), mas `parameter/vision.safetensors` con 276 tensores BF16 (3,11 GiB) para el codificador Pixtral, el patch merger y el adaptador de lenguaje. El peso total ronda los 68,6 GiB.

Su relevancia es de nicho pero concreta: permite ejecutar un MoE multimodal de ~95B en un equipo Strix Halo con memoria unificada, usando caches KV e indexer en Q8_0 y decodificacion especulativa hibrida (6-gram + MTP a profundidad 7), algo que en formatos convencionales exigiria mucha mas memoria. La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones especificas que deben revisarse antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (texto + vision Pixtral); detalles internos del backbone no disponibles |
| Parametros totales | ~95B (segun denominacion del modelo) |
| Parametros activos | ~7B (segun denominacion A7B) |
| Longitud de contexto | 1.048.576 tokens por carril (4 carriles en el preset de chat) |
| Tipos de cuantizacion | Precision mixta: expertos MXFP4 coalescidos, pesos de texto Q4_0/Q8_0, caches KV e indexer Q8_0, vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Loom 0.3.0 (32 ficheros de parametros; no Transformers, no GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con codificador de vision Pixtral integrado mediante patch merger y adaptador de lenguaje. La conversion de Quat3rnion no reentrena el modelo: reorganiza los pesos del checkpoint oficial en un paquete Loom 0.3.0 para Halogen. Los expertos se almacenan en MXFP4 coalescido y el resto de pesos de texto en precision mixta Q4_0/Q8_0, mientras que el codificador de vision, el patch merger y el adaptador se mantienen en BF16 (276 tensores, 3,11 GiB).

En inferencia, el preset de chat usa cuatro carriles de 1.048.576 tokens cada uno, caches KV e indexer en Q8_0, RoPE YaRN con factor 4 y decodificacion especulativa hibrida que combina borrador por 6-gram y multi-token prediction (MTP) a profundidad 7. La politica Mistral v15 separa razonamiento, llamadas a herramientas y texto de respuesta (etiquetas think). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con separacion de razonamiento, tool calls y respuesta final (etiquetas think).
- Entrada multimodal imagen-texto: hasta 32 apariciones de imagen por peticion a lo largo de todo el historial de chat (las imagenes repetidas cuentan cada vez), enviadas como partes `image_url` con URL base64 `data:`.
- Soporte de tool calling / function calling; Halogen 0.23.8 acepta `auto` y `none` como eleccion de herramienta.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1.048.576 tokens por carril.
- Decodificacion especulativa hibrida (6-gram + MTP a profundidad 7) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar historiales de hasta 1.048.576 tokens por carril con hasta 32 imagenes por peticion, lo que permite revisar informes largos con figuras, capturas o diagramas en una sola conversacion.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con contexto muy largo y permite al usuario adjuntar capturas o fotos del producto; la separacion entre razonamiento y respuesta de la politica v15 facilita respuestas limpias.
- Extraccion estructurada con herramientas: mediante tool calling en modo `auto`, se puede integrar en pipelines que consulten APIs o bases de datos y devuelvan resultados tabulados.
- Asistentes de codigo y agentes de desarrollo sobre repositorios grandes: la ventana de 1M tokens permite cargar ficheros y documentacion extensos, y MTP acelera la generacion de parches.
- Inferencia local en equipos Strix Halo: el empaquetado Loom 0.3.0 y la cuantizacion MXFP4/Q4_0/Q8_0 estan pensados para ejecutarse en APUs AMD gfx1151 con memoria unificada mediante Halogen, sin necesidad de GPU dedicada.
- Procesamiento por lotes de imagenes y texto: el preset con cuatro carriles y caches Q8_0 permite atender varias secuencias concurrentes en un mismo servidor Halogen.
- Analisis visual asistido en entornos con requisitos de privacidad: al ejecutarse en local con Halogen y contenedor Podman, las imagenes no salen del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `peonist-ai/textiles`, bajo `programs/Quat3rnion/nemochonk/`, donde se indica que existen benchmarks completos, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: el paquete de pesos ocupa aproximadamente 68,6 GiB (31 ficheros de texto en precision mixta mas 3,11 GiB de vision en BF16). Con caches KV e indexer en Q8_0 y cuatro carriles de contexto, la memoria adicional depende de la longitud efectiva de las secuencias.
- GPU objetivo: AMD Strix Halo (gfx1151), APU con memoria unificada; el empaquetado esta disenado explicitamente para este hardware.
- GPU consumer: no hay datos de ejecucion en RTX 4090 u otras GPU consumer; el formato Loom 0.3.0 no es GGUF ni Transformers, por lo que no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: servidor Halogen 0.23.8 en contenedor (`ghcr.io/peonist-ai/halogen-flash-server:0.23.8`) con Podman, dispositivos `/dev/kfd` y `/dev/dri`, y variables `HALOGEN_CHECKPOINT`, `HALOGEN_LOOM_PRESET=chat`, `HALOGEN_LOOM_MODE=native`, `HALOGEN_CTX=1048576`, `HALOGEN_ROPE_YARN=4`, `HALOGEN_KV_SLOTS=4`, `HALOGEN_MAX_TOKENS_DEFAULT=8192` y `HALOGEN_MAX_TOKENS_CAP=65536`.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa hibrida (6-gram + MTP a profundidad 7) como mecanismo de aceleracion, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview — Halogen Loom (Stock) | ~95B totales / ~7B activos | 1.048.576 tokens por carril | Loom 0.3.0 (precision mixta MXFP4/Q4_0/Q8_0) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, repo de 74,3 GB, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales / ~7B activos | no disponible en esta ficha | Checkpoint oficial (no especificado) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base) |
| Alternativas de ~95B MoE multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con su propio modelo base, del que esta conversion hereda arquitectura, licencia y capacidades, cambiando unicamente el formato y la cuantizacion para Halogen.

## Limitaciones y advertencias

- Formato no estandar: no es un checkpoint de Transformers ni GGUF; solo se ejecuta con Halogen 0.23.8 (o versiones compatibles con Loom 0.3.0). No funciona con vLLM, llama.cpp, Ollama ni TGI.
- Hardware muy especifico: orientado a AMD Strix Halo (gfx1151); no hay evidencia de soporte en otras GPU.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License; es obligatorio revisar `LICENSE.md` antes de cualquier uso, incluido el comercial.
- Gestion de ficheros: deben usarse los 32 ficheros de parametros y un directorio nuevo; mezclar ficheros de revisiones anteriores puede corromper el paquete.
- Imagenes: maximo 32 apariciones por peticion contando todo el historial (las repetidas cuentan cada vez). Halogen 0.23.8 puede informar `images: false` aunque la entrada de imagen funcione.
- Tool choice: Halogen 0.23.8 solo acepta `auto` y `none`, y no reenvia los niveles de esfuerzo de Mistral; el valor por defecto es `high`.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue concreta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion comunitaria.
- La model card advierte que el contenido de benchmarks completos esta en otro repositorio (`peonist-ai/textiles`), no verificado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-Halogen-Loom
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Licencia: `LICENSE.md` en el repositorio del modelo
- Programa, scripts de empaquetado y benchmarks: repositorio `peonist-ai/textiles`, ruta `programs/Quat3rnion/nemochonk/`
- Imagen de servidor: `ghcr.io/peonist-ai/halogen-flash-server:0.23.8`
