# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo de lenguaje de tipo híbrido creado por el autor independiente reaperdoesntknow dentro del porfolio de Convergent Intelligence LLC (Research Division). Se construye fusionando a nivel de pesos dos modelos existentes: el cuerpo y el MLP de Gemma-3 (1B) de Google y la atención y la cabeza de Qwen3-0.6B de Alibaba, proyectados y alineados al tamaño oculto de Gemma. Sobre esa base híbrida se aplica un ajuste supervisado (SFT) orientado a seguir instrucciones y a razonamiento paso a paso.

El modelo resuelve, en la práctica, una pregunta de investigación: si es posible combinar componentes de dos arquitecturas y tokenizadores distintos para obtener un modelo pequeño (del orden de mil millones de parámetros) con capacidad de razonamiento por pasos, entrenable en hardware modesto (el autor indica PyTorch 2.8.0+cpu). Es relevante ahora porque ilustra una línea de trabajo de "estructura sobre escala": fusionar bloques ya entrenados y hacer SFT ligero en lugar de preentrenar desde cero.

El repositorio ocupa 28,1 GB y se publica con licencia OSL-3.0, únicamente en inglés y con 2046 descargas y 1 like en el momento de la consulta. No se han publicado resultados de benchmarks que permitan cuantificar su rendimiento frente a Gemma-3-1B-it o Qwen3-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a 4×256 cabezas; cabeza y tokenizador de Gemma-3 |
| Parametros totales | No disponible de forma explícita; el tamaño del repositorio (28,1 GB) y los modelos base (Gemma-3-1B y Qwen3-0.6B) apuntan al orden de 1B, pero el autor no lo declara |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se documenta carga en bfloat16; no hay versiones GGUF publicadas en la información disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | osl-3.0 |
| Formato de pesos | Safetensors (repositorio de Transformers); también se indica compatibilidad con text-generation-inference y endpoints |

## Arquitectura y entrenamiento

Qemma combina dos modelos preentrenados a nivel de pesos, sin adaptadores (LoRA ni similares). El cuerpo es el de Gemma-3 (1B), con 26 capas, dimensión oculta 1152 y MLP de 6912; la atención es la de Qwen3-0.6B, reorganizada en 4 cabezas de 256 dimensiones para encajar en la dimensión oculta de Gemma. La cabeza de salida y el tokenizador (con su plantilla de chat en `chat_template.jinja`) proceden de Gemma-3. Esta mezcla obliga a proyectar y alinear los pesos de Qwen al espacio de Gemma, lo que el autor describe como el núcleo técnico del experimento.

El entrenamiento posterior es un SFT en cuatro fases, según la model card: unas 512 iteraciones de warm-start con datos estilo Alpaca (yahma/alpaca-cleaned), 256 iteraciones adicionales de preentrenamiento con O1-OPEN/OpenO1-SFT, 128 iteraciones de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 iteraciones de SFT con OpenO1-SFT. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se documenta RLHF, DPO ni ninguna técnica de decodificación especulativa. El marco teórico que el autor asocia al modelo, "Discrepancy Calculus" (DISC), es una propuesta de análisis del entrenamiento (operador de discrepancia, conjuntos de salto, "ghost imprinting") que no altera la arquitectura descrita.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat propia.
- Seguimiento de instrucciones tras el SFT (datos Alpaca y OpenO1-SFT).
- Razonamiento paso a paso ("stepwise reasoning"), reforzado con datos de razonamiento STEM.
- Resolución de problemas técnicos y matemáticos básicos, a partir del dataset STEM de 5K ejemplos.
- Carga directa con Transformers (`AutoModelForCausalLM`) para inferencia en bfloat16.
- Compatibilidad declarada con text-generation-inference y endpoints.
- Uso como base para nuevo SFT o RLHF, según indica el propio autor.
- No se documentan: tool calling, function calling, capacidades de agente, visión, audio, modo thinking explícito ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación sobre fusión de arquitecturas: laboratorio para reproducir la mezcla Gemma-3 + Qwen3 y medir el efecto de sustituir la atención sin preentrenar desde cero.
- Generación de explicaciones paso a paso en inglés: utilizable como asistente de tutoría técnica para problemas STEM sencillos, aprovechando el SFT sobre datos de razonamiento.
- Punto de partida para SFT propio: modelo pequeño (orden de 1B) que cabe en una GPU de consumo o incluso CPU y que puede ajustarse con TRL sobre un dataset de nicho.
- Prototipado rápido de chatbots instructivos en inglés con `apply_chat_template` y pocas líneas de Python.
- Análisis de textos cortos y resúmenes de documentación técnica en inglés, siempre con revisión humana por el riesgo de alucinación.
- Evaluaciones académicas de transferencia de conocimiento entre modelos ("ghost imprinting") comparando Qwen3-0.6B, Gemma-3-1B-it y Qemma-sft con el mismo conjunto de prompts.
- Pruebas de despliegue ligero con text-generation-inference o endpoints en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. En bfloat16, un modelo del orden de 1B parámetros requiere aproximadamente 2 GB de pesos más el coste de activaciones y caché KV, lo que en la práctica se traduce en unos 3-4 GB. La cifra exacta depende del recuento real de parámetros del híbrido, que el autor no declara.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) debería ser suficiente en bfloat16 o float16.
- GPU de consumo: sí, el modelo está en el rango de GPU de consumo; también es viable en CPU, dado que el autor entrenó con PyTorch 2.8.0+cpu.
- Opciones de despliegue: Transformers (documentado en la model card), text-generation-inference y endpoints (declarados en tags). No hay GGUF publicado en la información disponible, por lo que llama.cpp y Ollama no están verificados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-sft | No declarado (orden de 1B) | No disponible | Sin benchmarks publicados | OSL-3.0 | Hugging Face (2046 descargas) |
| Gemma-3-1B-it (base) | 1B | No disponible en esta ficha | Benchmarks publicados por Google, no reproducidos aquí | Términos de Gemma | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | Benchmarks publicados por Alibaba, no reproducidos aquí | Licencia Apache 2.0 (según el repositorio base) | Hugging Face |

La comparación directa no es posible por falta de benchmarks del modelo fusionado. La diferencia estructural clave es que Qemma-sft sustituye la atención de Gemma por la de Qwen y añade SFT sobre datos de razonamiento, mientras que los dos modelos base son instructivos oficiales con licencias y documentación más completas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede alucinar y de que no debe usarse para decisiones críticas de seguridad, médicas, legales o financieras.
- Solo soporta inglés; no se documenta ningún otro idioma.
- La fusión de arquitecturas (Gemma + Qwen) implica un alineamiento de pesos que el autor describe pero no valida con métricas; el comportamiento fuera de los datos de SFT es incierto.
- Licencia OSL-3.0: conviene revisar sus condiciones antes de cualquier uso comercial, ya que no es una licencia permisiva estándar y el modelo hereda componentes de Google y de Alibaba con sus propias condiciones.
- El repositorio ocupa 28,1 GB, muy por encima de lo esperable para un modelo de ~1B en bfloat16; probablemente incluye checkpoints intermedios o ficheros de entrenamiento no documentados, lo que complica su despliegue.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) publicadas, lo que limita el despliegue en entornos sin GPU.
- El modelo tiene un like y 2046 descargas: no hay evidencia comunitaria de calidad ni de estabilidad en producción.
- La extensa documentación filosófica asociada (Discrepancy Calculus) no está respaldada por evaluaciones empíricas del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it (referenciado en tags)
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B (referenciado en tags)
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl
- Discrepancy Calculus (documento del autor): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- DOI Discrepancy Calculus: https://doi.org/10.57967/hf/8194
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- DOI Structure Over Scale: https://doi.org/10.57967/hf/8165
- DualMind Methodology: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI DualMind: https://doi.org/10.57967/hf/8184
