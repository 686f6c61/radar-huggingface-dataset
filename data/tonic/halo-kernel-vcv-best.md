# Tonic/halo-kernel-vcv-best

## Resumen

Tonic/halo-kernel-vcv-best es un fine-tune de Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario Tonic en el marco de la White Circle Halo Competition (Track 1, rama kernel-VCV RL). El modelo se entrenó mediante GRPO (Group Relative Policy Optimization) con casos de kernel verificados y bootstrapeados, con semilla 732, 30 pasos y alpha=0 (VCV desactivado), usando LoRA con rango 16. El objetivo declarado es mejorar la generación de kernels en el contexto de la competición.

El checkpoint se presenta como un adaptador LoRA o fine-tune completo producido con la herramienta Halo (repositorio abierto de White Circle) dentro de la competición, sin pesos copiados de otras entregas. El autor reporta una mejora en holdout pass@1 de 0.500 (base) a 0.833 (modelo afinado) sobre 8 casos de holdout con familias de kernel excluidas del entrenamiento. La relevancia del modelo es acotada: es una pieza de competición, no un modelo de propósito general, y su utilidad fuera del entorno de evaluación de la competición es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B-Instruct-2507); no se detalla en la model card |
| Parametros totales | No disponible (modelo base Qwen3-4B, tamano nominal 4B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers); LoRA/adapter o fine-tune completo, no se especifica cual |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 (r=16) entrenado mediante GRPO, un algoritmo de optimizacion por politica con recompensas relativas de grupo. La configuracion exacta reportada es: semilla 732, 30 pasos, alpha=0 (VCV desactivado), entrenamiento con Halo sobre la imagen de Blackwell mediante HF Jobs.

Los datos de entrenamiento provienen de `competition/data/kernels`, generados por `competition.kernelgen2` con semilla 732. Las filas del profesor (teacher rows) se verificaron antes de su uso y el autor declara que no hay solapamiento con el conjunto de evaluacion. La evaluacion se realizo con `python -m competition.eval_kernel --base_url <sglang>/v1 --holdout 8 --seed 732`, obteniendo un holdout pass@1 de 0.833 frente a 0.500 del modelo base. El autor advierte que la semilla 732 base estaba saturada en 1.000, por lo que el delta de 732 no debe considerarse el resultado principal, y que una rama de 120 pasos se mantuvo plana en 0.500.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation).
- Generacion de kernels en el contexto de la competicion Halo, con verificacion de casos de kernel.
- Razonamiento de tipo RL aplicado a tareas de programacion de kernels.
- Capacidad multilingue: limitada al ingles segun la etiqueta de idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponible en la informacion proporcionada.
- Etiquetas think: el modelo base Qwen3 las emplea, pero la model card no confirma su presencia en este checkpoint.

## Casos de uso

- Evaluacion de kernels en la White Circle Halo Competition: el modelo se diseno especificamente para la tarea `competition.eval_kernel`, de modo que su uso principal es generar y validar kernels dentro de ese pipeline de evaluacion con holdout de 8 casos.
- Generacion asistida de kernels para desarrollo de bajo nivel: el modelo puede producir kernels candidatos que posteriormente se verifican con el pipeline de la competicion, aprovechando el ajuste con GRPO sobre casos verificados.
- Investigacion en RL aplicado a generacion de codigo: el checkpoint sirve como referencia reproducible de un experimento GRPO con semilla fija (732), 30 pasos y LoRA r=16, util para estudiar la varianza entre semillas.
- Experimentos de comparacion base vs. ajuste: al publicarse el modelo base Qwen3-4B-Instruct-2507 y este checkpoint, se puede medir el efecto del ajuste GRPO sobre pass@1 en familias de kernel no vistas.
- Prototipado de pipelines de evaluacion con sglang: la model card documenta el comando de evaluacion contra un servidor sglang, por lo que el modelo puede usarse para validar infraestructura de inferencia y evaluacion.
- Reproduccion de la configuracion de entrenamiento Halo: el repositorio Halo y la configuracion exacta (seed, pasos, LoRA, imagen Blackwell) permiten reproducir o extender el experimento en HF Jobs.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Tonic/halo-kernel-vcv-best |
|---|---|---|
| Holdout pass@1 (8 casos, familias excluidas, seed 732) | 0.500 | 0.833 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que la semilla 732 base estaba saturada en 1.000, por lo que el delta reportado no es representativo del rendimiento global, y que una rama de 120 pasos permanecio plana en 0.500.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 4B en precision completa requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2-3 GB, pero estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizo sobre la imagen de Blackwell via HF Jobs, lo que sugiere uso de GPU Blackwell en entrenamiento, pero no se especifica el modelo exacto.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card documenta evaluacion contra un servidor sglang (`--base_url <sglang>/v1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-vcv-best | ~4B (base Qwen3-4B) | No disponible | Holdout pass@1 0.833 (8 casos, seed 732) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible | Holdout pass@1 0.500 (mismo protocolo) | Apache-2.0 | Hugging Face |
| Otros modelos de la White Circle Halo Competition | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables fuera del modelo base y de las referencias genericas de la competicion.

## Limitaciones y advertencias

- Un solo seed (732); el autor reconoce que la varianza entre semillas no esta caracterizada y que una rama de 120 pasos se mantuvo plana en 0.500.
- La semilla 732 del modelo base estaba saturada en 1.000, por lo que el delta de 0.833 frente a 0.500 no es el resultado principal y puede no generalizar.
- Evaluacion sobre solo 8 casos de holdout, lo que implica alta incertidumbre estadistica.
- Idioma limitado al ingles.
- Riesgo de alucinacion en generacion de kernels no verificado por el pipeline de evaluacion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo esta orientado a una competicion concreta y su rendimiento fuera de ese dominio no esta validado.
- El repo tiene tamano 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar completamente subidos o que el checkpoint es un adaptador LoRA de pequeno tamano; conviene verificar la integridad de los artefactos antes de usarlo en produccion.
- No se especifica si el checkpoint es un adaptador LoRA o un fine-tune completo, lo que afecta a los requisitos de carga.
- No se documentan sesgos conocidos ni restricciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-vcv-best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio Halo: https://github.com/whitecircle/halo
- Demo de resultados de la competicion: https://huggingface.co/Tonic/halo-demo-v1
