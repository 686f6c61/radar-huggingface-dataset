# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6` es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti sobre una base de la familia Qwen 3.5, según indica el identificador del repositorio y la etiqueta de arquitectura `qwen3_5_text`. El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 3,9 GB, lo que sugiere pesos en precisión de 16 bits.

El nombre del checkpoint apunta a un experimento de entrenamiento orientado a GSM8K con una variante lingüística denominada "su" y una configuración de "language medium", con un identificador de ejecución `s01c` y revisión `r6`. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción: no hay model card sustantiva, no se declaran licencia ni idiomas, y no se han publicado resultados de evaluación.

Su relevancia es limitada pero concreta: sirve como referencia para quienes reproducen experimentos de SFT con TRL sobre bases pequeñas de la familia Qwen, y como punto de partida para evaluar cómo se comporta un modelo de menos de 2B parámetros tras un ajuste específico en tareas de razonamiento aritmético. La ausencia de documentación obliga a tratar cualquier uso en producción con extrema cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, etiqueta `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer decoder-only de la familia Qwen 3.5, con 1,88B parámetros. El tag `qwen3_5_text` confirma que se trata de la variante exclusivamente textual de dicha familia, sin componentes multimodales. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni sobre la longitud de contexto nativa del modelo base.

El entrenamiento se realizó mediante SFT con la librería TRL, según los tags `trl` y `sft`. El identificador del repositorio sugiere un experimento sobre GSM8K con una configuración de "language medium" y una revisión `r6`, pero no se han publicado hiperparámetros, composición del dataset, número de tokens de entrenamiento ni si hubo etapas posteriores de preferencia (DPO/RLHF). La model card es la plantilla automática de Hugging Face y no aporta detalles técnicos.

## Capacidades

- Generación de texto conversacional, según el tag `conversational`.
- Razonamiento aritmético y resolución de problemas de matemáticas de primaria, presumiblemente el objetivo del ajuste dado el nombre `gsm8k`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el ajuste en GSM8K implica cierta capacidad de cadena de razonamiento.
- Capacidades multilingües: no disponibles; el sufijo `su` en el nombre no está documentado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de técnicas de SFT: el checkpoint sirve para comparar recetas de ajuste supervisado con TRL sobre una base Qwen 3.5 de 2B, midiendo la ganancia en GSM8K frente al modelo base.
- Reproducción de experimentos académicos: útil para replicar configuraciones de "language medium" en tareas de razonamiento aritmético y contrastar resultados entre revisiones (`r6` frente a otras).
- Prototipado de tutores de matemáticas: un modelo de 1,88B ajustado en GSM8K puede desplegarse en entornos con recursos limitados para generar explicaciones paso a paso de problemas aritméticos sencillos, siempre con validación humana.
- Generación de datos sintéticos: puede emplearse para producir borradores de soluciones a problemas de matemáticas que luego se filtran y revisan antes de incorporarlos a un dataset mayor.
- Investigación sobre currículos de entrenamiento: el identificador `s01c` sugiere una etapa o configuración concreta dentro de una campaña más amplia, lo que permite estudiar el efecto de distintas etapas sobre el rendimiento final.
- Base para ajustes posteriores: al ser un modelo pequeño y con pesos en safetensors, es un punto de partida razonable para experimentos de destilación o de ajuste con DPO en dominios específicos.
- Pruebas de infraestructura de inferencia: su tamaño permite validar pipelines con vLLM, TGI o llama.cpp en una sola GPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 7 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, en torno a 1,1-1,3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para bf16; RTX 4090 o A100/H100 si se busca alto throughput o contextos largos.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más en bf16, y en GPUs de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama (previa conversión a GGUF), y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6 | ~1,88B | no disponible | no disponible | Hugging Face | SFT sobre base Qwen 3.5, sin evaluación publicada |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama | Modelo oficial con evaluación publicada |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | 4.096 tokens | Apache 2.0 | Hugging Face | Especializado en matemáticas, con benchmarks GSM8K/MATH |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña con model card completa |

La comparación es aproximada: el modelo de sanggusti no declara contexto, licencia ni resultados, por lo que no puede contrastarse su rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Model card automática sin información sustantiva: no hay datos sobre dataset, hiperparámetros ni evaluación, lo que impide verificar la calidad del ajuste.
- Licencia no declarada: no puede asumirse uso comercial; la base Qwen 3.5 podría imponer condiciones adicionales que el autor no ha reflejado.
- Idiomas no declarados: el sufijo `su` no está documentado y no se puede confirmar el alcance multilingüe.
- Riesgo de sobreajuste a GSM8K: al ser un ajuste específico, es probable que el rendimiento fuera de ese dominio sea inferior al del modelo base.
- Riesgo de alucinación: inherente a modelos de este tamaño, especialmente en razonamiento matemático de varios pasos sin verificación.
- Contexto desconocido: no se puede planificar su uso en conversaciones largas sin medir experimentalmente la ventana efectiva.
- Sin adopción comunitaria (0 descargas, 0 likes en el momento de la consulta): no hay señales de validación por terceros.
- Fecha de creación futura en los metadatos (2026-12-09): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Repositorio de Qwen (familia base): https://github.com/QwenLM/Qwen
