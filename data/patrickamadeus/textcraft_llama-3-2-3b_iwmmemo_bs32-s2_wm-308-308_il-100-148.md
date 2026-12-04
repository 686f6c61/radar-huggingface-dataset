# patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.100.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.100.148` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face patrickamadeus. No se trata de un modelo de propósito general, sino de un checkpoint especializado en el entorno TextCraft, un benchmark de planificación y ejecución de recetas de crafting mediante lenguaje natural. El nombre codifica con precisión la receta de entrenamiento: dos etapas secuenciales, una primera sobre filas de modelo del mundo (world-model) y una segunda sobre trayectorias expertas (imitation learning), con un snapshot intermedio en el paso 100 de 148.

El interés técnico del modelo reside en su esquema de entrenamiento en dos fases: primero aprende a predecir la siguiente observación dado un estado y una acción (modelo del mundo), y después imita trayectorias de un experto. Este enfoque híbrido es poco habitual en modelos publicados y resulta relevante para investigadores que estudian planificación, agentes basados en lenguaje y aprendizaje por imitación con modelos pequeños.

Con 3.606.752.256 parámetros y una ventana de contexto de 4.096 tokens durante el entrenamiento, es un modelo compacto que puede ejecutarse en hardware de consumo. Su licencia es la Llama 3.2 Community License, heredada del modelo base. La información publicada es escasa: no hay datos de benchmarks más allá del resultado en TextCraft, no se detallan idiomas soportados ni se incluyen enlaces a paper o repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, que es un transformer decoder-only con atención causal estándar. No se introducen modificaciones arquitectónicas: se conservan los 3.606.752.256 parámetros del modelo base. El entrenamiento se realizó con LlamaFactory en modalidad SFT (supervised fine-tuning), con tasa de aprendizaje 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El proceso consta de dos etapas. La primera, etiquetada `WM.308.308`, entrena sobre 9.855 filas de modelo del mundo del entorno MemoSim-IWM: pares (estado, acción) que predicen la siguiente observación, incluyendo resultados de MemoSim r2 y transiciones de experto. Esta etapa completó 308 pasos de 308, es decir, una época completa, partiendo del modelo base. La segunda etapa, `IL.100.148`, entrena sobre 2.992 trayectorias expertas publicadas (una fila por paso, del archivo `textcraft/expert_sft.jsonl` del repositorio osunlp/early-experience), con un batch efectivo de 32 filas por paso. El checkpoint publicado corresponde al paso 100 de un schedule de 148 pasos, es decir, un 1,07 de época sobre las trayectorias expertas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento de planificación en el dominio del entorno TextCraft (recetas de crafting).
- Ejecución de episodios multi-turno de hasta 20 rondas, según la configuración de evaluación publicada.
- Predicción de transiciones de estado (modelo del mundo): dado un estado y una acción, estimar la siguiente observación.
- Imitación de trayectorias expertas para resolver objetivos de crafting.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generación general, instrucciones), aunque no se documenta su preservación tras el ajuste fino.
- Soporte de tool calling y function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle de episodios del entorno TextCraft.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode), visión o audio: no disponible.

## Casos de uso

- Investigación en planificación con modelos del mundo: el modelo puede usarse para estudiar cómo un LLM pequeño aprende a predecir transiciones (estado, acción) → siguiente observación, sirviendo como banco de pruebas para comparar entrenamiento world-model frente a imitación pura.
- Evaluación de agentes en TextCraft: reproducir el protocolo publicado (170 objetivos sin trayectoria liberada, un episodio por objetivo, 20 rondas, temperatura 0,4) para comparar variantes de ajuste fino sobre el mismo modelo base.
- Aprendizaje por imitación con datos escasos: con solo 2.992 trayectorias expertas y 9.855 filas de modelo del mundo, el modelo demuestra un flujo de entrenamiento de bajo coste que puede replicarse en otros entornos con presupuesto limitado.
- Estudio de checkpoints intermedios: al publicarse un snapshot en el paso 100 de 148, es útil para analizar la dinámica de entrenamiento y el efecto del número de pasos sobre el éxito en la tarea.
- Base para ajustes posteriores en dominios de planificación similares: al ser un fine-tune completo sobre Llama 3.2 3B, puede servir como inicialización para tareas de agentes con vocabulario de acciones estructurado.
- Despliegue en hardware de consumo para experimentación: sus 3,6 mil millones de parámetros permiten iterar localmente en GPUs de gama alta de consumo, sin depender de infraestructura de servidor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| TextCraft | Tasa de exito | 55,3 | 170 objetivos sin trayectoria liberada, un episodio por objetivo, 20 rondas, temperatura 0,4; pesos en la actualizacion 100 de 148 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (aunque no se publican cuantizaciones oficiales, el modelo base es convertible con herramientas estándar).
- GPU recomendadas: A100 40 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para experimentación cómoda en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF; al ser un fine-tune completo de Llama 3.2 3B, es compatible con las herramientas del ecosistema Llama.
- Latencia y throughput estimados: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMmemo (este modelo) | 3,6 B | 4.096 (entrenamiento) | 55,3 de éxito en TextCraft | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (modelo base) | No evaluado en TextCraft en la información disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia Llama 3.2 de mayor tamano (p. ej., 3B frente a alternativas de 7-8B) | 7-8 B | variable | No disponible para TextCraft | variable | variable |

La comparación con alternativas específicas de TextCraft no está disponible en la información proporcionada; no se han publicado resultados de otros modelos en el mismo protocolo dentro de esta ficha.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino está orientado al entorno TextCraft; su rendimiento en tareas generales de lenguaje puede degradarse respecto al modelo base y no se documenta.
- Riesgo de alucinación: como todo LLM, puede generar acciones u observaciones inexistentes en el entorno; el protocolo de evaluación con 20 rondas y temperatura 0,4 sugiere que la estabilidad del bucle es un factor crítico.
- Checkpoint intermedio: los pesos corresponden al paso 100 de 148 de la segunda etapa, por lo que no representan el modelo completamente entrenado según el schedule previsto.
- Contexto limitado: la longitud máxima de entrenamiento es de 4.096 tokens; no se garantiza un comportamiento correcto más allá de esa ventana.
- Idiomas: no se especifican los idiomas soportados; se desconoce si conserva el multilingüismo del modelo base.
- Licencia: se hereda la Llama 3.2 Community License, que impone restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable); es necesario revisar sus términos antes de un despliegue en producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni documentación adicional; no hay evidencia de validación externa.
- Sin cuantizaciones oficiales ni artefactos GGUF publicados; cualquier conversión corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado en la model card: osunlp/early-experience (TextCraft, `expert_sft.jsonl`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado en la información disponible enlaces a paper, blog, repositorio de código ni demo.
