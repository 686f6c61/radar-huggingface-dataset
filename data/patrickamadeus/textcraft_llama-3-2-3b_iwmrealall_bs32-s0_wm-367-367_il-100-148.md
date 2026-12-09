# patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.100.148

## Resumen

textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.100.148 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno TextCraft, un dominio de agentes basados en texto donde el modelo debe ejecutar acciones sobre un mundo simulado para alcanzar objetivos expresados en lenguaje natural. No es un modelo de propósito general: es un checkpoint experimental de investigación orientado a evaluar el aprendizaje de dinámicas de mundo y la imitación de trayectorias expertas.

El nombre del repositorio codifica toda la receta de entrenamiento. La primera etapa (WM.367.367) entrena al modelo con 11.735 filas de "world model" que mapean pares (estado, acción) a la observación siguiente, durante 367 pasos completos (una época). La segunda etapa (IL.100.148) aplica imitación de comportamiento sobre 2.992 trayectorias expertas del dataset osunlp/early-experience, y el checkpoint publicado es una instantánea del paso 100 de un programa de 148 pasos, es decir, un entrenamiento incompleto.

La relevancia de este modelo es metodológica: ilustra una técnica de entrenamiento en dos fases (modelo de mundo y luego imitación) sobre un transformer denso de 3.600 millones de parámetros, con licencia Llama 3.2 y pesos en safetensors. Su rendimiento declarado en TextCraft es de 44,1 de éxito sobre 170 objetivos sin trayectoria publicada, con 20 rondas y temperatura 0,4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del modelo base Llama 3.2: 128.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16 en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parámetros en su variante Instruct, un transformer decoder-only denso con atención causal estándar. El ajuste fino es completo (no LoRA ni adaptadores), realizado con LlamaFactory SFT en bf16, con optimizador paged AdamW de 8 bits, learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se divide en dos etapas secuenciales. La primera, denominada IWMrealall (world model), emplea 11.735 filas que codifican transiciones reales del entorno TextCraft, incluyendo todas las alternativas sincronizadas, más transiciones expertas; se ejecutan 367 pasos de batch efectivo 32, lo que equivale a una época completa. La segunda etapa aplica imitación de comportamiento (IL) sobre 2.992 trayectorias expertas del dataset osunlp/early-experience, con una fila por paso y una programación de 148 pasos; el checkpoint publicado corresponde al paso 100, con 1,07 épocas sobre ese conjunto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de acciones en el entorno TextCraft: el modelo produce acciones de crafting a partir de objetivos en lenguaje natural y del estado del mundo.
- Modelado de dinámicas de mundo: predicción de la observación siguiente dado un par (estado, acción), adquirida en la primera etapa de entrenamiento.
- Imitación de trayectorias expertas: reproducción de secuencias de acciones orientadas a objetivos del dataset early-experience.
- Razonamiento multi-paso dentro de un episodio de hasta 20 rondas.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes basados en texto: el modelo sirve como referencia para estudiar cómo el preentrenamiento en dinámicas de mundo (etapa WM) afecta a la posterior imitación de comportamiento en entornos de crafting.
- Evaluación de técnicas de ajuste fino en dos fases: permite reproducir la receta completa (world model seguido de IL) sobre un modelo base abierto y comparar checkpoints intermedios frente a modelos entrenados solo con SFT.
- Simulación de planificación a corto horizonte: en tareas donde el agente debe encadenar acciones dentro de un mundo con reglas explícitas, el modelo puede generar secuencias de acciones condicionadas al estado actual.
- Generación de datos sintéticos de trayectorias: las predicciones del modelo de mundo pueden usarse para aumentar conjuntos de transiciones en entornos similares a TextCraft.
- Estudio de currículos de entrenamiento: al publicarse el checkpoint en el paso 100 de 148, es útil para analizar la evolución del rendimiento a mitad de la fase de imitación.
- Base para experimentos de alineación en dominios restringidos: permite comparar el comportamiento del modelo ajustado frente al Llama-3.2-3B-Instruct original en tareas de instrucciones acotadas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de éxito | 44,1 | 170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas, temperatura 0,4, checkpoint en el paso 100 de 148 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: NVIDIA A100 o H100 para entrenamiento e inferencia de referencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas con 8 GB usando cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con pesos Llama; el checkpoint está en safetensors, por lo que requiere conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B (este modelo) | 3,6 B | 4.096 tokens de entrenamiento | Agentes TextCraft (world model + IL) | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agentes TextCraft del ecosistema osunlp | no disponible | no disponible | Agentes de crafting | no disponible | no disponible |

La comparación directa con alternativas especializadas en TextCraft no está disponible en la información proporcionada; el modelo base Llama-3.2-3B-Instruct es la referencia natural para medir el efecto del ajuste.

## Limitaciones y advertencias

- Checkpoint incompleto: los pesos corresponden al paso 100 de una programación de 148 pasos en la segunda etapa, por lo que el rendimiento puede mejorar con el entrenamiento completo.
- Dominio muy restringido: el ajuste está orientado a TextCraft; fuera de ese entorno, el modelo puede degradar las capacidades generales del Llama-3.2-3B-Instruct original.
- Riesgo de alucinación en la predicción de transiciones: el modelo de mundo puede generar observaciones plausibles pero incorrectas, lo que afecta a la planificación.
- Contexto de entrenamiento limitado a 4.096 tokens, muy inferior al contexto nativo del modelo base.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe tras el ajuste.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluidos los requisitos de atribución y las restricciones de la política de uso aceptable.
- Sin datos de sesgos, evaluaciones de seguridad ni pruebas de robustez publicadas.
- Repositorio con muy poca tracción (32 descargas, 0 likes) y sin pipeline declarado, lo que limita la validación comunitaria.
- El estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento desde este checkpoint sin reinicializarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
