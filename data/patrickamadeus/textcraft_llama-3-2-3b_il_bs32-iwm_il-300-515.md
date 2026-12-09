# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.300.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.300.515 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en TextCraft, un entorno de benchmark basado en texto en el que un agente debe ejecutar acciones (recetas de crafting) para alcanzar objetivos expresados en lenguaje natural. El entrenamiento se realizó mediante aprendizaje por imitación (imitation learning) sobre trayectorias expertas, no mediante RLHF ni preferencias humanas.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 36 descargas y 0 likes, sin pipeline declarado ni idiomas especificados, y con un nombre que codifica el proceso de entrenamiento (benchmark, modelo, algoritmo, batch, etapa y checkpoint). Su interés principal es documental: muestra cómo se puede adaptar un modelo pequeño de 3.600 millones de parámetros a una tarea agéntica concreta con un presupuesto de entrenamiento modesto (515 pasos de optimización).

Arquitectónicamente hereda todo del modelo base Llama 3.2 3B Instruct: transformer decoder-only denso, sin mezcla de expertos, con 3.606.752.256 parámetros totales según los pesos en safetensors. El checkpoint publicado corresponde al paso 300 de un schedule de 515 pasos, es decir, un snapshot intermedio y no el modelo final del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base es mayor, pero no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.600 millones de parámetros. No hay modificaciones arquitectónicas: se conservan la tokenización, las capas de atención y el esquema de posiciones del modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada es de aprendizaje por imitación (IL) sobre filas experto de tipo (estado, acción), extraídas de 2.992 trayectorias expertas publicadas en osunlp/early-experience (archivo textcraft/expert_sft.jsonl), con una fila por paso del entorno. El batch efectivo es de 32 filas por actualización del optimizador. El checkpoint publicado corresponde al paso 300 de 515, lo que equivale a 3,21 épocas sobre las 2.992 filas; al no coincidir ambos números, se trata de un snapshot tomado a mitad del schedule y no del modelo final. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas agénticas en el entorno TextCraft: selección de acciones de crafting a partir de un estado textual y un objetivo en lenguaje natural.
- Razonamiento multi-paso dentro de episodios de hasta 20 rondas, según la configuración de evaluación declarada.
- Seguimiento de instrucciones en formato conversacional, al partir de un modelo Instruct.
- Capacidades multilingües: no disponibles (no se declaran idiomas en la model card ni en los metadatos).
- Tool calling / function calling: no disponible de forma explícita; el modelo emite acciones del entorno TextCraft, no llamadas a herramientas genéricas documentadas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el modelo sirve como referencia reproducible de un pipeline IL sobre un entorno de crafting, con hiperparámetros y número de pasos documentados, útil para comparar variantes de batch, learning rate o número de épocas.
- Evaluación de agentes en TextCraft: permite medir la tasa de éxito en los 170 objetivos sin trayectoria publicada, con la configuración declarada (20 rondas, temperatura 0,4), y contrastar con el modelo base sin ajustar.
- Generación de recetas de crafting en entornos simulados: dado un objetivo textual, el modelo propone secuencias de acciones encadenadas, aprovechando el formato (estado, acción) visto en entrenamiento.
- Baseline para experimentos de ajuste fino con LlamaFactory: al estar entrenado con una receta estándar (SFT, bf16, AdamW 8-bit paginado), sirve como punto de partida para probar otras etapas o currículos.
- Estudio de snapshots intermedios: al publicarse el paso 300 de 515, es útil para analizar cómo evoluciona la tasa de éxito a lo largo del entrenamiento y si el modelo final mejora al intermedio.
- Prototipado de agentes de bajo coste: con 3.600 millones de parámetros, puede desplegarse en una única GPU consumer para pruebas de integración antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo compacto de cómo se codifica la información de entrenamiento en el nombre del repositorio y de cómo se documenta un ajuste fino de un modelo Llama.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas, temperatura 0,4) | Pesos en la actualización 300 de 515 | Éxito 53,5 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se ofrecen cifras del modelo base ni de alternativas para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos (el repositorio ocupa 7,2 GB), más overhead de activaciones y caché KV; en la práctica, unos 9-10 GB para contextos moderados.
- Cuantización a 8 bits: aproximadamente 3,6 GB de pesos; a 4 bits, unos 1,8-2 GB, aunque no se publican versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo e inferencia en bf16.
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4060 Ti.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos últimos requieren conversión a GGUF, no publicada), así como transformers con PyTorch.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL (este) | 3.606.752.256 | 4.096 en entrenamiento | Agente TextCraft vía IL | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aproximado, según model card del base) | 128.000 tokens (según model card del base) | Propósito general, instrucciones | llama3.2 | Hugging Face, safetensors |
| Modelos de 3B de propósito general (p. ej., Qwen2.5-3B-Instruct) | ~3.000 millones | 32.000 tokens o más | Propósito general | Apache 2.0 en algunas variantes | Hugging Face |

La comparación con alternativas específicas de TextCraft no está disponible en la información proporcionada. El dato de parámetros del modelo base se cita de forma aproximada porque la model card de este ajuste no lo detalla; el recuento exacto de este checkpoint es 3.606.752.256.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 300 de 515), no el modelo final del schedule; su rendimiento puede ser inferior al del checkpoint completo.
- La tasa de éxito de 53,5 se midió solo en 170 objetivos y con una única configuración de decodificación (temperatura 0,4, 20 rondas); no hay intervalos de confianza ni repeticiones documentadas.
- El ajuste está especializado en TextCraft; fuera de ese entorno es probable que degrade el comportamiento instructivo general del modelo base.
- No se declaran idiomas soportados; el entrenamiento se realizó sobre trayectorias en inglés presumiblemente, pero no se confirma.
- Riesgo de alucinación en la selección de acciones: el modelo puede proponer recetas inválidas o pasos no disponibles en el estado actual.
- Sesgos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en Llama 3.2 3B Instruct.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, que incluye restricciones y obligaciones de atribución ("Built with Llama").
- No se publican cuantizaciones ni artefactos GGUF, lo que limita el despliegue en entornos de bajos recursos sin conversión manual.
- El repositorio tiene 36 descargas y 0 likes; no hay evidencia de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-04) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.300.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado: osunlp/early-experience (archivo textcraft/expert_sft.jsonl), referencia en la model card
- LlamaFactory (framework de entrenamiento citado): no se proporciona URL en la información disponible
- Paper o blog de TextCraft: no disponible en la información proporcionada
