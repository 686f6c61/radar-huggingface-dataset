# Shrijanagain/Speed-2-1B-SFT

## Resumen

Speed-2-1B-SFT es un ajuste fino supervisado (SFT) del modelo SPEED2-V0-0B7-CPT-SFT-fp8cpt, un transformer de tipo mixture-of-experts (MoE) de arquitectura personalizada desarrollado por el usuario Shrijanagain. El modelo parte de una base preentrenada con 999,4 millones de tokens de continuación de preentrenamiento (CPT) y se ajusta sobre el dataset SPEED-2-COOKER con 964,7 millones de tokens supervisados, empleando LoRA con rango 16 y alpha 32 sobre las capas de atención. Aunque el identificador del repositorio sugiere "1B", los pesos reales en safetensors suman 746,28 millones de parámetros totales.

El modelo se distribuye en formato PEFT con pesos fusionados en fp16, por lo que no requiere cargar el adaptador por separado. La model card está marcada explícitamente como "COMING SOON", lo que indica que la documentación oficial aún no está completa. La licencia es Apache 2.0, lo que facilita su uso comercial con atribución.

Por su tamaño y su naturaleza MoE, el modelo se posiciona en la categoría de modelos pequeños con activación dispersa, orientado a escenarios donde el coste de inferencia y la huella de memoria son críticos. La información pública disponible es escasa: no se detallan composición del dataset, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) personalizada, según tags del repo |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 (longitud de secuencia usada en el SFT) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, con pesos fusionados en fp16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint SPEED2-V0-0B7-CPT-SFT-fp8cpt, descrito por el autor como un MoE personalizado de la familia SPEED2 con 0B7 (aproximadamente 0,7 mil millones de parámetros). El preentrenamiento de continuación (CPT) se realizó sobre 999,4 millones de tokens. El SFT posterior se ejecutó durante 29.100 pasos, cubriendo 964.677.897 tokens supervisados y 465.600 ejemplos, con una longitud de secuencia de 4096, micro-batch de 1 y acumulación de gradiente de 16.

El ajuste empleó LoRA con rango 16, alpha 32 y target en las capas de atención, con una tasa de aprendizaje de 0,0002 y una plantilla de chat basada en etiquetas (template "tags"). Los pesos resultantes se fusionaron en fp16, de modo que el adaptador no es necesario en inferencia. La pérdida de validación reportada es 4,6167 y la perplejidad de validación 101,15. No se especifican detalles sobre la composición del dataset SPEED-2-COOKER, el número de expertos del MoE, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma inferido de la model card; no confirmado oficialmente).
- Razonamiento y respuesta conversacional tras el SFT sobre el dataset SPEED-2-COOKER.
- Soporte de plantilla de chat basada en etiquetas ("template: tags"), lo que implica un formato de prompt estructurado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: con 746 M de parámetros totales y pesos fp16 (aproximadamente 1,5 GB), el modelo puede desplegarse en una sola GPU consumer para experimentar con diálogos multi-turno dentro de la ventana de 4096 tokens.
- Generación de texto en entornos con recursos limitados: su tamaño permite ejecutarlo en portátiles con GPU de 8 GB o incluso en CPU con cuantización posterior, útil para demos y pruebas offline.
- Investigación sobre arquitecturas MoE: sirve como banco de pruebas para estudiar el comportamiento de un MoE pequeño ajustado con LoRA, comparando la pérdida de validación reportada (4,6167) con variantes propias.
- Fine-tuning adicional sobre dominios específicos: al estar bajo Apache 2.0 y publicarse como pesos fusionados en fp16, puede servir de base para nuevos SFT con LoRA en tareas verticales (soporte, clasificación, extracción).
- Generación de texto asistida en pipelines de datos: tareas de resumen, parafraseo o aumento de datos donde el throughput importa más que la calidad de un modelo grande.
- Evaluación comparativa de técnicas de fusión de adaptadores: el repo documenta la fusión LoRA en fp16, lo que lo hace útil para reproducir y comparar metodologías de merge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación (4,6167) y la perplejidad de validación (101,15) sobre el conjunto de validación del SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5 GB solo para pesos, más overhead de activaciones y caché KV para contexto de 4096 tokens (estimación orientativa de 2-3 GB en total).
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8 GB para pesos; en 4 bits, alrededor de 0,4 GB (requiere cuantización posterior, no incluida en el repo).
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; también cabe en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en la mayoría de modelos con 6-8 GB de VRAM.
- Opciones de despliegue: Al ser un modelo PEFT con pesos fusionados en safetensors, puede cargarse con transformers; para servir en producción se puede exportar a GGUF y usar llama.cpp u Ollama, o convertirlo a formatos compatibles con vLLM/TGI (requiere verificar compatibilidad con la arquitectura MoE personalizada, que usa `custom_code`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Speed-2-1B-SFT | 746 M (MoE) | 4096 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B (denso) | 2048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,49 B (denso) | 32768 | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7 B (denso) | 8192 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks para Speed-2-1B-SFT que permitan una comparación cuantitativa de rendimiento con estas alternativas. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card está marcada como "COMING SOON"; la documentación oficial está incompleta y puede cambiar.
- No se especifican los idiomas soportados; se desconoce si el modelo funciona correctamente en castellano.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar su calidad frente a alternativas.
- La perplejidad de validación de 101,15 es relativamente alta y sugiere que la calidad de generación puede ser limitada.
- Riesgo de alucinación: no cuantificado, pero esperable en un modelo de este tamaño y con datos de entrenamiento no documentados.
- Sesgos conocidos: no documentados; al desconocerse la composición del dataset SPEED-2-COOKER, no se pueden evaluar sesgos.
- La arquitectura MoE personalizada con `custom_code` puede requerir `trust_remote_code=True` y no es directamente compatible con todos los motores de inferencia (vLLM, TGI) sin adaptaciones.
- El repo ocupa 546,3 GB, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos finales; conviene revisar qué archivos se descargan.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento por posibles restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrijanagain/Speed-2-1B-SFT
- Modelo base: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt
