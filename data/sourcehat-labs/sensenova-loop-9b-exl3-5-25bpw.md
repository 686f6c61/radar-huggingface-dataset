# SourceHat-Labs/SenseNova-Loop-9B-EXL3-5.25bpw

## Resumen

SenseNova-Loop-9B-EXL3-5.25bpw es una cuantizacion EXL3 de 5,25 bits por peso del modelo multimodal SenseNova-Loop-9B desarrollado por SenseTime (publicado en el repositorio `sensenova/SenseNova-Loop-9B`). La cuantizacion la firma SourceHat-Labs y esta pensada para servir el modelo con ExLlamaV3, con el objetivo de reducir el peso en VRAM manteniendo una calidad cercana al original en BF16. El pipeline declarado es `image-text-to-text`, es decir, entrada conjunta de imagen y texto con salida de texto.

El modelo base es un transformer multimodal de aproximadamente 9.000 millones de parametros nominales; el checkpoint cuantizado serializa 4.669.788.800 parametros reales en safetensors (8,4 GB de repositorio). Mantiene la codificacion posicional nativa de 524.288 tokens, una cabeza de salida en BF16, 144 tensores recurrentes y de router en FP32, y lineales de vision, embedding de entrada y draft nativo en 8 bits. La licencia es Apache 2.0.

La relevancia de esta ficha es practica: permite desplegar un modelo multimodal de ~9B con contexto muy largo (hasta 262.144 tokens verificados en cache Q6 en las pruebas del autor) en GPUs de 16-24 GB, algo inviable con los pesos originales. El autor advierte que el modo verificado es solo target (sin decodificacion especulativa); la paridad especulativa y el despliegue fisico en 16 GiB quedan como comprobaciones pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), pesos cuantizados EXL3; incluye tensores recurrentes y de router en FP32 y lineales de vision en 8 bits |
| Parametros totales | 4.669.788.800 (segun safetensors del checkpoint cuantizado); el modelo base se denomina 9B |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 524.288 tokens de codificacion posicional nativa; cache verificada de 262.144 tokens en Q6 |
| Tipos de cuantizacion | EXL3 5,25 bpw (principal); embedding de entrada, lineales de vision y draft nativo en 8 bits; cabeza de salida en BF16; 144 tensores recurrentes y de router en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `custom_code` (libreria exllamav3); configuracion en `quantization_config.json` |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base; solo documenta el proceso de cuantizacion sobre los pesos originales de SenseTime en el commit `fa381f7c466739475e172a7d3234e77351e4f613`. Lo que si se detalla es la asignacion de precision: se conserva la cabeza de salida en BF16, la codificacion posicional nativa de 524.288 tokens, 144 tensores recurrentes y de router en FP32, y se aplica 8 bits al embedding de entrada, a las lineales de vision y a las lineales del draft nativo. El resto de pesos se serializa a 5,25 bpw en formato EXL3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica documentada en esta ficha es la cuantizacion mixta con preservacion selectiva de precision (FP32 para rutas recurrentes y de router, BF16 para la cabeza, 8 bits para vision y draft) y la inclusion de pesos especulativos nativos, aunque el autor indica que el modo verificado es solo target. El reparto exacto de precisiones esta en `PRECISION-ALLOCATION.csv`, `TENSOR-INVENTORY.csv` y `quantization_config.json` del repositorio.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de contexto largo: la codificacion posicional nativa alcanza 524.288 tokens y el autor valida una cache de 262.144 tokens en Q6.
- Razonamiento multimodal: al aceptar pares imagen-texto, puede describir, responder preguntas y razonar sobre contenido visual.
- Conversacion multi-turno (tag `conversational`).
- Pesos de decodificacion especulativa nativos incluidos, aunque su paridad exacta no esta verificada segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos escaneados de gran extension: con 262.144 tokens de cache verificada, el modelo puede ingerir lotes de paginas o informes completos junto con imagenes y responder preguntas sobre ellos sin trocear el contexto.
- Asistencia sobre capturas y diagramas tecnicos: al ser image-text-to-text, se puede usar para explicar diagramas de arquitectura, leer tablas en imagenes y resumir su contenido en texto.
- Procesamiento de historiales de conversacion largos: la ventana de contexto permite mantener dialogos multi-turno extensos con adjuntos de imagen intercalados, util en soporte tecnico especializado.
- Despliegue en estaciones de trabajo con GPU de 16-24 GB: la cuantizacion a 5,25 bpw y los picos medidos de 14,59-15,31 GiB en modo target permiten servir el modelo en hardware consumer de gama alta, algo inviable con los pesos BF16 originales.
- Extraccion de informacion de capturas de pantalla y formularios: el modelo puede transcribir y estructurar datos visibles en imagenes para pipelines de digitalizacion.
- Prototipado de asistentes multimodales con ExLlamaV3: el repositorio incluye fuente de serving, perfil de referencia y guia de despliegue (`runtime/SERVING.md`), lo que facilita montar un endpoint de inferencia reproducible.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de un modelo multimodal de ~9B al pasar a 5,25 bpw con precisiones mixtas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de memoria: picos de 15,31 GiB y 14,59 GiB en modo target sobre dos formas de test, con cache Q6 compartida de 262.144 tokens. Tambien menciona que la guia de serving incluye throughput para esta cuantizacion, pero las cifras concretas no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada: en torno a 14,6-15,3 GiB en modo target con cache Q6 de 262.144 tokens, segun las mediciones del autor. El repositorio pesa 8,4 GB, por lo que la carga de pesos en si cabe en GPUs de 12 GB, pero el contexto largo eleva el consumo.
- GPU recomendadas: el autor menciona un despliegue fisico en 16 GiB como comprobacion pendiente; por los picos medidos, encajan GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000) y con mas margen RTX 4090 (24 GB), A5000, A6000, L40S, A100 y H100.
- Cabe en GPU consumer: si, en modelos de 16 GB o mas en modo target; en 12 GB solo con contextos mas cortos o cache mas agresiva, no verificado por el autor.
- Opciones de despliegue: ExLlamaV3 es la libreria declarada; el repositorio incluye `runtime/exllamav3-sensenova-source.tar.gz`, `runtime/REFERENCE-PROFILE.json` y `runtime/SERVING.md`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras concretas en la informacion proporcionada; la guia de serving del repositorio las describe para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-EXL3-5.25bpw (esta ficha) | 4.669.788.800 reales en safetensors | 524.288 nativo; 262.144 verificados en cache Q6 | EXL3 5,25 bpw, safetensors, exllamav3 | Apache 2.0 | Hugging Face, 194 descargas |
| sensenova/SenseNova-Loop-9B (base) | ~9B nominales | 524.288 nativo | BF16 (presumiblemente) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | EXL3 | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- El modo verificado por el autor es solo target; la paridad de la decodificacion especulativa nativa no esta comprobada.
- El despliegue fisico en 16 GiB se describe como comprobacion pendiente, no confirmada.
- La cuantizacion a 5,25 bpw puede introducir degradacion respecto al BF16 original; no se publican benchmarks que la cuantifiquen.
- Riesgo de alucinacion inherente a modelos generativos multimodales; no hay evaluaciones publicadas en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no declarados, lo que impide garantizar cobertura multilingue en produccion.
- Soporte de tool calling y agentes no documentado.
- Dependencia de ExLlamaV3 y `custom_code`: requiere la fuente de serving incluida en el repositorio, lo que limita la portabilidad a otros runtimes.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base de SenseTime antes de un uso comercial a gran escala.
- El contexto nativo de 524.288 tokens no implica que la calidad se mantenga en toda la ventana; el autor solo valida 262.144 tokens en cache.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/SourceHat-Labs/SenseNova-Loop-9B-EXL3-5.25bpw
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Fuente de serving incluida en el repo: `runtime/exllamav3-sensenova-source.tar.gz`
- Perfil de referencia: `runtime/REFERENCE-PROFILE.json`
- Guia de serving: `runtime/SERVING.md`
- Asignacion de precisiones: `PRECISION-ALLOCATION.csv`
- Inventario de tensores: `TENSOR-INVENTORY.csv`
- Configuracion de cuantizacion: `quantization_config.json`
- Repositorio de ExLlamaV3: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
