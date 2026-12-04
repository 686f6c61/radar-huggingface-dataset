# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515

## Resumen

`textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 350 de un entrenamiento planificado de 515 pasos, dentro de un experimento denominado "textcraft" asociado al repositorio `github.com/patrickamadeus/imagined-experience` (rama `repro/srreal`, brazo "IL", run `srrtcilwm`).

El modelo hereda la arquitectura y capacidades base de Llama 3.2 3B Instruct, un transformer decoder-only de 3.606.752.256 parámetros (segun el recuento real de safetensors), pero el autor no documenta en la model card ni el objetivo del ajuste, ni la composición del dataset, ni métricas de evaluación. La información disponible se limita a metadatos de entrenamiento (batch size 32, paso 350 de 515, hashes de dataset en `resume/`).

Su relevancia práctica es limitada: se trata de un artefacto de investigación reproducible, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni pipeline declarado. Es útil principalmente para quien quiera reproducir el experimento o inspeccionar el estado intermedio del entrenamiento, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 soporta 128k tokens, pero el autor no lo confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3. El autor no describe modificaciones arquitectónicas; el fine-tune parte del checkpoint Instruct oficial de Meta. El recuento real de safetensors (3.606.752.256 parámetros) coincide con el tamaño esperado de la familia 3B, incluyendo embeddings.

El entrenamiento se realizó con batch size 32 y un schedule de 515 pasos, de los cuales este checkpoint corresponde al paso 350 (aproximadamente el 68 % del total). El run se identifica como `srrtcilwm`, brazo "IL", rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica que el estado del optimizador no se publica (permanece en la máquina de entrenamiento) y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o cualquier etapa de alineación adicional tras el fine-tune supervisado.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Soporte de instrucciones multi-turno (formato chat de Llama 3.2).
- Capacidad de generación de código y matemáticas básicas, limitada por el tamaño de 3B parámetros del modelo base.
- Soporte de tool calling / function calling heredado del Instruct original (no verificado específicamente en este checkpoint).
- Capacidades multilingües del modelo base (oficialmente 8 idiomas en Llama 3.2), aunque el autor no las documenta para este fine-tune.
- No se documentan capacidades especiales adicionales (thinking mode, visión, audio) introducidas por el ajuste.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite comparar el estado del modelo en el paso 350 frente al modelo base y frente al checkpoint final, útil para estudiar dinámicas de entrenamiento.
- Evaluación de fine-tunes intermedios: investigadores pueden medir cómo evolucionan las capacidades (perplejidad, seguimiento de instrucciones) a lo largo del schedule de 515 pasos.
- Generación de texto asistida en entornos controlados: al derivar de Llama 3.2 3B Instruct, puede usarse para tareas de redacción y resumen en prototipos, siempre que se valide su calidad frente al base.
- Experimentos de alineación y seguridad: sirve como punto de partida para estudiar el efecto de fine-tunes cortos sobre los sesgos y la robustez del modelo original.
- Docencia y formación: ejemplo práctico de publicación de checkpoints intermedios con trazabilidad (hashes, commit, configuración en `resume/`).
- Base para nuevos fine-tunes: el checkpoint puede servir como inicialización para ajustes posteriores en dominios específicos, aunque conviene partir del Instruct oficial si no se busca el efecto del experimento "textcraft".
- No se recomienda su uso en producción sin evaluación previa, dado que no hay benchmarks ni documentación de calidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: unos 4 GB; en 4 bits: unos 2,5-3 GB (estimaciones basadas en el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8k | Gemma | Hugging Face | Alternativa de Google, contexto menor |

## Limitaciones y advertencias

- No hay benchmarks ni evaluación de calidad publicados; se desconoce si el fine-tune mejora o degrada las capacidades del modelo base.
- Es un checkpoint intermedio (paso 350 de 515), por lo que no representa el estado final del entrenamiento.
- Riesgo de alucinación inherente al modelo base Llama 3.2 3B, agravado por la falta de evaluación del ajuste.
- Sesgos potenciales heredados del modelo base y del dataset de fine-tune, que no se documenta.
- Idiomas soportados no confirmados para este checkpoint; el autor no los especifica.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos completos antes de cualquier despliegue.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento desde este punto.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) publicadas; habría que generarlas manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
