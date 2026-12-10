# wooyg/Llama-3-Open-Ko-8B-psy-60steps-gguf

## Resumen

Llama-3-Open-Ko-8B-psy-60steps-gguf es un modelo de lenguaje derivado de la familia Llama 3, publicado por el usuario wooyg en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Llama-3-Open-Ko-8B, un modelo de 8.030.261.248 parametros (aproximadamente 8 mil millones) orientado al idioma coreano, que a su vez parte de la arquitectura Llama 3 de Meta. El sufijo "psy-60steps" sugiere un ajuste fino adicional de 60 pasos sobre el modelo base, y "Ko" indica un enfoque en coreano.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace directamente compatible con llama.cpp y con herramientas de inferencia local como llama-cli o llama-mtmd-cli. Segun la model card, la conversion a GGUF se realizo con Unsloth. El repositorio tiene un tamano de 8,5 GB y contiene un unico archivo de pesos cuantizado en Q8_0.

La relevancia de este modelo es limitada y de nicho: se publica sin pipeline declarado, sin licencia especificada, sin idiomas declarados y sin resultados de benchmarks. No obstante, para desarrolladores que necesiten un modelo Llama 3 de 8B en coreano con pesos GGUF listos para usar en llama.cpp, puede resultar de interes como punto de partida, siempre con las cautelas propias de un artefacto sin documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo incluido) |
| Idiomas soportados | no disponible (el nombre sugiere coreano) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3, un transformer decoder-only con atencion multi-cabeza y normalizacion RMSNorm, en su variante de aproximadamente 8 mil millones de parametros. El modelo parte de Llama-3-Open-Ko-8B, un ajuste del Llama 3 base orientado a coreano, sobre el que se ha aplicado un ajuste fino adicional de 60 pasos (de ahi el sufijo "psy-60steps") y una posterior conversion a GGUF mediante Unsloth.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas. La model card unicamente documenta el proceso de conversion a GGUF con Unsloth y el uso mediante llama-cli y llama-mtmd-cli. No se especifica la ventana de contexto efectiva, aunque por herencia de Llama 3 cabria esperar valores en el rango de 8K a 128K tokens; este dato no esta confirmado en la informacion disponible.

## Capacidades

- Generacion de texto en formato conversacional, con plantilla Jinja invocable mediante el flag `--jinja` de llama.cpp.
- Razonamiento y generacion de texto general, heredado del modelo base Llama 3.
- Soporte potencial de coreano, segun el sufijo "Ko" del nombre del modelo (no confirmado en la model card).
- Compatibilidad con llama.cpp, llama-cli y llama-mtmd-cli.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado rapido en llama.cpp: al ser un unico archivo GGUF Q8_0, se puede cargar con `llama-cli -hf wooyg/Llama-3-Open-Ko-8B-psy-60steps-gguf --jinja` sin necesidad de convertir pesos, lo que facilita pruebas de concepto en local.
- Experimentacion con modelos en coreano: para equipos que evaluen modelos Llama 3 ajustados a coreano, este artefacto permite comparar rapidamente el comportamiento del ajuste "psy-60steps" frente al modelo base.
- Inferencia en CPU o GPU de gama media: el formato GGUF Q8_0 permite ejecutar el modelo en hardware sin GPU dedicada de altas prestaciones, util para entornos de desarrollo sin infraestructura de datacenter.
- Base para cuantizaciones adicionales: al estar en GGUF, se puede recuantizar a Q4_K_M, Q5_K_M u otros formatos con llama.cpp para reducir requisitos de memoria en funcion del caso.
- Evaluacion comparativa de ajustes finos: util como referencia en experimentos academicos sobre el efecto de ajustes de pocos pasos (60) en modelos de 8B.
- Integracion en pipelines de generacion de texto offline: para aplicaciones que requieran generacion de texto sin conexion y con pesos abiertos, aunque con las cautelas de licencia indicadas mas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 8,5 GB de pesos mas overhead de contexto, en torno a 10-11 GB en total.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4 o superiores para inferencia en GPU con Q8_0.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM (RTX 3060 12GB, RTX 4070 Ti, RTX 4090). En GPUs con 8 GB seria necesario recuantizar a Q4 o Q5.
- Despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server), Ollama (previa importacion del GGUF) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-Open-Ko-8B-psy-60steps-gguf | 8,03B | no disponible | GGUF Q8_0 | no disponible | Hugging Face (wooyg) |
| Llama-3-Open-Ko-8B (base) | ~8B | no disponible | safetensors | no disponible | Hugging Face |
| Meta-Llama-3-8B | 8,03B | 8K | safetensors, GGUF | Llama 3 Community License | Hugging Face (Meta) |
| Llama-3.1-8B | 8,03B | 128K | safetensors, GGUF | Llama 3.1 Community License | Hugging Face (Meta) |

La comparativa con el modelo base y con los originales de Meta es aproximada: no se dispone de datos de rendimiento del ajuste "psy-60steps" frente a sus alternativas, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar la licencia del modelo base Llama-3-Open-Ko-8B antes de cualquier uso en produccion.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni de evaluacion en coreano, por lo que no se puede verificar la calidad del ajuste.
- Riesgo de alucinacion: inherente a los modelos Llama 3 de 8B, sin que se documenten mitigaciones especificas.
- Sesgos conocidos: no documentados; se heredan los sesgos del modelo base y del dataset de ajuste, que no se describe.
- Contexto e idiomas no confirmados: la ventana de contexto y el soporte real de coreano no estan verificados en la model card.
- Unico formato disponible: solo se ofrece Q8_0, lo que limita el despliegue en hardware con menos de 10 GB de VRAM sin recuantizar.
- Documentacion minima: la model card no incluye informacion sobre datos de entrenamiento, hiperparametros ni proceso de evaluacion.
- Repositorio sin descargas ni likes: no hay evidencia de uso por parte de la comunidad ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wooyg/Llama-3-Open-Ko-8B-psy-60steps-gguf
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
