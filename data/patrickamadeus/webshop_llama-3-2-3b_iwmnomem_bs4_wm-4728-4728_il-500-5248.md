# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.500.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`, orientado a la tarea WebShop (compra online simulada) del conjunto de datos Early Experience. El modelo forma parte de un experimento de investigación sobre "experiencia imaginada" (imagined experience) y combina dos etapas de entrenamiento supervisado: primero un modelo del mundo (world model) que predice la siguiente observación a partir de estado y acción, y después ajuste con trayectorias expertas.

El checkpoint publicado corresponde al paso 500 de una planificación de 5.248 pasos en la segunda etapa (0,13 épocas sobre 15.678 filas expertas), por lo que es una instantánea intermedia y no un modelo convergido. Con 3.606.752.256 parámetros y 7,2 GB de pesos en safetensors, es un modelo pequeño de la familia Llama 3.2 pensado para investigación en agentes de decisión secuencial, no para uso generalista en producción.

Su relevancia es acotada: sirve como artefacto reproducible de un estudio concreto sobre cómo el preentrenamiento con transiciones simuladas afecta al rendimiento de un agente en WebShop, con resultados modestos (17,2 de éxito y 35,5 de puntuación en 256 episodios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles (heredados de Llama 3.2 Instruct, no documentados en la ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parámetros, y se somete a un ajuste fino completo con LlamaFactory SFT. La configuración declarada es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El estado del optimizador no se publica; solo los pesos.

El entrenamiento tiene dos etapas secuenciales. La etapa 1 (`WM.4728.4728`) entrena un modelo del mundo sobre 18.911 filas de transiciones (estado, acción) -> siguiente observación, combinando transiciones expertas con transiciones alternativas generadas por el propio Llama-3.2-3B-Instruct sin memoria; se completó una época (4.728 de 4.728 pasos). La etapa 2 (`IL.500.5248`) parte de los pesos anteriores y entrena con 15.678 filas expertas de `osunlp/early-experience` (webshop/expert_sft.jsonl); el checkpoint publicado es el paso 500 de 5.248, es decir, 0,13 épocas. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva en el formato de instrucciones de Llama 3.2.
- Predicción de transiciones de entorno: dado un estado y una acción, genera la siguiente observación (capacidad entrenada en la etapa 1).
- Ejecución de políticas de agente para la tarea WebShop: selección de acciones de compra en un entorno simulado de 1.000 productos.
- Razonamiento multi-paso limitado: la evaluación usa 15 pasos por episodio, aunque no hay evidencia de capacidades de planificación general.
- Soporte de tool calling / function calling: no disponible de forma específica; el modelo hereda el formato de Llama 3.2 Instruct, pero no se documenta ni evalúa.
- Capacidades multilingües: no documentadas; la única evaluación es en inglés sobre WebShop.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en agentes de decisión secuencial: el modelo sirve como punto de comparación reproducible en experimentos sobre modelos del mundo y experiencia imaginada en WebShop, dado que la ficha documenta hashes de dataset, commit de git y configuración exacta.
- Reproducción de experimentos de la rama `repro/srreal`: permite replicar los resultados del paso 500 y contrastarlos con checkpoints posteriores del mismo schedule.
- Evaluación de políticas de compra simulada: se puede desplegar en el simulador WebShop con 1.000 productos y objetivos sintéticos para medir tasa de éxito y puntuación con 15 pasos y temperatura 0,4.
- Estudio de ajuste fino completo en modelos de 3B: sirve como referencia de hiperparámetros (lr 1e-5, bf16, paged AdamW 8-bit, contexto 4.096) para fine-tuning de Llama 3.2 3B en tareas de agente.
- Generación de transiciones sintéticas: la etapa de world model puede emplearse para producir observaciones alternativas a partir de pares (estado, acción) en dominios de comercio electrónico simulado.
- Base para ablaciones de memoria: al haberse entrenado con transiciones generadas sin memoria (`MEMOSIM_MEMORY=none`), es un punto de partida para comparar variantes con memoria en el mismo pipeline.
- Prototipado de bajo coste en una sola GPU: con 3,6B parámetros y pesos en bf16 de 7,2 GB, cabe en GPUs de consumo para experimentos de investigación, no para servicio a usuarios finales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 17,2 | 256 episodios, seeds 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuacion | 35,5 | Misma configuracion |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No hay comparación con el modelo base ni con checkpoints posteriores en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más overhead de KV cache; con contexto de 4.096 tokens se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas, habría que generarlas).
- GPU recomendadas: A100 40GB, H100, L40S para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16; en GPUs de 8 GB requeriría cuantización a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión); no se documenta compatibilidad específica con ninguno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6B | 4.096 | exito 17,2 / score 35,5 | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6B | 128K (nativo) | no evaluado en la ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Llama-3.2-1B-Instruct | 1,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Otros fine-tunes de WebShop sobre Llama 3.2 3B | no disponible | no disponible | no disponible | variable | no disponible |

La comparación directa con el modelo base no es posible porque la ficha no reporta el rendimiento de `Llama-3.2-3B-Instruct` sin ajuste en WebShop. Tampoco se identifican en la información proporcionada otros checkpoints comparables de la misma serie de experimentos.

## Limitaciones y advertencias

- Checkpoint intermedio: el paso 500 de 5.248 corresponde a 0,13 épocas de la etapa 2; el modelo no ha completado el entrenamiento y su rendimiento probablemente mejore en pasos posteriores.
- Rendimiento bajo en la tarea objetivo: 17,2 de tasa de éxito en WebShop indica que la política aprendida es débil y no apta para uso real en comercio electrónico.
- Sesgos: hereda los sesgos de Llama 3.2 Instruct; no se documenta ningún análisis de sesgo tras el ajuste.
- Riesgo de alucinación: alto en generación libre; el modelo está especializado en transiciones de entorno y puede producir observaciones plausibles pero incorrectas fuera del dominio WebShop.
- Contexto limitado a 4.096 tokens durante el entrenamiento, muy inferior a los 128K nativos de Llama 3.2; el comportamiento más allá de esa longitud no está garantizado.
- Idiomas: solo se ha evaluado en inglés sobre WebShop; el soporte multilingüe no está verificado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos antes de cualquier despliegue comercial.
- Trazabilidad: el estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este checkpoint.
- Uso previsto: artefacto de investigación; no se recomienda su despliegue en producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: `repro/srreal` en el repositorio anterior
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de referencia: `osunlp/early-experience` (webshop/expert_sft.jsonl)
