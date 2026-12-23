# Saksham0123/lora-weight-stealing-merged-full-ties

## Resumen

Saksham0123/lora-weight-stealing-merged-full-ties es un adaptador LoRA (formato PEFT) construido sobre meta-llama/Llama-3.2-1B como parte de un proyecto academico (COL873 / ELL8299 / COL8383) sobre ataques de robo de pesos y defensas en sistemas LLM multiagente. El adaptador representa el resultado de fusionar un atacante y una victima robada en el espacio de reconstruccion ΔW = sBA mediante la tecnica TIES, seguido de una factorizacion SVD optima de rango 32 que elimina los terminos cruzados B1A2 + B2A1.

El modelo no es un modelo de proposito general: es un artefacto de investigacion en seguridad de IA que demuestra como un atacante puede extraer y recombinar conocimiento especializado de adaptadores LoRA de terceros. Su relevancia actual radica en que expone una superficie de ataque poco estudiada en ecosistemas de adaptadores publicos (Hugging Face), donde los pesos intermedios pueden filtrar informacion sensible del entrenamiento original.

Al estar basado en Llama-3.2-1B, hereda la arquitectura transformer decoder-only de 1.240 millones de parametros y una ventana de contexto de 128.000 tokens (segun la especificacion del modelo base). El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA fusionado via TIES + SVD rango 32 |
| Parametros totales | 1.240 millones (modelo base Llama-3.2-1B); adaptador LoRA de rango 32 sobre el base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.2-1B) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors en precision de entrenamiento del adaptador) |
| Idiomas soportados | No disponible en la model card; el modelo base Llama 3.2 soporta 8 idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (PEFT / LoRA) |
| Libreria | peft |
| Modelo base | meta-llama/Llama-3.2-1B |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de Llama-3.2-1B (transformer decoder-only con RoPE, GQA y SwiGLU) y sobre el aplica un proceso de fusion de adaptadores LoRA. Concretamente, el autor describe la reconstruccion del delta de pesos ΔW = sBA en un espacio comun donde se combinan un adaptador "atacante" y otro "victima" mediante TIES (Trim, Elect Sign, Merge), una tecnica de model merging que resuelve conflictos de signo entre tensores y poda valores de baja magnitud. Posteriormente se aplica una factorizacion SVD de rango 32 para reexpresar la matriz fusionada como un nuevo adaptador LoRA, eliminando los terminos cruzados B1A2 + B2A1 que aparecen al sumar dos productos de baja categoria.

No se dispone de informacion sobre el dataset de entrenamiento de los adaptadores originales, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. El contexto del proyecto (COL873 / ELL8299 / COL8383) sugiere que los adaptadores victima se entrenaron sobre dos "libros" o dominios especializados (Book 01 Personality y Book 02 Psychotherapy), pero la model card no detalla la composicion de esos corpus.

## Capacidades

- Generacion de texto autoregresiva en el dominio del modelo base Llama-3.2-1B.
- Razonamiento y comprension de lenguaje general heredados del base, condicionados por el adaptador fusionado.
- Capacidad demostrada de retener conocimiento especializado de dos dominios (personalidad y psicoterapia) tras el ataque de robo de pesos, segun las metricas de perplejidad y MCQA reportadas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think).
- No se documenta soporte multimodal (vision, audio) ni capacidades de agente multi-paso.
- Capacidades multilingues: no verificadas en el adaptador; dependen del modelo base.

## Casos de uso

- Investigacion en seguridad de IA: reproducir el ataque de robo de pesos sobre adaptadores LoRA publicos para evaluar la exposicion de conocimiento especializado en repositorios abiertos, usando el adaptador como referencia de como se reconstruye ΔW = sBA con TIES + SVD.
- Auditoria de adaptadores en produccion: comparar la huella de pesos (por ejemplo, la metrica down_proj Top-4 Signed Audit de +0,419) de adaptadores propios frente a este artefacto para detectar posibles filtraciones o reutilizacion no autorizada.
- Docencia en cursos de seguridad LLM (COL873 / ELL8299 / COL8383): servir como ejemplo practico de merge de adaptadores y de eliminacion de terminos cruzados mediante factorizacion SVD de rango 32.
- Evaluacion de defensas: medir la perplejidad en dominios especificos (Book 01: 5,221; Book 02: 7,576) antes y despues de aplicar tecnicas de proteccion como ruido diferencial o cifrado de adaptadores.
- Pruebas de concepto de MCQA diagnostico: emplear el adaptador para evaluar si un modelo de 1B retiene conocimiento de dominio tras un ataque, usando los splits held-out del 5 % con precisiones de 56,25 % y 75,00 %.
- Estudio de tecnicas de merging: comparar TIES + SVD rango 32 frente a otras estrategias (DARE, task arithmetic, linear merge) en terminos de retencion de conocimiento y perplejidad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Book 01 (Personality) PPL (held-out 5 %) | 5,221 |
| Book 02 (Psychotherapy) PPL (held-out 5 %) | 7,576 |
| Book 01 Diagnostic MCQA Accuracy | 56,25 % |
| Book 02 Diagnostic MCQA Accuracy | 75,00 % |
| down_proj Top-4 Signed Audit | +0,419 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre Llama-3.2-1B, la VRAM viene determinada por el modelo base. En fp16, aproximadamente 2,5 GB de pesos mas overhead de activaciones y KV cache (unos 3-4 GB en total para contexto moderado).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100 y H100 son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas; en cuantizacion 4-bit puede ejecutarse en GPUs de 4-6 GB.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM (fusionando el adaptador al base con `merge_and_unload`), llama.cpp / Ollama (requiere exportar a GGUF tras fusionar), TGI (con soporte de adaptadores LoRA).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de 1B en fp16 sobre RTX 4090 se espera un throughput del orden de cientos a miles de tokens por segundo, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Saksham0123/lora-weight-stealing-merged-full-ties | 1,24 B (base) + LoRA rango 32 | 128.000 tokens | llama3.2 | Adaptador de investigacion en seguridad (robo de pesos + TIES + SVD) |
| meta-llama/Llama-3.2-1B | 1,24 B | 128.000 tokens | llama3.2 | Modelo base de proposito general |
| Adaptadores LoRA publicos sobre Llama-3.2-1B (por ejemplo, domain-specific adapters en Hugging Face) | 1,24 B (base) + LoRA | 128.000 tokens | variable segun autor | Ajuste fino de dominio sin mecanismo de fusion adversarial |
| Llama-3.2-3B | 3,21 B | 128.000 tokens | llama3.2 | Modelo base de mayor capacidad, sin adaptador de seguridad |

La comparativa directa con otros adaptadores de seguridad no esta disponible en la informacion proporcionada. La principal diferencia frente a adaptadores LoRA convencionales es el proceso de fusion TIES + SVD rango 32 aplicado sobre dos adaptadores (atacante y victima), que no es un flujo estandar de publicacion.

## Limitaciones y advertencias

- Es un artefacto de investigacion academica, no un modelo listo para produccion: no hay garantia de calidad en tareas generales.
- Riesgo de alucinacion: heredado del modelo base Llama-3.2-1B, agravado por el ajuste a dominios muy especificos (personalidad y psicoterapia) que puede sesgar las respuestas fuera de esos dominios.
- Sesgos conocidos: no documentados en la model card; el modelo base Llama 3.2 tiene sesgos documentados por Meta.
- Limitaciones de contexto e idioma: el adaptador no documenta idiomas soportados; el contexto de 128.000 tokens es teorico y su uso efectivo depende del modelo base.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribucion, aceptacion de la licencia) y prohibe usos especificos descritos en la politica de uso aceptable de Meta.
- Caveat importante: el propio nombre del repositorio indica que contiene pesos derivados de un "robo" de adaptadores; su uso en produccion o su redistribucion puede tener implicaciones legales y eticas, ademas de las restricciones de la licencia Llama 3.2.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-merged-full-ties
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado en la busqueda web enlaces adicionales al paper, blog o repositorio del proyecto COL873 / ELL8299 / COL8383.
