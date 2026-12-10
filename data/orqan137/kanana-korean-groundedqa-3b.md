# orqan137/Kanana-Korean-GroundedQA-3B

## Resumen

Kanana-Korean-GroundedQA-3B es un modelo generativo especializado en respuesta fundamentada (grounded QA) en coreano, desarrollado por el usuario independiente orqan137 a partir de Kanana 2 3B Instruct de Kakao. Su tarea es concreta: dado un documento fuente y una pregunta en coreano, devuelve un objeto JSON con `{"answer": "fragmento literal del documento"}` o `{"answer": null}` cuando la respuesta no esta soportada por el texto. El modelo no recupera documentos; la aplicacion debe proporcionarlos.

Tecnicamente es un ajuste LoRA sobre la arquitectura Qwen3 de 3.180 millones de parametros (3B), con 54.001.664 parametros LoRA entrenados en las 32 capas del transformer y posteriormente fusionados en pesos BF16 independientes. Se carga con `AutoModelForCausalLM` estandar, sin codigo de modelo personalizado ni adaptador separado. El presupuesto de secuencia en entrenamiento es de 2.048 tokens y la generacion en evaluacion usa decodificacion greedy con un maximo de 192 tokens nuevos.

Su relevancia reside en el enfoque de contrato estricto: el modelo debe extraer un span literal o abstenerse, lo que lo hace adecuado para pipelines de extraccion de informacion con validacion estructural. La licencia es la Kanana Open License, no estandar, y el modelo es de autoria comunitaria independiente, no oficial de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (Qwen3ForCausalLM) con ajuste LoRA fusionado |
| Parametros totales | 3.180.636.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto nativo declarado; presupuesto de entrenamiento de 2.048 tokens (prompt + respuesta); calidad en contexto largo no probada |
| Tipos de cuantizacion | No disponible (pesos distribuidos en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Kanana Open License (license: other, license_name: kanana-open-license) |
| Formato de pesos | Safetensors (BF16 fusionado), transformers |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, que internamente usa la arquitectura Qwen3 con 3.180 millones de parametros. Sobre esa base se entreno un adaptador LoRA de 54.001.664 parametros en las 32 capas del transformer, que despues se fusiono en pesos BF16 independientes. El resultado es un checkpoint standalone que se carga con `AutoModelForCausalLM` sin codigo personalizado ni adaptador separado.

El entrenamiento se realizo sobre el dataset KLUE (klue/klue), concretamente para la tarea de MRC (Machine Reading Comprehension). Se excluyeron 3.226 filas cuyo documento normalizado tambien aparecia en validacion, y la division de desarrollo se hizo por hash de documento para evitar fuga de datos. El presupuesto de secuencia fue de 2.048 tokens incluyendo prompt y respuesta. La model card menciona un "extended training" con un candidato que no supero todas las comprobaciones de reemplazo predefinidas, por lo que el repositorio conserva los pesos anteriores; los resultados del candidato son experimentales y no corresponden al checkpoint distribuido. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en coreano con formato JSON estructurado.
- Respuesta fundamentada (grounded QA): extrae un span literal del documento fuente o se abstiene con `null`.
- Abstención explicita cuando la respuesta no esta soportada por el documento.
- Salida JSON con contrato fijo: `{"answer": "..."}` o `{"answer": null}`.
- Validacion estructural mediante `output_guard.py`, que rechaza claves duplicadas, campos desconocidos, tipos incorrectos, salida sobredimensionada y texto generado que no sea un span literal del documento fuente.
- No soporta tool calling ni function calling de forma nativa.
- No se documentan capacidades de agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- Multilingue: solo coreano.
- No se documenta modo thinking; la plantilla de chat original es no-think.

## Casos de uso

- Extraccion de respuestas en atencion al cliente: dado un FAQ o manual de producto en coreano, el modelo devuelve el fragmento exacto que responde a la consulta del usuario, con abstención si la respuesta no esta en el documento. Adecuado por su contrato JSON y su validacion de span literal.
- Procesamiento de documentacion legal o administrativa: extraer clausulas o datos concretos de contratos y formularios coreanos, con `output_guard.py` verificando que la respuesta sea un span literal del texto fuente antes de persistirla.
- Pipelines de RAG (retrieval-augmented generation): el sistema de recuperacion aporta el documento y este modelo se encarga de la fase de extraccion de respuesta con abstención, evitando alucinaciones al limitar la salida a spans del contexto.
- Validacion de formularios y extraccion de campos: el modelo puede responder preguntas puntuales sobre documentos estructurados (horarios, precios, condiciones) devolviendo el valor literal, integrable en flujos de automatizacion documental.
- Moderacion de respuestas en sistemas de QA: usar la abstención (`null`) como senal para derivar a un humano cuando el documento no contiene la respuesta, reduciendo respuestas no fundamentadas en produccion.
- Evaluacion y benchmarking de sistemas de comprension lectora en coreano: el modelo sirve como baseline especializado en KLUE MRC con metricas de EM y F1 reproducibles mediante el stack incluido en el repositorio.
- Despliegue local sin API: al ser un modelo de 3B en BF16 (repo de 6,4 GB) y cargarse con transformers estandar, puede ejecutarse en entornos locales sin endpoint hospedado ni clave de API.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Metrica | Kanana original | Este modelo | Cambio (pp) |
|---|---:|---:|---:|
| KLUE-reference exact match | 51,98 | 79,49 | +27,51 |
| KLUE-reference character ROUGE-W (generacion JSON) | no disponible en el extracto | 83,4072 | no disponible |

El benchmark se realizo sobre KLUE MRC validation oficial (5.841 ejemplos). Las metricas de EM y F1 se calculan con maximo acuerdo sobre las referencias; una respuesta nula solo coincide con items no respondibles. Son metricas de generacion personalizadas, no el evaluador oficial del leaderboard de KLUE.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 8-10 GB de VRAM para contexto corto.
- GPU recomendadas: A100, H100 para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 (con cuantizacion adicional podria reducirse, aunque no se documentan variantes cuantizadas).
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-GroundedQA-3B | 3,18B | 2.048 tokens de entrenamiento | Grounded QA coreano con JSON y abstención | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (base) | 3B | no disponible | Instruccion general en coreano | Kanana Open License | Hugging Face |
| Qwen3 3B (familia base arquitectonica) | ~3B | no disponible | Generacion general multilingue | Apache 2.0 (segun variante) | Hugging Face |

El modelo se distingue de su base por la especializacion en extraccion de spans con abstención y salida JSON estricta, a costa de perder generalidad y soporte multilingue. Frente a la familia Qwen3, la comparacion directa no es posible sin datos de benchmarks comunes; no se dispone de resultados comparativos adicionales.

## Limitaciones y advertencias

- Solo soporta coreano; no es util para otros idiomas.
- Presupuesto de entrenamiento de 2.048 tokens: la calidad en contexto largo no esta probada y puede degradarse con documentos extensos.
- Riesgo de alucinacion mitigado pero no eliminado: el modelo puede copiar un span literal que sea enganoso o contenga instrucciones maliciosas; un span valido no garantiza correccion semantica.
- El validador `output_guard.py` comprueba estructura y literalidad, pero no autoriza la ejecucion de herramientas ni garantiza que la respuesta sea adecuada.
- La licencia Kanana Open License no es estandar; revisar el archivo LICENSE antes de uso comercial.
- El stack de reproduccion de benchmarks tiene avisos de dependencias upstream conocidos y no es una base de despliegue endurecida; mantener la reproduccion en entorno aislado y no cargar repositorios, codigo Python, pickle o artefactos PT2 no confiables.
- El candidato de "extended training" no supero todas las comprobaciones de reemplazo; los pesos distribuidos son la version anterior y los resultados del candidato son experimentales.
- Modelo de autoria comunitaria independiente, no oficial de Kakao; sin likes ni validacion de la comunidad en el momento de la ficha.
- No se documentan capacidades de tool calling, agentes ni vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- README en coreano: README_KO.md (en el repositorio)
- Notas de release: RELEASE_NOTES.md (en el repositorio)
- Politica de seguridad: SECURITY.md (en el repositorio)
- Guia de contribucion: CONTRIBUTING.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Ejemplos de salida: examples/outputs.json (en el repositorio)
- Visor interactivo: examples/viewer.html (en el repositorio)
