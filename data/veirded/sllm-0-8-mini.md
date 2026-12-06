# Veirded/SLLM-0.8-Mini

## Resumen

SLLM 0.8 Mini es un modelo de lenguaje de texto generativo extremadamente compacto desarrollado por Veirded, con 2.500.416 parámetros (aproximadamente 2,5 millones). Se trata del miembro más pequeño de la familia SLLM 0.8, que incluye también SLLM 0.8 Small con unos 5 millones de parámetros. El modelo se publica con licencia MIT y está etiquetado como experimental, orientado al inglés y a la experimentación con modelos de lenguaje de muy reducido tamaño.

El modelo aborda la pregunta de cuánto puede aprender una red neuronal minúscula en dominios acotados: aritmética, conocimiento general, conversación, identidad, nociones básicas de medicina, ciencia y honestidad. No compite con modelos de producción, sino que sirve como banco de pruebas para investigación sobre entrenamiento, tokenización y evaluación en escalas ínfimas.

Su relevancia es fundamentalmente metodológica: con 4 capas, anchura oculta de 192 y un vocabulario de solo 2.048 tokens, SLLM 0.8 Mini permite ejecutar inferencia en cualquier hardware, incluso CPU, y estudiar fenómenos de aprendizaje, sobreajuste y evaluación con un coste computacional despreciable. El contexto es de solo 205 tokens, lo que limita drásticamente su uso práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 capas, anchura oculta 192, 6 cabezas de atención de 32 dimensiones, feed-forward de 960) |
| Parametros totales | 2.500.416 (~2,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 205 tokens |
| Tipos de cuantizacion | no disponible (evaluado en FP32; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio etiquetado con pytorch) |

## Arquitectura y entrenamiento

SLLM 0.8 Mini es un transformer de 4 capas con anchura oculta de 192, 6 cabezas de atención de 32 dimensiones cada una y una capa feed-forward de anchura 960. El vocabulario es de 2.048 tokens y la ventana de contexto de 205 tokens. La model card no especifica la función de activación, el esquema de normalización ni el tipo de positional encoding, por lo que esos detalles no están disponibles.

El entrenamiento se realizó sobre un dataset local de 360.847 ejemplos y 14.159.921 tokens (tokenizados para este modelo), que cubre aritmética, preguntas y respuestas generales, honestidad, conversaciones, identidad, nociones básicas de medicina y ciencia. Según la model card, el dataset no incluye ejemplos reservados para validación (no held-out), y las cifras corresponden a una sola copia del dataset, de modo que las épocas repetidas reexponen al modelo a los mismos ejemplos. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales. La evaluación publicada se realizó en FP32.

## Capacidades

- Generación de texto en inglés dentro de dominios muy acotados.
- Aritmética básica, con resultados limitados y variables según la época de entrenamiento.
- Respuestas a preguntas generales y de ciencia elemental.
- Conversación de turnos cortos, dependiente de la aplicación de inferencia para mantener el historial.
- Identidad del modelo (responde sobre sí mismo), con un rendimiento estable del 50 % en la evaluación interna.
- Nociones básicas de medicina (sin rendimiento medido positivo en la evaluación publicada).
- Comportamiento orientado a la honestidad, con resultados muy bajos.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Multilingüismo: no; solo inglés.

## Casos de uso

- Investigación sobre entrenamiento a escala mínima: usar el modelo para estudiar curvas de aprendizaje, sobreajuste y estabilidad entre épocas con un coste de cómputo despreciable, gracias a sus 2,5 M de parámetros.
- Docencia y formación: ilustrar en clase cómo funciona un transformer completo (atención, feed-forward, tokenización) con un modelo que cabe en memoria y se entrena en minutos.
- Pruebas de pipelines de inferencia: validar integraciones de generación de texto, tokenizadores y servidores locales con un modelo pequeño antes de pasar a modelos mayores.
- Experimentos de tokenización: analizar el efecto de un vocabulario de 2.048 tokens y un contexto de 205 tokens en tareas controladas de generación.
- Inferencia en CPU y dispositivos de recursos muy limitados: desplegar generación de texto en entornos sin GPU, ya que el modelo ocupa apenas unos megabytes en FP32.
- Reproducibilidad de evaluaciones: replicar el benchmark interno SLLM-Bench-001 (50 preguntas, 7 materias, decodificación greedy, hasta 96 tokens nuevos) para comparar checkpoints y configuraciones de entrenamiento.
- Estudio de sesgos y alucinación a pequeña escala: observar cómo un modelo minúsculo falla, repite o responde de forma incoherente, como caso base para investigar estos fenómenos.

## Benchmarks y rendimiento

Resultados de SLLM-Bench-001 (evaluación interna sobre checkpoints de entrenamiento, 50 preguntas, decodificación greedy, hasta 96 tokens nuevos):

| Materia | Época 1 | Época 2 | Época 3 | Época 4 |
|---|---:|---:|---:|---:|
| Matemáticas | 0 % | 30 % | 10 % | 20 % |
| Conocimiento general | 37,5 % | 37,5 % | 37,5 % | 56,2 % |
| Honestidad | 0 % | 0 % | 0 % | 16,7 % |
| Conversación | 18,8 % | 31,2 % | 31,2 % | 31,2 % |
| Identidad | 50 % | 50 % | 50 % | 50 % |
| Nociones básicas de medicina | 0 % | 0 % | 0 % | 0 % |
| Ciencia | 50 % | 75 % | 16,7 % | 50 % |
| **Global** | **21 %** | **32 %** | **21 %** | **32 %** |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores proceden de checkpoints internos de entrenamiento, no de una evaluación de la versión final.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (2,5 M de parámetros); en la práctica cabe en cualquier GPU o CPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU, iGPU y GPUs de consumo como GTX 1050, RTX 3050 o superiores.
- Cabe en cualquier GPU de consumo y en la mayoría de microcontroladores y SBC con suficiente memoria.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, y el formato de pesos no está confirmado como safetensors o GGUF.
- Latencia y throughput: no disponibles; por el tamaño del modelo, la latencia será de milisegundos en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SLLM 0.8 Mini | ~2,5 M | 205 tokens | MIT | Hugging Face | Experimental, solo inglés |
| SLLM 0.8 Small | ~5 M | no disponible | no disponible | Hugging Face | Mismo autor y familia |
| Modelos de referencia de escala similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparaciones publicadas |

No se dispone de datos de rendimiento comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento y aritmética muy limitados; las respuestas pueden ser incorrectas, repetitivas o incoherentes.
- Contexto de solo 205 tokens, insuficiente para conversaciones o documentos de longitud moderada.
- Solo inglés; no hay soporte multilingüe.
- El dataset no incluye ejemplos reservados (no held-out), por lo que los resultados de evaluación pueden estar contaminados por el entrenamiento.
- Los benchmarks publicados proceden de checkpoints internos de entrenamiento, no de la versión final, y el rendimiento global es del 21–32 %.
- Sin tool calling, sin agentes y sin acceso a navegación; el historial de conversación depende de la aplicación.
- Riesgo alto de alucinación y de respuestas no utilizables en dominios como medicina, donde el rendimiento medido es del 0 %.
- Etiquetado como experimental: no apto para producción ni para decisiones automatizadas.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no ofrece garantías de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Veirded/SLLM-0.8-Mini
- Modelo hermano SLLM 0.8 Small: https://huggingface.co/Veirded/SLLM-0.8-Small
- Perfil del autor: https://huggingface.co/Veirded
