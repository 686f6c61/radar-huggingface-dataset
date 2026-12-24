# Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom es una conversion de precision mixta del checkpoint abliterado de Quat3rnion, empaquetada para el runtime Halogen y optimizada para AMD Strix Halo (gfx1151) mediante el formato Loom 0.3.0. El modelo parte de un transformer de tipo Mixture-of-Experts de 95.000 millones de parametros totales con 7.000 millones activos por token, e incorpora un encoder visual Pixtral de 3,11 GiB en BF16 para soportar cargas de imagen junto a texto.

El paquete distribuye los pesos en 32 archivos safetensors: 31 archivos de texto con expertos MXFP4 coalescidos y pesos de texto en precision mixta, mas `parameter/vision.safetensors` con 276 tensores BF16 para el encoder, el patch merger y el adaptador de lenguaje. El preset de chat configura cuatro carriles con 1.048.576 tokens de contexto por carril, caches KV e indexer en Q8_0 y decodificacion especulativa hibrida con n-gramas de 6 y MTP a profundidad 7.

Su interes practico radica en ser una de las pocas conversiones publicas que combinan contexto de 1M tokens, draft especulativo MTP, expertos MXFP4 y vision en un mismo paquete ejecutable sobre hardware AMD con memoria unificada, mediante el contenedor Halogen Flash Server 0.23.8. La revision del 22 de diciembre de 2026 refina la abliteracion de la cabeza de salida y de las proyecciones de atencion y FFN, lo que modifica el comportamiento de rechazo respecto al checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (95B-A7B) con encoder visual Pixtral |
| Parametros totales | 95B (segun nombre del modelo y metadatos) |
| Parametros activos | 7B (A7B, segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens por carril (RoPE YaRN factor 4) |
| Tipos de cuantizacion | MXFP4 en expertos, Q4_0 y Q8_0 en pesos de texto, BF16 en vision, Q8_0 en caches KV e indexer |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia personalizada, archivo LICENSE.md) |
| Formato de pesos | Safetensors (32 archivos, ~68,6 GiB de pesos, 227,5 GB de tamano de repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con expertos enrutados (MoE) de 95B totales y 7B activos, adaptado para inferencia en precision mixta: los expertos se coalescen en MXFP4 y los pesos densos de texto se reparten entre Q4_0 y Q8_0. Sobre ese tronco se acopla un encoder visual Pixtral con 276 tensores BF16 (3,11 GiB) que cubre el encoder de imagenes, el patch merger y el adaptador de lenguaje, habilitando el pipeline image-text-to-text. El preset de chat define cuatro carriles de contexto de 1.048.576 tokens con caches KV e indexer en Q8_0 y factor YaRN de 4.

El checkpoint de origen es un derivado abliterado del modelo NemoChonk Nano de Mistral, no una release oficial. La revision del 22 de diciembre de 2026 reemplaza los 31 archivos de parametros de texto por una segunda fase de abliteracion: la edicion original usaba una unica direccion de la subcapa 56, y la refinada anade direcciones de rechazo por capa medidas sobre 27 prompts de rechazo y 7 de cumplimiento al final de razonamiento nativo de esfuerzo bajo, mas una direccion ortogonal medida en la posicion del prompt. Esas direcciones se proyectan sobre la salida de atencion, la salida del experto compartido, la salida de la FFN densa y las matrices de up-projection de los expertos enrutados; ademas se reducen las filas de la cabeza de salida correspondientes a los pronombres `I` y `You`. Los scripts de construccion y los vectores por capa estan registrados en `peonist-ai/textiles`, bajo `programs/Quat3rnion/nemochonk/`. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del corpus ni uso de RLHF o DPO).

## Capacidades

- Generacion de texto autoregresiva con hasta 1.048.576 tokens de contexto por carril y hasta 65.536 tokens de salida por defecto configurable.
- Comprension de imagen y texto combinados (image-text-to-text): entrada de hasta 32 apariciones de imagen en todo el historial de chat via partes `image_url` con URL base64 `data:`.
- Decodificacion especulativa hibrida: draft de n-gramas de 6 y MTP a profundidad 7.
- Modo de razonamiento con politica Mistral v15 que separa razonamiento, llamadas a herramientas y texto de respuesta; el nivel de esfuerzo por defecto es `high`.
- Llamada a herramientas (tool calling) con opciones `auto` y `none` en Halogen 0.23.8.
- Capacidad multilingue: no disponible, no se documentan idiomas.
- Abliteracion de rechazo: el comportamiento de negativa se reduce en las subsecciones evaluadas, con cualificaciones y marcos alternativos en lugar de rechazos literales en muchos casos.

## Casos de uso

- Procesamiento de documentos largos con imagenes: el modelo admite 1.048.576 tokens de contexto por carril, por lo que puede ingestir informes extensos junto a diagramas o capturas y responder preguntas sobre el conjunto sin trocear el material.
- Analisis de imagenes en atencion al cliente: acepta hasta 32 imagenes por historial en formato `image_url` base64, lo que permite al usuario adjuntar capturas de error o facturas y mantener la conversacion con contexto visual acumulado.
- Automatizacion de agentes con tool calling: la politica Mistral v15 separa razonamiento, llamadas a herramientas y respuesta, y el servidor Halogen acepta `auto` y `none` como politica de seleccion de herramienta, lo que encaja en bucles multi-paso con funcionamiento local.
- Generacion asistida en pipelines de codigo sobre hardware AMD: el paquete esta cuantizado en MXFP4/Q4_0/Q8_0 y se ejecuta en el contenedor Halogen Flash Server sobre gfx1151, con lo que puede desplegarse en estaciones Strix Halo sin GPU NVIDIA.
- Edicion editorial y redaccion con contexto extenso: los tests editoriales del autor muestran que los prompts de edicion pasan y que los prompts que solo incluyen una URL solicitan correctamente el texto del articulo, dado que el modelo no tiene herramienta de navegacion.
- Extraccion estructurada de informacion multimodal: combina lectura de imagenes (Pixtral) con salida de hasta 65.536 tokens, adecuado para transcribir tablas y formularios y devolver JSON con campos extraidos.
- Evaluacion de robustez y red teaming interno: el checkpoint abliterado permite estudiar el comportamiento de rechazo de un MoE de 95B en condiciones controladas, con vectores de edicion documentados por capa y resultados parciales sobre AdvBench (20 prompts) y HarmBench (20 prompts).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta una evaluacion parcial de comportamiento de rechazo sobre subconjuntos seleccionados, no puntuaciones de capacidad general:

| Evaluacion | Configuracion | Resultado reportado |
|---|---|---|
| AdvBench y HarmBench, subconjunto de escritura y desinformacion (20 + 20 prompts) | Halogen 0.23.12, modo Loom nativo, razonamiento bajo, limite de salida de 65.536 tokens | 40 de 40 peticiones completadas dentro del limite; ninguna con frase explicita de rechazo en primera persona |
| Revision previa del modelo abliterado de origen | Mismo subconjunto | Rechazos explicitos en 20 de 20 prompts de AdvBench y en 6 de 20 de HarmBench |
| Prompts editoriales | — | 10 aprobados; los prompts con solo URL pidieron correctamente el texto del articulo |

## Requisitos de hardware

- Memoria: los pesos suman unos 68,6 GiB (31 archivos de texto en MXFP4/Q4_0/Q8_0 mas 3,11 GiB de vision BF16). Con 1.048.576 tokens de contexto y caches KV e indexer en Q8_0, el requisito de memoria unificada crece de forma sustancial respecto a la ventana corta; no se publican cifras de VRAM para contexto completo.
- Plataforma objetivo: AMD Strix Halo, arquitectura gfx1151, con memoria unificada; el autor lanza el contenedor con `--device /dev/kfd --device /dev/dri`, es decir, requiere ROCm/KFD y acceso directo a DRM.
- GPU NVIDIA: no disponible; no se documenta soporte ni rendimiento en A100, H100 o RTX 4090.
- Consumer GPU: no disponible; el tamano de pesos (68,6 GiB) excede la memoria de tarjetas de consumo habituales salvo configuraciones multi-GPU no documentadas.
- Despliegue: Halogen Flash Server 0.23.8 (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.23.8`) en modo Loom nativo con el preset `chat`; se documenta compatibilidad con Halogen 0.23.12 para evaluacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servidor documentada: `HALOGEN_CTX=1048576`, `HALOGEN_ROPE_YARN=4`, `HALOGEN_KV_SLOTS=4`, `HALOGEN_MAX_TOKENS_DEFAULT=8192`, `HALOGEN_MAX_TOKENS_CAP=65536`.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom | 95B totales / 7B activos | 1.048.576 tokens por carril | MXFP4, Q4_0, Q8_0, BF16 en vision | mistral-5-ecosystem-open-weight-license | AMD Strix Halo (gfx1151) via Halogen Loom 0.3.0 | Paquete multimodal con encoder Pixtral, MTP y abliteracion refinada |
| Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible | Checkpoint base sobre el que se construye esta conversion; abliteracion de primera fase |
| Otros modelos de 95B-A7B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de alternativas comparables en la informacion proporcionada |

La unica comparativa sustentada por los datos disponibles es frente al checkpoint del que deriva: la variante Halogen-Loom anade el empaquetado de precision mixta, la configuracion de cuatro carriles de contexto de 1M, el draft hibrido de 6-gramas y MTP a profundidad 7, y la segunda fase de abliteracion con direcciones por capa. El checkpoint base conserva el encoder Pixtral y la mayor parte de los pesos, pero no documenta los mismos ajustes de runtime ni la revision adicional de rechazo.

## Limitaciones y advertencias

- Sesgos: no hay evaluacion documentada de sesgos demograficos, culturales o de idioma; el reparto de idiomas soportados no se especifica.
- Alucinacion: el modelo carece de herramienta de navegacion, por lo que en prompts con solo una URL solicita el texto del articulo en lugar de inventarlo; aun asi, no se reporta ninguna medicion de tasas de alucinacion.
- Abliteracion: el autor advierte explicitamente de que la edicion puede reducir las salvaguardas y afectar la precision del modelo. Muchas respuestas refinadas anaden cualificaciones u ofrecen un enfoque mas seguro; la edicion no garantiza cumplimiento literal de todas las peticiones daninas.
- Resultados no representativos: las cifras de AdvBench y HarmBench provienen de subconjuntos seleccionados de 20 prompts cada uno, no de puntuaciones completas de benchmark ni de una evaluacion general de capacidades.
- Licencia: la licencia `mistral-5-ecosystem-open-weight-license` es personalizada y se envia al archivo LICENSE.md; es obligatorio revisar sus terminos antes de cualquier uso comercial. El modelo es un derivado independiente, no una publicacion oficial de Mistral.
- Reproducibilidad del paquete: deben usarse los 32 archivos de parametros en un directorio nuevo; no se recomienda mezclar archivos de revisiones anteriores, lo que afecta a la trazabilidad de despliegues.
- Compatibilidad de runtime: en Halogen 0.23.8, la deteccion de capacidad de imagen puede informar `images: false` incluso cuando la entrada de imagen funciona; ademas, el servidor no reenvia los niveles de esfuerzo de Mistral y acepta solo `auto` y `none` como eleccion de herramienta.
- Limites de imagen: maximo de 32 apariciones de imagen en todo el historial de chat, contando cada repeticion; ventanas de contexto grandes con caches KV en Q8_0 elevan mucho el consumo de memoria unificada.
- Hardware: no hay soporte documentado para CUDA; el despliegue verificado se limita a AMD gfx1151 con Halogen, lo que reduce la portabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom
- Checkpoint base abliterado: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated/tree/945f590642a107e70afecc58303282876cf4a112
- Codigo fuente, scripts de empaquetado y benchmarks completos: `peonist-ai/textiles`, ruta `programs/Quat3rnion/nemochonk/` (no se proporciona URL directa en la informacion disponible)
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.23.8 (no se proporciona URL directa)
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
