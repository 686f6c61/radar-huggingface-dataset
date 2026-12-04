# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.500.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.500.515 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo ha sido especializado mediante aprendizaje por imitación (imitation learning, IL) sobre trayectorias expertas del entorno TextCraft, un benchmark de fabricación de objetos basado en texto donde un agente debe ejecutar secuencias de acciones para alcanzar un objetivo. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a evaluar el comportamiento agéntico en una tarea concreta.

El nombre del repositorio codifica el proceso de entrenamiento: benchmark `textcraft`, modelo base `Llama-3.2-3B`, técnica `IL` (imitation learning), batch efectivo de 32 filas, y un bloque de etapa `IL.500.515` que indica que los pesos son una instantánea en el paso 500 de un calendario de 515 pasos. El ajuste se realizó sobre 2.992 trayectorias expertas liberadas, lo que equivale a 5,35 épocas sobre ese conjunto de datos.

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB en safetensors, el modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B y su licencia llama3.2. Es relevante ahora como ejemplo reproducible de especialización agéntica de bajo coste sobre un modelo pequeño, útil para investigadores que estudian imitación, planificación multi-paso y evaluación en entornos tipo TextCraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parámetros con atención causal estándar y tokenizador de Llama 3. Sobre esa base se aplicó un ajuste fino completo con LlamaFactory SFT, sin congelar capas. La configuración de entrenamiento reportada es: learning rate 1e-5, calendario cosine con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son 2.992 trayectorias expertas del entorno TextCraft (fichero osunlp/early-experience textcraft/expert_sft.jsonl), formateadas como pares estado-acción (una fila por paso). El batch efectivo es de 32 filas por actualización del optimizador. El calendario total es de 515 pasos, lo que corresponde a 5,35 épocas sobre las 2.992 filas; los pesos publicados son una instantánea del paso 500, no del final del calendario. No se reporta uso de RLHF ni DPO, solo imitación supervisada sobre acciones expertas.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de secuencias de acciones en el entorno TextCraft: el modelo ha sido entrenado para mapear estados del juego a la siguiente acción experta.
- Planificación multi-paso en un horizonte de hasta 20 rondas por episodio, según la configuración de evaluación reportada.
- Seguimiento de instrucciones en formato conversacional, al derivar de un modelo Instruct.
- Capacidades de código y matemáticas: no verificadas específicamente en este ajuste; se heredan del modelo base sin evaluación publicada.
- Tool calling / function calling: no disponible como capacidad declarada en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no documenta idiomas.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación: el checkpoint sirve para reproducir y comparar curvas de éxito en TextCraft frente a otros ajustes del mismo modelo base, dado que el nombre codifica batch, etapa y paso.
- Evaluación de agentes en entornos textuales: permite medir la tasa de éxito en los 170 objetivos de TextCraft sin trayectoria liberada, con la configuración D-86 (20 rondas, temperatura 0,4).
- Línea base para ajustes posteriores: al ser un full fine-tune sobre Llama 3.2 3B Instruct, puede usarse como punto de partida para RL, DPO o nuevas rondas de IL sobre el mismo entorno.
- Estudio de planificación a corto horizonte: con contexto de 4.096 tokens, es adecuado para analizar cómo un modelo de 3B gestiona secuencias de acciones de hasta 20 pasos.
- Prototipado de asistentes de fabricación guiada: el modelo puede adaptarse a dominios donde el usuario describe un objetivo y el sistema propone pasos intermedios, aunque requiere validación fuera de TextCraft.
- Docencia y experimentación de bajo coste: al caber en GPUs de consumo en bf16 (unos 7,2 GB de pesos), permite que estudiantes ejecuten experimentos de imitación sin infraestructura de datacenter.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria liberada, 1 episodio por objetivo, 20 rondas, temperatura 0,4) | Pesos en la actualización 500 de 515 | 57,1 de éxito |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican GGUF, habría que generarlos).
- GPU recomendadas: A100 40 GB, H100 o L40S para servir con vLLM o TGI a concurrencia media; RTX 4090 (24 GB) para inferencia individual en bf16.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y, en cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF (no hay GGUF publicado).
- Latencia y throughput: no disponibles; no se reportan mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.500.515 | 3.606 M | 4.096 | 57,1 de éxito (D-86) | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.606 M | 128.000 | no disponible | llama3.2 | Hugging Face |
| Otros ajustes textcraft de Llama-3.2-3B | no disponible | no disponible | no disponible | llama3.2 | no disponible |

No se dispone de datos de benchmarks de propósito general para este checkpoint que permitan una comparación más amplia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para el entorno TextCraft; su rendimiento fuera de esa tarea no está evaluado y puede degradarse respecto al modelo base.
- Instantánea intermedia: los pesos corresponden al paso 500 de un calendario de 515, por lo que no representan el modelo completamente entrenado.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones o pasos inexistentes en el entorno; la evaluación reportada usa temperatura 0,4, lo que sugiere sensibilidad al muestreo.
- Sesgos: no documentados en la model card; al heredar el modelo base, pueden persistir sesgos de Llama 3.2 3B Instruct.
- Idiomas: no se documenta qué idiomas soporta el ajuste; el entrenamiento se realizó sobre trayectorias en inglés presumiblemente, pero no se confirma.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que incluye restricciones y obligaciones de atribución; conviene revisarla antes de producción.
- Sin cuantizaciones publicadas: no hay GGUF ni otros formatos listos para llama.cpp u Ollama; habría que generarlos.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.500.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado: osunlp/early-experience (textcraft/expert_sft.jsonl)
