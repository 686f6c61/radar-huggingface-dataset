# smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF

## Resumen

NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF es una edicion GGUF cuantizada y "recortada" del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario smoothovalrock. Se trata de un transformer MoE (mixture of experts) de la familia Mistral/NemoChonk con 51B parametros totales y 7B parametros activos por token, disenado especificamente para caber al 100% en una GPU de 24 GB de VRAM.

El modelo aplica una tecnica de reduccion de expertos ("expert carving") que retiene 256 de los 512 expertos enrutados por cada bloque MoE (50% de los expertos, aproximadamente el 91,34% de la masa probabilistica del router), junto con un cabezal de prediccion multi-token (MTP) para decodificacion especulativa, un proyector de vision multimodal y una LoRA reversible de "refusal gating". El resultado es un archivo GGUF de 16,65 GiB que, sumado al drafter MTP, el proyector de vision y una cache KV de 16K, ocupa unos 20,50 GiB de VRAM.

Su relevancia actual radica en que demuestra que es posible ejecutar un modelo MoE de gran escala (derivado de un 95B) en hardware de consumo de 24 GB (RTX 3090, RTX 4090, RX 7900 XTX o Apple Silicon de 24 GB o mas) con decodificacion especulativa y capacidades multimodales, a costa de sacrificar parte de los expertos originales y con una licencia restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabezal MTP y proyector de vision |
| Parametros totales | 51B (edicion recortada de un modelo base de 95B) |
| Parametros activos | 7B por token |
| Longitud de contexto | No disponible (la cache KV de referencia en las pruebas es de 16K) |
| Tipos de cuantizacion | GSQ-RCO-IQ2_XS (expertos) + Q8_0 (tronco), MXFP4 (drafter MTP), Q8_0 (proyector de vision), F32 (LoRA) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda el tronco post-entrenado del modelo base de 95B, que segun la model card incluye un subespacio de rechazo ("refusal subspace") de 3 puertas en base limpia protegido por un SVD benigno Top-16, entrenamiento en dos fases (Stage 2A con doble profesor de 1,1T y 552B parametros usando CKA lineal y entropia cruzada ponderada por salida; Stage 2B con RL verificable tipo Dr. GRPO y eficiencia de longitud FastThink) y una proyeccion de rechazo de rango 2 no conmutativa. Las 84 matrices de expertos compartidos y cuellos de botella latentes se almacenan en Q8_0 (8,5 bpw).

La innovacion principal es el proceso de "carving" de expertos de 512 a 256 por bloque MoE: se perfila la masa probabilistica del router sobre 1.536 estados ocultos en 16 dominios (codigo, sistemas y derivaciones matematicas), se retienen los 256 expertos principales por bloque y se resuelve un sistema de Cholesky regularizado en FP64 de 4.864 x 4.864 por capa para plegar la contribucion esperada de los expertos descartados en las matrices ffn_latent_up y ffn_down_shexp. El cabezal MTP se recorta de forma analoga (blk.40, 512 a 256 expertos). Todo ello sin recuantizar los expertos retenidos.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (reasoning_effort con valores "low" y "high" en la plantilla Jinja).
- Generacion de codigo y resolucion de problemas de algoritmia (la model card reporta pruebas unitarias superadas en tareas como Dijkstra, SCC de Tarjan, segment tree perezoso, regex por programacion dinamica, interval scheduling y toposort lexicografico).
- Matematicas y derivaciones formales.
- Capacidades multimodales de imagen a texto mediante el proyector de vision mmproj (pipeline image-text-to-text).
- Decodificacion especulativa mediante el cabezal MTP co-recortado, con tasas de aceptacion reportadas del 41% al 57%.
- Comportamiento "uncensored" (sin rechazos) gracias a la LoRA reversible Clean-Basis Heretic; la LoRA puede aplicarse con escala -1.0 para restaurar el comportamiento de rechazo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de 24 GB: el modelo esta disenado para cargarse al 100% en VRAM en tarjetas como RTX 3090, RTX 4090, RX 7900 XTX o Apple Silicon de 24 GB o mas, con un consumo de unos 20,50 GiB incluyendo MTP, vision y cache KV de 16K. Es adecuado para desarrolladores que quieren un MoE grande sin servidor en la nube.
- Asistente de programacion con razonamiento de alto esfuerzo: las pruebas reportadas muestran resolucion correcta de problemas algoritmicos complejos (segment trees, SCC, programacion dinamica) con reasoning_effort="high", lo que lo hace util para generacion y depuracion de codigo algoritmico.
- Analisis de documentos con imagenes: el proyector mmproj Q8_0 (1,80 GiB) permite procesar entradas de imagen y texto, util para extraccion de informacion de capturas, diagramas o documentos escaneados en local.
- Despliegue con decodificacion especulativa: el drafter MTP de 256 expertos (2,49 GiB) acelera la generacion con tasas de aceptacion del 41% al 57%, alcanzando entre 40,5 y 75,8 tok/s en RX 7900 XTX segun la model card. Adecuado para entornos interactivos donde la latencia importa.
- Experimentacion en investigacion sobre reduccion de MoE: el pipeline de carving con Cholesky y la LoRA reversible permiten estudiar el efecto de recortar expertos y de modular el comportamiento de rechazo, util para investigadores que trabajan en compresion de modelos.
- Uso en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp, es adecuado para procesar codigo o datos sensibles sin enviarlos a servicios externos.
- Evaluacion de modelos sin censura: la variante Heretic con la LoRA aplicada (o sin ella) permite comparar comportamientos con y sin rechazo en tareas de seguridad, util para investigacion en alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye, en cambio, resultados empiricos propios en AMD Radeon RX 7900 XTX 24 GB (ROCm 7.14, gfx1100):

| Metrica | Valor reportado |
|---|---|
| Tamano del archivo principal | 16,65 GiB |
| VRAM cargada (modelo + MTP + mmproj + KV 16K) | 20,50 GiB |
| Expertos retenidos | 256 / 512 (50,0%), 91,34% de masa del router |
| Rechazos de frase | 0 / 12 (0,0%) |
| Pruebas unitarias de algoritmos superadas | 6 / 10 (60,0%) |
| Tokens totales en tareas de algoritmos | 15.785 (-57,6% frente a la variante v0) |
| Throughput de decodificacion | 40,5 - 75,8 tok/s |
| Aceptacion del drafter MTP | 41,0% - 57,4% |

Tareas verificadas como superadas (reasoning_effort="high"): 1_dijkstra_max_edges (394 tokens, 9,80 s, 41,0 tok/s), 3_scc_longest_weighted_walk (3.464 tokens, 85,85 s, 40,5 tok/s), 4_range_add_range_sum (872 tokens, 18,17 s, 48,6 tok/s, 54,7% MTP), 5_regex_dot_star_plus (1.092 tokens, 23,01 s, 47,8 tok/s, 53,6% MTP), 9_weighted_interval_scheduling (759 tokens, 16,94 s, 45,4 tok/s, 49,1% MTP) y 10_lex_smallest_toposort (1.215 tokens, 27,80 s, 44,0 tok/s, 46,6% MTP).

## Requisitos de hardware

- VRAM estimada para inferencia: 20,50 GiB para el modelo principal (16,65 GiB) mas el drafter MTP (2,49 GiB) mas el proyector de vision (1,80 GiB) mas cache KV de 16K; unos 18,7 GiB en modo solo texto (sin mmproj).
- GPU recomendadas: AMD Radeon RX 7900 XTX 24 GB, NVIDIA RTX 3090 24 GB, RTX 4090 24 GB, o Apple Silicon con 24 GB o mas de memoria unificada. La model card indica que deja unos 3,5 GiB de margen para el compositor de escritorio.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB. Para sistemas de 36 GB a 80 GB o mas, o para inferencia hibrida con --n-cpu-moe 20 usando los 512 expertos completos, la model card remite al repositorio del modelo de 95B.
- Opciones de despliegue: llama.cpp (llama-server), con los archivos GGUF, el drafter MTP, el mmproj y la LoRA. No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: 40,5 a 75,8 tok/s en RX 7900 XTX con MTP activo; latencias por tarea reportadas de 9,80 s a 85,85 s segun la longitud de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic | 51B totales, 7B activos | No disponible (KV de referencia 16K) | 6/10 pruebas de algoritmos; 40,5-75,8 tok/s en RX 7900 XTX | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (0 descargas, 0 likes) |
| smoothovalrock/NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF | 95B totales, 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales, 7B activos | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks estandar para comparar con modelos de referencia como Mixtral 8x7B o Qwen-MoE, por lo que la comparativa se limita a las variantes de la misma familia publicadas por el mismo autor.

## Limitaciones y advertencias

- El recorte de 512 a 256 expertos descarta el 8,66% de la masa probabilistica del router; en dominios no cubiertos por el perfilado (codigo, sistemas y matematicas) el impacto puede ser mayor.
- La cuantizacion GSQ-RCO-IQ2_XS de los expertos es agresiva (IQ2_XS); la model card solo protege las matrices compartidas y latentes en Q8_0, por lo que puede haber perdida de calidad frente al modelo base de 95B.
- El modelo es "uncensored" (variante Heretic): puede generar contenido que otros modelos alineados rechazarian; la LoRA reversible permite restaurar el rechazo con escala -1.0, pero el comportamiento por defecto no esta alineado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o factualidad; las pruebas reportadas son de algoritmia y no cubren conocimiento general.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se garantiza soporte multilingue.
- Longitud de contexto: no disponible; las pruebas se hicieron con cache KV de 16K, por lo que no hay evidencia de rendimiento con contextos mayores.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (categoria "other"); es necesario revisar los terminos antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (28 de diciembre de 2026), sin validacion externa de la comunidad.
- La model card esta truncada en la seccion de uso (plantilla Jinja), por lo que faltan instrucciones completas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF
- Repositorio del modelo de 95B de la misma familia: smoothovalrock/NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF (referenciado en la model card, sin URL directa proporcionada)
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en los metadatos, sin URL directa proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
