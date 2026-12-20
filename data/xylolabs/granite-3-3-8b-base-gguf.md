# Xylolabs/granite-3.3-8b-base-GGUF

## Resumen

`Xylolabs/granite-3.3-8b-base-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `ibm-granite/granite-3.3-8b-base` de IBM, publicadas por Xylolabs para su uso con `llama.cpp`. El modelo subyacente es un transformer decoder-only de 8.170.835.968 parámetros (aproximadamente 8,17 mil millones) entrenado por IBM como modelo base de la familia Granite 3.3, sin ajuste de instrucciones ni de chat.

El repositorio ofrece versiones cuantizadas calibradas con imatrix desde `Q2_K` (3,10 GB) hasta `Q8_0` (8,68 GB), con métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y texto reservado). Esto permite desplegar el modelo en GPUs de consumo de 12 GB o superiores y en Apple Silicon manteniendo hasta 32K de contexto con la variante `Q8_0`.

Es relevante porque facilita la ejecución local de un modelo base de licencia Apache 2.0 con pesos abiertos, útil como base para fine-tuning, evaluación y pipelines de generación de texto sin depender de infraestructura en la nube. El repositorio acumula 12.626 descargas y no registra likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 8.170.835.968 (aproximadamente 8,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K según la model card del repositorio GGUF |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original en safetensors no forma parte de este repo |

## Arquitectura y entrenamiento

El modelo subyacente, `ibm-granite/granite-3.3-8b-base`, es un transformer decoder-only de aproximadamente 8,17B de parámetros publicado por IBM. La información disponible en esta ficha no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; al tratarse de un modelo base, lo habitual es que no incluya ajuste de instrucciones.

La contribución específica de este repositorio es la cuantización con calibración imatrix (importance matrix) para `llama.cpp`, que reduce el error de cuantización en capas sensibles. La model card reporta métricas de fidelidad frente a la referencia BF16: por ejemplo, `Q4_K_M` (4,94 GB) alcanza una divergencia KL de 0,021326 y un acuerdo top-1 del 93,83% en WikiText-2, mientras que `Q8_0` (8,68 GB) baja a KL 0,000843 y 98,68% top-1. Estas cifras permiten elegir el nivel de cuantización según el equilibrio entre tamaño y fidelidad.

## Capacidades

- Generación de texto autoregresiva como modelo base (sin formato de chat ni instrucciones integradas).
- Punto de partida para fine-tuning supervisado, DPO o RLHF en tareas específicas.
- Evaluación de perplejidad y comparación de cuantizaciones frente a la referencia BF16.
- Ejecución local con `llama.cpp` mediante `llama-cli -hf Xylolabs/granite-3.3-8b-base-GGUF:Q4_K_M`.
- Compatibilidad con endpoints de la infraestructura de Hugging Face (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada; al ser un modelo base, no se documentan capacidades de este tipo.

## Casos de uso

- Fine-tuning supervisado para dominios verticales: el modelo base de 8,17B con licencia Apache 2.0 sirve como punto de partida para adaptar a tareas de clasificación, extracción o generación en sectores como legal, sanitario o financiero, usando la cuantización `Q8_0` para evaluación y la versión BF16 para entrenamiento.
- Evaluación de cuantizaciones en pipelines de I+D: las métricas de KL y acuerdo top-1 publicadas permiten seleccionar la cuantización adecuada (`Q4_K_M` para equilibrio, `Q8_0` para máxima fidelidad) según restricciones de memoria y tolerancia a degradación.
- Despliegue en estaciones de trabajo con GPU de consumo: con `Q4_K_M` (4,94 GB) o `Q5_K_M` (5,80 GB) el modelo cabe en GPUs de 12 GB y en Apple Silicon, habilitando prototipos locales de generación de texto sin coste de API.
- Generación de texto por lotes en entornos con presupuesto limitado: la variante `Q2_K` (3,10 GB) permite ejecutar inferencia en hardware modesto aceptando una degradación notable (KL 0,221830, top-1 80,48% en WikiText-2).
- Investigación sobre calibración imatrix: el repositorio publica curvas de KL y top-1 por nivel de cuantización, útil para estudiar el impacto de la calibración en modelos de 8B.
- Integración en pipelines de CI para validación de modelos: el formato GGUF y `llama.cpp` permiten ejecutar pruebas reproducibles de perplejidad y generación en entornos contenedorizados.
- Base para destilación o adaptación con LoRA: al ser un modelo base sin ajuste de instrucciones, es adecuado para aplicar LoRA en tareas concretas manteniendo el checkpoint original intacto.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de las cuantizaciones frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,221830 | 80,48% | 0,352184 | 72,08% |
| Q3_K_M | 4,00 GB | 0,076613 | 88,48% | 0,087755 | 85,02% |
| IQ4_XS | 4,43 GB | 0,027557 | 93,09% | 0,029445 | 90,87% |
| Q4_K_S | 4,69 GB | 0,026113 | 93,17% | 0,026606 | 91,51% |
| Q4_K_M | 4,94 GB | 0,021326 | 93,83% | 0,021222 | 92,57% |
| Q5_K_M | 5,80 GB | 0,008197 | 95,75% | 0,008204 | 95,20% |
| Q6_K | 6,71 GB | 0,002839 | 97,56% | 0,003299 | 97,06% |
| Q8_0 | 8,68 GB | 0,000843 | 98,68% | 0,001109 | 98,14% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,1 GB (`Q2_K`) hasta 8,7 GB (`Q8_0`) solo para pesos; hay que sumar la memoria de la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que cabe en GPUs de 12 GB o superiores y en Apple Silicon Macs con hasta 32K de contexto usando `Q8_0` (8,7 GB). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con cuantizaciones `Q4_K_M` o superiores; `Q2_K` y `Q3_K_M` podrían caber en GPUs de 6-8 GB según el contexto.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), y por extensión herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-base-GGUF | 8,17B | Hasta 32K | Apache 2.0 | GGUF | Cuantizaciones imatrix de Q2_K a Q8_0 |
| ibm-granite/granite-3.3-8b-base | 8,17B | No disponible en esta ficha | Apache 2.0 | Safetensors (modelo original) | Modelo base de referencia |
| ibm-granite/granite-3.3-8b-instruct | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | No disponible en esta ficha | Variante ajustada para instrucciones del mismo tamaño |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | Safetensors, GGUF | Licencia no Apache; comparación de referencia por tamaño |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento en benchmarks de tareas para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Al ser un modelo base, no está ajustado para seguir instrucciones ni para mantener conversaciones; requiere prompts de continuación o fine-tuning previo.
- La cuantización introduce degradación medible: `Q2_K` pierde más de 25 puntos de acuerdo top-1 en texto reservado frente a BF16 (72,08% frente a la referencia), por lo que no es adecuada para tareas sensibles a la fidelidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de IBM puede tener condiciones adicionales que conviene revisar en su model card original.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la adopción y el mantenimiento a largo plazo no están contrastados.
- No se publican benchmarks de tareas estándar, por lo que la calidad en razonamiento, código o matemáticas no está verificada en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- `llama.cpp`: no se proporciona enlace en la información disponible.
