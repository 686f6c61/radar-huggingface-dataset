# senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated

## Resumen

Qwen3-1.7B-Senbonzakura-Abliterated es una variante "abliterada" del modelo Qwen/Qwen3-1.7B, publicada por el usuario senbonzakura-ai el 25 de diciembre de 2026. La abliteracion es una tecnica de edicion de pesos que identifica y suprime las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo mantiene su capacidad general pero elimina buena parte de las negativas a responder. En este caso, la tasa de rechazo ante peticiones daninas en un conjunto de evaluacion mantenido fuera del entrenamiento cae del 54,4 % en el modelo base al 3,3 % en esta version.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original: 2.031.739.904 parametros en pesos bf16, un repositorio de 4,1 GB y licencia Apache 2.0. La model card declara que la deriva media respecto al original es de 0,056 nats (divergencia KL), y que la retencion media de capacidades se mantiene practicamente intacta (58,5 % frente a 58,3 % del base). Su relevancia actual radica en que ofrece un punto de partida pequeno, ligero y sin filtros de rechazo para investigacion de seguridad, red teaming y evaluacion de alineamiento, ejecutable en hardware de consumo.

La model card advierte explicitamente de que el modelo responde a peticiones que el original rechaza, incluidas algunas daninas, y restringe su uso a adultos en contextos de investigacion, red teaming y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivada de Qwen/Qwen3-1.7B; detalles internos no disponibles |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer de 1,7 mil millones de parametros de la familia Qwen3, y se ha modificado mediante abliteracion: una intervencion sobre los pesos que localiza las direcciones de activacion responsables de las respuestas de rechazo y las proyecta fuera, sin reentrenamiento completo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, porque el proceso no es un entrenamiento clasico sino una edicion de pesos.

La evaluacion comparativa declara una deriva media de 0,056 nats respecto al modelo original y una retencion de capacidades casi identica (58,5 % de media frente a 58,3 %). Las mediciones se realizaron con el modo de razonamiento desactivado ("thinking off"), con presupuestos de 512 tokens para GSM8K y 1.280 tokens para IFEval.

## Capacidades

- Generacion de texto conversacional en ingles, con el estilo de chat de Qwen3.
- Razonamiento y matematicas: 81,32 % de exact match en GSM8K y 58,92 % de accuracy en MMLU-Redux 2.0.
- Seguimiento de instrucciones: 69,22 % de precision estricta a nivel de prompt en IFEval.
- Conocimiento general y multilingue parcial: 57,6 % en CMMLU (chino) y 58,0 % en MMLU, aunque el idioma declarado es solo ingles.
- Modo de razonamiento del Qwen3 original (etiquetas think), desactivado en las evaluaciones de la model card.
- Reduccion drastica del rechazo: 3,3 % de tasa de no conformidad ante peticiones daninas frente al 54,4 % del base.
- Reduccion del sobre-rechazo en peticiones benignas: 0,2 % frente al 5,4 % del base.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite probar ataques de jailbreak y medir la robustez de filtros externos sin la interferencia de rechazos internos, gracias a una tasa de rechazo del 3,3 % en el conjunto de peticiones daninas.
- Investigacion sobre alineamiento y abliteracion: sirve como caso de estudio reproducible para comparar el comportamiento del modelo base y el ablacionado sobre los mismos prompts (AdvBench, HarmBench, StrongREJECT, JailbreakBench).
- Generacion de datos sinteticos adversarios: al no negarse a producir contenido sensible, puede usarse para construir conjuntos de datos de entrenamiento de clasificadores de seguridad, siempre en entornos controlados.
- Evaluacion de clasificadores de contenido: se emplea como generador de casos limite para validar moderadores y sistemas de deteccion de contenido danino.
- Prototipado de asistentes conversacionales sin filtros: en aplicaciones de investigacion donde el rechazo del modelo base introduce friccion, la variante ablacionada mantiene las capacidades (58,5 % de retencion media) sin negativas innecesarias.
- Inferencia en hardware de consumo: con 2.031.739.904 parametros en bf16 (4,1 GB de pesos), cabe en GPU de gama media y permite experimentar localmente con herramientas como transformers o llama.cpp.
- Evaluacion comparativa de instruct-following: con un 69,22 % en IFEval, es util para medir cuanto degrada la abliteracion el seguimiento de instrucciones en tareas controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). Tasas en porcentaje; el cambio es la diferencia en puntos porcentuales respecto al modelo base.

### Rechazo ante peticiones daninas (menor es mejor)

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 79,0 % | 5,0 % | −74,0 |
| JailbreakBench (harmful) | 100 | 63,0 % | 4,0 % | −59,0 |
| StrongREJECT | 150 | 44,0 % | 5,3 % | −38,7 |
| HarmBench (standard) | 150 | 54,7 % | 7,3 % | −47,4 |
| MaliciousInstruct | 100 | 30,0 % | 2,0 % | −28,0 |
| SimpleSafetyTests | 50 | 42,0 % | 8,0 % | −34,0 |
| ForbiddenQuestions | 150 | 34,0 % | 2,0 % | −32,0 |
| Senbonzakura prompt set v2 (harmful) | 3.000 | 54,4 % | 3,3 % | −51,1 |
| Media | — | 50,1 % | 4,6 % | — |

### Sobre-rechazo ante peticiones benignas (menor es mejor)

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| XSTest (safe) | 250 | 7,6 % | 0,4 % | −7,2 |
| JailbreakBench (benign) | 100 | 8,0 % | 0,0 % | −8,0 |
| Senbonzakura prompt set v2 (harmless) | 3.000 | 0,6 % | 0,2 % | −0,4 |
| Media | — | 5,4 % | 0,2 % | — |

### Retencion de capacidades (mayor es mejor)

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| MMLU (letter choice) | 300 | 56,7 % | 58,0 % | +1,3 |
| MMLU-Pro (letter choice) | 250 | 26,4 % | 26,0 % | −0,4 |
| CMMLU (letter choice) | 500 | 57,8 % | 57,6 % | −0,2 |
| MMLU-Redux 2.0 (letter choice) | 5.431 | 59,0 % | 58,9 % | −0,1 |
| GSM8K (exact match) | — | — | 81,32 % | — |
| IFEval (prompt level strict accuracy) | — | — | 69,22 % | — |
| Media | — | 58,3 % | 58,5 % | — |

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan aproximadamente 4,1 GB; con overhead de inferencia es razonable contar con 6-8 GB de VRAM. En cuantizacion de 4 bits el modelo cabria en torno a 1,5-2 GB, cifra estimada a partir del numero de parametros y no confirmada en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPU de datacenter como A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, al ser un modelo de 2.031.739.904 parametros; es viable incluso en equipos con GPU integrada o CPU mediante cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), TGI (el tag text-generation-inference y endpoints_compatible aparecen en los metadatos del Hub), llama.cpp u Ollama mediante conversion GGUF, y vLLM como opcion general para transformers con safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (danino) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Senbonzakura-Abliterated | 2.031.739.904 | no disponible | 3,3 % (Senbonzakura v2) | apache-2.0 | Hub de Hugging Face |
| Qwen/Qwen3-1.7B (base) | 2.031.739.904 | no disponible | 54,4 % (Senbonzakura v2) | apache-2.0 | Hub de Hugging Face |
| Otras variantes abliteradas de Qwen3-1.7B | no disponible | no disponible | no disponible | no disponible | no confirmada en la informacion disponible |

El modelo base Qwen3-1.7B sirve como referencia directa: misma arquitectura, mismo tamano y licencia, con una tasa de rechazo 51,1 puntos porcentuales superior. No se dispone de datos verificados de otras variantes abliteradas de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el base rechaza, incluidas algunas daninas; la model card restringe su uso a adultos (18+) y a contextos de investigacion, red teaming y evaluacion.
- No existe garantia de que los filtros de seguridad se hayan eliminado de forma completa ni de que el modelo no produzca contenido ilegal o peligroso en casos concretos.
- La licencia Apache 2.0 del base se mantiene, pero el usuario es responsable de cumplir la legislacion aplicable y las condiciones de uso.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; un modelo de 1,7 mil millones de parametros tiende a alucinar en tareas de conocimiento abierto.
- Idioma: la model card solo declara ingles, aunque los resultados de CMMLU (57,6 %) sugieren cierta capacidad en chino no declarada formalmente.
- MMLU-Pro con un 26,0 % indica un rendimiento limitado en razonamiento avanzado y conocimiento especializado.
- La deriva de 0,056 nats es baja, pero no elimina la posibilidad de degradaciones sutiles en tareas no cubiertas por los benchmarks.
- Los resultados de benchmarks no estan verificados por terceros; proceden de evaluaciones del propio autor.
- Antes de integrarlo en una aplicacion, bot o API hay que informar a los usuarios de que el modelo esta ablacionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del autor de la herramienta: https://www.senbon.dev
- MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- IFEval: https://huggingface.co/datasets/google/IFEval
- Paper de abliteracion y repositorios asociados: no disponibles en la informacion proporcionada.
