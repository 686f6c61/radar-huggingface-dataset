# VladShash/ape-with-real-hints-full-sft

## Resumen

`ape-with-real-hints-full-sft` es un ajuste fino (fine-tuning) completo del modelo base `VladShash/ape-with-real-hints-warm-start`, publicado por el usuario VladShash en Hugging Face. Se trata de un modelo de generación de texto de 4.022 millones de parámetros (aproximadamente 4B) construido sobre la familia Qwen3, según indican las etiquetas del repositorio. El entrenamiento se realizó con Llama Factory en modo full fine-tuning (no LoRA) sobre un dataset de SFT (supervised fine-tuning) no documentado en la model card.

La relevancia de este modelo es limitada y su naturaleza es experimental: el repositorio no incluye descripción del modelo, datos de entrenamiento, casos de uso previstos ni resultados de evaluación. La model card es la generada automáticamente por el Trainer de Hugging Face y contiene múltiples secciones marcadas como "More information needed". No se han publicado benchmarks y el modelo registra cero descargas y cero likes en el momento de redactar esta ficha.

Por tanto, esta ficha debe interpretarse como una descripción técnica de lo que se puede verificar a partir de los metadatos y del proceso de entrenamiento declarado, no como una evaluación de capacidades reales. Cualquier uso en producción requeriría una evaluación independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no especificada; hereda presumiblemente las restricciones del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (full SFT) del checkpoint `VladShash/ape-with-real-hints-warm-start`, que a su vez parece ser un warm start sobre un modelo de la familia Qwen3. Los tags del repositorio confirman la arquitectura Qwen3 y el pipeline de text-generation, pero no se detalla la configuración exacta (número de capas, dimensiones ocultas, cabezas de atención, tipo de atención o uso de atención lineal). El tamaño de 4,02B parámetros es coherente con un modelo denso de escala ~4B, aunque no se puede confirmar la variante exacta.

El entrenamiento se realizó con Llama Factory en 8 dispositivos (multi-GPU), con un batch total de 8, learning rate de 1e-5, scheduler coseno con warmup del 5%, optimizador AdamW fused y 2 épocas completas. No se especifica el número de tokens de entrenamiento, la composición del dataset SFT, ni si hubo etapas de RLHF o DPO posteriores. Las versiones de framework declaradas son Transformers 4.57.6, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.22.2.

## Capacidades

- Generación de texto conversacional: el tag `conversational` sugiere un ajuste orientado a diálogo multi-turno, aunque no se detalla el formato de plantilla utilizado.
- Razonamiento y generación de código: capacidades heredadas presumiblemente del modelo base Qwen3, no verificadas en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la documentación; dependería del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; los idiomas no están declarados en el repositorio.
- Modo thinking: no documentado en la model card; si el modelo base lo soporta, no se confirma su preservación tras el fine-tuning.
- Visión y audio: no disponibles (pipeline text-generation únicamente).

## Casos de uso

Dado que no hay documentación de capacidades ni evaluación, los casos de uso son hipotéticos y requieren validación previa:

- Investigación sobre fine-tuning completo: el modelo sirve como referencia para estudiar el efecto de un SFT completo sobre un warm start en la familia Qwen3, comparando con la variante LoRA o con el checkpoint base.
- Experimentos de alineación conversacional: si el dataset SFT está orientado a diálogo, puede usarse para analizar cómo un ajuste completo modifica el comportamiento conversacional frente al warm start.
- Reproducción de pipelines con Llama Factory: los hiperparámetros declarados permiten replicar el entrenamiento en entornos multi-GPU con 8 dispositivos.
- Base para evaluaciones comparativas internas: útil como punto de partida para medir degradación o mejora respecto al modelo base en tareas concretas del dominio de entrenamiento.
- Prototipado de asistentes conversacionales en entornos controlados: solo tras una evaluación de calidad y seguridad, dado que no hay benchmarks publicados.
- Estudio de licencias y trazabilidad: al declarar licencia "other" y depender de un modelo base, puede emplearse para analizar cadenas de licencias en modelos derivados.

## Benchmarks y rendimiento

El model-index del repositorio declara una entrada con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 10-14 GB según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB para pesos (requiere convertir los safetensors a GGUF o AWQ/GPTQ, no publicado).
- GPU recomendadas: A100 40GB o H100 para entrenamiento o inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (el tag `text-generation-inference` y `endpoints_compatible` lo indican), llama.cpp/Ollama solo tras conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Benchmarks públicos |
|---|---|---|---|---|---|
| ape-with-real-hints-full-sft | ~4B | no disponible | other | Hugging Face (0 descargas) | ninguno |
| Qwen3 (variante ~4B) | ~4B | no disponible en esta ficha | Apache 2.0 (según variante) | Hugging Face, muy extendido | sí, publicados por el autor original |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente adoptado | sí |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face, ampliamente adoptado | sí |

La comparación es estructural: este checkpoint no publica evaluación, por lo que no puede compararse en rendimiento con las alternativas. La ventaja de los modelos citados es la documentación, los benchmarks y una licencia clara para uso comercial.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe el dataset SFT, los idiomas, el contexto ni los usos previstos.
- Sin benchmarks ni evaluación: no hay evidencia de calidad, por lo que no debería usarse en producción sin una evaluación propia.
- Licencia "other" sin texto: no se especifican los términos de uso comercial; además, la licencia del modelo base Qwen3 (Apache 2.0 en la mayoría de variantes) condiciona la distribución del derivado.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala y no mitigado de forma documentada.
- Sesgos: no evaluados; el dataset SFT es desconocido y podría introducir sesgos específicos del dominio de entrenamiento.
- Idiomas: no declarados; no se garantiza un rendimiento multilingüe correcto.
- Contexto: la longitud máxima no está documentada, lo que impide planificar despliegues con ventanas largas.
- Madurez: cero descargas y cero likes, creado en diciembre de 2026, sin señales de mantenimiento.
- Trazabilidad del entrenamiento: no se indica el número de tokens ni la composición del dataset, lo que impide reproducir o auditar el ajuste.

## Enlaces

- Repositorio del modelo: https://huggingface.co/VladShash/ape-with-real-hints-full-sft
- Modelo base (warm start): https://huggingface.co/VladShash/ape-with-real-hints-warm-start
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Familia Qwen3 (referencia del modelo base): https://huggingface.co/Qwen
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la búsqueda web realizada.
