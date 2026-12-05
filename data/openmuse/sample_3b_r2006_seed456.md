# openmuse/sample_3B_r2006_seed456

## Resumen

`openmuse/sample_3B_r2006_seed456` es un ajuste fino completo (full fine-tuning) del modelo `meta-llama/Llama-3.2-3B` de Meta, publicado por el usuario `openmuse` en Hugging Face. El entrenamiento se realizó con LLaMA-Factory sobre un conjunto de datos denominado `sample_r2006`, del que la model card no ofrece ninguna descripción, composición ni procedencia. El modelo conserva la arquitectura y el tokenizador del modelo base, por lo que hereda sus 3.606.752.256 parámetros y su ventana de contexto.

Se trata de un artefacto de experimentación más que de un modelo listo para producción: la model card está generada automáticamente por el `Trainer` de Transformers, carece de sección de usos previstos, de descripción del dataset y de evaluación cualitativa, y no declara ningún resultado en el `model-index`. La pérdida de validación se mantiene prácticamente plana a lo largo de las cinco evaluaciones registradas (entre 1,0426 y 1,0458), lo que sugiere que el ajuste no aporta una mejora medible sobre el modelo base en el conjunto de validación empleado.

Su relevancia actual es limitada y de carácter metodológico: sirve como ejemplo reproducible de un pipeline de fine-tuning completo con LLaMA-Factory (semilla 456, cuatro GPU, 250 pasos, 1.044.942.252 tokens de entrada vistos) y como punto de partida para quien quiera replicar o auditar un ajuste sobre Llama 3.2 3B. No debe confundirse con un modelo instructivo pulido ni con un modelo evaluado en benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos safetensors admiten cuantización posterior a GGUF/AWQ/GPTQ, pero el autor no la declara) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (`license: llama3.2`) |
| Formato de pesos | safetensors (repo de 7,2 GB, pesos en precisión completa) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los pesos de Llama 3.2 3B, un transformer decoder-only denso con atención causal estándar. No se introducen cambios arquitectónicos: no hay mezcla de expertos, ni capas SSM, ni atención lineal, ni decodificación especulativa propia. El tokenizador es el de Llama 3.2 (Tokenizer 0.21.1), y el entrenamiento se ejecutó con Transformers 4.51.0 y PyTorch 2.7.1+cu128 sobre cuatro GPU con `distributed_type: multi-GPU`.

Los hiperparámetros registrados son: tasa de aprendizaje 2e-05 con scheduler lineal, optimizador AdamW (`betas=(0.9, 0.999)`, `epsilon=1e-08`), tamaño de lote efectivo de 512 (lote por dispositivo 1 × acumulación de gradiente 128 × 4 dispositivos), 250 pasos de entrenamiento y semilla 456. En total se procesaron 1.044.942.252 tokens de entrada, lo que equivale a aproximadamente 1,28 épocas sobre el dataset `sample_r2006`. La pérdida de entrenamiento descendió de 1,8452 (paso 50) a 1,8114 (paso 250), mientras que la pérdida de validación se movió entre 1,0426 y 1,0458 sin tendencia clara de mejora. No se documenta ninguna fase de RLHF, DPO o ajuste por preferencias, ni la composición del dataset de entrenamiento.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational` y fue ajustado sobre un dataset de muestras, por lo que puede producir respuestas en formato de diálogo, aunque sin garantías de calidad instructiva.
- Generación de texto general: conserva la capacidad base de Llama 3.2 3B para completar texto, resumir y responder preguntas.
- Razonamiento y matemáticas: capacidad heredada del modelo base, no evaluada ni reforzada específicamente en este ajuste.
- Generación de código: capacidad heredada del modelo base; no hay evidencia de que el ajuste la haya mejorado o degradado.
- Tool calling / function calling: no documentado por el autor; el modelo base Llama 3.2 3B incluye soporte de llamadas a herramientas, pero este ajuste no lo declara ni lo valida.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Replicación de experimentos de fine-tuning: sirve como referencia reproducible de un pipeline LLaMA-Factory con semilla fija, cuatro GPU y 250 pasos, útil para comparar configuraciones de entrenamiento o estudiar el efecto de la acumulación de gradiente en modelos de 3B.
- Auditoría de ajustes sobre Llama 3.2 3B: investigadores que necesiten inspeccionar cómo se comporta un full fine-tuning con pérdida de validación plana pueden usar este checkpoint como caso de estudio de sobreajuste mínimo o de dataset poco informativo.
- Base para un ajuste instructivo posterior: al conservar la arquitectura y el tokenizador originales, puede servir como punto de partida para un SFT adicional con datos conversacionales de calidad, aunque no hay evidencia de que aporte ventaja sobre el modelo base.
- Generación de texto en entornos de prueba: para prototipos internos donde se requiera un modelo de 3B con licencia Llama 3.2 y no se dependa de benchmarks, puede desplegarse con vLLM o TGI para validar pipelines de inferencia.
- Docencia y formación: como ejemplo didáctico de model card autogenerada y de los riesgos de publicar checkpoints sin documentación de datos ni evaluación.
- Comparación de semillas y datasets: el nombre (`seed456`, `r2006`) sugiere que forma parte de una familia de ejecuciones; puede usarse para comparar variabilidad entre semillas sobre el mismo dataset `sample_r2006`.

## Benchmarks y rendimiento

El `model-index` de la model card declara una lista de resultados vacía (`results: []`). El autor no publica MMLU, HumanEval, GSM8K ni ninguna otra métrica estándar.

| Metrica | Valor |
|---|---|
| Resultados en model-index | Ninguno (lista vacía) |
| Pérdida de validación final | 1,0458 (paso 250) |
| Pérdida de validación mínima registrada | 1,0426 (paso 50) |
| Pérdida de entrenamiento final | 1,8114 (paso 250) |
| Tokens de entrada vistos | 1.044.942.252 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones a partir del número de parámetros, no declaradas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia con contexto largo; L40S o A10G para servir en producción.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en fp16 sin problema para contextos moderados; en RTX 4060 Ti 16 GB o RTX 4070 Ti Super 16 GB entra en fp16 con contexto limitado, y en 8 bits o 4 bits en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM y TGI (el modelo está etiquetado `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama tras conversión a GGUF, y Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| openmuse/sample_3B_r2006_seed456 | 3,6B | No disponible | Llama 3.2 Community | Hugging Face, 135 descargas | Fine-tuning sin evaluación ni documentación de datos |
| meta-llama/Llama-3.2-3B | 3,2B | 128K (según model card oficial de Meta) | Llama 3.2 Community | Hugging Face, ampliamente adoptado | Modelo base oficial, con evaluación publicada por Meta |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (según model card oficial de Meta) | Llama 3.2 Community | Hugging Face, ampliamente adoptado | Variante instructiva con RLHF, lista para uso conversacional |
| Qwen2.5-3B | 3,1B | 32K (versión base) | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva con benchmarks publicados |

La comparación directa con el modelo base es la más relevante: este checkpoint no declara mejoras medibles sobre Llama 3.2 3B y carece de la documentación y evaluación que sí acompañan al modelo oficial. Frente a Qwen2.5-3B, la diferencia principal es la licencia (Llama 3.2 Community frente a Apache 2.0) y la ausencia de benchmarks en este ajuste.

## Limitaciones y advertencias

- Dataset no documentado: se desconoce la composición, procedencia y licencia de `sample_r2006`, lo que impide evaluar sesgos, contaminación o cumplimiento legal del ajuste.
- Sin evaluación: no hay benchmarks, ni evaluación cualitativa, ni análisis de regresiones frente al modelo base.
- Pérdida de validación plana: los valores entre 1,0426 y 1,0458 sugieren que el ajuste no mejora de forma apreciable la modelización del conjunto de validación; el checkpoint podría estar infrautilizado o el dataset ser poco informativo.
- Riesgo de alucinación: heredado de Llama 3.2 3B y no mitigado por el ajuste; sin RLHF ni DPO, no hay alineación adicional.
- Sesgos: no evaluados; el modelo base presenta sesgos conocidos de género, etnia y geografía que este ajuste no corrige.
- Idiomas: no declarados; el modelo base soporta principalmente inglés y un conjunto limitado de idiomas, con rendimiento inferior en castellano.
- Licencia Llama 3.2 Community: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", umbral de 700 millones de usuarios activos mensuales para licencia adicional); no es una licencia de código abierto permisiva.
- Model card autogenerada: el autor no ha revisado ni completado la documentación; no hay información sobre usos previstos ni limitaciones declaradas.
- Contexto: la longitud de contexto no se especifica en la información proporcionada; debe verificarse contra la configuración del tokenizador y del modelo base antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmuse/sample_3B_r2006_seed456
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de uso aceptable de Llama: https://www.llama.com/llama3_2/use-policy/
