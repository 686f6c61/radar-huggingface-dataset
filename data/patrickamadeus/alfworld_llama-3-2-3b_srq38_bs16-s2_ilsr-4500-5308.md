# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4500.5308

## Resumen

El modelo `patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4500.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario patrickamadeus. Se trata de un checkpoint intermedio extraído en el paso 4.500 de un total de 5.308 pasos de entrenamiento, perteneciente a una ejecución experimental denominada `srralfq38_s2` (rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto) y a alguna variante de aprendizaje por refuerzo o preferencias (las siglas ILSR podrían corresponder a una combinación de imitation learning y self-reward, aunque no se confirma en la información disponible).

Al derivar de Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta con 3.606.752.256 parámetros y una ventana de contexto de 128.000 tokens (según las especificaciones del modelo base). El modelo se distribuye únicamente en formato safetensors, con un tamaño de repositorio de 7,2 GB, y no incluye el estado del optimizador (se mantiene en la máquina de entrenamiento). La carpeta `resume/` contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git.

La relevancia de este modelo es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva más allá de la información de entrenamiento, y sin datos publicados sobre benchmarks, idiomas o capacidades específicas. Su interés principal radica en ser un ejemplo reproducible de un pipeline de ajuste fino sobre Llama-3.2-3B-Instruct para tareas de agentes, más que en su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (heredados del modelo base, pero no confirmados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `meta-llama/Llama-3.2-3B-Instruct`, por lo que su arquitectura subyacente es la de Llama-3.2-3B: un transformer decoder-only denso con 3.606.752.256 parámetros, atención con RoPE y ventana de contexto de 128.000 tokens en el modelo base. No se introduce ninguna modificación arquitectónica conocida; el cambio respecto al base es exclusivamente en los pesos tras el ajuste fino.

El entrenamiento se realizó durante 5.308 pasos, de los cuales este checkpoint corresponde al paso 4.500 (aproximadamente el 84,8 % del schedule). La ejecución se identifica como `srralfq38_s2`, brazo `SRreal`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo incluye referencias a ALFWorld (entorno de agentes textuales), a un tamaño de batch de 16 (`bs16`) y a la variante `ILSR`, lo que sugiere un entrenamiento con datos de interacción en entornos de agentes y posiblemente una combinación de imitation learning y self-reward. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. La carpeta `resume/` del repositorio contiene la configuración exacta, hashes del dataset y el commit de git, pero estos detalles no se reproducen en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional: heredadas del modelo base Llama-3.2-3B-Instruct, aunque no se documentan evaluaciones específicas tras el fine-tune.
- Capacidad potencial para tareas de agentes en entornos textuales (ALFWorld), dado el nombre del modelo y el pipeline de entrenamiento, pero no confirmada en la model card.
- Soporte de tool calling / function calling: no documentado para este checkpoint; el modelo base Llama-3.2-3B-Instruct lo soporta, pero no se verifica que el fine-tune lo preserve.
- Soporte de agentes y razonamiento multi-paso: plausible por el contexto de entrenamiento (ALFWorld), pero sin documentación ni ejemplos.
- Capacidades multilingües: no documentadas; se heredarían del modelo base, pero no se confirman.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo para agentes: el checkpoint puede utilizarse como punto de partida o de comparación en experimentos de entrenamiento de agentes en entornos textuales como ALFWorld, dado que se distribuye con la configuración de entrenamiento en `resume/`.
- Reproducibilidad de experimentos: al incluir hashes del dataset y el commit de git, permite reproducir el pipeline de ajuste fino y validar resultados intermedios del schedule de entrenamiento.
- Evaluación de checkpoints intermedios: al ser el paso 4.500 de 5.308, es útil para estudiar la evolución del rendimiento durante el entrenamiento y comparar con el checkpoint final.
- Generación de texto en tareas de dominio específico (si el dataset de entrenamiento lo justifica): podría emplearse para generar trayectorias de acciones en entornos simulados, aunque no hay evidencia publicada de su calidad.
- Base para nuevos fine-tunes: al partir de Llama-3.2-3B-Instruct, puede servir como inicialización para experimentos posteriores en agentes o razonamiento multi-paso.
- Docencia y experimentación con modelos pequeños: su tamaño (3,6 B parámetros) permite ejecutarlo en GPUs de consumo con cuantización, lo que facilita la experimentación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,6-4 GB para pesos; en 4 bits, aproximadamente 1,8-2,5 GB, aunque no se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con contexto moderado; RTX 4060 Ti (16 GB) o RTX 4070 (12 GB) para cuantización 8 bits.
- ¿Cabe en GPU de consumo? Sí, en FP16 cabe en GPUs con 12 GB o más (con contexto limitado); en cuantización 4/8 bits cabe en GPUs con 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida), Ollama (requiere conversión), Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la implementación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4500.5308 | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | llama3.2 | Hugging Face (ampliamente disponible) | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar, licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Alternativa de tamaño similar, licencia permisiva |

No se dispone de datos de rendimiento comparativo para el modelo evaluado, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigación sin documentación de capacidades, idiomas o rendimiento; no apto para producción sin evaluación previa.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- No se han publicado benchmarks ni evaluaciones cualitativas; se desconoce si el fine-tune degrada capacidades del modelo base (por ejemplo, tool calling o multilingüismo).
- Riesgo de alucinación inherente a los modelos de 3 B parámetros, potencialmente agravado por el ajuste fino en un dominio específico (ALFWorld).
- Licencia llama3.2: permite uso comercial bajo las condiciones de la licencia de Meta, pero requiere revisar los términos de la licencia Llama 3.2 (incluye restricciones de uso aceptable y obligaciones de atribución).
- El checkpoint es intermedio (paso 4.500 de 5.308), no el final del entrenamiento; su rendimiento puede ser inferior al del checkpoint final.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este repositorio sin la configuración adicional de `resume/`.
- Idiomas no confirmados; aunque el modelo base es multilingüe, el fine-tune podría haber reducido el soporte en idiomas distintos del inglés si el dataset era monolingüe.
- Sin garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4500.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
