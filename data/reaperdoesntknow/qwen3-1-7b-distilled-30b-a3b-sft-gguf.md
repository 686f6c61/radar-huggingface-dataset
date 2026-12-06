# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la versión cuantizada en formato GGUF de un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Reaperdoesntrun bajo el paraguas de Convergent Intelligence LLC (Research Division). El modelo parte de la base Qwen/Qwen3-1.7B y se construye en dos etapas: una destilación de conocimiento desde Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de cadena de pensamiento (chain-of-thought) de ámbito STEM, seguida de un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para añadir seguimiento de instrucciones y conocimiento del dominio legal.

El objetivo del modelo es claro: ofrecer capacidades de razonamiento estructurado (derivaciones matemáticas, físicas e ingenieriles) y razonamiento legal en un tamaño que cabe en un teléfono móvil. Esta versión GGUF, publicada el 22 de marzo de 2026 y actualizada el 5 de diciembre de 2026, acumula 8.423 descargas y está pensada para despliegue local y en el borde (edge) mediante llama.cpp y runtimes compatibles como Ollama o LM Studio.

La relevancia del modelo radica en su relación tamaño/capacidad: es un modelo de 1.7B parámetros con licencia Apache 2.0 que busca emular parte del comportamiento de razonamiento de un profesor MoE de 30B parámetros totales (3B activos), manteniendo un peso de repositorio de 9 GB que se reduce a entre 1,2 y 2,1 GB según la cuantización elegida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles de capas y atención no disponibles) |
| Parámetros totales | 2.031.739.904 (~1.7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de la model card usan n_ctx=1024) |
| Tipos de cuantización | F16 (~3,8 GB), Q8_0 (~2,1 GB), Q5_K_M (~1,4 GB), Q4_K_M (~1,2 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1.7B parámetros cuyo backbone es Qwen/Qwen3-1.7B. El entrenamiento se estructura en dos fases. La primera es una destilación de conocimiento informada por DISC (Discrepancy-Informed Knowledge Distillation, según la model card) desde el profesor Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de cadena de pensamiento STEM, procedentes de 12 datasets atribuidos a 0xZee. La pérdida combina entropía cruzada ponderada por demostración (con decaimiento de 2,5x a 1,5x sobre los tokens de derivación) y divergencia KL a temperatura T=2.0, con el objetivo declarado de enfatizar el razonamiento multi-paso frente al emparejamiento de patrones de respuesta final.

La segunda fase es un ajuste supervisado sobre Alignment-Lab-AI/Lawyer-Instruct, que añade seguimiento de instrucciones y conocimiento legal sobre el sustrato de razonamiento STEM. La model card menciona fundamentos matemáticos (cálculo de discrepancias, operador Df(x), descomposición BV) que supuestamente informan el pipeline de entrenamiento y que, según el autor, se preservan a través de la cuantización porque los límites estructurales detectados durante el entrenamiento quedan codificados en los pesos. No se especifican hiperparámetros, número total de tokens de entrenamiento ni si hubo fases de RLHF/DPO adicionales.

## Capacidades

- Generación de razonamiento estructurado en matemáticas, física e ingeniería, con derivaciones paso a paso (chain-of-thought).
- Razonamiento legal y seguimiento de instrucciones en el dominio jurídico, adquirido en la fase de SFT.
- Soporte de dos formatos de prompt diferenciados: derivación STEM ("Solve the following problem carefully and show a rigorous derivation") y seguimiento de instrucciones ("### Instruction: ... ### Response:").
- Generación de texto conversacional en inglés.
- Capacidad de ejecución local en dispositivos de borde y móviles gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Puntos fuertes declarados: física, ecuaciones diferenciales y seguimiento de instrucciones legales.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Tutoría de matemáticas y física: el modelo puede generar derivaciones paso a paso de problemas de cálculo, álgebra o mecánica, adecuado para entornos educativos donde se requiere explicar el procedimiento y no solo la respuesta.
- Asistencia legal preliminar: gracias al SFT sobre Lawyer-Instruct, puede responder preguntas sobre doctrinas jurídicas (por ejemplo, promissory estoppel o res judicata) y redactar borradores explicativos, siempre con verificación humana posterior.
- Despliegue en aplicaciones móviles offline: con la cuantización Q4_K_M (~1,2 GB) cabe en un teléfono y permite razonamiento local sin conexión, útil para apps de estudio o consulta en campo.
- Prototipado rápido de pipelines de razonamiento: su formato de prompt de derivación permite integrarlo en scripts de validación de soluciones matemáticas o generación de explicaciones técnicas.
- Educación STEM en entornos con recursos limitados: al ejecutarse en CPU vía llama.cpp, puede desplegarse en portátiles sin GPU dedicada para generar material didáctico.
- Filtrado y anotación de problemas científico-técnicos: puede generar justificaciones estructuradas que sirvan como borrador para etiquetado humano en datasets de razonamiento.
- Asistencia en ingeniería con verificación: para cálculos y explicaciones de ecuaciones diferenciales en documentación técnica, con revisión obligatoria por parte de un profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,8 GB en F16, ~2,1 GB en Q8_0, ~1,4 GB en Q5_K_M y ~1,2 GB en Q4_K_M (tamaños de fichero; el consumo en ejecución añade overhead del contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M/Q5_K_M (por ejemplo, RTX 3050, RTX 4060, GTX 1660). Para F16 se recomienda 6 GB o más. No se requieren A100 ni H100.
- Cabe en GPU consumer y en dispositivos móviles: la model card indica explícitamente que el modelo "cabe en un teléfono" con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y binding de Python `llama_cpp`), Ollama (mediante Modelfile), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan n_ctx=1024 y max_tokens=512 con temperatura 0.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (este) | 1.7B | No disponible | Apache 2.0 | GGUF | Destilado STEM + SFT legal, orientado a edge |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en la información | Apache 2.0 | safetensors | Modelo base sin destilación ni SFT legal |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales / 3B activos (MoE) | No disponible en la información | No disponible en la información | safetensors | Profesor usado para la destilación; mucho mayor y no apto para móvil |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo con estas alternativas.

## Limitaciones y advertencias

- Es un modelo de 1.7B parámetros: puede producir derivaciones fluidas pero incorrectas; la model card advierte explícitamente que no sustituye la verificación formal de demostraciones, el asesoramiento legal ni el análisis de ingeniería profesional.
- Riesgo de alucinación en razonamiento multi-paso y en contenido legal; se recomienda verificar todas las salidas de forma independiente.
- Rendimiento más débil en dominios poco representados en el entrenamiento, como biología molecular y fisiología.
- Solo soporta inglés; no se documenta capacidad multilingüe.
- La longitud de contexto no está especificada y los ejemplos usan n_ctx=1024, lo que limita conversaciones o documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece SLA ni soporte.
- Las afirmaciones sobre fundamentos matemáticos propios (cálculo de discrepancias, descomposición BV) no están avaladas por publicaciones revisadas por pares en la información disponible; conviene tratarlas con cautela.
- No se documenta soporte de tool calling ni de agentes, por lo que integrarlo en pipelines automatizados requiere envoltorio propio.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente (SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo de destilación previo: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Sitio de Convergent Intelligence LLC: https://convergentintel.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
