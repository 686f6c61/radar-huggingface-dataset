# QinEmPeRoR93/nassila-sanad-7b-unquant

## Resumen

Nassila Sanad 7B (unquantized) es un modelo de generacion de texto bilingue ingles-arabe desarrollado por QinEmPeRoR93, obtenido mediante la fusion de un LoRA de ajuste fino (checkpoint FT-7L, version v131) sobre el modelo base inception42/Jais-3-7B. Su proposito principal es realizar grounding de afirmaciones (claim grounding) sobre texto completo: dado un pasaje y una afirmacion, el modelo emite un veredicto estructurado en JSON indicando si la afirmacion esta respaldada por el pasaje.

El modelo emplea la arquitectura k2_horizon del base Jais-3-7B, con 8.999.178.240 parametros en precision completa bfloat16 y un unico checkpoint de safetensors de 18,0 GB. Se distribuye bajo licencia Apache-2.0 y esta disenado para integrarse en el pipeline de verificacion determinista de Nassila, una aplicacion de escritorio de grounding documental. Su relevancia actual radica en el soporte bilingue real (con una puerta ciega en arabe de 10/10 barras superadas en 3 semillas) y en la salida JSON estricta sin tokens de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (model_type: k2_horizon), transformer causal |
| Parametros totales | 8.999.178.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 nativo; el autor indica compatibilidad con MLX, EXL2, AWQ, FP8 e imatrix personalizada; versiones GGUF en repo separado |
| Idiomas soportados | ingles (en) y arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~17 GiB / 18,0 GB), bfloat16 |

## Arquitectura y entrenamiento

El modelo parte de inception42/Jais-3-7B, un transformer causal con codigo de modelado personalizado (K2HorizonForCausalLM), que requiere trust_remote_code=True y esta verificado con transformers==5.13.0. Sobre ese base se aplico un ajuste fino LoRA (FT-7L, v131) que posteriormente se fusiono de forma limpia en bfloat16 con safe_merge=True, sin pesos no finitos (0 non-finite weights).

El ajuste fino esta orientado al contrato de grounding sanad-grounding-v1: el modelo fue entrenado para responder de forma inmediata con un objeto JSON tras la etiqueta de apertura del asistente, sin emitir tokens de razonamiento (0 reasoning tokens y 1.0000 de parseo JSON estricto). La evaluacion se realizo con 3 semillas (42, 43 y 44) sobre conjuntos ciegos en arabe, ingles, documentos PDF procesados con Docling y afirmaciones compuestas multi-claim. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y evaluacion de afirmaciones (claim grounding) sobre pasajes completos.
- Salida estructurada en JSON estricto con veredicto, estado del pasaje y validez de citas.
- Soporte bilingue ingles-arabe, con evaluacion ciega especifica en arabe.
- Modo de respuesta directa: no genera tokens de razonamiento intermedios, lo que reduce latencia y facilita el parseo.
- Integracion con el verificador determinista de Nassila, que asume la decision final de envio.
- Capacidad de procesar afirmaciones compuestas (multi-claim) en ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Verificacion de afirmaciones en documentos legales o regulatorios: el modelo recibe un pasaje y una afirmacion y devuelve un veredicto JSON con validez de cita (1.0000 en los conjuntos evaluados), adecuado para revisiones donde se exige trazabilidad de la fuente.
- Grounding de PDFs extraidos con Docling: el conjunto product_docling_v2 (208 filas) alcanza 0.9952 de veredicto y 0.0000 de falsos positivos, por lo que es apto para pipelines de extraccion documental con control de calidad.
- Atencion al cliente en arabe e ingles: el modelo puede comprobar si las respuestas generadas por otro sistema estan respaldadas por la documentacion de soporte antes de enviarlas, gracias a su evaluacion ciega en arabe (0.9071 de veredicto).
- Auditoria de resumenes automaticos: dado un resumen y el texto original, el modelo valida cada afirmacion del resumen y marca las no soportadas, util en flujos editoriales o de compliance.
- Integracion en aplicaciones de escritorio: la version GGUF del mismo checkpoint (Q6_K recomendado) permite ejecutar el modelo en equipos de sobremesa con llama.cpp dentro de la app Nassila.
- Evaluacion e investigacion en PyTorch/transformers: el checkpoint bfloat16 sirve como referencia para cuantizaciones personalizadas (AWQ, EXL2, FP8, imatrix) y para reproducir las metricas publicadas con las semillas 42/43/44.
- Deteccion de afirmaciones compuestas no soportadas: el conjunto en_compound (93 filas multi-claim) muestra 1.0000 de pass recall, util para descomponer y validar parrafos con varias aserciones.

## Benchmarks y rendimiento

Resultados publicados en bfloat16 con 3 semillas (42/43/44):

| Suite | Parse | Verdict | Passage Status | Quote Validity | Pass Recall | False Pass | False Supported |
|---|---:|---:|---:|---:|---:|---:|---:|
| ar_blind_v3 (267 filas AR, ciego) | 1.0000 | 0.9071 | 0.9226 | 1.0000 | 0.9265 | 0.0000 | 0.0050 |
| en_v3_gate (240 filas EN) | 1.0000 | 0.9792 | 0.9861 | 1.0000 | 0.9886 | 0.0132 | 0.0241 |
| product_docling_v2 (208 filas PDF Docling) | 0.9952 | 0.9952 | 0.9904 | 1.0000 | 0.9904 | 0.0000 | 0.0000 |
| en_compound (93 filas multi-claim EN) | 1.0000 | 0.9570 | 0.9713 | 1.0000 | 1.0000 | 0.0437 | 0.0437 |

El autor indica que, tras auditoria forense de las afirmaciones en ingles, se confirmaron 0 fallos genuinos de seguridad en las 3 semillas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18-20 GB en bfloat16 (indicado por el autor).
- GPU recomendadas: no especificadas; por el requisito de memoria, encajan A100 40/80 GB, H100 y GPUs de 24 GB como RTX 4090 o RTX 3090 con margen justo.
- GPU de consumo: cabe en RTX 4090/3090 (24 GB) en bfloat16; para equipos con menos VRAM se recomienda la version GGUF del repo QinEmPeRoR93/nassila-sanad-7b (Q6_K como opcion por defecto).
- Opciones de despliegue: transformers (fijado a 5.13.0 por la interfaz de KV-cache personalizada), llama.cpp y aplicacion de escritorio Nassila mediante GGUF; el autor menciona compatibilidad con MLX, EXL2, AWQ y FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nassila Sanad 7B (unquant) | 8.999.178.240 | no disponible | Grounding bilingue EN/AR | Apache-2.0 | Hugging Face (safetensors bf16) |
| Nassila Sanad 7B (GGUF) | mismos pesos | no disponible | Grounding bilingue EN/AR | Apache-2.0 | Hugging Face (GGUF, Q6_K recomendado) |
| Nassila Sanad 9B (FT-6) | no disponible | no disponible | Grounding solo en ingles | no disponible | Hugging Face |
| inception42/Jais-3-7B | ~7B (base) | no disponible | LLM bilingue EN/AR | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Descarga grande (~17 GiB) y requisito de ~18-20 GB de VRAM para inferencia en bfloat16.
- Grounding de caracter advisory: el veredicto final de envio siempre lo decide el verificador determinista de Nassila, no el modelo.
- Solo soporta ingles y arabe; no hay cobertura documentada de otros idiomas.
- Requiere fijar transformers==5.13.0 y usar trust_remote_code=True; versiones 5.27+ rompen la interfaz personalizada de KV-cache.
- Al decodificar con skip_special_tokens=False hay que eliminar la etiqueta inicial de think; el modelo no genera tokens de razonamiento, lo que puede limitar tareas que requieran deliberacion.
- Riesgo de alucinacion no cuantificado fuera de los conjuntos evaluados; en en_v3_gate y en_compound se observan tasas de false pass de 0.0132 y 0.0437 respectivamente.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia comercial (Apache-2.0 permite uso comercial).

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b-unquant
- Repositorio GGUF: https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b
- Release previa en ingles (FT-6): https://huggingface.co/QinEmPeRoR93/nassila-sanad-9b
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Web y documentacion: https://nassila-web.vercel.app/
- Aplicacion de escritorio (GitHub): https://github.com/gsakkaf93/Nassila
