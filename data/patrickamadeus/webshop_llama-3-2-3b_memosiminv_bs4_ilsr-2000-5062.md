# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2000.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el contexto del repositorio github.com/patrickamadeus/imagined-experience. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado donde un agente debe navegar por un catálogo de productos y ejecutar acciones para satisfacer objetivos sintéticos de compra. No es un modelo de propósito general, sino un checkpoint intermedio de un experimento de investigación sobre aprendizaje por imitación y reflexión en agentes.

El checkpoint corresponde al paso 2.000 de un schedule de 5.062 pasos (aproximadamente 0,40 épocas sobre 20.246 filas de entrenamiento), por lo que se trata de una instantánea a mitad del entrenamiento, no de un modelo final convergido. El brazo de entrenamiento se denomina MemoSimInv y combina 15.678 filas expertas del dataset Early Experience de WebShop con 4.568 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados del mundo simulado MemoSim.

Con 3.212.749.824 parámetros y una ventana de contexto de 4.096 tokens usada durante el entrenamiento, el modelo es relevante como artefacto de investigación reproducible: el repositorio incluye la configuración exacta, hashes del dataset y commit de git en el directorio `resume/`. Su utilidad práctica fuera del entorno WebShop es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin datos especificos) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.200 millones de parámetros con atención causal estándar. El ajuste es un full fine-tune (no LoRA ni QLoRA) realizado con LlamaFactory en modo SFT, con learning rate 1e-5, schedule cosine con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El dataset de la etapa ILSR combina 15.678 filas expertas del split Early Experience de WebShop (osunlp/early-experience, webshop/expert_sft.jsonl) con 4.568 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados del mundo simulado MemoSim. Las alternativas inválidas se representan como la página sin cambios (MEMOSIM_INVALID=unchanged, decisión D-125) y el conjunto se filtró con el modelo base (decisiones D-108 y D-122). El batch efectivo es de 4 filas por paso de optimizador, lo que da 5.062 pasos para 0,40 épocas sobre 20.246 filas.

No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones arquitectónicas adicionales sobre el modelo base. La innovación del trabajo reside en la metodología de generación de datos de reflexión mediante un modelo mundo (MemoSim) y un modelo generador (Qwen3.8-27B-FP8), no en la arquitectura.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de acciones en el entorno WebShop: búsqueda de productos, clic en resultados, navegación entre páginas y selección de opciones de compra.
- Razonamiento multi-paso orientado a objetivos de compra sintéticos dentro de la simulación.
- Aprendizaje por imitación de trayectorias expertas y de reflexiones generadas por otro modelo.
- Soporte de tool calling y function calling: no documentado específicamente para este checkpoint; heredado potencialmente del base, pero no verificado.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como checkpoint de referencia para reproducir el experimento MemoSimInv y comparar curvas de éxito frente a otros brazos del mismo estudio.
- Evaluación de metodologías de datos sintéticos: permite medir el impacto de mezclar filas expertas con reflexiones generadas por un modelo mundo en el rendimiento de un agente de 3B.
- Baseline para ajustes finos posteriores: al ser un full fine-tune de Llama-3.2-3B-Instruct, puede reutilizarse como punto de partida para continuar el schedule hasta los 5.062 pasos.
- Estudio de la brecha entre checkpoints intermedios y finales: al estar al 40% del schedule, es útil para analizar cómo evoluciona la tasa de éxito (18,0 en el paso 2.000) a lo largo del entrenamiento.
- Reproducibilidad de experimentos: el directorio `resume/` con configuración, hashes y commit permite replicar exactamente el entrenamiento en otra máquina.
- Docencia y divulgación sobre agentes LLM: ejemplo concreto de pipeline SFT con LlamaFactory, generación de datos de reflexión y evaluación con verl-agent en un entorno acotado.
- No se recomienda su uso en producción de atención al cliente, generación de código, matemáticas o tareas generales: el ajuste está sesgado hacia el formato de acciones de WebShop.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) | Success rate | 18,0 |
| WebShop (mismas condiciones) | Score | 42,3 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8-10 GB en GPU.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (no se publican pesos cuantizados, habría que generarlos).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090, A10G o L4 para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras conversión), transformers con accelerate.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3,21B | 4.096 | WebShop, agente de compras | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 (modelo base) | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Proposito general, instrucciones | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otros checkpoints del mismo estudio (brazos alternativos de imagened-experience) | 3,21B | 4.096 | WebShop | llama3.2 | No verificados en la informacion disponible |

La comparación directa con el modelo base es la más informativa: este checkpoint reduce el contexto efectivo a 4.096 tokens y especializa el comportamiento hacia el formato de acciones de WebShop, por lo que pierde capacidades generales a cambio de un rendimiento específico en la tarea (18,0 de éxito).

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.000 de 5.062, por lo que no es un modelo final ni convergido; su rendimiento puede mejorar sustancialmente al completar el schedule.
- Especialización estrecha: entrenado exclusivamente para WebShop; su comportamiento fuera de ese entorno es impredecible y probablemente degradado respecto al modelo base.
- Contexto limitado a 4.096 tokens en entrenamiento, muy inferior a los 128.000 del Llama-3.2-3B-Instruct original.
- Riesgo de alucinación en la selección de productos y acciones: el agente puede generar clics o búsquedas inválidas, aunque el entrenamiento incluye ejemplos de alternativas inválidas representadas como página sin cambios.
- Sesgos: no documentados, pero heredados del modelo base y del dataset Early Experience de WebShop, que puede contener sesgos de catálogo y de objetivos sintéticos.
- Licencia llama3.2: permite uso comercial con las condiciones de la Llama 3.2 Community License (incluye restricciones para entidades con más de 700 millones de usuarios mensuales y obligaciones de atribución "Built with Llama").
- Sin datos publicados sobre cuantizaciones, idiomas soportados ni latencia; cualquier despliegue en producción requeriría validación adicional.
- El estado del optimizador no se publica; solo los pesos, la configuración y los hashes en `resume/`.
- Uso previsto: investigación reproducible, no producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2000.5062
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience de WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Documentacion de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion verl-agent: https://github.com/volcengine/verl
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
