# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1194.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1194.2287 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de entrenamiento: concretamente el paso 1.194 de un total de 2.287, correspondiente a la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, con identificador de ejecución NR_RUN=srrswAil y brazo (arm) IL. El nombre del modelo sugiere que el ajuste se ha orientado a la tarea ScienceWorld, un entorno de evaluación de razonamiento científico y ejecución de tareas en texto.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros en formato safetensors y un repositorio de 7,2 GB. No se trata de un modelo nuevo ni de una arquitectura propia, sino de una continuación del entrenamiento del modelo instruct de Meta. Su relevancia es limitada: es un artefacto de investigación reproducible, con cero descargas y cero likes, sin model card descriptiva más allá de la procedencia del checkpoint.

La información publicada es deliberadamente mínima: solo se indica el paso de entrenamiento, el brazo experimental y que los pesos se ofrecen sin el estado del optimizador, conservado en la máquina de entrenamiento. El directorio `resume/` contendría la configuración exacta, los hashes del dataset y el commit de git, pero no se detalla en la información disponible. Cualquier uso en producción requeriría validación adicional, ya que el checkpoint no es final (paso 1.194 de 2.287).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero no se confirma en este checkpoint) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.194 de 2.287 |
| Tamano del repo | 7,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención causal, normalización RMSNorm y las innovaciones propias de la familia Llama 3 (RoPE, GQA en el modelo base, tokenizador de 128k entradas). Este checkpoint no introduce cambios arquitectónicos; es un ajuste fino sobre los pesos instruct originales.

El entrenamiento se realizó con tamaño de batch 32 (bs32), en el brazo IL de la ejecución `srrswAil`, sobre la rama `repro/srreal` del repositorio `imagined-experience`. El nombre del modelo incluye "scienceworld", lo que apunta a un ajuste orientado al benchmark ScienceWorld, aunque no se detalla la composición del dataset, el número de tokens vistos ni si se aplicó RLHF o DPO. El checkpoint corresponde al paso 1.194 de 2.287, por lo que es un estado intermedio y no el resultado final del entrenamiento. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las del modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones en formato conversacional (modelo instruct).
- Razonamiento científico y ejecución de tareas en texto, presumiblemente reforzado por el ajuste sobre ScienceWorld (no verificado en la información disponible).
- Soporte de tool calling / function calling: no confirmado para este checkpoint; el modelo base Llama-3.2-3B-Instruct lo soporta, pero no se documenta aquí.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Capacidades multilingües: no disponibles (no se enumeran idiomas).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación reproducible en entornos ScienceWorld: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 1.194 para estudiar la curva de aprendizaje del brazo IL.
- Evaluación de ajuste fino intermedio: útil para analizar cómo evoluciona el rendimiento de un modelo instruct de 3B a lo largo de un schedule de 2.287 pasos.
- Reproducción de experimentos: junto con el directorio `resume/` (configuración, hashes y commit), sirve para replicar la ejecución `srrswAil` en la rama `repro/srreal`.
- Baseline para comparativas de fine-tuning: al ser un checkpoint intermedio, puede usarse como referencia frente al modelo base y al checkpoint final.
- Prototipado de agentes en tareas de razonamiento científico: el ajuste orientado a ScienceWorld puede ser adecuado para experimentos de ejecución de acciones en texto, siempre con validación previa.
- Docencia y experimentación con modelos de 3B: su tamaño (3,6B parámetros, 7,2 GB en safetensors) permite desplegarlo en hardware modesto para pruebas de inferencia y ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 9-10 GB para contextos cortos).
- En cuantización de 8 bits: en torno a 4 GB de VRAM; en 4 bits, en torno a 2-2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 sin problemas en contextos moderados; RTX 4060 Ti (16 GB) o RTX 4070 (12 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB usando cuantización, y en 16-24 GB en precisión completa.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (requiere conversión a GGUF, no publicada), Transformers con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1194.2287 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

La comparativa se basa en características generales de modelos de tamaño similar; no hay datos de rendimiento publicados para este checkpoint que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.194 de 2.287): no representa el resultado final del entrenamiento y su rendimiento puede ser inferior al del modelo completado.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset, hiperparámetros ni evaluación.
- Riesgo de alucinación: inherente a los modelos de 3B, no mitigado ni evaluado en la información disponible.
- Sesgos conocidos: no documentados; se heredan los del modelo base Llama-3.2-3B-Instruct.
- Idiomas soportados: no especificados; no se garantiza un comportamiento multilingüe más allá del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin conversión manual.
- El estado del optimizador no está incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1194.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
