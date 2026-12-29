# vukien2301/Qwen2.5-14B-Instruct-twinpath-14b8b-merge-teacher_pos

## Resumen

Qwen2.5-14B-Instruct-twinpath-14b8b-merge-teacher_pos es un adaptador LoRA de rango 64 publicado por el usuario vukien2301 sobre el modelo base Qwen/Qwen2.5-14B-Instruct. Forma parte de una ejecución experimental llamada TwinPath (run 14b8b-merge, semilla 0), en la que el modelo Qwen2.5-14B-Instruct actúa como profesor y un Llama-3.1-8B destilado como alumno. El checkpoint recogido aquí es el estado del profesor tras una fase de optimización de preferencias (DPO) sobre el conjunto HuggingFaceH4/ultrafeedback_binarized.

El artefacto es relevante no como modelo autónomo, sino como pieza de investigación en destilación de conocimiento entre tokenizadores distintos (cross-tokenizer). Permite reproducir o inspeccionar el estado intermedio del profesor en la tubería de destilación, con un tamaño de repositorio de 1,1 GB que corresponde únicamente a los pesos del adaptador. La model card indica explícitamente que el uso está sujeto a la licencia de Qwen/Qwen2.5-14B-Instruct.

El modelo base subyacente, Qwen2.5-14B-Instruct, tiene una longitud de contexto de 131.072 tokens y fue desarrollado por Alibaba Qwen. Este adaptador concreto no publica datos propios de benchmarks, idiomas ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-14B-Instruct) con adaptador LoRA de rango 64 |
| Parametros totales | 14B en el modelo base; tamaño del adaptador no disponible (repo de 1,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base (no validado específicamente para el adaptador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | sujeta a la licencia de Qwen/Qwen2.5-14B-Instruct (no se indica licencia propia) |
| Formato de pesos | safetensors (adaptador PEFT; requiere cargar el base Qwen2.5-14B-Instruct revisión cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 acoplado a Qwen/Qwen2.5-14B-Instruct (revisión cf98f3b3bbb4). El modelo base es un transformer decoder-only de 14.000 millones de parámetros con soporte de ventana de contexto de 131.072 tokens según la documentación de Qwen. El adaptador se ha entrenado con PEFT y se carga mediante PeftModel.from_pretrained sobre el modelo base en bfloat16.

El entrenamiento pertenece a una ejecución TwinPath que conecta un profesor Qwen2.5-14B-Instruct con un alumno Llama-3.1-8B (revisión del alumno: xsample/Llama-3.1-MIG-Tulu-3-8B-SFT, 0deaf1b0b334). Las etiquetas del repositorio indican destilación de conocimiento adversa a tokenizadores distintos entre ambos modelos (cross-tokenizer), optimización de preferencias y uso del conjunto HuggingFaceH4/ultrafeedback_binarized para los prompts de preferencia. Este checkpoint corresponde al profesor después de DPO (denominado teacher_dpo en el informe). No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset de destilación ni detalles sobre la función de pérdida, aunque el repositorio incluye un archivo training.json con los ajustes y la pérdida de cada actualización.

## Capacidades

- Generación de texto en el modelo base Qwen2.5-14B-Instruct; las capacidades del adaptador concreto no están evaluadas.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, sin evaluación específica publicada para este adaptador.
- Generación de código: no evaluada en este artefacto.
- Tool calling / function calling: disponible en el modelo base Qwen2.5-14B-Instruct; no validado tras el adaptador.
- Soporte de agentes y razonamiento multi-paso: no validado.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Rol experimental en destilación: alineación de preferencias del profesor para transferir señal a un alumno Llama-3.1-8B con distinto tokenizador.

## Casos de uso

- Investigación en destilación de conocimiento cross-tokenizer: usar este checkpoint como estado del profesor tras DPO en la tubería TwinPath para estudiar cómo la alineación de preferencias afecta a la transferencia a un alumno Llama-3.1-8B.
- Reproducción de experimentos de optimización de preferencias: cargar el adaptador sobre Qwen/Qwen2.5-14B-Instruct revisión cf98f3b3bbb4 y verificar las pérdidas registradas en training.json frente a la configuración original.
- Análisis de la fase DPO en un pipeline de alineación: comparar las salidas de teacher_pos con el modelo base sin adaptador sobre prompts de UltraFeedback para medir el efecto del DPO en el profesor.
- Estudio de viabilidad de destilación entre arquitecturas de tokenizadores distintos: usar el checkpoint como referencia para determinar el coste de alinear profesor y alumno con tokenizadores incompatibles.
- Baseline experimental para trabajos sobre preferencias sintéticas: dado que utiliza prompts de HuggingFaceH4/ultrafeedback_binarized, sirve como punto de comparación en experimentos con preferencias generadas.
- Referencia para depuración de pipelines PEFT: los archivos del adaptador permiten validar la carga, mezcla de pesos y conversión a formatos de inferencia en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade poca sobrecarga, pero requiere cargar el modelo base Qwen2.5-14B-Instruct (14B parámetros). En bfloat16/fp16 serían necesarios aproximadamente 28-30 GB de VRAM solo para pesos; con cuantización de 4 bits en el base, en torno a 8-10 GB, sujeta a que el adaptador sea compatible con el esquema de cuantización.
- GPU recomendadas: para bfloat16 completo, A100 40/80 GB, H100 80 GB, L40S 48 GB o una RTX 4090/3090 con 24 GB en configuraciones cuantizadas agresivamente o con offloading.
- Cabe en GPU de consumo (RTX 4090/3090, 24 GB) únicamente con cuantización del modelo base (por ejemplo, 4 bits) o descarga parcial de capas a CPU; no se publican configuraciones probadas para este adaptador.
- Opciones de despliegue: el repositorio usa PEFT con transformers (PeftModel.from_pretrained). No se ha probado ni documentado su integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo base y del hardware, no de este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evidencia de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (twinpath-14b8b-merge-teacher_pos) | Base 14B más LoRA rango 64 | 131.072 tokens en base (no evaluado) | Sin benchmarks publicados | Sujeta a la licencia de Qwen2.5-14B-Instruct | Repo HF PEFT, 0 descargas, 8 likes |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14B | 131.072 tokens | Publicados en la model card de Qwen (no detallados aquí) | Licencia Qwen | Ampliamente disponible |
| Qwen2.5-7B-Instruct | 7B | 131.072 tokens | Publicados por Qwen | Licencia Qwen | Ampliamente disponible |
| Llama-3.1-8B (alumno del experimento) | 8B | 131.072 tokens | Publicados por Meta | Licencia Llama 3.1 Community | Ampliamente disponible |

Nota: la comparación es de referencia estructural; no existe evidencia de que este adaptador supere o iguale al modelo base en ninguna tarea.

## Limitaciones y advertencias

- Al ser un adaptador LoRA, no puede usarse sin cargar el modelo base Qwen/Qwen2.5-14B-Instruct en la revisión exacta cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8; el adaptador no define idiomas, licencia propia ni evaluación.
- El repositorio declara 0 descargas y solo 8 likes en el momento de la consulta: no hay validación externa de la calidad del checkpoint.
- El uso está sujeto a la licencia de Qwen/Qwen2.5-14B-Instruct; no se indica una licencia adicional para el adaptador. Es necesario revisar los términos del modelo base para uso comercial.
- No hay datos de benchmarks, sesgos ni evaluación de seguridad específicos para este adaptador; no debe asumirse que las salidas tras el DPO mantengan las propiedades del base sin verificación.
- Riesgo de alucinación: inherente al modelo base y potencialmente alterado por el DPO; sin evaluación publicada.
- No se especifican cuantizaciones compatibles ni integraciones con motores de inferencia; el uso en producción requiere validación adicional.
- Puede estar asociado a un trabajo de investigación no revisado por pares sobre destilación cross-tokenizer; el archivo training.json es la única fuente de información sobre el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vukien2301/Qwen2.5-14B-Instruct-twinpath-14b8b-merge-teacher_pos
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Modelo alumno del experimento: https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Revisiones: base https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/tree/cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8 ; alumno https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT/tree/0deaf1b0b334
- No se han encontrado en la información disponible enlaces a papers, demos o repositorios adicionales del autor.
