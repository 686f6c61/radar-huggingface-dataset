# vlevy26/asmg-probe-qwen3-1.7b

## Resumen

`asmg-probe-qwen3-1.7b` es un ajuste fino con LoRA de `Qwen/Qwen3-1.7B` desarrollado por el usuario vlevy26 dentro del proyecto ASMG (Adaptive Specialized Model Graph), un grafo de modelos pequenos especializados que se cargan bajo demanda con un presupuesto de memoria. El modelo recibe el censo de ficheros de un repositorio de codigo fuente y devuelve una lista de capacidades que ese repositorio ejercita (por ejemplo, "manejadores de rutas REST API"), cada una con un peso (`weight`), una puntuacion de destilabilidad (`distillable`) y ficheros de evidencia citados.

Se trata de un artefacto de investigacion, no de un modelo de proposito general: solo conoce el formato de prompt del probe y las entradas libres quedan fuera de distribucion. Fue destilado a partir de `openai/gpt-oss-120b` (Apache-2.0) para que el probe pueda ejecutarse en local en lugar de llamar a una API. El repositorio incluye el adaptador PEFT (67 MB), una fusion en bf16 (3,2 GB) y una version cuantizada a 4 bits para `mlx-lm` (934 MB), que es la variante evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA r=16, alpha=32, dropout 0.05 en todas las capas lineales |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento uso secuencias de hasta 8704 tokens |
| Tipos de cuantizacion | 4 bits (MLX); bf16 en la fusion; adaptador LoRA en precision original |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y fusion transformers en bf16); formato MLX cuantizado a 4 bits |
| Parametros entrenables | 17,4 M (1,00 % del total) |
| Libreria | peft (adaptador), mlx-lm (variante 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only, y anade un adaptador LoRA con rango 16 y alpha 32 sobre todas las capas lineales, con dropout 0.05. El entrenamiento se realizo con tasa de aprendizaje 2e-4, schedule coseno, 3 % de warmup, batch efectivo de 16 (1 x 16 de acumulacion), 2 epocas (436 pasos) y longitud maxima de secuencia de 8704 tokens sin descartar ejemplos. La ejecucion completa llevo unos 73 minutos en una A100 de 80 GB.

Las etiquetas se generaron con `openai/gpt-oss-120b`, con un probe por fragmento de directorio y una fila de fusion por repositorio, verificando que cada capacidad citase un fichero real. El conjunto de datos cubre unos 500 repositorios publicos de GitHub (licencia MIT, entre 300 y 5000 estrellas), divididos por hash de repositorio: 407 de entrenamiento (3486 filas), 48 de validacion (411 filas) y 43 de test reservados. El dataset no se ha publicado porque contiene extractos de repositorios de terceros. Las perdidas finales fueron 0,744 en entrenamiento y 0,724 en evaluacion, sin signos de sobreajuste.

## Capacidades

- Analisis de repositorios de codigo: dado el censo de ficheros de un repositorio, enumera las capacidades que este ejercita.
- Salida estructurada en JSON con capacidades, peso (`weight`), puntuacion de destilabilidad (`distillable`) y ficheros de evidencia.
- Flujo en dos etapas: una generacion por fragmento de directorio (unos 5k tokens de prompt cada uno) y una generacion de fusion sobre las salidas de los fragmentos.
- Filtrado por evidencia: una capacidad solo se conserva si cita un fichero real del repositorio.
- No soporta tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo solo conoce el formato de prompt del probe.

## Casos de uso

- Catalogacion de capacidades en repositorios: el modelo procesa el censo de ficheros de un repositorio y devuelve una lista JSON de capacidades con pesos, util para construir indices de funcionalidad sobre grandes colecciones de codigo.
- Enrutamiento dentro del grafo ASMG: los pesos y puntuaciones de destilabilidad sirven como heuristicas para decidir que modelos especializados cargar bajo un presupuesto de memoria.
- Seleccion de candidatos a destilacion: la puntuacion `distillable` permite priorizar que capacidades de un repositorio merecen generar un modelo especializado.
- Analisis de repositorios en local sin API: al estar destilado de `gpt-oss-120b`, el probe puede ejecutarse en una maquina con Apple silicon usando la variante MLX de 4 bits (934 MB) sin enviar codigo a servicios externos.
- Auditoria de cobertura funcional: al exigir evidencia en ficheros reales, la salida puede revisarse contra el repositorio para verificar que capacidades se detectaron y cuales se omitieron.
- Experimentacion academica sobre destilacion de tareas estructuradas: el repositorio documenta etiquetas, particiones y metricas, lo que permite reproducir el pipeline con los builders de `asmg/chunk_probe.py`.

## Benchmarks y rendimiento

Evaluacion de la variante MLX de 4 bits sobre los 10 primeros repositorios de test reservados, comparando la lista fusionada del estudiante con la etiqueta fusionada de `gpt-oss-120b` mediante un juez LLM (`google/gemma-4-31b-it`) en ambas direcciones:

| Metrica | Valor |
|---|---|
| Repositorios con etiqueta parseable | 10 / 10 |
| Capacidades del estudiante presentes en la lista del profesor | 0,92 |
| Capacidades del profesor presentes en la lista del estudiante | 0,81 |
| Error de peso (menor es mejor) | 0,113 |
| Error de destilabilidad (menor es mejor) | 0,062 |
| Solapamiento top-3 | 0,67 |

Advertencias del autor sobre estas cifras: la muestra es de solo 10 repositorios; la referencia es la salida de otro modelo, no ground truth, y el juez es a su vez un LLM; el error de destilabilidad esta favorecido porque el profesor puntua la mayoria de capacidades como muy destilables (media aproximada de 0,75); solo se evaluo la variante MLX de 4 bits, no el adaptador ni la fusion en fp16; no existe comparacion directa con el estudiante anterior de 1,5B etiquetado con Haiku porque cambian profesor y juez; y 33 de los 43 repositorios de test no se puntuaron. Frente al hermano de 0,6B, el 1,7B es mejor en precision y error de peso, pero peor en top-3 (0,67 frente a 0,77), diferencia dentro del ruido para 10 repositorios.

## Requisitos de hardware

- Variante MLX de 4 bits: 934 MB de pesos; cabe en cualquier Mac con Apple silicon con memoria unificada suficiente para el contexto (los prompts de fragmento rondan los 5k tokens).
- Fusion en bf16: 3,2 GB de pesos; requiere al menos 4-8 GB de VRAM segun la longitud de contexto.
- Adaptador LoRA: 67 MB adicionales sobre el modelo base `Qwen/Qwen3-1.7B`.
- GPU recomendadas: el entrenamiento se realizo en una A100 de 80 GB; para inferencia basta una GPU consumer (RTX 3060 12 GB o superior) en el caso bf16, y la variante MLX esta pensada para Apple silicon.
- Opciones de despliegue: `mlx-lm` para la variante 4 bits; transformers con PEFT para el adaptador o la fusion en bf16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asmg-probe-qwen3-1.7b` | 1,7B (17,4 M entrenables) | Secuencias de hasta 8704 tokens en entrenamiento; contexto de inferencia no disponible | Probe de capacidades sobre repositorios | Apache-2.0 | Hugging Face (adaptador, fusion bf16 y MLX 4 bits) |
| `asmg-probe-qwen3-0.6b` | 0,6B | No disponible | Misma tarea (hermano menor) | No disponible | Hugging Face, segun la model card |
| `Qwen/Qwen3-1.7B` | 1,7B | No disponible | Modelo base de proposito general | Apache-2.0 | Hugging Face |
| `openai/gpt-oss-120b` | 120B | No disponible | Profesor que genero las etiquetas | Apache-2.0 | No disponible en la informacion proporcionada |

No se dispone de comparaciones directas con otros modelos de la misma categoria fuera del hermano de 0,6B y del profesor; los datos de contexto y rendimiento de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: solo conoce el formato de prompt del probe; los prompts libres quedan fuera de distribucion.
- Entrenado y evaluado unicamente en la tarea de probe sobre repositorios publicos de GitHub; no es un modelo de proposito general.
- Los nombres de capacidades son de forma libre y los pesos son estimaciones del modelo: heuristicas de enrutamiento, no mediciones.
- Las etiquetas provienen de un unico profesor LLM (`gpt-oss-120b`) y heredan sus sesgos.
- Riesgo de alucinacion en las rutas citadas: el autor recomienda verificar los ficheros de evidencia contra el repositorio antes de usarlos.
- Evaluacion con muestra muy pequena (10 repositorios), referencia generada por otro modelo y juez LLM; las metricas deben interpretarse con cautela.
- El error de destilabilidad esta favorecido por la distribucion sesgada del profesor hacia valores altos.
- Solo se evaluo la variante MLX de 4 bits; el adaptador y la fusion en fp16 no se puntuaron por separado.
- El dataset de entrenamiento no se ha publicado por contener extractos de repositorios de terceros, lo que limita la reproducibilidad completa.
- Licencia Apache-2.0, compatible con uso comercial, pero el modelo base y el profesor tambien son Apache-2.0; no hay restricciones adicionales documentadas.
- Idiomas soportados no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/vlevy26/asmg-probe-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Hermano menor: `asmg-probe-qwen3-0.6b` (referenciado en la model card; URL no disponible)
- Profesor: `openai/gpt-oss-120b` (referenciado en la model card; URL no disponible)
- Juez de evaluacion: `google/gemma-4-31b-it` (referenciado en la model card; URL no disponible)
- Codigo del proyecto: `asmg/chunk_probe.py` (referenciado en la model card; URL no disponible)
