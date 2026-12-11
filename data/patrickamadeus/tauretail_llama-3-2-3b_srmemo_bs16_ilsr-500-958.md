# patrickamadeus/tauretail_Llama-3.2-3B_SRmemo_bs16_ILSR.500.958

## Resumen

tauretail_Llama-3.2-3B_SRmemo_bs16_ILSR.500.958 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de atención al cliente y razonamiento agéntico dentro del dominio retail, concretamente en el entorno de evaluación tau-bench retail. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre entrenamiento con trayectorias de agentes y filas de reflexión.

El nombre del repositorio codifica la configuración del entrenamiento: benchmark tauretail, modelo Llama-3.2-3B, brazo experimental SRmemo, batch efectivo de 16 filas, y una etapa de entrenamiento ILSR que va del paso 500 al 958. Al ser un snapshot en el paso 500 de 958, los pesos representan aproximadamente 1,04 épocas sobre un conjunto de 7.657 filas, es decir, un estado intermedio del schedule y no el modelo final convergido.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 27 descargas y sin likes, orientado a reproducir un experimento concreto sobre agentes conversacionales en retail. Su interés radica en la metodología (replay de trayectorias APIGen-MT-5k limpiadas en tau-bench más filas de reflexión generadas por el modelo base) y en su resultado medido en tau-bench retail, no en su uso como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base Llama-3.2-3B es mayor, pero no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.2-3B-Instruct, sin detalle en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 500 de 958 (snapshot intermedio) |
| Batch efectivo | 16 filas por paso |
| Epocas | 1,04 sobre 7.657 filas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only de 3.606 millones de parámetros con atención causal estándar. Sobre esta base se aplica un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con un 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El conjunto de entrenamiento de la etapa ILSR combina dos fuentes: 4.838 trayectorias de retail de APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente (decisión D-140); y 2.819 filas de reflexión escritas por el propio Llama-3.2-3B-Instruct base a partir de las alternativas del modelo y sus resultados MemoSim r2 (usando un world model Qwen3.8-27B), filtradas como SR-self (decisión D-145). En total, 7.657 filas barajadas conjuntamente. El estado del optimizador no se publica; solo los pesos, junto con la configuración exacta, los hashes del dataset y el commit de git en el directorio `resume/`.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio de atención al cliente retail.
- Ejecución de tareas agénticas de múltiples pasos en el entorno tau-bench (hasta 30 pasos de agente en la evaluación reportada).
- Razonamiento sobre alternativas de acción y reflexión, derivado del entrenamiento con filas de reflexión SR-self.
- Seguimiento de instrucciones heredado del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base, aunque no se documenta explícitamente en la model card para este ajuste.
- Capacidades multilingües: no disponibles de forma específica; dependen del modelo base.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Evaluación de agentes conversacionales en retail: el modelo sirve como referencia para reproducir el resultado de tau-bench retail (22,4 de éxito) y comparar variantes del brazo SRmemo en experimentos controlados.
- Investigación sobre entrenamiento con reflexión: permite estudiar el efecto de las filas de reflexión SR-self generadas por el modelo base en el comportamiento agéntico, dado que el checkpoint intermedio aísla el estado en el paso 500.
- Reproducibilidad de experimentos: junto con el directorio `resume/` (configuración, hashes y commit), facilita replicar el pipeline de LlamaFactory con los mismos hiperparámetros.
- Simulación de diálogos de atención al cliente: adecuado para generar respuestas de agente en escenarios de devoluciones, consultas de pedidos o cambios de producto dentro del esquema de tau-bench.
- Análisis de currículo de entrenamiento: al ser un snapshot intermedio, permite comparar el rendimiento en el paso 500 frente al estado final del schedule de 958 pasos.
- Docencia y divulgación técnica: ejemplo compacto (3B parámetros, 7,2 GB) de ajuste fino completo con datos sintéticos y evaluación en un benchmark de agentes, ejecutable en hardware modesto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| tau-bench retail | success (pass^1, pass^4) | 22,4 | 115 tareas de test, 4 trials, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8, pesos en el update 500 de 958 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 o H100 para evaluación a gran escala con múltiples trials; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; el formato publicado es safetensors, por lo que requiere conversión para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRmemo (este) | 3,6B | 4.096 en entrenamiento | Ajuste fino agéntico en retail | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Instrucción general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos especializados en tau-bench | no disponible | no disponible | Agentes de atención al cliente | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos de tau-bench para el modelo base ni para alternativas de la misma categoría, por lo que la comparación de rendimiento queda limitada al dato aislado de 22,4 de éxito.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 958, por lo que no representan el modelo final del schedule y su rendimiento puede mejorar con el entrenamiento completo.
- Dominio restringido: el ajuste está orientado a tau-bench retail; su comportamiento fuera de ese dominio no está evaluado y probablemente degrade respecto al modelo base.
- Sesgos: no se documentan análisis de sesgo; al derivar de Llama-3.2-3B-Instruct, hereda los sesgos del modelo base y los de los datos sintéticos de APIGen-MT-5k y las reflexiones generadas por el propio modelo.
- Riesgo de alucinación: presente, agravado por el entrenamiento sobre trayectorias sintéticas y filas de reflexión autogeneradas, que pueden reforzar errores del modelo base.
- Idiomas: no se especifican; el entrenamiento se realizó presumiblemente en inglés, dado el benchmark y el origen de los datos.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos antes de cualquier despliegue en producción.
- Sin estado del optimizador: el repositorio solo contiene pesos, configuración y hashes; reanudar el entrenamiento exactamente requiere reconstruir el estado a partir de la configuración en `resume/`.
- Madurez: 27 descargas y ningún like indican un artefacto de investigación sin validación comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRmemo_bs16_ILSR.500.958
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Convención de nombres y campos: `HF_UPLOAD.md` en https://github.com/patrickamadeus/imagined-experience
- Documentación del diseño: `report/DESIGN.md` (Amendment 2026-11-30) en el repositorio del experimento
- Decisiones: `report/DECISIONS.md` (D-107, D-108, D-140, D-145) en el repositorio del experimento
