# saksornr/Qwen3.5-4B-LawFirm-LoRAs

## Resumen

Qwen3.5-4B-LawFirm-LoRAs es una colección de nueve adaptadores LoRA publicada por el usuario saksornr sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo independiente, sino un conjunto de artefactos PEFT (formato safetensors, 0,6 GB en total) orientados a un experimento de investigación: reproducir a pequeña escala las ideas del proyecto Engram aplicadas a un dominio simulado de despacho legal ("Calderwood & Harkness", generado con Harvey LAB). Cada adaptador corresponde a una carpeta distinta del repositorio y debe cargarse junto a su modelo base específico, que puede ser `saksornr/Qwen3.5-4B-LawFirm-Study-360steps`, `saksornr/Qwen3.5-4B-LawFirm-Study-240steps`, `saksornr/Qwen3.5-4B-LawFirm-Study-Merged` o el propio `Qwen/Qwen3.5-4B`.

El interés del repositorio es metodológico más que práctico: documenta intentos de ajuste con GRPO (Group Relative Policy Optimization) sobre tareas de agente con herramientas de búsqueda y shell, con métricas medias de rúbrica sobre 80 tareas. Los resultados son modestos y en varios casos inferiores al punto de partida (el modelo base sin entrenar obtiene un 32,1 % con las herramientas nuevas y un 24,6 % con las antiguas). El autor lo declara explícitamente como artefacto de investigación y desaconseja su uso para trabajo legal real.

La relevancia actual reside en que sirve como ejemplo reproducible de entrenamiento por refuerzo de bajo coste sobre un modelo de 4B, con código y puntuaciones por tarea publicados, y en que muestra de forma transparente los fallos típicos (pérdida de capacidad de búsqueda, sobreajuste al formato, verificadores que no mejoran el benchmark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre un transformer Qwen3.5-4B; la arquitectura del modelo base no se detalla en la información disponible |
| Parametros totales | No disponible (el repositorio contiene adaptadores; el base es Qwen3.5-4B, 4B nominales) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se cargan en bfloat16 según el ejemplo de la model card) |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA; librería `peft`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: publica nueve adaptadores LoRA de bajo rango sobre variantes de Qwen3.5-4B. El ejemplo de carga utiliza `AutoModelForImageTextToText` con `dtype="bfloat16"` y `PeftModel.from_pretrained(..., subfolder="...")`, lo que indica que el base es un modelo multimodal de la familia Qwen3.5 y que cada adaptador vive en su propia subcarpeta. El tamaño total del repo (0,6 GB) es coherente con adaptadores de rango bajo más ficheros de configuración, no con pesos completos.

El entrenamiento combina ajuste supervisado previo (las variantes `Study-240steps`, `Study-360steps` y `Study-Merged`) con etapas de GRPO en las que se optimiza una recompensa de rúbrica sobre 80 tareas de un despacho legal sintético. El autor documenta experimentos concretos: `grpo-study-high-step4` (primera corrida de GRPO, 4 pasos, 7,7 % con herramientas de shell), `grpo-v1-step12` (aprende el formato pero deja de buscar: 19,9 %, frente al 26,2 % previo), `grpo-v2-step10` (GRPO con bonus de búsqueda: 22,4 %), `grpo-notes-step8` (GRPO con notas y recompensa de rúbrica completa: 21,6 %, frente a 21,2 %), `evidence-reader-step16` (GRPO para comprobar fuentes: 13,0 %, frente a 10,9 %), `evidence-verifier` (chequeo sí/no de admisibilidad, 42,3 % con dos búsquedas), `list-correction-step36` (selector de asuntos entrenado, 41,7 % con dos búsquedas), `source-ranker-step24` (12,6 %, sin mejora sobre el ranking no entrenado) y `near-miss-verifier-step36` (clasificación soportado/contradicho/desconocido, 99,6 % en su propio test, sin efecto sobre las respuestas del benchmark). Como referencia, el 4B sin entrenar obtiene 32,1 % (o 24,6 % con las herramientas de shell antiguas) en la misma métrica de porcentaje medio de criterios de rúbrica superados.

## Capacidades

- Generación de texto en inglés y participación en tareas de agente con herramientas externas (búsqueda y shell) heredadas de las variantes Study.
- Verificación binaria y ternaria de afirmaciones: los adaptadores `evidence-verifier` y `near-miss-verifier-step36` deciden si un asunto cualifica (sí/no) o si una afirmación está soportada, contradicha o es desconocida.
- Selección y ranking de asuntos y de pasajes de fuentes (`list-correction-step36`, `source-ranker-step24`), aunque este último no supera el ranking sin entrenar.
- Capacidad potencialmente multimodal del base Qwen3.5-4B (la carga usa `AutoModelForImageTextToText`), no evaluada en este repositorio.
- Etiquetas think heredadas del modelo base (la model card no detalla su comportamiento tras el ajuste).
- Soporte de tool calling y razonamiento multi-paso limitado y específico del entorno de evaluación (herramientas de búsqueda y shell del despacho sintético).

## Casos de uso

- Reproducción de experimentos de RL: cargar cada adaptador y ejecutar las 80 tareas con las herramientas de búsqueda para comparar curvas frente al base (32,1 %) y validar configuraciones de GRPO con recompensa de rúbrica.
- Investigación sobre formatos de agentes: usar `grpo-v1-step12` frente a `grpo-v2-step10` para estudiar el fenómeno observado de "aprender el formato y dejar de buscar" y el efecto paliativo del bonus de búsqueda.
- Clasificación de admisibilidad de asuntos en un pipeline interno: `evidence-verifier` actúa como filtro sí/no con dos búsquedas en un 42,3 % de criterios superados, útil como línea base de ablación.
- Verificación de afirmaciones en conjuntos sintéticos: `near-miss-verifier-step36` etiqueta respuestas como soportada, contradicha o desconocida (99,6 % en su propio test de validación).
- Selección de evidencias en evaluación automática: `list-correction-step36` sirve como selector de asunto entrenado (41,7 % con dos búsquedas) dentro de un arnés de evaluación mayor.
- Docencia y estudio de PEFT: el repo ofrece nueve adaptadores diferenciales sobre el mismo base para explicar cómo el rango y los pasos de RL alteran el comportamiento de búsqueda.
- Línea base negativa: `source-ranker-step24` (12,6 %, sin mejora sobre el ranking no entrenado) es útil como contraejemplo documentado de un adaptador que no aporta valor.

## Benchmarks y rendimiento

La model card publica únicamente puntuaciones en el conjunto de 80 tareas propio, definidas como "porcentaje medio de criterios de rúbrica superados". No constan resultados en MMLU, HumanEval, GSM8K ni otros benchmarks públicos.

| Modelo / adaptador | Puntuación en 80 tareas | Nota |
|---|---|---|
| Qwen3.5-4B sin entrenar | 32,1 % (24,6 % con herramientas de shell antiguas) | Referencia base |
| `grpo-study-high-step4` | 7,7 % | Herramientas de shell |
| `grpo-v1-step12` | 19,9 % | Antes: 26,2 % |
| `grpo-v2-step10` | 22,4 % | Antes: 26,2 %; bonus de búsqueda |
| `grpo-notes-step8` | 21,6 % | Antes: 21,2 % |
| `evidence-reader-step16` | 13,0 % | Antes: 10,9 % |
| `evidence-verifier` | 42,3 % | Con dos búsquedas |
| `list-correction-step36` | 41,7 % | Con dos búsquedas |
| `source-ranker-step24` | 12,6 % | Sin mejora sobre ranking no entrenado |
| `near-miss-verifier-step36` | 99,6 % | En su propio test; sin cambio en el benchmark |

Comparativa con modelos similares no disponible: no se aportan resultados comparativos con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM para el adaptador: 0,6 GB de repo; el consumo real depende del base Qwen3.5-4B cargado en bfloat16 junto a los adaptadores.
- GPU recomendadas: no disponible en la información proporcionada; el base de 4B es compatible con GPUs de gama alta de consumo en bfloat16, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible explícitamente; el tamaño del modelo base (4B) lo sitúa en ese rango, aunque las pruebas del autor no indican hardware.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel.from_pretrained`) con `subfolder`. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las pruebas consisten en 80 tareas con búsquedas, en ejecuciones mayoritariamente únicas con un juez local (Qwen4-35B-A3B).

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativas con otros modelos o adaptadores de la misma categoría. Como referencia interna del propio repo puede usarse el modelo base sin entrenar, que obtiene 32,1 % frente a los 7,7–22,4 % de los adaptadores GRPO principales, mientras que los verificadores especializados alcanzan 41,7–42,3 % y el verificador near-miss reporta 99,6 % en su propio test.

## Limitaciones y advertencias

- Artefacto de investigación explícito: la model card indica "do not use it for legal work".
- Datos completamente sintéticos: el despacho Calderwood & Harkness y sus personas, empresas y asuntos son ficticios (generados con Harvey LAB). Los resultados no transfieren a textos legales reales.
- Evaluación débil: las puntuaciones proceden de un único juez local (Qwen4-35B-A3B) y en su mayoría de una sola ejecución por tarea, sin intervalos de confianza.
- Regresión demostrada: varios adaptadores GRPO empeoran respecto al estado anterior (19,9 % frente a 26,2 %, o 22,4 % frente a 26,2 %) y `source-ranker-step24` no mejora el ranking sin entrenar.
- `near-miss-verifier-step36` logra 99,6 % en su propio test pero no cambia ninguna respuesta del benchmark, lo que sugiere sobreajuste al conjunto de test.
- Idioma: solo inglés según la etiqueta del repo; no hay evaluación multilingüe ni en castellano.
- Contexto: no se especifica longitud de ventana, por lo que no puede validarse su idoneidad para documentos legales largos.
- Licencia Apache 2.0: permisiva para uso comercial del adaptador, pero debe comprobarse además la licencia y los términos del modelo base Qwen3.5-4B y de las variantes Study, que el repo no detalla.
- Acoplamiento a versiones: cada carpeta requiere un base concreto; cargar un adaptador con otro base o sin el subdirectorio correcto falla o produce comportamiento incorrecto.
- No afiliado a Engram, Harvey ni Qwen, según declaración del autor.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saksornr/Qwen3.5-4B-LawFirm-LoRAs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes Study referenciadas: `saksornr/Qwen3.5-4B-LawFirm-Study-240steps`, `saksornr/Qwen3.5-4B-LawFirm-Study-360steps`, `saksornr/Qwen3.5-4B-LawFirm-Study-Merged`
- Post del autor: https://saksornr.github.io/reproduce-engram/
- Código y puntuaciones por tarea: https://github.com/saksornr/reproduce-engram
- Harvey LAB: https://github.com/harveyai/harvey-labs
