# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la distribucion cuantizada en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow. Se trata de un ajuste fino de Qwen3-1.7B orientado a razonamiento estructurado mediante un esquema de cognicion dual que separa la generacion en tres fases explicitas: exploracion libre, autocritica adversarial y sintesis final. El modelo esta pensado para ejecucion local en CPU y GPU de gama consumer gracias a sus cuantizaciones de 1,1 a 3,4 GB.

El modelo deriva de una cadena de destilacion de conocimiento (Qwen3-1.7B, DistilQwen3, Disctil, checkpoint TKD-512) y se entrena con SFT sobre trazas de razonamiento de Claude Opus 4.6 filtradas (Opus-4.6-Reasoning-3000x-filtered). Frente a la variante DualMind, entrenada con LogicInference_OA, esta version prioriza cadenas de razonamiento mas largas y estructuradas en lugar de pruebas formales de logica.

Su relevancia actual radica en que demuestra que un modelo de 1.700 millones de parametros puede incorporar un patron de deliberacion en dos mentes (explorar y examinar antes de responder) sin aumentar el tamano, lo que lo hace viable para despliegues en el borde con llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con esquema de cognicion dual en tres fases |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (~3,4 GB), Q8_0 (~1,8 GB), Q5_K_M (~1,3 GB), Q4_K_M (~1,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de destilacion de conocimiento: Qwen3-1.7B, DistilQwen3, Disctil, checkpoint TKD-512 y finalmente SFT. La destilacion TKD (topology-aware distillation) se realizo desde Qwen3-30B-A3B-Thinking sobre datos de cadena de pensamiento de fisica, segun la model card. Sobre ese checkpoint se aplica un ajuste supervisado con el dataset Opus-4.6-Reasoning-3000x-filtered, que contiene trazas de razonamiento de Claude Opus 4.6.

La innovacion principal es el bucle cognitivo en tres fases que el modelo produce de forma explicita: una etiqueta explore para razonamiento sin restricciones, una etiqueta examine para autocritica adversarial y una etiqueta response para la sintesis limpia. En esta variante, la fase de exploracion se mapea directamente desde la columna thinking del dataset de Opus, sin division heuristica, lo que produce transiciones cognitivas mas limpias que en la variante DualMind. La model card menciona fundamentos matematicos como Discrepancy Calculus y Topological Knowledge Distillation, documentados en el modelo base, aunque no se detallan hiperparametros de entrenamiento ni numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles con razonamiento estructurado en tres fases (explorar, examinar, responder).
- Autocritica adversarial integrada: el modelo revisa su propio razonamiento antes de emitir la respuesta final.
- Razonamiento de tipo cadena de pensamiento extendida, derivado de trazas de Opus 4.6.
- Capacidad de derivacion creativa y razonamiento matematico (por ejemplo, explicaciones sobre valores propios de matrices simetricas reales, segun el ejemplo de la model card).
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede explicar demostraciones y derivaciones paso a paso, con la fase examine actuando como verificacion antes de la respuesta final, adecuado para entornos donde no se puede enviar datos a la nube.
- Tutoria educativa en ingles: el desglose explore/examine/response permite mostrar al estudiante el proceso de razonamiento completo, no solo el resultado, lo que resulta util en plataformas de aprendizaje.
- Despliegue en el borde (edge): con la cuantizacion Q4_K_M (~1,1 GB) cabe en dispositivos con poca memoria y se ejecuta en CPU mediante llama.cpp, ideal para aplicaciones offline.
- Prototipado rapido con Ollama: el modelo se distribuye listo para `ollama run`, lo que permite a desarrolladores probar razonamiento deliberativo en local sin infraestructura GPU.
- Evaluacion de tecnicas de autocritica: investigadores pueden usar el modelo como banco de pruebas para estudiar como la fase de autocritica adversarial afecta a la calidad de las respuestas en modelos pequenos.
- Generacion de explicaciones tecnicas en ingles: para documentacion o respuestas tecnicas donde se requiere justificar el razonamiento, el modelo produce cadenas estructuradas con transiciones limpias.
- Integracion en LM Studio o runtimes GGUF compatibles para asistentes de escritorio con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M), 1,3 GB (Q5_K_M), 1,8 GB (Q8_0) y 3,4 GB (F16), sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q4_K_M; Q8_0 y F16 requieren 2-4 GB. La model card menciona "CPU/6GB GPU" para la variante DualMind-GGUF, lo que sugiere que 6 GB de VRAM es un objetivo comodo para las cuantizaciones mayores.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Parametros recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeracion), num_predict 512-1024.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | ~2,03 B | No disponible | Razonamiento dual con trazas de Opus 4.6 | Apache 2.0 | GGUF |
| DualMind (mismo autor) | ~2,03 B | No disponible | Razonamiento dual con LogicInference_OA | Apache 2.0 | BF16 |
| DualMind-GGUF | ~2,03 B | No disponible | Variante LogicInference cuantizada | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | ~2,03 B | No disponible | Modelo generalista de Qwen | Apache 2.0 | Safetensors/GGUF |

La diferencia clave frente a DualMind es el dataset de SFT: DualMinded usa trazas de Opus 4.6 y prioriza razonamiento extendido y derivacion creativa, mientras que DualMind usa LogicInference_OA y prioriza logica formal y pruebas estructuradas. Ambos comparten la base TKD destilada de Qwen3-30B-A3B-Thinking.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Riesgo de bucles de enumeracion: el propio autor recomienda repeat_penalty 1.3 para evitarlos.
- Riesgo de alucinacion inherente a modelos de 1.700 millones de parametros, especialmente en conocimiento factual.
- El esquema de tres fases requiere que el prompt incluya la etiqueta de apertura de la fase explore para funcionar como se espera.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que dependan de ellas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo deriva de trazas de razonamiento de Claude Opus 4.6; conviene revisar las condiciones de uso de esos datos antes de un despliegue comercial.
- No hay benchmarks publicados que respalden las afirmaciones de calidad del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Metodologia (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
