# sitao/X-Tree-WebShop-RLVR-7B

## Resumen

X-Tree-WebShop-RLVR-7B es un agente WebShop derivado de Qwen/Qwen2.5-7B-Instruct, publicado por el autor sitao (Sitao Cheng) como parte del paper ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. El modelo está especializado en la tarea WebShop, un entorno de compra online simulado en el que el agente debe navegar por un catálogo, seleccionar productos y ejecutar acciones para completar pedidos a partir de una instrucción en lenguaje natural.

Su relevancia radica en el método de entrenamiento: X-Tree extrae de trayectorias de agente las rutinas que se repiten y las organiza en un árbol de habilidades reutilizables sin llamadas a un LLM, y ese árbol se usa para guiar el entrenamiento por refuerzo. Sobre el modelo base se aplica un calentamiento SFT con 500 trayectorias y después RLVR con GRPO, añadiendo un bonus por nodo del árbol X-Tree (novedad, progreso, recall de opciones y compuertas de disponibilidad).

El modelo tiene 7.615.616.512 parámetros, se distribuye en formato safetensors con licencia Apache 2.0 y está etiquetado únicamente para inglés. La longitud de contexto no se indica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con SFT + RLVR/GRPO |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parámetros. El ajuste se realiza en dos fases: primero un calentamiento SFT sobre 500 trayectorias, y después RLVR (reinforcement learning with verifiable rewards) mediante GRPO sobre el reward de resultado de WebShop más un bonus por nodo del árbol X-Tree. Ese bonus combina compuertas de novedad, progreso, recall de opciones y disponibilidad, con peso por grupo GRPO, lambda0 0.75 y w_ref 0.85.

La innovación principal es el árbol X-Tree: un mecanismo que mina las rutinas recurrentes de las trayectorias del agente y las tokeniza en una jerarquía de habilidades reutilizables, sin invocar a un LLM durante la construcción del árbol. El entrenamiento RL usa 150 pasos GRPO, 16 tareas × 8 rollouts por paso, un máximo de 15 acciones por episodio, tasa de aprendizaje 1e-6 y pérdida KL de 0.01, sobre el harness verl-agent WebShop. La receta completa está en `webshop/scripts/run_rlvr.sh` del repositorio de código (`SCALE=7b`).

## Capacidades

- Generación de texto y razonamiento orientado a tareas de agente en entornos WebShop.
- Ejecución de acciones multi-paso: hasta 15 acciones por episodio en la evaluación.
- Navegación de catálogo y selección de productos a partir de instrucciones en lenguaje natural.
- Soporte de tool calling / function calling: no disponible explícitamente en la información; el formato de interacción es el del harness WebShop.
- Soporte de agentes y razonamiento multi-paso: sí, es la capacidad principal del modelo.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Automatización de compra en entornos simulados: el modelo ejecuta búsquedas, filtros y selección de productos en WebShop siguiendo instrucciones en inglés, con hasta 15 acciones por episodio, lo que lo hace adecuado para evaluar y entrenar agentes de comercio electrónico.
- Investigación en RL para agentes: sirve como referencia reproducible para probar el método X-Tree y comparar curvas de éxito frente a GRPO estándar sobre el mismo harness verl-agent.
- Generación de trayectorias de entrenamiento: al estar especializado en WebShop, puede usarse para producir rollouts que alimenten pipelines de SFT o RL posteriores.
- Benchmarking de agentes de navegación web: permite medir tasas de éxito en el conjunto de test de WebShop (512 episodios por ejecución, promediado sobre 3 ejecuciones) con temperatura 0.4.
- Prototipado de asistentes de compra conversacionales: el modelo mantiene el formato conversacional de Qwen2.5-7B-Instruct y puede integrarse en demos de atención al cliente en inglés.
- Evaluación de métodos de bonus por recompensa: útil para estudiar el efecto de pesos como lambda0 0.75 y w_ref 0.85 en el rendimiento del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación (temperatura 0.4, máximo 15 acciones, éxito = puntuación completa de la tarea, media de 3 ejecuciones de 512 episodios de test) y el comando `run_eval.sh`, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7.615.616.512 parámetros, en fp16 se sitúa en torno a 15 GB de pesos, y en cuantizaciones de 8 y 4 bits aproximadamente 8 GB y 4-5 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPU consumer de gama alta (RTX 4090, 24 GB) en fp16 y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: sí, previsiblemente en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización, aunque no hay datos oficiales.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama y vLLM no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-RLVR-7B | 7.615.616.512 | no disponible | Agente WebShop (SFT + RLVR/GRPO) | Apache 2.0 | Hugging Face (36 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct | 7.615.616.512 | no disponible en esta ficha | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Otros agentes WebShop de 7B | no disponible | no disponible | Agentes WebShop | no disponible | no disponible |

La comparativa directa con otros agentes WebShop de 7B no está disponible en la información proporcionada. El modelo base Qwen2.5-7B-Instruct comparte arquitectura y número de parámetros, pero carece del ajuste específico para WebShop y del bonus X-Tree.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen2.5-7B-Instruct hereda los del modelo base.
- Riesgo de alucinación: no evaluado en la model card; en tareas de agente el riesgo se manifiesta como acciones inválidas o selección de productos inexistentes.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no se indican restricciones adicionales.
- Caveats para producción: el modelo está especializado en WebShop y no se ha validado en otros entornos; el número de descargas (36) y likes (0) sugiere un uso muy limitado; el rendimiento en benchmarks no está publicado; la evaluación se limita a 512 episodios de test por ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-RLVR-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Código: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
