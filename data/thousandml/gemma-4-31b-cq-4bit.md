# thousandml/gemma-4-31B-CQ-4bit

## Resumen

Gemma 4 31B CQ 4-bit es una versión cuantizada a 4 bits del modelo multimodal Gemma 4 31B de Google DeepMind, publicada por el usuario thousandml. La cuantización emplea el esquema CQ (probablemente "Calibration-free Quantization") de ThousandML, que no requiere datos de calibración para comprimir los pesos. El resultado es un checkpoint que mantiene las capas lineales en 4 bits mientras conserva en 16 bits los embeddings, las normas, la capa de salida y el codificador visual, con una verificación automática de error por matriz que devuelve a 16 bits cualquier matriz cuya métrica supere el umbral de -22 dB de error cuadrático medio normalizado.

El modelo base es un transformer multimodal de 31.000 millones de parámetros que procesa texto e imágenes, orientado a tareas de razonamiento, generación de código y comprensión visual. La cuantización reduce el espacio en disco y la VRAM necesaria para servir el modelo, manteniendo el pipeline image-text-to-text. El repositorio ocupa 18,1 GB y las estadísticas del Hub reportan 1.469.564.780 parámetros, cifra que el propio autor advierte que es inferior al tamaño real porque cuenta los tensores empaquetados en 4 bits en lugar de los pesos originales.

La relevancia de esta ficha radica en que permite desplegar un modelo de 31B multimodal en hardware más asequible que el checkpoint original, con soporte para vLLM mediante un plugin de cuantización específico y con la posibilidad de aplicar adaptadores GCMP (una alternativa a LoRA) sobre la base congelada. El modelo se distribuye bajo licencia Apache 2.0, aunque las herramientas de ThousandML (Training Factory, kernels CQ y GCMP) tienen su propia licencia y requieren una comprobación de licencia nativa, gratuita durante el acceso anticipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imágenes), cuantizado con esquema CQ de ThousandML |
| Parametros totales | 31B en el modelo base; el Hub reporta 1.469.564.780 para los tensores empaquetados en 4 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; 16-bit en embeddings, normas, capa de salida y codificador visual |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); Training Factory y componentes CQ/GCMP bajo licencia propia |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer multimodal de Google DeepMind que combina un codificador de texto y un codificador visual para tareas image-text-to-text. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento con el esquema CQ de ThousandML, que no necesita datos de calibración. Las capas lineales se almacenan en 4 bits, mientras que los embeddings, las capas de normalización, la cabeza de salida y el codificador de visión permanecen en 16 bits. Además, cada matriz se evalúa tras la cuantización y, si su error cuadrático medio normalizado supera el umbral de -22 dB, se conserva en 16 bits y se carga automáticamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO, ya que la model card de esta versión cuantizada no los detalla. La innovación técnica destacable es el esquema CQ sin calibración y la verificación por matriz con umbral de error, que actúa como red de seguridad para preservar la calidad en las capas más sensibles. El autor también menciona que el modelo se puede afinar con adaptadores GCMP sobre la base congelada en 4 bits, y que un único servidor vLLM puede servir varios adaptadores simultáneamente.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredado del modelo base Gemma 4 31B.
- Comprensión de imágenes y respuesta a preguntas visuales (pipeline image-text-to-text).
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Soporte de tool calling y function calling a través de la API compatible con OpenAI que expone vLLM.
- Capacidad de servir múltiples adaptadores GCMP en un mismo servidor, seleccionando el adaptador por nombre en cada petición.
- Fine-tuning sobre la base cuantizada con Training Factory, manteniendo la base congelada en 4 bits.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia multimodal en atención al cliente: el modelo puede procesar capturas de pantalla o fotos de productos junto con texto para resolver incidencias, gracias a su pipeline image-text-to-text y a la API compatible con OpenAI.
- Generación de código en pipelines de CI/CD: se puede desplegar con vLLM y consumir mediante la API de chat completions para tareas de revisión, generación de tests o documentación técnica.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos combinando el codificador visual con el razonamiento textual del modelo.
- Prototipado de agentes con adaptadores específicos: usando GCMP se pueden entrenar adaptadores ligeros para dominios concretos (soporte, legal, médico) y servirlos todos desde un único servidor vLLM, seleccionando el adaptador por petición.
- Fine-tuning eficiente en hardware limitado: al mantener la base en 4 bits y entrenar solo adaptadores GCMP, se reduce el coste de ajuste frente a un fine-tuning completo del modelo de 31B.
- Evaluación de modelos multimodales en investigación: el checkpoint cuantizado permite reproducir experimentos con un consumo de VRAM menor que el modelo original, facilitando pruebas en entornos académicos.
- Despliegue en infraestructura con GPUs de gama alta pero no exclusivas: el formato de 18,1 GB en disco y la cuantización de capas lineales permiten servir el modelo en configuraciones de una o varias GPUs que no admitirían el checkpoint en 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 18,1 GB, por lo que se necesita al menos esa cantidad de VRAM más el espacio para el contexto y las activaciones, además de los tensores que permanecen en 16 bits.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo se requiere una GPU con suficiente memoria, como A100 o H100, o varias GPUs consumer de gama alta.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del checkpoint (18,1 GB) sugiere que no cabe en GPUs de 16 GB sin técnicas adicionales de offloading.
- Opciones de despliegue: vLLM con el plugin de cuantización CQ (imagen Docker `docker.io/thousandml/cq:4bit-main` o Training Factory instalado). En Windows con WSL2 se recomienda añadir `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thousandml/gemma-4-31B-CQ-4bit | 31B (base), 1.469.564.780 en tensores empaquetados | No disponible | Apache 2.0 | Hugging Face, vLLM con plugin CQ |
| google/gemma-4-31B-it | 31B | No disponible | No disponible en la información | Hugging Face (modelo base) |
| Alternativas de 31B multimodal | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- El recuento de parámetros que muestra el Hub (1.469.564.780) no refleja el tamaño real del modelo, ya que cuenta los tensores empaquetados en 4 bits; hay que tenerlo en cuenta al planificar recursos.
- La cuantización a 4 bits puede introducir degradación en tareas sensibles; el autor mitiga el riesgo con la verificación por matriz y el umbral de -22 dB, pero no se han publicado evaluaciones de calidad.
- Los kernels nativos de CQ y GCMP requieren una comprobación de licencia de ThousandML, gratuita solo durante el acceso anticipado; esto puede afectar al uso en producción a largo plazo.
- La licencia Apache 2.0 se aplica a los pesos, pero Training Factory y los componentes compilados tienen su propia licencia, lo que puede limitar la redistribución de las herramientas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas de esta versión cuantizada.
- El modelo base es de Google DeepMind; conviene revisar la model card original para conocer las limitaciones y los términos de uso del modelo sin cuantizar.
- El despliegue requiere el plugin de cuantización CQ de vLLM, lo que añade una dependencia de terceros frente a un despliegue estándar con transformers.

## Enlaces

- [Hugging Face: thousandml/gemma-4-31B-CQ-4bit](https://huggingface.co/thousandml/gemma-4-31B-CQ-4bit)
- [Modelo base: google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)
- [Repositorio Training Factory](https://github.com/thousandml/training-factory)
- [Licencia de Training Factory](https://github.com/thousandml/training-factory/blob/main/LICENSE.md)
- [Issues de Training Factory](https://github.com/thousandml/training-factory/issues)
- Contacto: contact@thousandml.com
