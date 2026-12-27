# Xylolabs/gemma-4-E4B-NVFP4

## Resumen

`Xylolabs/gemma-4-E4B-NVFP4` es una cuantizacion en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del checkpoint `google/gemma-4-E4B`, un modelo multimodal de la familia Gemma 4 de Google DeepMind. El modelo base es un modelo any-to-any que procesa texto, imagen y audio como entrada y genera texto, con una ventana de contexto de 128K tokens en los tamanos pequenos de la familia (frente a 256K en los medianos). Xylolabs publica los pesos cuantizados con el objetivo de reducir el peso en disco y la huella de memoria para despliegue en GPU, manteniendo la licencia Apache 2.0 del checkpoint original.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de la gama E4B con pesos de 4 bits (11,24 GB) en una unica GPU NVIDIA H200 o DGX Spark mediante vLLM con el backend `modelopt_fp4`, con una perdida de calidad medida de forma explicita (KL medio de 0,03221 y 92,03% de acuerdo Top-1 frente a BF16). Es, por tanto, una opcion practica para quien necesite multimodalidad y contexto largo con menos VRAM que el checkpoint BF16, siempre que acepte la penalizacion de perplejidad documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local intercalada con atencion global); familia Gemma 4 con variantes Dense y MoE |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (modelos pequenos de Gemma 4); el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits con activaciones en 16 bits); el autor menciona tambien una variante con activaciones de 4 bits |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de Gemma 4; la ficha de HF no lista idiomas especificos |
| Licencia | Apache 2.0 (coincide con el checkpoint upstream `google/gemma-4-E4B`) |
| Formato de pesos | safetensors (libreria `transformers`, backend `modelopt_fp4` en vLLM) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B` pertenece a la familia Gemma 4, que combina arquitecturas Dense y Mixture-of-Experts y emplea un mecanismo de atencion hibrida: capas de atencion local con ventana deslizante intercaladas con capas de atencion global, garantizando que la ultima capa sea siempre global. Este diseno busca reducir el coste de memoria en contextos largos sin perder capacidad de modelado global. El modelo es multimodal nativo: acepta texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio (audio nativo en E2B, E4B y 12B) y genera texto.

El checkpoint base se publica en variantes preentrenada e instruction-tuned, con soporte nativo del rol `system` y modos de razonamiento configurables. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion NVFP4 la realiza Xylolabs sobre el checkpoint `google/gemma-4-E4B` (commit `11b8250ef5`) y solo redondea los pesos: con activaciones tambien en 4 bits, la perplejidad en DGX Spark empeora de 11,0/10,7 a 12,5/12,0.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal: texto, imagen, video y audio como entrada; salida de texto.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling y de rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Contexto largo de hasta 128K tokens en los modelos pequenos de la familia.
- Disenado para ejecucion en dispositivo (laptops y moviles) en los tamanos E2B y E4B.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multi-turno, aprovechando la ventana de 128K tokens para mantener el historial completo sin truncar.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando entrada de imagen y texto, con salida estructurada mediante function calling.
- Asistentes de codigo en local: integracion en un IDE o pipeline de CI/CD con soporte de function calling para invocar herramientas y ejecutar tareas de varios pasos, desplegado en una GPU unica con vLLM.
- Transcripcion y comprension de audio: al soportar audio de forma nativa, puede resumir reuniones o clasificar llamadas grabadas sin un pipeline ASR separado.
- Agentes autonomos de varios pasos: el modo de razonamiento configurable y el soporte de `system` permiten orquestar tareas con planificacion intermedia y llamadas a herramientas.
- Procesamiento de video para moderacion o catalogacion: entrada de video con resolucion variable para etiquetar contenido o detectar eventos en clips cortos.
- Despliegue en edge o workstation: la cuantizacion NVFP4 de 11,24 GB permite ejecutar el modelo en un DGX Spark o en una GPU consumer de gama alta con 16-24 GB de VRAM, algo inviable con el checkpoint BF16 en equipos pequenos.

## Benchmarks y rendimiento

Datos de precision de la cuantizacion publicados por el autor (medidos en una NVIDIA H200 con BF16 `google/gemma-4-E4B` como referencia, sobre 159 fragmentos de 512 tokens en WikiText-2, chat en ingles y prosa reservada):

| Metrica | Valor |
|---|---|
| Tamano de pesos | 11,24 GB |
| WikiText-2 KL | 0,03645 |
| Chat KL | 0,03120 |
| Held-out KL | 0,02899 |
| Mean KL | 0,03221 |
| Top-1 agreement | 92,03% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| NVFP4, NVIDIA H200 | solo pesos | 11,0 | 10,7 |
| BF16, NVIDIA H200 | - | 10,7 | 10,4 |
| NVFP4, NVIDIA DGX Spark | solo pesos | 11,0 | 10,7 |
| BF16, NVIDIA DGX Spark | - | 10,7 | 10,4 |

Con activaciones tambien en 4 bits, la perplejidad en DGX Spark sube a 12,5 y 12,0. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 11,24 GB; con cache KV para contexto largo y overhead de vLLM, se recomienda al menos 16-24 GB de VRAM para `--max-model-len 32768`.
- GPU recomendadas: NVIDIA H200 (configuracion validada por el autor), NVIDIA DGX Spark (tambien validada); cualquier GPU NVIDIA con soporte de NVFP4 y al menos 16 GB de VRAM.
- GPU consumer: cabe en tarjetas de 16-24 GB (por ejemplo, RTX 4090) siempre que el backend soporte NVFP4; no se ha validado en la informacion disponible.
- Despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4`; el autor no documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-NVFP4 | No disponible (base E4B) | 128K | NVFP4 (W4A16) | Apache 2.0 | Hugging Face, vLLM |
| google/gemma-4-E4B (BF16) | No disponible (base E4B) | 128K | BF16 | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B | No disponible (base E2B) | 128K | BF16 | Apache 2.0 | Hugging Face |
| google/gemma-4-12B | No disponible (base 12B) | 256K | BF16 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (por ejemplo, Llama o Qwen en el mismo rango de tamano) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: perplejidad de 11,0 frente a 10,7 en WikiText-2 y 92,03% de acuerdo Top-1 con BF16; con activaciones en 4 bits la degradacion es mayor (12,5/12,0).
- No se han publicado evaluaciones de tareas (razonamiento, codigo, matematicas) para esta version cuantizada; solo metricas de divergencia respecto al BF16.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar VRAM.
- El soporte de NVFP4 depende del backend: vLLM 0.35.0 con `modelopt_fp4` es la unica ruta validada; otros runtimes pueden no funcionar.
- El ejemplo de despliegue limita el contexto a 32768 tokens aunque el modelo base soporta 128K; usar el maximo requiere mas VRAM para cache KV.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son inherentes al modelo base y deben evaluarse antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de Gemma 4 enlazados por Google por si el checkpoint upstream impone condiciones adicionales.
- El modelo tiene 131 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4/blob/main/accuracy-by-size.csv
