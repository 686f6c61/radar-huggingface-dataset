# textclf/Qwen3-Coder-Next-TQ-4bit

## Resumen

Qwen3-Coder-Next-TQ-4bit es una cuantización a 4 bits del modelo Qwen3-Coder-Next, un mixture of experts (MoE) orientado a generación de código desarrollado por el equipo Qwen de Alibaba. La cuantización la publica el usuario textclf en Hugging Face empleando la técnica CQ de ThousandML, que no requiere datos de calibración. El modelo base cuenta con 80.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token, y una ventana de contexto de 262.144 tokens.

El objetivo de esta versión es reducir el coste de memoria y de despliegue del modelo original manteniendo la calidad: las capas lineales (incluidos todos los expertos enrutados) se almacenan en CQ 4-bit, mientras que embeddings, normalizaciones, routers y capa de salida permanecen en 16 bits. Además, cualquier matriz cuyo error tras la cuantización supere -22 dB (MSE normalizado) se conserva automáticamente en 16 bits.

Es relevante para desarrolladores que quieran servir un modelo de código de gran escala en infraestructura más modesta, ya que se integra con vLLM mediante un plugin de cuantización y admite fine-tuning con adaptadores GCMP sobre la base congelada en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer, familia Qwen3-Next |
| Parametros totales | 80.000 millones (modelo base); el repo declara 752.270.080 en safetensors por contar los tensores empaquetados en 4 bits |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | CQ 4-bit en capas lineales y expertos enrutados; 16-bit en embeddings, norms, routers y capa de salida; fallback automático a 16-bit por matriz si el error supera -22 dB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado CQ 4-bit), librería transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de la familia Qwen3-Next: 80.000 millones de parámetros totales con enrutamiento que activa aproximadamente 3.000 millones por token, lo que permite un coste de cómputo por token mucho menor que el de un modelo denso del mismo tamaño. La ventana de contexto alcanza los 262.144 tokens, adecuada para repositorios de código extensos y conversaciones multi-turno largas.

Esta publicación no entrena el modelo desde cero: aplica la cuantización CQ de ThousandML sobre los pesos de Qwen3-Coder-Next. CQ no necesita datos de calibración y verifica cada matriz tras la cuantización, conservando en 16 bits aquellas con error superior a -22 dB en MSE normalizado. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base.

## Capacidades

- Generación de texto y código en múltiples lenguajes de programación, heredadas del modelo base Qwen3-Coder-Next.
- Razonamiento multi-paso y resolución de tareas de programación complejas.
- Soporte de tool calling y function calling, con parser específico `qwen3_coder` en vLLM y `--enable-auto-tool-choice`.
- Uso en flujos agénticos: la ventana de 262.144 tokens permite mantener estado de repositorio y resultados de herramientas en contexto.
- Fine-tuning con adaptadores GCMP sobre la base congelada en 4 bits, con servicio multi-adaptador en un único servidor vLLM.
- API compatible con OpenAI a través de vLLM.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en IDE: el modelo puede completar y explicar fragmentos con contexto de hasta 262.144 tokens, suficiente para incluir varios ficheros de un proyecto en la misma ventana.
- Revisión de pull requests automatizada: se le pasa el diff junto con los ficheros afectados y genera comentarios o parches; el formato safetensors y la integración con vLLM permiten desplegarlo como servicio interno.
- Agentes de refactorización multi-paso: con tool calling activado, el modelo puede invocar herramientas de búsqueda, ejecución de tests y edición de ficheros en un bucle agéntico.
- Generación de tests unitarios: dado un módulo, produce casos de prueba y los ejecuta mediante herramientas externas dentro del mismo contexto.
- Fine-tuning por dominio con GCMP: una empresa puede entrenar adaptadores ligeros sobre la base 4-bit para su estilo de código o su API interna y servir varios adaptadores desde un único servidor vLLM.
- Migración de código entre lenguajes o frameworks: la ventana larga permite procesar módulos completos y mantener coherencia entre ficheros.
- Documentación técnica automatizada: generar docstrings y documentación de API a partir del código fuente, con contexto suficiente para respetar convenciones del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repo ocupa 41,8 GB, por lo que el despliegue en 4 bits requiere del orden de 40-45 GB de VRAM solo para pesos, más overhead de caché KV.
- La caché KV para 262.144 tokens de contexto puede ser muy exigente en memoria; conviene limitar `max_model_len` según el hardware.
- GPU recomendadas: no disponibles de forma explícita; por tamaño de pesos, una A100 80 GB o H100 80 GB son opciones razonables para contexto largo. En GPUs consumer de 24 GB (RTX 4090) no cabe el modelo completo en 4 bits.
- Despliegue: vLLM con el plugin de cuantización CQ (imagen Docker `thousandml/cq:4bit-main` o Training Factory instalado). No se menciona soporte de llama.cpp, Ollama ni TGI.
- En Windows con WSL2 se recomienda la variable `VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-TQ-4bit | 80B totales / ~3B activos | 262.144 | CQ 4-bit | Apache 2.0 | Requiere plugin CQ en vLLM |
| Qwen3-Coder-Next (base) | 80B totales / ~3B activos | 262.144 | 16-bit | Apache 2.0 | Mayor huella de memoria |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 80B totales / ~3B activos | 262.144 | 4-bit alternativas | Apache 2.0 | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad en tareas de razonamiento o código frente al modelo base en 16 bits; el propio autor aplica un umbral de error (-22 dB) para mitigarlo, pero no se publican evaluaciones comparativas.
- El recuento de parámetros que muestra el Hub (752 millones) no refleja el tamaño real del modelo, porque cuenta tensores empaquetados en 4 bits; no debe usarse para dimensionar hardware.
- El despliegue depende del plugin propietario CQ de ThousandML: los kernels nativos requieren una comprobación de licencia (gratuita durante el early access), lo que introduce una dependencia de terceros en producción.
- El fine-tuning con GCMP también depende de Training Factory y de su licencia específica, distinta de la Apache 2.0 de los pesos.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en APIs o librerías poco representadas en el entrenamiento.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe debe verificarse contra la model card del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero las herramientas de ThousandML (CQ, GCMP, Training Factory) tienen su propia licencia que debe revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textclf/Qwen3-Coder-Next-TQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Imagen Docker CQ: docker.io/thousandml/cq:4bit-main
