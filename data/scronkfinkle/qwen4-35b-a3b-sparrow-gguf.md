# scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF

## Resumen

Qwen4-35B-A3B-sparrow-GGUF es una coleccion de cuantizaciones GGUF del modelo "sparrow", una edicion abliterada (abliteration mediante Heretic) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. El autor de la cuantizacion es el usuario de Hugging Face scronkfinkle, y el objetivo es ofrecer versiones optimizadas para llama.cpp de un modelo MoE multimodal, desde BF16 hasta IQ4_XS, cada una evaluada mediante divergencia KL frente al BF16 de referencia.

El modelo base es un MoE con 56.376.690.560 parametros totales (segun los safetensors del repo base) y, por su nombre, 3B de parametros activos por token. Incluye capacidades multimodales (pipeline image-text-to-text) y una capa MTP (multi-token prediction) preservada en la conversion. La edicion sparrow elimina los rechazos del modelo original, lo que cambia su comportamiento en produccion y traslada al usuario la responsabilidad de uso.

La relevancia de esta ficha es practica: documenta con rigor el compromiso entre tamano, KLD y top-1 de cada cuantizacion, y establece un "suelo" de ruido de 0.0149 KLD por la propia variabilidad del routing MoE, dato imprescindible para interpretar correctamente las metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (con capa MTP, GDN, hyper-connections, QSA indexer y PLE) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B (por el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | no disponible (el imatrix incluye texto en aleman, chino, japones y frances, pero no es una lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), segun los tags y la model card. La cuantizacion preserva componentes especificos: la capa MTP (multi-token prediction), las hyper-connections, el modulo GDN, el indexer QSA y la tabla de embeddings n-gram por capas (`per_layer_token_embd`, PLE). El proyector de vision se convierte por separado como `--mmproj` en BF16.

El proceso de cuantizacion uso `convert_hf_to_gguf.py --outtype bf16` con llama.cpp 62e9a6c56. Para Q6_K e inferiores se genero una importance matrix con `llama-imatrix` sobre 307.396 tokens (620 chunks de 512) de conversaciones renderizadas con la plantilla de chat del propio modelo, extraidas a partes iguales (seed 0) de los sets de post-entrenamiento abiertos Nemotron de NVIDIA: programacion competitiva (Python, C++), matematicas, ciencia, SWE y STEM/codigo/matematicas multilingue (aleman, chino, japones, frances). El texto es disjunto de wikitext-2. Se aplico una modificacion no estandar: la convolucion PLE (`ple_conv1d`, filtro `[4, 8192]` de 4 taps) se mantiene en BF16 con `--tensor-type ple_conv1d=bf16`, ya que los tipos de imatrix no pueden cuantizarla. Los routers, normas y compuertas GDN se mantienen en F32; el indexer QSA, en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento con modo thinking activado por defecto; se desactiva por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Capacidades multimodales de imagen a texto: el autor verifico lectura correcta de formas y texto impreso en una imagen.
- Decodificacion especulativa mediante la capa MTP incluida (no probada en llama-server segun la model card).
- Soporte de plantilla Jinja (`--jinja`) para el chat template del modelo.
- Multilingue: el imatrix incluye datos en aleman, chino, japones y frances, lo que sugiere cobertura de esos idiomas, aunque no se publica una lista oficial.
- Tool calling: no probado por el autor en esta cuantizacion.

## Casos de uso

- Asistencia conversacional multimodal: atender consultas que combinan texto e imagenes (capturas, diagramas, documentos escaneados) usando el proyector de vision BF16 junto con el modelo cuantizado.
- Razonamiento con thinking en local: ejecutar tareas de razonamiento paso a paso en una sola GPU profesional con el quant Q8_0 o Q6_K, manteniendo una fidelidad cercana al BF16 (KLD 0.0270 y 0.0371 respectivamente).
- Despliegue en hardware limitado: usar IQ4_XS (28,8 GiB) o Q4_K_M (33,6 GiB) cuando el presupuesto de VRAM no permite cuantizaciones mayores, aceptando la perdida medida de top-1 (86,30% y 87,56%).
- Generacion de codigo y matematicas: el imatrix se construyo con datos de programacion competitiva, SWE y matematicas, lo que orienta la calibracion hacia esos dominios.
- Prototipado de agentes con decodificacion especulativa: la capa MTP permite experimentar con speculative decoding en llama.cpp, aunque el autor no la haya validado.
- Investigacion sobre abliteration: comparar el comportamiento de sparrow frente al Qwen4-35B-A3B original (KLD 0.0291 entre ambos BF16) para estudiar el efecto de eliminar rechazos en las respuestas.
- Evaluacion de cuantizaciones: reutilizar la imatrix y la receta publicadas para generar otros tamanos con `llama-quantize`, manteniendo `--tensor-type ple_conv1d=bf16`.

## Benchmarks y rendimiento

Calidad medida como KLD frente a los logits del GGUF BF16 en wikitext-2 test (100 chunks de 512 tokens, segunda mitad puntuada, vocabulario completo, llama.cpp 62e9a6c56, una RTX PRO 6000). PPL BF16 de referencia en esos chunks: 7,5049.

| Quant | KLD mean | KLD median | KLD p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 0,0270 ± 0,0005 | 0,0092 | 0,276 | 93,37 ± 0,16% | 7,4869 |
| Q6_K | 0,0371 ± 0,0007 | 0,0137 | 0,383 | 92,18 ± 0,17% | 7,5028 |
| Q5_K_M | 0,0521 ± 0,0010 | 0,0194 | 0,525 | 90,70 ± 0,18% | 7,4525 |
| Q4_K_M | 0,0963 ± 0,0014 | 0,0391 | 0,975 | 87,56 ± 0,21% | 7,5935 |
| IQ4_XS | 0,1136 ± 0,0016 | 0,0466 | 1,127 | 86,30 ± 0,22% | 7,6693 |

Suelo de ruido: el BF16 evaluado contra si mismo con distinto batch size y expertos en CPU da KLD 0,0149 y top-1 95,20%, por la variabilidad del routing con 256 expertos. El Q8_0 del modelo original frente a su propio BF16 da KLD 0,0285 y top-1 93,16%, equivalente a este Q8_0 dentro del error. El autor advierte que PPL no ordena las cuantizaciones en este texto.

## Requisitos de hardware

- VRAM estimada (pesos): BF16 105,1 GiB; Q8_0 55,9 GiB; Q6_K 47,8 GiB; Q5_K_M 38,2 GiB; Q4_K_M 33,6 GiB; IQ4_XS 28,8 GiB. Sumar 0,84 GiB del proyector de vision BF16 si se usa multimodalidad.
- GPU probada: una RTX PRO 6000 Blackwell de 96 GB con CUDA, IQ4_XS y proyector de vision, a 185-242 tokens/s.
- GPU recomendadas: RTX PRO 6000 (96 GB) para BF16/Q8_0; A100 80 GB o H100 80 GB para Q8_0 y Q6_K; Q4_K_M e IQ4_XS podrian caber en GPUs consumer de 32-48 GB (RTX 5090, RTX 6000 Ada) dejando margen para contexto, aunque no se ha verificado.
- Despliegue: llama.cpp (`llama-server`), con `-ngl 999 -c 32768 --jinja` como configuracion de referencia. vLLM, TGI y Ollama no se mencionan en la model card.
- Throughput conocido: 185-242 tokens/s en la configuracion probada. No se publican latencias para el resto de cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow (este) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Abliterado; cuantizaciones con KLD medido |
| Qwen4-35B-A3B original | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Base sin editar; rechaza peticiones que sparrow acepta |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de otros fabricantes en la documentacion facilitada.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado los rechazos, por lo que respondera a peticiones que el original declina. La responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos.
- El suelo de KLD (0,0149) implica que las diferencias entre cuantizaciones pequenas pueden quedar dentro del ruido del routing MoE; interpretar las metricas con cautela.
- Solo se probo IQ4_XS en llama-server; el resto de cuantizaciones se puntuaron pero no se sirvieron.
- No se validaron la decodificacion especulativa MTP, el contexto largo ni el tool calling.
- No se publica lista oficial de idiomas ni longitud de contexto maxima del modelo base.
- La cuantizacion requiere mantener `ple_conv1d` en BF16 para tipos imatrix; de lo contrario `llama-quantize` falla.
- Repo de 333,5 GB: los archivos BF16 estan divididos en 4 partes y Q8_0/Q6_K en 2; hay que cargar desde la primera parte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Heretic (abliteration): no disponible en la informacion proporcionada
- Nemotron post-training sets (NVIDIA): no disponible enlace directo en la informacion proporcionada
