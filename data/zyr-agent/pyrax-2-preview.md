# zyr-AGENT/PYRAX-2-Preview

## Resumen

PYRAX-2-Preview es un modelo de generacion de codigo experimental publicado por zyr-AGENT (ZYR AI) sobre la base de Qwen/Qwen2.5-Coder-1.5B-Instruct. Se construye encadenando dos adaptadores LoRA: primero se fusiona el LoRA de PYRAX-1-Preview sobre el modelo base y despues se entrena y fusiona un segundo LoRA (r=16, alpha=32) con entrenamiento continuado orientado a Python, depuracion de codigo y resolucion de problemas de programacion.

El modelo es una release de vista previa explicitamente marcada como no lista para produccion. Su interes radica en el enfoque de bajo coste: 500 pasos de entrenamiento, batch efectivo de 16 y unos 8000 ejemplos para mejorar la capacidad de correccion de errores (HumanEvalFix pasa del 29,88% de PYRAX-1-Preview al 40,85%) manteniendo el rendimiento en generacion de codigo (64,02% en HumanEval y 61,87% en MBPP).

Al estar construido sobre un transformer Qwen2 de 1,5B parametros con licencia Apache 2.0, es un candidato ligero para experimentacion en entornos con recursos limitados, aunque su utilidad en produccion queda condicionada por la falta de evaluaciones independientes y por su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: Qwen/Qwen2.5-Coder-1.5B-Instruct) con adaptadores LoRA fusionados |
| Parametros totales | 1,5B (heredados del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32 768 tokens, pero la model card no lo confirma) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fp16 fusionados en la raiz del repositorio; LoRA adicional en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer denso de tipo decoder-only de 1,5B parametros. Sobre esa base se aplica una cadena de dos LoRA: primero se fusiona el adaptador de PYRAX-1-Preview y despues se entrena un nuevo LoRA con rango 16 y alpha 32 que se fusiona en los pesos finales. El repositorio incluye los pesos fusionados en fp16 en la raiz, el adaptador nuevo en `adapter/`, los resultados de evaluacion en `eval_results/` y los scripts de entrenamiento y evaluacion en `code/`.

El entrenamiento continuado consistio en 500 pasos con batch efectivo de 16, aproximadamente 8000 ejemplos y una tasa de aprendizaje coseno de 0,0001. Los datos provienen de tres fuentes: bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-BY, 6949 ejemplos), nvidia/OpenCodeInstruct (CC BY 4.0, filtrado a filas con puntuacion media de test >= 0,9, 6387 ejemplos) y creeperdatasets/python_debugging (MIT, 68 ejemplos). Se eliminaron las filas que mencionaban nombres de funciones de HumanEval o MBPP para evitar contaminacion. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo en Python, con enfasis en resolucion de problemas tipo HumanEval y MBPP.
- Correccion de errores (bug fixing): el modelo recibe una funcion con un fallo y sus tests y propone la version corregida.
- Razonamiento de programacion conversacional, heredado de la variante Instruct del modelo base.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada de Qwen2.5-Coder-1.5B-Instruct).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2.5-Coder soporta varios lenguajes de programacion y lenguas naturales, pero la model card no lo detalla).

## Casos de uso

- Correccion automatica de errores en Python: el modelo puede integrarse en un pipeline que reciba una funcion defectuosa junto con sus tests y devuelva una version corregida. Es su punto mas fuerte segun la evaluacion propia (40,85% en HumanEvalFix).
- Asistente de programacion en IDE para proyectos pequenos: con 1,5B parametros y pesos fp16 de unos 3,2 GB, puede ejecutarse en local y ofrecer autocompletado y generacion de funciones en Python.
- Generacion de tests unitarios: a partir de una funcion dada, el modelo puede proponer casos de prueba, aprovechando su entrenamiento en datasets de instrucciones de codigo.
- Prototipado educativo y experimentacion academica: util para investigar tecnicas de fine-tuning con LoRA sobre modelos pequenos de codigo, ya que el repositorio incluye scripts de entrenamiento y evaluacion.
- Filtrado y revision de codigo en CI: el modelo puede usarse como primera pasada para detectar funciones sospechosas o proponer parches en pull requests, siempre con revision humana posterior.
- Base para fine-tuning especifico de dominio: al ser Apache 2.0 y de tamano reducido, sirve como punto de partida para adaptar a lenguajes o estilos de codigo concretos con recursos modestos.
- Evaluacion comparativa de tecnicas de depuracion: el arnes de evaluacion incluido (HumanEvalFix, HumanEval, MBPP) permite reproducir y comparar experimentos.

## Benchmarks y rendimiento

Resultados publicados por el autor (decodificacion greedy, pass@1, una muestra por problema, mismo arnes y prompt de sistema para todos los modelos; ejecuciones propias, no numeros oficiales de leaderboard):

| Test | PYRAX-1-Preview | PYRAX-2-Preview | PYRAX-2.1-Preview |
|---|---|---|---|
| HumanEvalFix (correccion de errores) | 29,88% (49/164) | 40,85% (67/164) | 45,12% (74/164) |
| HumanEval | 65,24% (107/164) | 64,02% (105/164) | 62,80% (103/164) |
| MBPP | 59,53% (153/257) | 61,87% (159/257) | 61,87% (159/257) |

Notas: las puntuaciones de HumanEvalFix de los tres modelos provienen de una misma ejecucion con los mismos ajustes. HumanEval y MBPP de PYRAX-1-Preview y PYRAX-2-Preview provienen de una ronda anterior con el mismo arnes. HumanEvalFix usa el split de Python de bigcode/humanevalpack (164 funciones con un bug cada una); HumanEval usa los 164 problemas completos; MBPP usa el split de test sanitizado (257 problemas).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB de pesos mas overhead de activaciones y KV cache, en torno a 4-5 GB en total para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,8-2,5 GB; en 4 bits: aproximadamente 1,2-1,8 GB (estimaciones basadas en el tamano de 1,5B parametros; el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutarlo en fp16; en cuantizacion 4 bits cabe en GPUs de 4 GB. Para entrenamiento o fine-tuning se recomienda al menos 16 GB (RTX 4090, A10, L4) y para entrenamiento a mayor escala A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas en fp16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` presente), endpoints compatibles (tag `endpoints_compatible`); al ser arquitectura Qwen2, es compatible con vLLM, llama.cpp y Ollama tras conversion a GGUF, aunque el autor no publica esos formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PYRAX-2-Preview | 1,5B | No disponible | 64,02% (propio) | 61,87% (propio) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32 768 tokens | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| PYRAX-1-Preview | 1,5B | No disponible | 65,24% (propio) | 59,53% (propio) | Apache 2.0 | Hugging Face |
| PYRAX-2.1-Preview | 1,5B | No disponible | 62,80% (propio) | 61,87% (propio) | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de codigo de tamano similar (por ejemplo, variantes de 1-2B de CodeLlama o StarCoder) no esta disponible en la informacion proporcionada. Los datos de Qwen2.5-Coder-1.5B-Instruct no se incluyen en la model card de PYRAX-2-Preview, por lo que no se pueden contrastar directamente.

## Limitaciones y advertencias

- Release de vista previa explicitamente marcada como no lista para produccion por el autor.
- Evaluaciones realizadas por el propio autor con su propio arnes; no hay resultados de leaderboards independientes ni verificacion externa.
- El modelo es muy pequeno (1,5B parametros), por lo que su rendimiento en tareas complejas de programacion sera limitado en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en generacion de codigo: puede producir APIs inexistentes o soluciones incorrectas que pasen tests simples pero fallen en casos limite.
- Entrenamiento centrado en Python: la cobertura de otros lenguajes de programacion no esta documentada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben mantenerse las atribuciones de los datos de entrenamiento (ODC-BY para self-oss-instruct, CC BY 4.0 para OpenCodeInstruct, MIT para python_debugging) y las condiciones de PYRAX-1-Preview.
- Los datos de entrenamiento se filtraron para evitar contaminacion con HumanEval y MBPP, pero no hay garantia de ausencia total de solapamiento.
- El repositorio incluye un adaptador LoRA adicional en `adapter/` que se aplica sobre PYRAX-1-Preview fusionado en el modelo base; es necesario entender esta cadena para reproducir los pesos correctamente.
- No se documentan cuantizaciones oficiales ni soporte multilingue verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyr-AGENT/PYRAX-2-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- PYRAX-1-Preview: https://huggingface.co/zyr-AGENT/PYRAX-1-Preview
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset creeperdatasets/python_debugging: https://huggingface.co/datasets/creeperdatasets/python_debugging
