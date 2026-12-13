# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4500.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. Se trata de un checkpoint intermedio de un proceso de entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes textuales con instrucciones en lenguaje natural), dentro de un experimento de investigación sobre "imagined experience" (experiencia imaginada) que el autor mantiene en el repositorio `github.com/patrickamadeus/imagined-experience`.

El artefacto publicado son únicamente los pesos del paso 4.500 de un total de 5.234 pasos de entrenamiento (run `NR_RUN=srralfabnomem`, brazo `IWM`, rama `repro/srreal`). No se publica el estado del optimizador, que permanece en la máquina de entrenamiento; el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git. Esto lo convierte en un checkpoint de reproducibilidad más que en un modelo listo para producción.

Por su naturaleza (checkpoint intermedio, cero descargas, cero likes, sin pipeline declarado ni idiomas especificados), la ficha debe interpretarse como una evaluación de un artefacto de investigación. La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parámetros según safetensors), con licencia Llama 3.2 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (no se declaran en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 4.500 de 5.234 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Run / brazo / rama | srralfabnomem / IWM / repro/srreal |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y tokenizador BPE de Llama 3. No se introducen modificaciones arquitectónicas documentadas en la información disponible; el interés del checkpoint reside en el proceso de ajuste fino, no en cambios estructurales.

El entrenamiento corresponde a un experimento de "imagined experience" (IWM, presumiblemente "imagined world model" o similar) sobre tareas ALFWorld, con un schedule de 5.234 pasos y batch size 16 (indicado en el nombre del modelo como `bs16`). El checkpoint publicado es el paso 4.500, es decir, un estado intermedio y no el final del entrenamiento. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO adicionales sobre el modelo base. El directorio `resume/` del repositorio del autor contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esos datos no están incluidos en la model card.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones multi-turno, propia de la variante Instruct.
- Razonamiento orientado a agentes y entornos textuales, dado el ajuste sobre ALFWorld (tareas de manipulación de objetos en habitaciones simuladas).
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base Llama 3.2 3B Instruct lo soporta, pero no se documenta en la model card.
- Capacidades multilingües: no disponibles; no se declaran idiomas en la información proporcionada.
- Modo "thinking" o etiquetas think: no documentado.
- Visión, audio u otras modalidades: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación en agentes textuales: el checkpoint sirve para reproducir y comparar el efecto de la "experiencia imaginada" (IWM) en tareas ALFWorld, gracias a que el repositorio incluye configuración, hashes y commit de git.
- Reproducibilidad de experimentos: al ser el paso 4.500 de un schedule de 5.234, permite estudiar la curva de aprendizaje y el efecto de continuar el entrenamiento hasta el paso final.
- Evaluación de fine-tunes intermedios: útil para analizar si un checkpoint no final conserva las capacidades del modelo base o si ya ha sufrido degradación por sobreajuste a la tarea.
- Baseline en comparativas de métodos de entrenamiento: puede usarse como referencia frente a otros brazos del mismo experimento (el nombre indica el brazo IWM y la rama `repro/srreal`).
- Generación de trayectorias de agente en entornos simulados: para estudiar la planificación multi-paso en tareas tipo ALFWorld (buscar, coger, colocar objetos).
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint intermedio con metadatos de reproducibilidad (run, brazo, rama, paso).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en fp16 con contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con margen; RTX 4070 Ti / 4080 (16 GB) para fp16 con contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en cuantización de 8 bits; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (requiere conversión a GGUF, no incluida en el repo), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMnomem) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128k tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados por Meta |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 millones aprox. | 128k tokens | llama3.2 | Hugging Face | Alternativa más ligera de la misma familia |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32k tokens (128k en variantes Turbo) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más relevante: este checkpoint añade un ajuste específico para ALFWorld pero no documenta mejoras medibles ni conserva garantías de rendimiento general. Frente a Qwen2.5-3B-Instruct, la diferencia clave es la licencia (Llama 3.2 frente a Apache 2.0) y la ausencia de benchmarks en este fine-tune.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.500 de 5.234, por lo que no representa el estado final del entrenamiento ni necesariamente el mejor.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni en tareas ALFWorld que permita validar su calidad.
- Sin idiomas declarados: no se confirma el soporte multilingüe, aunque el modelo base Llama 3.2 es mayoritariamente inglés.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros, especialmente en razonamiento multi-paso y contextos largos.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste (no especificado).
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable de Meta, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licenciatarios, etc.).
- Artefacto de investigación: cero descargas y cero likes; no hay garantía de mantenimiento ni soporte.
- No incluye estado del optimizador ni cuantizaciones GGUF: para desplegar en llama.cpp u Ollama hay que convertir los pesos.
- El nombre del modelo codifica metadatos del experimento (run, brazo, rama, paso) que no se traducen en documentación adicional en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4500.5234
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (entorno de referencia): https://alfworld.github.io/
