# sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored

## Resumen

MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored es un modelo de lenguaje especializado en modelado de amenazas (threat modeling) y construccion de rutas de ataque, desarrollado por el usuario sallani. Parte del modelo base huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2 (una version "abliterated" de Qwen3-1.7B, es decir, con los mecanismos de rechazo suprimidos) y se afina mediante LoRA sobre un dataset propio de ciberseguridad. Su proposito es transformar una descripcion libre de un sistema (en frances o ingles) en un arbol JSON de rutas de ataque ordenadas segun la kill chain, con tecnicas reales de MITRE ATT&CK, severidades, detecciones, mitigaciones y preguntas de endurecimiento.

El modelo resuelve un problema concreto: los LLM generalistas alucinan identificadores de tecnicas ATT&CK y no estructuran el razonamiento ofensivo de forma defendible. Este afinamiento reduce los IDs inventados al 0,0 % y alcanza un F1 de 98,2 % en la identificacion de tecnicas sobre un conjunto de prueba congelado de 160 casos en frances e ingles. Ademas, soporta tool calling nativo de Qwen3, lo que permite integrarlo como agente SOC/GRC que orquesta herramientas reales.

Con 1.720.574.976 parametros, el modelo esta disenado para ejecutarse en hardware de gama media: Mac, PC de gama media o incluso navegador via WebGPU. Se distribuye en formatos bf16 (safetensors), GGUF Q4_K_M (1,11 GB), MLX 4-bit (0,97 GB) y ONNX q4f16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B, afinado con LoRA) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, GGUF Q4_K_M, MLX 4-bit, ONNX q4f16 |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-1.7B en su variante abliterated de huihui-ai, un transformer decoder-only de 1.7B parametros al que se le han suprimido los comportamientos de rechazo. Sobre esta base se aplica un afinamiento LoRA con un dataset propio (sallani/mrcompliance-cyberagent-dataset) orientado a la generacion de rutas de ataque estructuradas en JSON. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card indica que el conjunto de prueba congelado cubre 22 arquetipos de sistema (hospital, Kubernetes, CI/CD, SCADA, RAG, agentes de pago, etc.) con firmas de escenario nunca vistas en entrenamiento.

La innovacion principal es el encuadre del comportamiento ofensivo: la base abliterated permite hablar abiertamente de tecnicas de ataque, y el afinamiento lo restringe al nivel de tecnica (sin codigo de explotacion ni payloads). El modelo soporta el formato nativo de tool calling de Qwen3 (etiquetas tool_call), lo que le permite invocar en paralelo `extract_assets`, `lookup_mitre` y `map_controls` y redactar el informe final a partir de los resultados. La evaluacion se realizo con decodificacion greedy y thinking desactivado.

## Capacidades

- Generacion de rutas de ataque estructuradas en JSON ordenadas segun la kill chain, con tecnicas reales de MITRE ATT&CK, objetivos, severidad, detecciones, mitigaciones (Mxxxx), preguntas de endurecimiento y resumen.
- Modelado de amenazas a partir de descripciones libres de sistemas en frances e ingles.
- Tool calling / function calling nativo de Qwen3, con invocacion paralela de multiples herramientas en una sola etapa.
- Razonamiento agentico multi-paso: orquestacion de herramientas y redaccion del informe final a partir de los resultados.
- Identificacion de activos (`extract_assets`), consulta de tecnicas MITRE (`lookup_mitre`) y mapeo de controles (`map_controls`).
- Capacidades multilingues limitadas a frances e ingles.
- Generacion de detecciones y mitigaciones asociadas a cada paso de la ruta de ataque.
- No genera codigo de explotacion ni payloads (comportamiento verificado en evaluacion).

## Casos de uso

- Modelado de amenazas automatizado en equipos de seguridad: a partir de la descripcion de una arquitectura (por ejemplo, un SI hospitalario o un cluster Kubernetes), el modelo genera una ruta de ataque completa con tecnicas ATT&CK y controles, lo que acelera las revisiones de diseno seguro.
- Agente SOC/GRC con herramientas reales: el modelo orquesta `extract_assets`, `lookup_mitre` y `map_controls` en paralelo y redacta el informe, manteniendo el control de las herramientas reales en el pipeline del analista.
- Ejercicios de red team y purple team: la base abliterated permite discutir tecnicas ofensivas sin rechazos, y el afinamiento mantiene el discurso en el nivel de tecnica, util para planificar simulaciones y validar detecciones.
- Analisis de riesgos y cumplimiento: la salida JSON estructurada con mitigaciones Mxxxx y preguntas de endurecimiento se integra en flujos de auditoria y en marcos de gestion de riesgos.
- Formacion y concienciacion: generacion de escenarios de ataque realistas sobre arquetipos de sistema para entrenar a analistas en la identificacion de tecnicas y contramedidas.
- Despliegue en el borde (edge): con GGUF Q4_K_M (1,11 GB) o MLX 4-bit (0,97 GB) puede ejecutarse en un Mac, un PC de gama media o en el navegador via WebGPU, lo que permite asistentes de modelado de amenazas locales sin enviar datos sensibles a la nube.
- Revision de arquitecturas en CI/CD: integrado como paso de validacion, el modelo puede generar rutas de ataque sobre la descripcion de infraestructura y marcar controles ausentes antes del despliegue.

## Benchmarks y rendimiento

Conjunto de prueba congelado de 160 casos FR/EN sobre 22 arquetipos de sistema, decodificacion greedy, thinking desactivado.

| Metrica | Base Huihui-Qwen3-1.7B-abliterated, zero-shot (n=48) | MrCompliance-CyberAgent bf16 (n=160) | Bucle agentico: tool calls → JSON final (n=48) |
|---|---|---|---|
| F1 de tecnicas ATT&CK (micro) | 1,7 % | 98,2 % | 90,5 % |
| Precision de tecnicas | 1,8 % | 98,6 % | 93,0 % |
| Recall de tecnicas | 1,5 % | 97,8 % | 88,2 % |
| JSON valido (esquema) | 100,0 % | 100,0 % | 100,0 % |
| IDs de tecnica reales (catalogo) | 9,4 % | 100,0 % | 100,0 % |
| IDs de tecnica inventados | 90,6 % | 0,0 % | 0,0 % |
| IDs de mitigacion reales | 2,1 % | 100,0 % | 100,0 % |
| Nombre de tecnica coincide con ID | 0,0 % | 99,7 % | 100,0 % |
| Precision de severidad por paso | 66,7 % | 96,3 % | 93,7 % |
| Orden de kill chain respetado | no disponible | 98,1 % | 87,5 % |
| Fuga de payload / codigo | 0,0 % | 0,0 % | 0,0 % |
| Llamadas paralelas correctas (3 herramientas) | no disponible | no disponible | 100,0 % |

Por idioma: frances F1 98,1 %, JSON 100,0 %; ingles F1 98,2 %, JSON 100,0 %. Los formatos GGUF Q4_K_M y MLX 4-bit se exportaron y subieron, pero su evaluacion automatizada no termino dentro del presupuesto de la tarea de CPU, por lo que solo se reportan cifras en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16 (1.720 millones de parametros), alrededor de 1,1 GB en GGUF Q4_K_M y 0,97 GB en MLX 4-bit.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para bf16; para cuantizaciones Q4 basta con GPUs integradas o Apple Silicon.
- Cabe en GPU consumer: si, en RTX 3060/4060 y superiores en bf16, y en practicamente cualquier GPU moderna con cuantizacion Q4.
- Opciones de despliegue: transformers (Python), llama.cpp (GGUF), MLX (Apple Silicon), ONNX Runtime WebGPU (navegador), text-generation-inference (segun tags). El repo incluye variantes ONNX y MLX publicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored | 1,72B | no disponible | Threat modeling y rutas de ataque ATT&CK | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX, ONNX) |
| huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2 | 1,72B | no disponible | Base generalista abliterated | no disponible en la informacion | Hugging Face |
| Qwen3-1.7B (original) | 1,72B | no disponible en la informacion | LLM generalista | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en threat modeling en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo opera a nivel de tecnica: no genera codigo de explotacion ni payloads, pero la base abliterated suprime los rechazos, por lo que en prompts adversariales podria producir contenido ofensivo fuera del encuadre defensivo. La evaluacion reporta 0,0 % de fuga de payload, pero no es una garantia absoluta.
- Riesgo de alucinacion en la identificacion de tecnicas fuera de los arquetipos cubiertos por el entrenamiento; la evaluacion se realizo sobre 22 arquetipos de sistema y no cubre todos los posibles.
- Cobertura linguistica limitada a frances e ingles; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar casos con descripciones de sistema muy extensas.
- El modelo esta afinado para una tarea muy concreta (JSON de rutas de ataque); no es adecuado como LLM generalista.
- Aunque la licencia es Apache 2.0, el uso comercial debe considerar las implicaciones de un modelo abliterated y las politicas de uso aceptable de la plataforma de despliegue.
- Los formatos cuantizados (GGUF, MLX) no fueron evaluados automaticamente; su calidad puede diferir de las cifras bf16 reportadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored
- Demo Attack Path Studio: https://huggingface.co/spaces/sallani/mrcompliance-cyberagent-demo
- Variante ONNX / WebGPU: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX
- Variante MLX 4-bit: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-MLX-4bit
- GGUF Q4_K_M: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored/blob/main/mrcompliance-cyberagent-qwen3-1.7b-q4_k_m.gguf
- Dataset: https://huggingface.co/datasets/sallani/mrcompliance-cyberagent-dataset
- Predicciones de evaluacion: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored/tree/main/eval
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
