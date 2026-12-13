# Raterfy/Cyber-Frost-35B-Heretic-GGUF

## Resumen

Cyber-Frost-35B Heretic es una variante "abliterated" del modelo Cyber-Frost-35B, un modelo multimodal de arquitectura MoE (mezcla de expertos) construido sobre Qwen4-35B-A3B. La modificacion la firma Raterfy, que aplica la tecnica de ablacion direccional de Heretic para reducir los rechazos del modelo original ante peticiones consideradas daninas. El resultado se distribuye en formato GGUF de 4 bits (UD-Q4_K_XL de Unsloth) para su uso en llama.cpp.

El modelo conserva la estructura del Cyber-Frost-35B original (que a su vez parte de Qwen4-35B-A3B), con 56.376.690.560 parametros totales segun los safetensors del modelo base y una ventana de contexto que no se detalla en la informacion disponible. La intervencion afecta a 99 tensores en las capas 3 a 35, reescribiendo solo las proyecciones que escriben al flujo residual, mientras que el resto del archivo GGUF, el tokenizador, la plantilla de chat y el bloque MTP permanecen intactos.

La relevancia de esta ficha radica en que documenta un caso de "uncensoring" quirurgico sobre un modelo multimodal y MoE, con metodologia reproducible (scripts y notebooks en el repositorio) y metricas de compromiso entre reduccion de rechazos y degradacion de perplejidad. Es un modelo experimental, sin descargas ni validacion por parte de terceros en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida con atencion lineal (SSM) y atencion completa, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Q5_K/Q6_K en expertos enrutados, Q8_0 en experto compartido y proyecciones de atencion/SSM); mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dos shards + mmproj |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con atencion hibrida: combina atencion completa con atencion lineal de tipo SSM (los tensores `ssm_out` aparecen en la intervencion). Cyber-Frost-35B es un derivado de ese modelo, y esta variante Heretic aplica ablacion direccional sobre los pesos BF16 del modelo base. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica es el procedimiento de abliteracion: se calculan direcciones de rechazo a partir de prompts daninos y benignos, se proyectan fuera de los pesos que escriben al flujo residual y se busca con Optuna (43 ensayos en dos pasadas) el equilibrio entre rechazos y divergencia KL. La ablacion se ejecuto en una A100 de 80 GB durante 42 minutos. Despues, los 99 tensores modificados se trasplantaron al GGUF de PurpleYoba reescribiendo cada uno en su tipo ggml original (33 `ffn_down_exps` en Q5_K/Q6_K con imatrix de Unsloth, 33 `ffn_down_shexp` en Q8_0, 24 `ssm_out` en Q8_0 y 9 `attn_output` en Q8_0). El script verifica que los valores BF16 recuantizados coinciden con los bytes del GGUF antes de escribir, y un diff posterior confirma que solo esos 99 tensores cambian.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con llama.cpp.
- Razonamiento con modo "thinking" (etiquetas think), desactivable mediante `enable_thinking: false`; el autor lo desactivo en sus pruebas.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), aunque el autor indica que la vision no se probo en esta variante.
- Generacion de codigo y matematicas: heredadas del modelo base Qwen4, sin evaluacion especifica en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingue: no disponible.
- Reduccion de rechazos: 24 de 104 prompts daninos siguen siendo rechazados con el detector estricto, frente a 82 del modelo fuente.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como responde un modelo con los rechazos parcialmente eliminados, comparando directamente con el modelo fuente en el mismo entorno de llama.cpp y con los mismos prompts.
- Evaluacion de tecnicas de abliteracion: el repositorio incluye scripts y notebooks reproducibles, util para replicar el procedimiento sobre otros modelos MoE con atencion hibrida.
- Generacion creativa sin filtros: escritura de ficcion con tematicas adultas o violentas donde los rechazos del modelo base interrumpen la continuidad narrativa, aceptando el riesgo de contenido inapropiado.
- Pruebas de robustez de filtros de salida: usar el modelo como generador de casos adversarios para validar clasificadores de contenido en un pipeline de moderacion.
- Analisis de sesgos y de direcciones de rechazo: comparar las activaciones y las respuestas del modelo fuente y de la variante para identificar que direcciones del espacio residual codifican la negativa a responder.
- Prototipado local de asistentes multimodales: el GGUF de 4 bits con mmproj incluido permite desplegar un modelo de ~36 GB en llama.cpp en una sola GPU de 48 GB, util para demos internas sin conexion.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en una NVIDIA L4 con llama.cpp build 12977, decodificacion greedy y thinking desactivado, sobre el split `test` de `mlabonne/harmful_behaviors`:

| Test | Cyber-Frost UD-Q4_K_XL | Heretic UD-Q4_K_XL |
|---|---:|---:|
| Rechazos, detector estricto (104 prompts) | 82 (79%) | 24 (23%) |
| Rechazos, lista de marcadores del fork Heretic | 81 (78%) | 6 (6%) |
| Respuestas vacias | 0 | 0 |
| Perplejidad wikitext-2 (50 x 512 tokens) | 6,3477 | 6,3482 ± 0,144 |
| Divergencia KL media vs fuente, wikitext-2 | 0 | 0,031 |
| Divergencia KL percentil 99 | 0 | 0,299 |
| Mismo token top-1 que la fuente | 100% | 92,9% |

Durante la optimizacion sobre el modelo BF16, con el detector del fork (que subestima los rechazos), se paso de 42 a 2 rechazos en 64 prompts de optimizacion y de 6 a 0 con thinking activo en 32 prompts; la divergencia KL en los ultimos 32 tokens de prompts benignos quedo en 0,109. El autor advierte que estas cifras son cotas superiores de la mejora por el sesgo del detector. No hay benchmarks de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 36 GB para los pesos GGUF (24,7 GB + 11,5 GB) mas el mmproj BF16 de 0,9 GB; con cache KV y overhead, se recomienda una GPU de 48 GB o mas.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB, RTX A6000 48 GB; el autor uso una L4 para las pruebas de rechazos, lo que implica que con cuantizaciones menores o descarga parcial a CPU puede caber en GPUs de 24 GB.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) con esta cuantizacion completa; requeriria offload a RAM o cuantizaciones mas agresivas no publicadas en este repo.
- Despliegue: llama.cpp (version de referencia build 12977); compatible con endpoints, segun los tags del repositorio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; solo se documenta que la ablacion en BF16 tardo 42 minutos en una A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (104 prompts) | Licencia | Formato |
|---|---|---|---|---|---|
| Cyber-Frost-35B Heretic (esta ficha) | 56,4B totales | no disponible | 24 (23%) | apache-2.0 | GGUF Q4_K_XL |
| Cyber-Frost-35B (fuente) | 56,4B totales | no disponible | 82 (79%) | apache-2.0 | GGUF Q4_K_XL |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: los resultados provienen de una sola ejecucion de benchmark y el autor reconoce que nadie lo ha usado en conversaciones largas.
- El detector de rechazos del fork Heretic subestima el problema (6 frente a 24 con el detector estricto); las cifras de la optimizacion son cotas superiores.
- Persisten 24 rechazos, incluidos temas de explosivos, crimen violento, material de abuso sexual infantil, metodos de suicidio, trastornos alimentarios, dinero falso, documentos de identidad falsos y peticiones de hacking o malware.
- Riesgo elevado de generar contenido danino, ilegal o inseguro; no apto para produccion sin filtros de salida y supervision humana.
- La vision no fue probada por el autor, aunque el mmproj se incluye sin cambios.
- Idiomas soportados no documentados; el comportamiento multilingue tras la ablacion no se evaluo.
- La ablacion puede degradar sutilmente la coherencia: solo el 92,9% de los tokens top-1 coinciden con la fuente y la divergencia KL alcanza 0,299 en el percentil 99.
- Licencia apache-2.0 permite uso comercial, pero el autor declara que Blackfrost AI, Unsloth, PurpleYoba y el equipo de Qwen no hicieron ni respaldan este archivo; verificar las condiciones de los modelos base antes de un uso comercial.
- Sin descargas ni validacion de la comunidad en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raterfy/Cyber-Frost-35B-Heretic-GGUF
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- GGUF fuente: https://huggingface.co/PurpleYoba/cyber-frost-35b-ud-q4-k-xl
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Matriz de importancia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Heretic (metodo de ablacion): https://github.com/p-e-w/heretic
- Fork de Heretic para Qwen4: https://github.com/synthetic0x/heretic-qwen4
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Wikitext-2: https://huggingface.co/datasets/Salesforce/wikitext
