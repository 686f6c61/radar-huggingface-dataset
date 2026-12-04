# radiosilent/mbe-gemma4-26b-sysml

## Resumen

MBE Gemma 4 26B SysML es un ajuste fino del modelo instructivo Gemma 4 26B-A4B de Google, desarrollado por Vector Stream Systems LLC (bajo el perfil de Hugging Face `radiosilent`) para la generación, reparación y colocación de modelos textuales en SysML v2, el lenguaje de modelado de sistemas de nueva generación. El modelo está pensado como motor del agente de MBEstudio, una herramienta de ingeniería de sistemas basada en modelos (MBSE). Esta es la segunda ronda de entrenamiento; la primera se conserva en la rama `round1` del repositorio.

El modelo parte de una arquitectura de mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, lo que permite ejecutarlo en una sola GPU consumer o de gama media-alta. El ajuste se realizó mediante LoRA en proyecciones de atención, MLP y expertos, en precisión de 16 bits, sobre 12.764 filas de datos de entrenamiento derivadas de repositorios públicos y librerías de referencia de SysML v2, cada una validada por el compilador de MBEstudio.

Su relevancia actual radica en que cubre un nicho muy específico —el modelado de sistemas formales— con un rendimiento medido sobre conjuntos de evaluación retenidos, y se distribuye en formato GGUF cuantizado Q4_K_M (16,8 GB) listo para Ollama, LM Studio y llama.cpp, además del adaptador LoRA en safetensors. La licencia Apache-2.0 facilita su uso comercial y su integración en pipelines de ingeniería.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 26B totales, ~4B activos por token |
| Parámetros totales | 25.233.142.046 (dato real de safetensors) |
| Parámetros activos | ~4B por token |
| Longitud de contexto | No disponible (longitud de secuencia de entrenamiento: 16.384) |
| Tipos de cuantización | Q4_K_M (GGUF); adaptador LoRA en 16 bits; pesos base en bf16 (no incluidos en esta versión) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B instruct de Google, una arquitectura de mezcla de expertos con 26B parámetros totales y aproximadamente 4B activos por token. Sobre él se aplicó un adaptador LoRA de 16 bits (sin cuantización durante el entrenamiento) en las proyecciones de atención, MLP y expertos. El entrenamiento se realizó con Unsloth y TRL, con una sola época, 1.596 pasos, tasa de aprendizaje 5e-5, longitud de secuencia 16.384 y una pérdida final de entrenamiento de 0,271. Todo el proceso se ejecutó en una única NVIDIA H100 de 80 GB en un centro de datos de EE. UU. en 79 minutos.

Los datos de entrenamiento consisten en 12.764 filas con modelos SysML v2 procedentes de repositorios públicos con licencias abiertas y librerías de referencia, cubriendo tareas de generación, reparación y rellenado (fill-in), cada una verificada por el compilador de MBEstudio. Además se incluyeron tareas de importación construidas a partir de fixtures de intercambio abiertos, que consisten en colocar requisitos y elementos importados dentro de un modelo existente. El modelo se entrenó y evaluó con el canal de razonamiento (thinking) desactivado, lo cual es un detalle operativo importante para el despliegue.

## Capacidades

- Generación de modelos textuales SysML v2 completos y sintácticamente válidos, verificados por compilador.
- Reparación de modelos SysML v2 existentes con errores de compilación.
- Rellenado (fill-in) de partes incompletas de un modelo SysML v2.
- Colocación de importaciones: insertar requisitos y elementos importados en el propietario correcto dentro de un modelo existente.
- Generación de JSON válido para tareas de importación y colocación estructurada.
- Razonamiento multi-paso orientado a tareas de ingeniería de sistemas (MBSE).
- Capacidad conversacional multi-turno (pipeline `text-generation`, `conversational`).
- Soporte de plantilla de chat con canales de pensamiento (etiquetas think), aunque el modelo rinde mejor con el canal cerrado.
- Capacidades generales heredadas del modelo base Gemma 4 26B-A4B instruct (generación de texto, código, matemáticas), aunque no evaluadas específicamente en esta ficha.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta capacidad de visión ni audio en la información disponible.

## Casos de uso

- Generación de modelos SysML v2 en MBEstudio: el modelo escribe paquetes, requisitos, partes y conexiones a partir de una descripción en lenguaje natural, con validación automática por el compilador integrado. Es adecuado porque fue entrenado específicamente sobre pares descripción-modelo verificados.
- Reparación automática de modelos con errores de compilación: dado un modelo que no compila, el modelo propone una versión corregida; en la evaluación retenida pasó de 28/32 a 32/32 en la tarea de reparación de corpus.
- Colocación de importaciones en modelos existentes: al integrar requisitos importados de otras fuentes, el modelo decide el propietario correcto dentro del modelo destino y emite JSON válido, con un 14/19 en el conjunto de evaluación estrictamente retenido.
- Asistencia a ingenieros de sistemas en la fase de diseño conceptual: el modelo puede generar borradores de arquitectura SysML v2 (por ejemplo, un cuadricóptero con cuatro rotores, batería y requisitos) que el ingeniero revisa y refina.
- Despliegue local en entornos con requisitos de confidencialidad: al ejecutarse con Ollama o llama.cpp en una sola GPU, ningún dato sale de la máquina, lo que encaja en proyectos de defensa, aeroespacial o automoción con datos sensibles.
- Integración en pipelines de CI/CD de modelado: el modelo puede usarse como paso de validación y autocorrección de modelos SysML v2 antes de fusionar cambios en un repositorio de ingeniería de sistemas.
- Formación y prototipado de equipos MBSE: sirve como motor de un asistente interno que explica y propone estructuras SysML v2, con la ventaja de la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Evaluación de colocación de importaciones sobre 19 filas con archivos fuente retenidos a nivel de repositorio (el modelo nunca vio esos archivos), con thinking desactivado:

| Sistema | Propietario correcto | JSON válido | Declaración exacta |
|---|---|---|---|
| Baseline de solapamiento de palabras | 2 / 19 | — | — |
| Gemma 4 26B-A4B base | 10 / 19 | 19 / 19 | 7 / 19 |
| **Round 2 (este modelo)** | **14 / 19** | 19 / 19 | 10 / 19 |
| Claude Sonnet (referencia) | 18 / 19 | 19 / 19 | 15 / 19 |

Con el canal de pensamiento abierto, el modelo baja a 8/19 en esta misma tarea, porque fue entrenado con thinking desactivado.

Subconjunto retenido original de 196 filas (68 de colocación de importaciones más 128 estratificadas), decodificación greedy, base y ajustado evaluados de la misma forma:

| Comprobación | Gemma 4 26B-A4B base | Round 2 |
|---|---|---|
| La respuesta compila limpia (128 filas de generación y reparación) | 86 / 128 | **118 / 128** |
| Colocación de importaciones: propietario correcto (68 filas; baseline de solapamiento 10/68) | 27 / 68 | 57 / 68 |
| Coincidencia exacta con la respuesta de referencia (196 filas) | 11 / 196 | 94 / 196 |
| Respuestas atrapadas en bucles de repetición | 0 | 0 |

Compilación limpia por tarea (base → round 2): importación 12 → 30 de 32, corpus 21 → 24 de 32, reparación de corpus 28 → 32 de 32, rellenado de corpus 19 → 24 de 24, reparación de referencia 6 → 8 de 8.

Comprobación del archivo cuantizado sobre 20 filas retenidas (10 de colocación, 10 de compilación): el Q4_K_M colocó 10/10 correctamente y compiló limpio en 8/10, frente a 10/10 y 9/10 del modelo bf16 round 2 y 6/10 y 8/10 del modelo base. Sin bucles de repetición.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB de memoria GPU con el archivo Q4_K_M (16,8 GB en disco).
- GPU recomendadas: NVIDIA H100 80 GB (usada para entrenamiento), A100, y para inferencia una sola GPU con al menos 18-20 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090, RTX 5090). En tarjetas de 16 GB no cabe el Q4_K_M completo sin offloading a CPU.
- Opciones de despliegue: Ollama, LM Studio, llama.cpp (con el GGUF Q4_K_M); transformers + PEFT para aplicar el adaptador LoRA sobre el modelo base en bf16; vLLM y TGI no están documentados explícitamente en la información disponible, pero el adaptador es compatible con el ecosistema transformers.
- Latencia y throughput estimados: no disponible. El autor solo documenta que el entrenamiento en una H100 tardó 79 minutos y que la inferencia con thinking abierto es más lenta y menos precisa.
- El adaptador LoRA (2,0 GB) requiere cargar el modelo base completo en bf16, lo que eleva los requisitos de memoria a los del modelo base (26B parámetros en bf16, aproximadamente 52 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MBE Gemma 4 26B SysML (este) | 26B totales, ~4B activos | No disponible (entrenamiento 16.384) | SysML v2 / MBSE | Apache-2.0 | GGUF Q4_K_M + adaptador LoRA |
| Gemma 4 26B-A4B instruct (base) | 26B totales, ~4B activos | No disponible | Propósito general | Apache-2.0 (según base) | Pesos completos |
| Claude Sonnet (referencia del autor) | No disponible | No disponible | Propósito general | Propietaria | API |
| Baseline de solapamiento de palabras | — | — | Heurístico | — | — |

La comparación con Claude Sonnet se incluye solo como referencia de la evaluación del autor: en la tarea de colocación de importaciones sobre 19 filas, Claude Sonnet obtuvo 18/19 frente a 14/19 de este modelo. No se dispone de comparativas con otros modelos especializados en SysML v2 en la información proporcionada.

## Limitaciones y advertencias

- La evaluación principal es un subconjunto de 196 filas, no el conjunto completo retenido de 1.498 filas. Las filas se dividieron individualmente, no por repositorio fuente, por lo que filas retenidas pueden compartir repositorio e incluso archivo con filas de entrenamiento. Esto infla la puntuación de colocación: 41 de los 46 archivos detrás de las 68 filas de colocación también estaban en entrenamiento. El autor recomienda usar el resultado de 19 filas (14/19) en lugar de 57/68.
- El modelo fue entrenado y evaluado con thinking desactivado. Si se deja el canal de pensamiento abierto, el rendimiento cae (8/19 frente a 14/19 en colocación) y las respuestas son más lentas. Es imprescindible usar la plantilla de chat que cierra el canal de pensamiento.
- Solo soporta inglés (`language: en`). No se documenta soporte multilingüe, lo que limita su uso en entornos en castellano sin traducción previa.
- Riesgo de alucinación: aunque el autor reporta 0 bucles de repetición, no se documenta una evaluación específica de alucinación semántica en modelos SysML v2. La validación por compilador mitiga errores sintácticos, pero no errores de modelado conceptual.
- Sesgos conocidos: no disponible. No se documenta ninguna evaluación de sesgos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (Gemma 4 26B-A4B) y los términos de uso de Google para modelos Gemma, que pueden imponer condiciones adicionales.
- El adaptador LoRA requiere cargar el modelo base completo en bf16, lo que eleva los requisitos de memoria muy por encima del GGUF cuantizado.
- No se documenta soporte de tool calling ni function calling, lo que limita su integración en agentes que dependan de llamadas a herramientas estructuradas.
- La cuantización Q4_K_M introduce una ligera pérdida de precisión: 8/10 en compilación limpia frente a 9/10 del bf16 en la comprobación de 20 filas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radiosilent/mbe-gemma4-26b-sysml
- Rama round 1: https://huggingface.co/radiosilent/mbe-gemma4-26b-sysml/tree/round1
- Modelo base (unsloth/gemma-4-26B-A4B-it): https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- MBEstudio (Vector Stream Systems): https://vectorstreamsystems.com/mbestudio/
