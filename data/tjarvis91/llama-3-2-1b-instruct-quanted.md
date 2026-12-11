# tjarvis91/Llama-3.2-1B-Instruct-quanted

## Resumen

Llama-3.2-1B-Instruct-quanted es una cuantización extrema del modelo meta-llama/Llama-3.2-1B-Instruct publicada por el usuario tjarvis91 bajo la librería lookatmyquant. El objetivo es reducir el peso del checkpoint original de 2,302 GiB a 0,357 GiB (una compresión de 6,44×) mediante una combinación de transformadas de Hadamard aleatorizadas, un trellis de fila con 4.096 estados y una asignación de bits por capa guiada por sensibilidad KL. El resultado son 2,483 bits efectivos por peso, lo que permite ejecutar el modelo en GPUs de consumo con 4, 6, 8 o 16 GB de VRAM.

El modelo base es un transformer decoder-only de Meta con 1.235.746.816 pesos en 113 matrices, entrenado para instrucciones y conversación. La cuantización no altera la arquitectura ni el tokenizador, sino únicamente la representación de los pesos, que se empaquetan en bitstreams uint32 descritos por un fichero lamq.json. El repositorio ocupa 0,4 GB e incluye safetensors junto con los metadatos de cuantización.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (trellis con Viterbi en lugar de round-to-nearest) y, por otro, advierte de que la degradación medida es sustancial (perplejidad de 125,39 frente a 54,39 en BF16, y divergencia KL de 1,3459 nats/token), por lo que su uso en producción debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado con Hadamard + trellis de fila |
| Parametros totales | 1.235.746.816 pesos en 113 matrices (el campo safetensors declara 96.445.696, dato inconsistente con la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128k tokens, pero la model card no lo confirma) |
| Tipos de cuantizacion | 2,483 bits efectivos por peso; mezcla de 2 bits (tr2), 3 bits (tr3) y 4 bits (lm4) segun capa |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors + bitstreams uint32 empaquetados con lamq.json (libreria lookatmyquant) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.2 con 1B parametros, afinado por Meta para instrucciones y conversacion. La model card no aporta detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card de meta-llama/Llama-3.2-1B-Instruct, no a esta cuantizacion.

La innovacion tecnica de esta version reside en el pipeline de cuantizacion. Primero se aplican transformadas de Hadamard ortogonales con vectores de signo Rademacher deterministas (Sylvester ⊗ Paley RHT) para repartir los outliers de activaciones y pesos en gaussianas unitarias casi i.i.d. antes de cuantizar. Despues, cada fila se codifica mediante busqueda de Viterbi sobre un trellis de registro de desplazamiento de 2^12 estados, ajustado con EMA de decaimiento coseno y con reajuste de escala por minimos cuadrados tras la ruta. Finalmente, una asignacion de roles por sensibilidad KL mantiene 3-4 bits en proyecciones sensibles (v_proj, gates router/shared, primera y ultima capa del decoder, tablas de tokens) y comprime a 2 bits las proyecciones MLP/MoE interiores.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Llama-3.2-1B-Instruct.
- Razonamiento basico y respuesta a instrucciones en ingles.
- Generacion de codigo y matematicas sencillas, limitada por el tamano de 1B parametros.
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base lo soporta de forma parcial, pero la cuantizacion agresiva puede degradarlo.
- Capacidades de agente y razonamiento multi-paso: no confirmadas y previsiblemente mermadas por la perdida de fidelidad de pesos.
- Capacidades multilingues: solo ingles declarado; el modelo base soporta otros idiomas, pero la cuantizacion no los garantiza.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Pruebas de concepto en GPUs de 4 GB: permite cargar un Llama 3.2 1B en tarjetas integradas o de gama baja para validar pipelines de inferencia sin OOM, gracias a los 0,357 GiB de checkpoint.
- Prototipado de agentes locales en Windows 11: junto con las herramientas de JE Horizon (PyRe GPU, Pool Forge), sirve para experimentar con reparto de capas entre GPUs consumer sin NVLink.
- Evaluacion de tecnicas de cuantizacion: util como caso de estudio de trellis con Viterbi frente a round-to-nearest, comparando perplejidad y KL con el BF16 original.
- Generacion de texto de baja criticidad: borradores, resumenes o respuestas conversacionales donde la fidelidad exacta no es requisito y prima el coste de VRAM.
- Educacion e investigacion: permite a estudiantes ejecutar un modelo Llama en portatiles con 8 GB de RAM/VRAM para experimentar con prompts e instrucciones.
- Benchmarking de pipelines lamq: sirve para validar la compatibilidad del formato lookatmyquant con CUDA y Apple Silicon MLX antes de invertir en modelos mayores.

No se recomienda su uso en atencion al cliente en produccion, generacion de codigo critico ni tareas de razonamiento estricto, dada la degradacion medida.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Huella original (BF16) | 2,302 GiB |
| Tamano empaquetado | 0,357 GiB (6,44× menor) |
| Bits efectivos por peso | 2,483 bpw |
| Matrices cuantizadas | 113 (1.235.746.816 pesos) |
| RMSE relativo medio (matriz rotada) | 0,20124 |
| RMSE relativo maximo | 0,26326 |
| Perplejidad BF16 (held-out) | 54,3949 |
| Perplejidad cuantizada | 125,3924 |
| Divergencia KL next-token vs BF16 | 1,3459 nats/token |
| Integridad de shards y checksums | PASS (lamq.json + quant_test_report.json) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica prueba de generacion codiciosa incluida en la model card produce una respuesta incoherente y con errores gramaticales, lo que sugiere una degradacion notable en la calidad del texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,36 GiB solo para pesos; con overhead de runtime y cache KV, entre 0,5 y 1,5 GiB segun longitud de contexto y batch.
- GPUs recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090), asi como Apple Silicon via MLX.
- Cabe en GPU consumer: si, en todas las gamas mencionadas; tambien en portatiles con 8 GB de RAM compartida.
- Opciones de despliegue: el formato propietario lookatmyquant (lamq-1) requiere la libreria del repositorio github.com/ShinMegamiBoson/lookatmyquant; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tjarvis91/Llama-3.2-1B-Instruct-quanted | 1,24B (2,483 bpw) | no disponible | no disponible | safetensors + lamq | Perplejidad 125,39; requiere libreria lamq |
| meta-llama/Llama-3.2-1B-Instruct (BF16) | 1,24B | 128k (segun model card oficial) | Llama 3.2 Community License | safetensors | Referencia de calidad; perplejidad 54,39 en el test del autor |
| meta-llama/Llama-3.2-1B-Instruct (GGUF Q4_K_M) | 1,24B | 128k | Llama 3.2 Community License | GGUF | Compatible con llama.cpp/Ollama; degradacion mucho menor que 2,483 bpw |
| meta-llama/Llama-3.2-1B-Instruct (AWQ/GPTQ 4-bit) | 1,24B | 128k | Llama 3.2 Community License | safetensors | Compatible con vLLM/TGI; equilibrio calidad-tamano mas conservador |

La comparativa se basa en el modelo base y en alternativas de cuantizacion estandar; no se dispone de benchmarks propios del checkpoint cuantizado frente a estas alternativas.

## Limitaciones y advertencias

- Degradacion severa de calidad: perplejidad de 125,39 frente a 54,39 en BF16 y KL de 1,3459 nats/token; el ejemplo de generacion incluido es incoherente.
- Licencia no declarada en el repositorio: aunque el modelo base usa la Llama 3.2 Community License, la ausencia de licencia explicita en este checkpoint genera incertidumbre para uso comercial.
- Solo ingles declarado; no se garantiza el comportamiento multilingue del modelo base.
- Formato propietario lamq-1: no es compatible con los runtimes estandar (llama.cpp, vLLM, TGI, Ollama) sin conversion, lo que limita su portabilidad.
- Dependencia de una unica libreria mantenida por un tercero (lookatmyquant), con riesgo de abandono o cambios incompatibles.
- Inconsistencia de metadatos: el campo de parametros de safetensors (96.445.696) no coincide con los 1.235.746.816 pesos declarados en la model card.
- Riesgo elevado de alucinacion y de errores gramaticales, especialmente en contextos largos o tareas de razonamiento.
- No recomendado para produccion en atencion al cliente, generacion de codigo critico ni tareas que requieran fidelidad factual.
- Sin datos publicados de benchmarks estandar ni de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Llama-3.2-1B-Instruct-quanted
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio de la libreria lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
- JE Horizon (autor): https://jehorizon.com/
- PyRe GPU: https://jehorizon.com/pyre/
- Pool Forge: https://jehorizon.com/poolforge/
- PyRe GPU en Microsoft Store: https://apps.microsoft.com/detail/9MZPG0LSZS31
- YouTube: https://www.youtube.com/@J.E.HERIZONLLC
- Discord: https://discord.gg/PtuHZDv5ju
