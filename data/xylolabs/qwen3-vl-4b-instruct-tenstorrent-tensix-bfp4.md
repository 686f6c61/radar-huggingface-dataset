# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La publica Xylolabs, que mantiene el conjunto de herramientas `tensix-bfp-gptq` y el runtime `tensix-runner` con los que se generan y cargan estos pesos. No es un modelo nuevo: es un artefacto de despliegue que conserva la funcionalidad del original (image-text-to-text) con un formato de pesos propio del hardware Tensix.

El modelo base es un transformer denso de unos 4.400 millones de parametros (4.437.815.808 exactos segun safetensors), con capacidades de vision-lenguaje, contexto nativo de 256K tokens expandible a 1M, OCR en 32 idiomas y soporte de agentes visuales y grounding 2D/3D. La cuantizacion aplica bfloat4 a las capas MLP y bfloat8 a la atencion, manteniendo el resto en bf16, con un tamano empaquetado de 4,136 GB y una divergencia media de KL de 0,0284 frente a bf16.

Su relevancia es practica: permite ejecutar un VLM de 4B en aceleradores Tensix sin GPU convencional, con una perdida de calidad medida y documentada. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial. El repo tiene un volumen de descargas bajo (100) y ninguna valoracion, lo que sugiere un ecosistema aun incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje), base Qwen3-VL; pesos empaquetados en tiles Tensix |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativo, expandible a 1M (heredado del modelo base) |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b), BFP8 (atencion en bfloat8_b), resto bf16; formato tile-packed Tensix |
| Idiomas soportados | en, ko (segun metadatos); el base soporta mas idiomas y OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); safetensors como formato de repo; desempquetable a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso con fusion texto-vision, que incorpora innovaciones como Interleaved-MRoPE (asignacion de frecuencias sobre tiempo, anchura y altura para razonamiento de video de largo horizonte) y DeepStack (inyeccion de caracteristicas visuales en multiples capas del decoder). El modelo original se entrena con datos multimodales a gran escala y ajuste por instrucciones; la model card upstream no detalla el numero exacto de tokens ni la composicion del dataset en el extracto disponible.

Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ adaptado a formatos de bloque flotante de Tenstorrent (bfloat4_b y bfloat8_b). La innovacion tecnica es el empaquetado en tiles nativos de Tensix, que permite cargar los pesos directamente en el runtime `tensix-runner` sin conversion en tiempo de ejecucion. La model card reporta una KL media de 0,0284 frente a bf16 tras el ajuste del mix de MLP (mejora desde 0,0423), con un incremento de tamano de 2,82 a 3,29 GB en la version previa al empaquetado.

## Capacidades

- Generacion de texto y comprension lectora a nivel de LLM puro, con fusion texto-vision sin perdida segun el autor del modelo base.
- Razonamiento multimodal en STEM y matematicas, con analisis causal y respuestas basadas en evidencia.
- Codigo visual: generacion de Draw.io, HTML, CSS y JS a partir de imagenes o videos.
- Agente visual: reconocimiento de elementos de GUI de PC y movil, comprension de funciones e invocacion de herramientas.
- Percepcion espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para IA encarnada.
- OCR ampliado a 32 idiomas, robusto ante poca luz, desenfoque, inclinacion, caracteres raros y jerga; mejor analisis de estructura de documentos largos.
- Comprension de video de horas de duracion con recuperacion completa e indexacion a nivel de segundo.
- Soporte de contexto largo (256K nativo, 1M expandible) para libros y documentos extensos.
- Capacidades multilingues segun el modelo base (OCR en 32 idiomas); los metadatos de esta cuantizacion declaran en y ko.

## Casos de uso

- Digitalizacion de documentos con OCR multilingue: el modelo procesa documentos largos con estructura compleja (tablas, formularios, texto inclinado) en 32 idiomas y contexto de 256K, adecuado para pipelines de extraccion en entornos con NPU Tensix.
- Automatizacion de interfaces graficas: como agente visual reconoce elementos de GUI de escritorio y movil, comprende su funcion e invoca acciones, util para RPA sobre hardware Tenstorrent sin GPU.
- Generacion de diagramas y prototipos web desde capturas: produce Draw.io, HTML/CSS/JS a partir de imagenes, lo que acelera el paso de diseno a codigo en equipos de frontend.
- Analisis de video de vigilancia o industrial: con indexacion a nivel de segundo y contexto largo, permite consultas sobre horas de grabacion en entornos de borde con Wormhole o Blackhole.
- Asistencia en IA encarnada y robotica: el grounding 3D y la percepcion espacial permiten razonar sobre posiciones y oclusiones para planificacion de manipulacion.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias al contexto extendido y a la comprension de texto a nivel de LLM.
- Despliegue en borde con bajo consumo: al ejecutarse en NPU Tensix con pesos BFP4/BFP8 de 4,1 GB, encaja en escenarios donde no hay GPU disponible o el consumo es critico.

## Benchmarks y rendimiento

La model card de esta cuantizacion reporta unicamente la divergencia frente a bf16, no resultados de tareas estandar:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,0284 |
| Tamano empaquetado | 4,136 GB |
| Formato | MLP bfloat4_b; atencion bfloat8_b; resto bf16 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion. El autor remite a `BENCHMARKS.md` del repositorio para la comparativa completa con rivales, no incluida en el extracto.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No esta pensado para GPU convencional en su formato empaquetado.
- VRAM estimada: no aplica en el sentido habitual; requiere memoria de la NPU Tensix. El tamano empaquetado es de 4,136 GB, por lo que la NPU debe disponer de al menos esa capacidad mas overhead del runtime.
- GPU recomendadas: no disponible para el formato empaquetado; para ejecutar el modelo base en GPU se necesitarian aproximadamente 9 GB en bf16 o 3-5 GB en cuantizaciones de 4 bits, pero esta version no esta validada para CUDA.
- Cabe en consumer GPU: no en su formato Tensix; el modelo base cuantizado a 4 bits si cabria en GPUs de consumo con 8 GB o mas, pero requeriria desempquetar y reconvertir.
- Opciones de despliegue: `tensix-runner` (version e4361257 o posterior) para el formato empaquetado; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempquetar a bf16 y usar con Transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 (este) | 4,44B | 256K (1M expandible) | Apache 2.0 | NPU Tensix | Cuantizacion BFP4/BFP8, KL 0,0284 |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4,44B | 256K (1M expandible) | Apache 2.0 | GPU/CPU | Referencia en bf16, sin perdida de cuantizacion |
| Qwen2.5-VL-7B-Instruct | ~7B | 128K | Apache 2.0 | GPU/CPU | Generacion anterior, mas parametros, contexto menor |
| Llama-3.2-11B-Vision-Instruct | 11B | 128K | Llama 3.2 Community | GPU/CPU | Mayor tamano, licencia con restricciones de uso |

La comparativa se limita a caracteristicas estructurales; no hay datos de rendimiento de tareas publicados para esta cuantizacion que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos solo cargan en NPU Tensix mediante `tensix-runner` e4361257 o posterior; no son utilizables directamente en CUDA, ROCm ni CPU sin desempquetar y reconvertir.
- Perdida de calidad por cuantizacion: KL media de 0,0284 frente a bf16; puede degradar tareas sensibles a precision, como OCR de caracteres raros o grounding fino.
- Idiomas declarados limitados: los metadatos solo listan en y ko, aunque el base soporta mas; conviene validar el comportamiento multilingue antes de produccion.
- Riesgo de alucinacion: inherente a los VLM, especialmente en descripcion de imagenes ambiguas o documentos de baja calidad.
- Sesgos: no documentados en la informacion disponible; el modelo base hereda sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor incluye un NOTICE con los cambios; conviene revisarlo y conservar atribuciones.
- Ecosistema inmaduro: 100 descargas y ninguna valoracion; el runtime y el formato son propietarios de Xylolabs, con riesgo de cambios incompatibles entre versiones.
- Cambios recientes en el repo: se elimino la carpeta `bfp4/` desempquetada el 2026-12-12, por lo que solo queda el formato tile-packed; scripts antiguos pueden romperse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Model card upstream: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/ebb281ec70b05090aa6165b016eac8ec08e71b17/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Chat de Qwen: https://chat.qwenlm.ai/
- Benchmarks del repo: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Paper Qwen3-VL (referencia): arXiv:2505.09388
- Paper Qwen2.5-VL (referencia): arXiv:2502.13923
- Paper Qwen2-VL (referencia): arXiv:2409.12191
- Paper Qwen-VL (referencia): arXiv:2308.12966
