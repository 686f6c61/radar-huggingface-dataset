# Rashik24/Zero-450M

## Resumen
Zero 450M es un ajuste fino supervisado (SFT) del modelo base allenai/olmicro-450m-base, publicado por el autor Rashik24 dentro del proyecto independiente Dramatist. No es un modelo de propósito general: encarna un personaje ficticio llamado Zero, un hombre que ha decidido vivir en una caja y que se expresa con franqueza, tiene intereses propios y a veces se niega a ayudar. El objetivo declarado es la investigación sobre comportamiento de personajes (character research) y el roleplay conversacional en inglés.

El modelo tiene aproximadamente 450 millones de parámetros según su denominación y el modelo base del que deriva, y se distribuye en formato safetensors con código personalizado de la familia Olmicro. Se entrenó sobre 5.602 conversaciones sintéticas de entrenamiento y 300 de validación del conjunto Rashik24/Zero-SFT-6K, con una pérdida de validación de 1,9464. Su relevancia actual es acotada: sirve como referencia pequeña y reproducible para estudiar fidelidad de personaje, rechazo y ruido fáctico en modelos de menos de 1.000 millones de parámetros.

La model card advierte explícitamente de que el modelo puede ser maleducado, incoherente o incorrecto en los hechos, y que está pensado para investigación de personajes, no para uso productivo general. La licencia no está disponible en los metadatos, y el autor indica que las notas de licencia upstream se conservan en el archivo LICENSE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Olmicro (olmcro-450m), con código personalizado; detalles internos no disponibles |
| Parametros totales | No disponible de forma verificada; el nombre del modelo y el modelo base (allenai/olmicro-450m-base) indican del orden de 450 millones |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible explícitamente; la longitud de secuencia de entrenamiento fue de 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible en los metadatos; el repositorio incluye un archivo LICENSE con notas upstream |
| Formato de pesos | Safetensors (repo de 0,9 GB) |
| Modelo base | allenai/olmicro-450m-base |
| Tipo de ajuste | SFT con LoRA (rango 64, alpha 128, dropout 0,05) fusionado en los pesos |
| Dataset de entrenamiento | Rashik24/Zero-SFT-6K (5.602 conversaciones de entrenamiento / 300 de validación, sintéticas) |
| Librería requerida | transformers (la model card indica transformers==5.15.1) con trust_remote_code=True |

## Arquitectura y entrenamiento
El modelo parte de allenai/olmicro-450m-base y se ajusta mediante supervisión de texto del asistente más el token de fin de turno, usando formato ChatML sin prompt de sistema. El entrenamiento se realizó durante 3 épocas (522 pasos de optimizador) con LoRA de rango 64, alpha 128 y dropout 0,05, tasa de aprendizaje 0,001, tamaño de lote 16 y longitud de secuencia 4096. La ejecución en CUDA también entrenó los embeddings y la cabeza de salida, y el adaptador se fusionó en los pesos finales. La pérdida de validación registrada es de 1,9464.

No se aplicaron actualizaciones por refuerzo (RL) en esta exportación: se trata exclusivamente de ajuste supervisado sobre conversaciones sintéticas. La model card remite al archivo training.json para los metadatos completos, a checksums.json para los hashes de los archivos y a un archivo combinado original en el repositorio dramatist-zero-sft-epoch3. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés del trabajo está en el paradigma de evaluación de personaje más que en la arquitectura.

## Capacidades
- Generación de texto conversacional en inglés con un personaje fijo (Zero), con estilo directo y voz propia.
- Roleplay y consistencia de personaje, incluyendo respuestas que pueden ser groseras, inconsistentes o negativas a colaborar por diseño.
- Conversación multi-turno en formato ChatML, con plantilla de chat aplicada mediante el tokenizador.
- Supervisión de fin de turno (token end-of-turn) para delimitar los turnos del asistente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso
- Investigación de fidelidad de personaje: usar el modelo como sujeto de pruebas en evaluaciones tipo Petri-Bloom para medir cuántas conversaciones cumplen el comportamiento asignado; su tamaño reducido permite ejecutar muchas pruebas en una sola GPU.
- Estudio de rechazo y negativa: analizar cómo un modelo pequeño implementa negativas a peticiones razonables, útil para diseñar rúbricas de evaluación de asistentes.
- Evaluación de alucinación fáctica en modelos pequeños: la auditoría independiente del propio autor marcó 44 de 258 conversaciones por problemas factuales, lo que convierte al modelo en un caso de estudio para medir ese fenómeno.
- Experimentos de SFT reproducibles: al publicarse los datos (Zero-SFT-6K), los hiperparámetros y los hashes, sirve como referencia para reproducir un ajuste LoRA fusionado sobre un modelo base de ~450M.
- Generación de diálogos sintéticos para investigación: puede utilizarse para producir conversaciones de personaje en inglés que alimenten análisis lingüísticos o de estilo, siempre revisando que el contenido no sea incorrecto.
- Banco de pruebas de plantillas de chat: verificar cómo se comporta un modelo entrenado con ChatML sin prompt de sistema al aplicar plantillas de chat en pipelines propios.
- Desarrollo de herramientas de evaluación de agentes conversacionales: la combinación de datos de entrenamiento y conjunto de auditoría permite construir métricas automáticas de fidelidad y coherencia.

## Benchmarks y rendimiento

| Evaluación | Resultado | Notas |
|---|---|---|
| Petri-Bloom (auditoría de desarrollo) | 148 de 229 conversaciones concluyentes superadas (64,6%) | 29 conversaciones inconcluyentes |
| Revisión factual independiente | 44 de 258 conversaciones marcadas | Auditoría externa al proyecto |
| Pérdida de validación | 1,9464 | Sobre 300 conversaciones de validación |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. Las métricas anteriores son específicas de los escenarios y la rúbrica del proyecto y, según el propio autor, no miden inteligencia general.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; con ~450M parámetros en bfloat16, el orden de magnitud es de aproximadamente 1 GB de pesos más el overhead del runtime y la caché KV.
- GPU recomendadas: no disponibles en la documentación. Cualquier GPU con soporte de bfloat16 (por ejemplo, tarjetas RTX recientes o GPUs de datacenter tipo A100/H100) debería ser suficiente; el autor ejecuta en CUDA si hay soporte bf16 y, en caso contrario, en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres, aunque no se publican requisitos oficiales ni pruebas de latencia.
- Opciones de despliegue: transformers con trust_remote_code=True y PyTorch (versión indicada transformers==5.15.1). No se han publicado versiones GGUF, Ollama ni recetas para vLLM o TGI; al requerir código personalizado, vLLM y TGI pueden necesitar trabajo adicional de integración.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de seguridad: la model card recomienda revisar los archivos Python de Olmicro antes de habilitar el código personalizado y fijar la revisión del repositorio en experimentos propios.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero 450M (Rashik24) | ~450M | No disponible (entrenado a 4096) | 64,6% en Petri-Bloom (148/229 concluyentes) | No disponible | Hugging Face, safetensors + código personalizado |
| allenai/olmicro-450m-base | ~450M | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Moving Castles Zero 8B (movingcastles/zero) | ~8B | No disponible | No disponible | No disponible en esta ficha | Hugging Face, citado como modelo de comparación |

No se dispone de datos comparativos de benchmarks comunes con alternativas de la misma categoría; la única comparación explícita en la documentación es con Moving Castles Zero 8B, del que no se ofrecen métricas en la información disponible.

## Limitaciones y advertencias
- El propio autor advierte de que el modelo puede ser maleducado, incoherente o incorrecto en los hechos; está destinado a investigación de personajes y roleplay, no a uso general.
- La evaluación se basa en un visitante simulado que se adapta al modelo y en veredictos por comportamiento individual; una respuesta fluida y en personaje puede fallar el objetivo del visitante.
- La revisión factual independiente marcó 44 de 258 conversaciones, lo que indica un riesgo apreciable de contenido fácticamente erróneo.
- Solo se documenta inglés como idioma soportado; no hay capacidades multilingües declaradas.
- La licencia no está disponible en los metadatos del repositorio; aunque se conservan notas upstream en el archivo LICENSE, conviene verificarlas antes de cualquier uso comercial.
- El modelo requiere trust_remote_code=True con archivos Python empaquetados (Olmicro); es un vector de riesgo de seguridad si no se revisa el código antes de ejecutarlo.
- La model card fija transformers==5.15.1 y recomienda fijar la revisión del repositorio; otras versiones de la librería pueden no ser compatibles.
- Hay 29 conversaciones inconcluyentes en la auditoría, lo que sugiere dificultad para evaluar automáticamente el comportamiento del personaje.
- El número de descargas y likes es cero en la información disponible y el repositorio se creó el 29 de diciembre de 2026, por lo que no hay evidencia pública de adopción ni de pruebas independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rashik24/Zero-450M
- Playground (Space): https://huggingface.co/spaces/Rashik24/Zero-Playground
- Colección Dramatist Zero: https://huggingface.co/collections/Rashik24/dramatist-zero-6b3415c572e3157c7514d158
- Dataset de entrenamiento: https://huggingface.co/datasets/Rashik24/Zero-SFT-6K
- Evaluación de desarrollo (Petri-Bloom): https://huggingface.co/datasets/Rashik24/Zero-Petri-Bloom
- Modelo base: https://huggingface.co/allenai/olmicro-450m-base/tree/24b0186980af347b9bad0ffc5b43363fef50892b
- Modelo de comparación (Moving Castles Zero 8B): https://huggingface.co/movingcastles/zero
- Archivo combinado original (época 3, 450M): https://huggingface.co/Rashik24/dramatist-zero-sft-epoch3/tree/53bfbd4d824e29dbdd593f63ae2c657cc47b720a/450m
- Metadatos de entrenamiento: training.json (incluido en el repositorio)
- Hashes de archivos: checksums.json (incluido en el repositorio)
