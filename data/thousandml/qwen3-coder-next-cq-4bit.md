# thousandml/Qwen3-Coder-Next-CQ-4bit

## Resumen

Qwen3-Coder-Next-CQ-4bit es una versión cuantizada a 4 bits del modelo Qwen3-Coder-Next de Alibaba Qwen, publicada por el usuario thousandml. La cuantización emplea el esquema propietario CQ de ThousandML, que no requiere datos de calibración y mantiene en 16 bits las capas sensibles (embeddings, normas, routers y capa de salida), además de cualquier matriz cuya métrica de error supere los -22 dB de NMSE. El modelo base es un mixture of experts orientado a código con 80 000 millones de parámetros totales, unos 3 000 millones activos por token y una ventana de contexto de 262 144 tokens.

La relevancia de esta ficha radica en que permite desplegar un modelo de código de escala 80B en hardware mucho más modesto que el original en BF16, manteniendo la API compatible con OpenAI a través de vLLM y habilitando ajuste fino mediante adaptadores GCMP sobre la base cuantizada congelada. El repositorio ocupa 41,8 GB y declara 752 270 080 parámetros en safetensors, cifra que el propio autor aclara que corresponde a los tensores empaquetados en 4 bits y no al recuento real de pesos.

Es importante señalar que esta es una ficha de una cuantización de terceros, no del modelo original: las capacidades, benchmarks y comportamiento heredan del Qwen3-Coder-Next subyacente, mientras que los requisitos de hardware, el formato de pesos y el ecosistema de despliegue son específicos de la implementación CQ de ThousandML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) transformer, base Qwen3-Coder-Next |
| Parametros totales | 80 000 millones (modelo base); 752 270 080 en safetensors del repo (tensores empaquetados en 4 bits) |
| Parametros activos | Aproximadamente 3 000 millones por token |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | CQ 4-bit en capas lineales (incluidos todos los expertos enrutados); 16-bit en embeddings, normas, routers y capa de salida; fallback automático a 16-bit si el error NMSE supera -22 dB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); componentes CQ y GCMP bajo licencia de Training Factory |
| Formato de pesos | safetensors (empaquetado CQ 4-bit) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mixture of experts con 80 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, especializado en generación de código y con una ventana de contexto de 262 144 tokens. La model card de esta cuantización no detalla la composición del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa información corresponde a la model card de Qwen/Qwen3-Coder-Next.

La innovación técnica de esta publicación es el esquema de cuantización CQ de ThousandML, que no necesita datos de calibración. Las capas lineales, incluidos todos los expertos enrutados, se almacenan en CQ 4-bit, mientras que embeddings, normas, routers y capa de salida permanecen en 16 bits. Tras cuantizar, cada matriz se verifica y aquellas cuyo error normalizado (NMSE) supera -22 dB se conservan en 16 bits y se cargan automáticamente. Sobre esta base cuantizada congelada se pueden entrenar adaptadores GCMP, presentados por el autor como una alternativa a LoRA que entrena menos parámetros y permite servir múltiples adaptadores desde un único servidor vLLM.

## Capacidades

- Generación de texto y código, con especialización en tareas de programación heredada del modelo base Qwen3-Coder-Next.
- Razonamiento multi-paso y resolución de problemas de código de cierta complejidad, apoyado en la ventana de 262 144 tokens.
- Soporte de tool calling y function calling, con parser `qwen3_coder` integrado en vLLM mediante `--enable-auto-tool-choice`.
- Capacidad de operar como agente en flujos multi-turno con herramientas externas.
- Ajuste fino mediante adaptadores GCMP sobre la base cuantizada, con posibilidad de servir varios adaptadores simultáneamente.
- API compatible con OpenAI a través de vLLM, lo que facilita la integración en aplicaciones existentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en IDE o CLI: el modelo puede completar y explicar fragmentos de código en conversaciones multi-turno gracias a su ventana de 262 144 tokens, suficiente para incluir repositorios completos o varios ficheros en el contexto.
- Generación de código en producción con tool calling: al ejecutarse en vLLM con `--enable-auto-tool-choice` y el parser `qwen3_coder`, puede invocar funciones de compilación, tests o despliegue dentro de un pipeline de CI/CD.
- Automatización de revisiones de código: dado su contexto largo, puede analizar diferencias de gran tamaño o módulos completos y generar comentarios estructurados sobre posibles errores y mejoras.
- Agentes de ingeniería de software: con capacidad de razonamiento multi-paso y llamadas a herramientas, puede encadenar lectura de ficheros, ejecución de tests y corrección de errores en un bucle controlado.
- Despliegue en infraestructura con VRAM limitada: la cuantización CQ 4-bit reduce el peso del modelo respecto al BF16, lo que permite servirlo en GPUs de menor capacidad que las necesarias para el modelo original, manteniendo la API de vLLM.
- Personalización por dominio con adaptadores GCMP: un equipo puede entrenar adaptadores específicos (por ejemplo, para un framework interno) sobre la base cuantizada congelada y servirlos desde un único servidor vLLM, seleccionando el adaptador por petición.
- Migración de aplicaciones existentes basadas en la API de OpenAI: al exponer un endpoint compatible, se puede redirigir el tráfico a este modelo sin reescribir la capa de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con el modelo base u otras cuantizaciones; solo se documenta el criterio de error NMSE (-22 dB) para decidir qué matrices permanecen en 16 bits.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 41,8 GB en safetensors empaquetados en 4 bits, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos, más margen para el KV cache y las capas en 16 bits. Con contexto de 262 144 tokens el KV cache puede ser considerable y requiere planificación adicional.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, se requiere una GPU con 48 GB o más (A6000, L40S, A100 80 GB, H100) para una carga cómoda; configuraciones multi-GPU no están documentadas.
- GPU de consumo: no disponible. Un único modelo de 41,8 GB no cabe en GPUs de consumo de 24 GB (RTX 4090, 3090) sin técnicas adicionales no descritas.
- Opciones de despliegue: vLLM con el plugin CQ, preferiblemente mediante la imagen Docker `docker.io/thousandml/cq:4bit-main` o con Training Factory instalado. En Windows con WSL2 se recomienda la variable `VLLM_WSL2_ENABLE_PIN_MEMORY=1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-CQ-4bit (esta ficha) | 80B totales, ~3B activos | 262 144 | CQ 4-bit con capas selectivas en 16-bit | Apache 2.0 (pesos); componentes CQ con licencia propia | Hugging Face, despliegue vía vLLM con plugin CQ |
| Qwen/Qwen3-Coder-Next (base) | 80B totales, ~3B activos | 262 144 | BF16 | Apache 2.0 | Hugging Face, despliegue estándar en vLLM/TGI |
| Otras cuantizaciones 4-bit de Qwen3-Coder-Next | 80B totales, ~3B activos | 262 144 | Esquemas tipo GPTQ/AWQ (no confirmado) | Según el publicador | No disponible en la información proporcionada |

La comparación con alternativas de la misma categoría (otros modelos de código de escala 80B o cuantizaciones alternativas del mismo base) no está disponible en la información proporcionada; no se aportan datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El recuento de parámetros mostrado por el Hub (752 270 080) no refleja el tamaño real del modelo, sino los tensores empaquetados en 4 bits; cualquier cálculo de requisitos debe basarse en los 80B del modelo base y en el tamaño del repositorio (41,8 GB).
- La cuantización a 4 bits introduce pérdida de precisión; el autor mitiga parte del riesgo manteniendo en 16 bits las matrices con error NMSE superior a -22 dB, pero no se publican evaluaciones comparativas frente al modelo base.
- Los kernels nativos de CQ requieren una comprobación de licencia de ThousandML, gratuita durante el acceso anticipado; esto puede condicionar el despliegue en producción a largo plazo.
- Training Factory y sus componentes compilados CQ y GCMP están cubiertos por su propia licencia, distinta de la Apache 2.0 de los pesos.
- No se documentan sesgos conocidos, comportamiento multilingüe ni tasas de alucinación en la información disponible.
- El despliegue está atado al ecosistema de ThousandML (imagen Docker propia o Training Factory); no se documenta compatibilidad con llama.cpp, Ollama, TGI u otras herramientas.
- El contexto de 262 144 tokens implica un consumo de KV cache elevado que puede limitar el número de peticiones concurrentes en GPUs de 48-80 GB.
- La fecha de creación del repositorio (2026-08-30) y la de actualización (2026-12-06) son posteriores a la mayoría de referencias públicas sobre Qwen3-Coder-Next; conviene verificar la vigencia del modelo base antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thousandml/Qwen3-Coder-Next-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Training Factory (GitHub): https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de Training Factory: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
- Imagen Docker: docker.io/thousandml/cq:4bit-main
