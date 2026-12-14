# Xylolabs/Llama-3.1-8B-GGUF

## Resumen

Llama-3.1-8B-GGUF es una conversión al formato GGUF del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs. No se trata de un modelo nuevo ni de un ajuste fino: es una redistribución cuantizada del checkpoint original de Meta en 8.030.261.312 parámetros, empaquetada en un único fichero Q4_K_M de 4,921 GB para su ejecución con llama.cpp. Su relevancia es práctica: permite desplegar el modelo base de 8B de Llama 3.1 en hardware de consumo con una pérdida de calidad medida y documentada frente a BF16.

La model card del autor es explícitamente escueta: no hay datos de entrenamiento propios, ni proceso de alineación, ni benchmarks de tareas (MMLU, HumanEval, GSM8K). Lo que sí aporta es una evaluación de la cuantización frente al original en BF16, con divergencia KL y precisión top-1 sobre WikiText-2 y un conjunto held-out, además de una tabla de recomendaciones de hardware por VRAM y longitud de contexto.

Conviene subrayar que se distribuye como modelo base, sin instrucciones ni chat template, por lo que su uso previsto es la continuación de texto, no el diálogo directo. La licencia es la Llama 3.1 Community License, heredada del modelo original, con su correspondiente política de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Llama 3.1, sin modificaciones) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (contexto nativo del modelo base; la model card indica 64K en GPUs de 24 GB y 128K desde 32 GB) |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado) |
| Idiomas soportados | en, ko (según metadatos del Hub y model card) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (fichero Llama-3.1-8B-Q4_K_M.gguf, 4,921 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original de Meta: un transformer decoder-only denso con 8.030 millones de parámetros, atención con RoPE y contexto nativo de 128.000 tokens. Xylolabs no ha modificado la arquitectura ni ha realizado entrenamiento adicional; su aportación es la conversión de los pesos a GGUF y su cuantización a Q4_K_M. No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO, más allá de lo que corresponda al release original de Meta, que esta ficha no puede verificar con la información proporcionada.

La innovación técnica documentada es la propia metodología de cuantización y su validación: el autor publica métricas de divergencia KL y precisión top-1 frente a BF16 tanto en WikiText-2 como en un conjunto held-out, lo que permite estimar la degradación introducida por la cuantización en lugar de asumirla. Según la model card, el fichero Q4_K_M obtiene una KL de 0,029846 y un top-1 del 92,162% en WikiText-2, y una KL de 0,026917 con top-1 del 91,716% en held-out. El autor remite a un BENCHMARKS.md para la comparación completa con otras cuantizaciones y rivales, pero ese contenido no está incluido en la información disponible.

## Capacidades

- Generación de texto por continuación de prefijo: el modelo es un base model, pensado para completar texto a partir de un prompt, no para seguir instrucciones.
- Razonamiento y conocimiento general heredados del Llama 3.1 8B original; no hay evaluación propia en la model card.
- Capacidad multilingüe limitada según metadatos: inglés y coreano declarados explícitamente.
- Ejecución local con llama.cpp mediante `llama-completion` en modo no conversacional (`-no-cnv`).
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; al ser un modelo base, estas capacidades no están garantizadas.

## Casos de uso

- Continuación de texto y generación libre: el modelo está diseñado para completar un prefijo guardado en `prompt.txt` mediante `llama-completion -f prompt.txt -no-cnv`, lo que encaja en tareas de redacción asistida por continuación y generación de borradores.
- Prototipado local en estaciones de trabajo con GPU de consumo: con 4,9 GB de pesos, cabe en una RTX 4090 o RTX 3090 de 24 GB dejando espacio para KV cache y contexto de hasta 64K, lo que permite experimentar sin infraestructura en la nube.
- Evaluación de cuantizaciones: útil como referencia para comparar la degradación de Q4_K_M frente a BF16 usando las métricas KL y top-1 publicadas, o para replicar la metodología con otros modelos.
- Generación de datos sintéticos en pipelines offline: al ser un modelo base, puede producir continuaciones a gran escala sobre corpus de entrada, con la ventaja de ejecutarse en local y sin coste por token.
- Despliegue en hardware unificado (Mac Studio, DGX Spark): la model card indica contexto de 128K en configuraciones de memoria unificada de 128 GB o más, lo que habilita tareas de continuación sobre documentos largos.
- Base para ajuste fino o destilación: el GGUF no es el formato habitual para entrenar, pero el modelo original en safetensors sirve como punto de partida; esta conversión es más adecuada para inferencia y validación.
- Servicio de bajo coste en una sola GPU: con un único fichero de 4,9 GB, se puede servir mediante llama.cpp en una H100 o similar con contexto completo de 128K, útil para cargas de generación por lotes.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo incluye métricas de fidelidad de la cuantización frente a BF16:

| Metrica | WikiText-2 | Held-out |
|---|---|---|
| Divergencia KL (Q4_K_M) | 0,029846 | 0,026917 |
| Precisión top-1 (Q4_K_M) | 92,162% | 91,716% |
| Tamano del fichero | 4,921 GB | 4,921 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible. La comparación completa con otras cuantizaciones y modelos rivales se remite a BENCHMARKS.md, cuyo contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,9 GB solo para los pesos en Q4_K_M; hay que sumar la KV cache, que crece con el contexto y es el factor limitante real.
- GPU de consumo: RTX 4090 y RTX 3090 (24 GB) con contexto de 64K según la model card; RTX 5090 (32 GB) con contexto de 128K.
- GPU profesionales: RTX 6000 Ada o 2 x 24 GB (48 GB) con 128K; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con 128K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con 128K.
- Opciones de despliegue: llama.cpp (build indicado en la model card o posterior) mediante `llama-completion`; el formato GGUF es también compatible con otros runners basados en llama.cpp, aunque la model card solo documenta ese binario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-GGUF (Q4_K_M) | 8,03B | 128K (64K en 24 GB) | GGUF, 4,921 GB | llama3.1 | Cuantización validada con KL y top-1 frente a BF16 |
| meta-llama/Llama-3.1-8B (original) | 8,03B | 128K | safetensors (BF16) | llama3.1 | Modelo base de referencia; mayor huella de memoria |
| Otras cuantizaciones GGUF del mismo modelo | 8,03B | 128K | GGUF | llama3.1 | El autor remite a BENCHMARKS.md para la comparación, no incluida |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría (por ejemplo, otros modelos de 7-9B en GGUF); por tanto, esa comparación se considera no disponible.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de instrucciones: no sigue instrucciones ni mantiene diálogo de forma fiable sin un ajuste posterior o un formato de prompt adecuado.
- Solo se publica una cuantización (Q4_K_M); no hay opciones de mayor precisión (Q5, Q6, Q8) ni de menor tamaño en este repositorio.
- La pérdida de calidad frente a BF16 está cuantificada (top-1 de aproximadamente 92% en WikiText-2), pero no se traduce en métricas de tareas, por lo que el impacto real en usos concretos es desconocido.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está documentado y no debería asumirse.
- Riesgo de alucinación inherente a un modelo de 8B sin alineación específica; la model card no aporta evaluaciones de veracidad.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Licencia Llama 3.1 Community License: impone condiciones al uso comercial y remite a una política de uso aceptable (USE_POLICY.md); es necesario revisar ambos documentos antes de un despliegue en producción.
- La model card incluye una tabla de hardware con modelos de GPU muy recientes; conviene validar la disponibilidad real de esos builds de llama.cpp antes de planificar el despliegue.
- El repositorio tiene 0 likes y unas 1.085 descargas en la fecha de consulta, lo que indica una adopción limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-8B
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/BENCHMARKS.md
