# qda-lab/QDA-Qwen4-35B-A3B-W4A16

## Resumen

QDA-Qwen4-35B-A3B-W4A16 es una cuantización de pesos a 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el laboratorio qda-lab. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de visión y texto (pipeline image-text-to-text), y esta versión comprimida reduce el peso en disco de 113,6 GB en BF16 a 43,9 GB, un factor de 2,6×, manteniendo según el autor el 99,2 % de la precisión del original.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE multimodal de gran tamaño en infraestructura más modesta sin renunciar de forma apreciable a la calidad. Según los datos declarados, la media de benchmarks cae solo 0,6 puntos respecto a BF16 (80,6 frente a 81,2), y en varias pruebas (HMMT, IFBench, MMLU-Pro, LiveCodeBench) la versión cuantizada iguala o supera ligeramente al modelo original.

El nombre comercial indica 35B-A3B (35 000 millones de parámetros totales con 3 000 millones activos), pero el recuento real de safetensors asciende a 56 823 261 843 parámetros, discrepancia que conviene tener en cuenta al planificar el despliegue. La licencia es Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención, linear-attention, QSA indexer, hyper-connection mixers y encoder de visión |
| Parametros totales | 56 823 261 843 (recuento real de safetensors); la nomenclatura comercial indica 35B |
| Parametros activos | 3B segun la nomenclatura (A3B); no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4 en grupos de 128 con GPTQ, escalas afinadas por destilación); proyecciones de atención y shared experts en 8 bits; tabla PLE n-gram en FP8; routers MoE, hyper-connection mixers, QSA indexer, embeddings, output head, MTP head y encoder de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con componentes híbridos: atención estándar, proyecciones de linear-attention, un indexer QSA, mezcladores hyper-connection, una tabla PLE de n-gram, cabecera MTP (multi-token prediction) y un encoder de visión que habilita la entrada image-text-to-text. La nomenclatura A3B sugiere 3 000 millones de parámetros activos por token, aunque el recuento real de pesos es de 56,8 mil millones.

Esta versión no reentrena el modelo desde cero: aplica cuantización GPTQ de pesos a 4 bits en grupos de 128 y después afina las escalas de grupo mediante destilación. La receta de qué capas mantener en 8 bits o BF16 fue seleccionada por búsqueda automática del propio framework QDA, descrito en el paper *QDA: Closed-Loop LLM Quantization Design with Agents* (arXiv:2611.23388). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking (el autor reporta resultados con pass@1 promediado sobre 1–16 semillas).
- Razonamiento matemático de competición: AIME 2025 y HMMT Feb 2026.
- Razonamiento científico de nivel experto: GPQA-Diamond.
- Generación de código: LiveCodeBench v6.
- Seguimiento de instrucciones: IFEval e IFBench.
- Conocimiento general y multidisciplinar: MMLU-Pro.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, encoder de visión conservado en BF16).
- Tool calling y function calling: la receta de vLLM incluye `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Soporte de razonamiento multi-paso y modo agente a través del parser de razonamiento `qwen4` en vLLM.
- Capacidades multilingües: no disponible el detalle de idiomas.

## Casos de uso

- Asistencia técnica con razonamiento matemático: el modelo obtiene 95,4 en AIME 2025 y 90,0 en HMMT Feb 2026, por lo que es adecuado para tutores o verificadores de problemas cuantitativos donde se necesita cadena de razonamiento verificable.
- Generación de código en pipelines de CI/CD: con 72,8 en LiveCodeBench v6 y soporte de tool calling en vLLM, puede integrarse como agente que propone parches, ejecuta tests y consulta herramientas externas.
- Análisis de documentos con imágenes: al conservar el encoder de visión en BF16 y el pipeline image-text-to-text, sirve para extraer información de capturas, diagramas o formularios escaneados junto a texto.
- Agentes multi-paso con herramientas: el parser `qwen4` de vLLM y `--enable-auto-tool-choice` permiten construir agentes que encadenan llamadas a APIs con razonamiento intermedio.
- Evaluación de calidad científica: con 87,3 en GPQA-Diamond, es útil como revisor preliminar de hipótesis o respuestas de nivel posgrado en dominios STEM.
- Despliegue en infraestructura con VRAM limitada: al ocupar 43,9 GB en lugar de 113,6 GB, permite servir el modelo en un solo nodo con menos GPUs o con GPUs de menor memoria que las requeridas por BF16.
- Clasificación y extracción de información con instrucciones estrictas: 81,6 en IFEval y 52,3 en IFBench lo hacen viable para tareas de formato rígido y validación de salidas.

## Benchmarks y rendimiento

Datos declarados por el autor (modo thinking, pass@1 promediado sobre 1–16 semillas, mismo muestreo y topes de tokens para todos los modelos):

| Benchmark | BF16 (113,6 GB) | QDA W4A16 (43,9 GB) | Qwen FP8 (60,2 GB) |
|---|---|---|---|
| AIME 2025 | 96,9 | 95,4 | 96,7 |
| HMMT Feb 2026 | 89,4 | 90,0 | 89,8 |
| GPQA-Diamond | 88,0 | 87,3 | 88,1 |
| IFBench | 51,7 | 52,3 | 53,3 |
| IFEval | 82,6 | 81,6 | 82,4 |
| MMLU-Pro | 84,9 | 84,7 | 84,6 |
| LiveCodeBench v6 | 75,2 | 72,8 | 72,7 |
| Media | 81,2 | 80,6 | 81,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 43,9 GB en pesos, por lo que se necesita al menos esa cifra más overhead de activaciones y caché KV; el contexto no está documentado, así que el margen adicional debe calibrarse en pruebas.
- GPUs recomendadas: el autor indica explícitamente NVIDIA H100 y H200 con una versión de vLLM con soporte para Qwen4.
- GPU de consumo: no disponible confirmación de que quepa en GPUs consumer; 43,9 GB supera la VRAM de una RTX 4090 (24 GB), por lo que requeriría múltiples GPUs o cuantización adicional no documentada.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4` y `--enable-auto-tool-choice`. La librería declarada es transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QDA-Qwen4-35B-A3B-W4A16 | 56,8B reales (3B activos nominales) | W4A16, 43,9 GB | 80,6 | Apache-2.0 | Hugging Face (qda-lab) |
| Qwen4-35B-A3B BF16 | 56,8B reales (3B activos nominales) | BF16, 113,6 GB | 81,2 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B FP8 | 56,8B reales (3B activos nominales) | FP8, 60,2 GB | 81,1 | Apache-2.0 | Hugging Face (Qwen) |

La comparativa se limita a las tres variantes del mismo modelo base, que son las que aparecen en la información disponible. No se han proporcionado datos de modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- La nomenclatura 35B-A3B no coincide con el recuento real de safetensors (56,8 mil millones de parámetros), lo que puede provocar errores de planificación de memoria si se toma el nombre al pie de la letra.
- La pérdida de precisión es pequeña pero existe: la media baja de 81,2 a 80,6 y LiveCodeBench v6 cae de 75,2 a 72,8, la mayor regresión del conjunto.
- Los benchmarks son datos declarados por el autor, con protocolo de semillas y topes de tokens propio; no se han verificado de forma independiente.
- No se documenta la longitud de contexto soportada, lo que impide garantizar escenarios de contexto largo.
- No se detallan los idiomas soportados ni la composición del dataset de entrenamiento del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan métricas de calibración ni de tasa de alucinación.
- Sesgos conocidos: no disponibles.
- El despliegue recomendado depende de una versión de vLLM con soporte para Qwen4 y de `--trust-remote-code`, lo que introduce dependencia de código remoto en producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si añaden restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qda-lab/QDA-Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper QDA: https://arxiv.org/abs/2611.23388
