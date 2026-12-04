# Praha-Labs/Qwen3.5-9B-TikZ-RFT-Stage1

## Resumen

Qwen3.5-9B-TikZ-RFT-Stage1 es un ajuste fino supervisado del modelo denso Qwen3.5-9B (9.653 millones de parametros) desarrollado por Praha-Labs, especializado en la generacion de codigo TikZ y LaTeX para diagramas tecnicos. El modelo se obtiene mediante destilacion por rechazo (rejection-sampling fine-tuning, RFT) a partir de un modelo MoE de 35B de la misma casa, que actua como profesor. El objetivo es trasladar la calidad de generacion de diagramas de un modelo grande a uno de tamano medio que pueda desplegarse con menos recursos.

La relevancia practica radica en que la generacion de TikZ correcto es una tarea notoriamente fragil: errores de compilacion, bucles infinitos en el codigo LaTeX y solapamientos de elementos son habituales incluso en modelos grandes. Este ajuste esta disenado especificamente para reducir esos fallos, con un filtrado de datos basado en compilacion real y evaluacion multimodal. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El modelo parte de un checkpoint ya sometido a SFT sobre el dataset DaTikZ-V4-Instruct-422K, y esta pensado como primera etapa (Stage 1) de una cadena de entrenamiento que presumiblemente continuara con etapas posteriores. No se trata de un modelo de proposito general, sino de un especialista vertical en diagramacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; repo de 19,3 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5, con 9.653 millones de parametros. Sobre el checkpoint base Qwen3.5-9B ya ajustado con SFT sobre DaTikZ-V4-Instruct-422K (denominado t400), se aplico un entrenamiento LoRA con rango 64 y alpha 64 sobre las siete proyecciones lineales densas, durante 2 epocas, con tasa de aprendizaje 2e-5, scheduler coseno, batch global de 64 y perdida calculada solo sobre los tokens del asistente. Posteriormente los adaptadores se fusionaron a bf16. El entrenamiento se ejecuto en 4 GPU con DDP.

El proceso de destilacion es el elemento tecnico mas destacable. Se generaron 200.000 rollouts (25.000 prompts por 8 muestras) a partir del modelo profesor MoE de 35B, mezclando 20.000 prompts del pool DaTikZ A con 5.000 prompts sinteticos de diagramas generales en lenguaje natural, disjuntos respecto a evaluacion y a la reserva de la Stage 3. Cada rollout paso por un filtro de compilacion unica en /dev/shm en CPU (compile_gate v3) mas un detector de solapamientos que exigia cero solapamientos, y despues por una evaluacion con checklist mediante Gemma-4-26B. Se seleccionaron 11.841 trazas DaTikZ "ultra puras" (cero solapamientos, cero defectos detectados por VLM, fidelidad mayor o igual a 0,90) mas 2.328 trazas sinteticas fuera de distribucion (16,43 % del total), con media de fidelidad 0,990 y de layout 0,992.

## Capacidades

- Generacion de codigo TikZ y LaTeX para diagramas tecnicos, con enfasis en que el resultado compile a la primera.
- Razonamiento espacial y de layout para evitar solapamientos entre nodos y elementos del diagrama.
- Generacion de diagramas a partir de descripciones en lenguaje natural (prompts sinteticos OOD incluidos en el entrenamiento).
- Reparacion implicita de errores de compilacion LaTeX dentro del propio flujo de generacion (se miden errores no debidos a bucles).
- Capacidades generales heredadas de Qwen3.5-9B (texto, codigo, matematicas), aunque no son el foco del ajuste y no se han evaluado en esta ficha.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de diagramas en documentacion tecnica: el modelo produce codigo TikZ que compila en el 90,7 % de los casos medidos, lo que permite integrarlo en pipelines de documentacion que renderizan figuras a partir de descripciones textuales.
- Publicaciones cientificas y academicas: investigadores que necesitan figuras de calidad editorial en LaTeX pueden describir el diagrama y obtener codigo TikZ editable, con menor tasa de solapamientos (34,2 % detectados frente al 42,6 % del modelo de partida).
- Educacion y material didactico: generacion de diagramas de flujo, arboles y esquemas para apuntes y presentaciones, aprovechando la mejora en prompts fuera de distribucion (0,367 a 0,688 en eval50).
- Automatizacion de figuras en CI/CD de documentacion: al reducir errores de compilacion no debidos a bucles (3 de 150 en eval50), el modelo es adecuado para un paso de generacion de figuras que falla poco y cuyo fallo es detectable por compilacion.
- Asistentes para editores LaTeX: integracion en editores o plugins que sugieren o generan bloques TikZ a partir de lenguaje natural, con validacion por compilacion antes de insertar el codigo.
- Prototipado rapido de diagramas de arquitectura de software o de sistemas: el modelo maneja prompts sinteticos de diagramas generales, no solo del dominio DaTikZ, lo que cubre esquemas de bloques y flujos.
- Destilacion y ajuste como receta reproducible: el pipeline (rollouts, filtro de compilacion, grading con VLM, LoRA) sirve de referencia para equipos que quieran especializar modelos medios en dominios con verificador automatico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 150 prompts por 3 muestras (450 respuestas por modelo). Las columnas de Gemma-4-26B, Qwen3.8-27B e Inkling-2-Mini son puntuaciones de evaluadores; la media de tres familias agrega esas senales.

| Modelo | Compila | Gate pass | Bucles | Solapamiento | Gemma-4-26B | Qwen3.8-27B | Inkling-2-Mini (reward) | Inkling-2-Mini (faith) | Media 3 familias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 35B SFT | 89,1 % | 82,2 % | 4,0 % | 41,4 % | 0,545 | 0,602 | 0,602 | 0,666 | 0,583 |
| 35B Champ (GDPO v3) | 93,3 % | 91,3 % | 0,9 % | 35,3 % | 0,698 | 0,779 | 0,749 | 0,820 | 0,742 |
| Qwen3.5-9B SFT (Stage 0) | 81,1 % | 75,8 % | 8,4 % | 42,6 % | 0,468 | 0,538 | 0,549 | 0,617 | 0,518 |
| Qwen3.5-9B RFT (Stage 1) | 90,7 % | 89,1 % | 5,6 % | 34,2 % | 0,656 | 0,726 | 0,722 | 0,788 | 0,701 |

Resultados adicionales por conjunto:

| Conjunto | Metrica | Stage 0 | Stage 1 |
|---|---|---:|---:|
| datikz_eval (in-distribution) | media dual | 0,536 | 0,662 |
| datikz_eval | errores LaTeX no debidos a bucles | no disponible | 14 (frente a 17 del 35B Champ) |
| eval50 (general/OOD) | media dual | 0,367 | 0,688 (+0,321) |
| eval50 | gate pass | no disponible | 91,3 % (empata con el 35B Champ) |
| eval50 | errores LaTeX no debidos a bucles | no disponible | 3 de 150 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19-20 GB solo para pesos, mas cache KV; en la practica se recomienda 24 GB o mas.
- En cuantizacion de 8 bits: alrededor de 10-11 GB de pesos; en 4 bits: alrededor de 5-6 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 (24 GB) queda al limite.
- Cabe en GPU de consumo: si, en RTX 4090 o 3090 con bf16 justo, y con holgura en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF; el formato publicado es safetensors, por lo que la cuantizacion requiere conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-TikZ-RFT-Stage1 | 9,65B denso | no disponible | Compila 90,7 %; media 3 familias 0,701 | Apache 2.0 | Hugging Face, 17 descargas |
| Qwen3.5-9B SFT (Stage 0) | 9,65B denso | no disponible | Compila 81,1 %; media 3 familias 0,518 | Apache 2.0 (heredada) | checkpoint previo del mismo autor |
| MoE-tikz-GDPO-V1-dpo-v2a-100 (35B Champ) | MoE 35B | no disponible | Compila 93,3 %; media 3 familias 0,742 | no disponible | Hugging Face, mismo autor |
| Qwen3.5-9B (base) | 9,65B denso | no disponible | no evaluado en esta tarea | Apache 2.0 | Hugging Face |

La comparacion interna es la mas informativa: el Stage 1 recupera buena parte de la calidad del profesor de 35B (0,701 frente a 0,742 de media) con un modelo denso de menos de un tercio de parametros, y supera ampliamente a su propio punto de partida (0,518).

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de la generacion de TikZ y LaTeX no esta evaluado y probablemente sea inferior al del Qwen3.5-9B base en tareas generales.
- Tasa de bucles del 5,6 %: aunque inferior al 8,4 % del Stage 0, sigue siendo superior al 0,9 % del profesor de 35B, por lo que en produccion conviene imponer timeouts en la compilacion.
- Solapamientos detectados en el 34,2 % de las respuestas: es una mejora sobre el 42,6 % del Stage 0, pero sigue siendo un problema frecuente; se recomienda validacion automatica del layout.
- Riesgo de alucinacion en la estructura del diagrama: el modelo puede generar codigo sintacticamente valido pero semanticamente incorrecto respecto a la descripcion del usuario.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se hizo con prompts en lenguaje natural sin especificar el idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos DaTikZ subyacentes.
- Es un checkpoint intermedio (Stage 1) dentro de una cadena de entrenamiento; el autor no lo presenta como version final, por lo que puede haber etapas posteriores con mejor rendimiento.
- Trazas de evaluacion generadas por modelos de otra familia (Gemma-4-26B, Qwen3.8-27B, Inkling-2-Mini): las puntuaciones son relativas a esos evaluadores y no directamente comparables con otras publicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-RFT-Stage1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo profesor (35B Champ): https://huggingface.co/Praha-Labs/MoE-tikz-GDPO-V1-dpo-v2a-100
- Dataset de SFT inicial: https://huggingface.co/datasets/Praha-Labs/DaTikZ-V4-Instruct-422K
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
