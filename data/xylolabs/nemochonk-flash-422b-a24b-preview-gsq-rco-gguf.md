# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF es una cuantización mixta de precisión no uniforme en formato GGUF del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de arquitectura mixture-of-experts (MoE) con 422,1B parámetros totales y 24,1B parámetros activos, desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. El modelo original está orientado a cargas de trabajo agénticas y de programación, con una ventana de contexto de 1M tokens y entrada multimodal (texto e imagen).

La versión GSQ-RCO aplica una asignación de precisión basada en Fisher-KL extremo a extremo y refinamiento discreto de pesos sobre los 72 tensores de expertos MoE enrutados, ofreciendo cuatro niveles de cuantización que van de 124,7 GB (2,36 bpw) a 192,1 GB (3,64 bpw). Es relevante ahora porque permite ejecutar un modelo fronterizo MoE de 422B parámetros en configuraciones de memoria limitada que no podrían alojar los pesos completos en BF16 o MXFP4, manteniendo una tasa de acuerdo top-1 con el modelo original entre el 84,4% y el 91,1% según el nivel elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 422.234.747.987 (422,1B) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens (modelo base); configuracion de ejemplo con `-c 8192` |
| Tipos de cuantizacion | GSQ-RCO Q3_K_XL (3,64 bpw, 192,1 GB), IQ3_XXS (3,32 bpw, 175,2 GB), IQ2_XS (2,62 bpw, 138,2 GB), IQ2_XXS (2,36 bpw, 124,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer MoE con 422,1B parámetros totales y 24,1B activos, entrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens. El modelo soporta entrada multimodal (texto e imagen) con salida de texto, y ofrece tres niveles de esfuerzo de razonamiento (Low, High, Max; por defecto High). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta versión concreta es una cuantización GGUF de precisión mixta no uniforme con asignación de precisión Fisher-KL extremo a extremo y refinamiento discreto de pesos sobre los 72 tensores de expertos MoE enrutados. Las mediciones de precisión se realizaron en NVIDIA H200 con llama.cpp (`MODEL_ARCH.NEMOCHONK`, `-ngl 99 -fa on -fit off`, con offload parcial a CPU de expertos enrutados de capas superiores en niveles por encima de 140 GB), comparando log-probabilidades contra los pesos nativos BF16 + OCP MXFP4 de PyTorch sobre WikiText-2 (80x512), Mistral v15 chat (40x512) y texto held-out (40x512).

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (Low, High, Max).
- Programación y tareas de código, con especial énfasis del modelo base en cargas de trabajo de coding.
- Uso de herramientas (tool calling) y razonamiento multi-paso para tareas de largo horizonte.
- Capacidades agénticas y flujos de trabajo multi-paso.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Copilotos de programación: el modelo base está optimizado para coding y soporta tool calling, lo que permite integrarlo en asistentes de IDE que generan código, ejecutan herramientas y resuelven tareas de varios pasos con contexto de 1M tokens.
- Flujos agénticos de largo horizonte: con 1M tokens de contexto y razonamiento multi-paso, puede gestionar sesiones agénticas extendidas que mantienen estado a lo largo de muchas interacciones.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada sin fragmentación.
- Automatización con entrada de imagen: al aceptar texto e imagen, puede extraer información de capturas, diagramas o documentos escaneados y continuar el razonamiento en texto.
- Despliegue en entornos con memoria limitada: los niveles IQ2_XXS (124,7 GB) e IQ2_XS (138,2 GB) permiten ejecutar el modelo en configuraciones que no admitirían los pesos completos, usando llama.cpp con offload parcial a CPU.
- Atención al cliente técnica multi-turno: el contexto largo y el soporte de tool calling permiten conversaciones multi-turno con acceso a herramientas de consulta de estado o documentación.
- Evaluación e investigación de cuantización: los cuatro niveles con métricas KL y acuerdo top-1 publicadas sirven para estudiar el compromiso precisión-tamaño en modelos MoE de gran escala.

## Benchmarks y rendimiento

Mediciones de cuantización frente a log-probabilidades de referencia (BF16 + OCP MXFP4 nativo en PyTorch), en NVIDIA H200 con llama.cpp:

| Cuantizacion | Tamano | bpw | Mean KL | Mean top-1 | Answers | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO Q3_K_XL | 192,104 GB | 3,64 | 0,103771 | 91,11% | 7/7 | 5/5 |
| GSQ-RCO IQ3_XXS | 175,192 GB | 3,32 | 0,154896 | 89,13% | 7/7 | 4/5 |
| GSQ-RCO IQ2_XS | 138,198 GB | 2,62 | 0,268870 | 85,08% | 7/7 | 5/5 |
| GSQ-RCO IQ2_XXS | 124,707 GB | 2,36 | 0,292692 | 84,39% | 7/7 | 5/5 |

Comparaciones publicadas por el autor frente a la cuantización estándar del mismo modelo base:

| Comparacion | GSQ-RCO | Estandar |
|---|---:|---:|
| IQ3_XXS mean KL (175 GB) | 0,155 | 0,126 |
| IQ3_XXS WikiText-2 KL | 0,095 | 0,157 |
| IQ3_XXS chat KL | 0,045 | 0,071 |
| IQ3_XXS held-out text KL | 0,325 | 0,150 |
| Q3_K_XL mean KL | 0,104 | 0,071 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 124,7 GB (IQ2_XXS) y 192,1 GB (Q3_K_XL) solo para pesos, más overhead de contexto KV y activaciones.
- GPU recomendadas: el modelo base indica 8xH100, 4xH200, 2xB200 o 2xB300; las mediciones de esta cuantización se hicieron en una H200 con offload parcial a CPU de expertos enrutados de capas superiores en niveles por encima de 140 GB.
- Cabe en GPU consumer: no en una sola GPU consumer; los niveles más pequeños (124,7 GB) requieren al menos configuraciones multi-GPU o memoria unificada de gran capacidad.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-ngl 99 -fa on`; también descarga vía `hf download` incluyendo el subdirectorio del nivel deseado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF | 422,1B totales / 24,1B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | GGUF | Cuantización mixta Fisher-KL; 4 niveles de 124,7 a 192,1 GB |
| NemoChonk-Flash-422B-A24B-Preview-GGUF (estandar) | 422,1B totales / 24,1B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | GGUF | Cuantización estándar del mismo base; menor KL medio en IQ3_XXS y Q3_K_XL según el autor |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | BF16 + OCP MXFP4 | Modelo base original de Mistral AI y NVIDIA |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que los niveles por debajo de 4,5 bpw están pensados para configuraciones con memoria limitada, con la consiguiente pérdida de precisión frente al modelo original.
- En IQ3_XXS a 175 GB, la cuantización estándar tiene menor KL medio (0,126 frente a 0,155); GSQ-RCO mejora en WikiText-2 y chat pero empeora en texto held-out (0,325 frente a 0,150). Lo mismo ocurre en Q3_K_XL (0,104 frente a 0,071).
- El modelo base no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: la licencia Mistral 5 Ecosystem Open Weight License puede imponer condiciones específicas para uso comercial; es necesario revisar LICENSE.md antes de desplegar en producción.
- Los pesos son una cuantización de terceros (Xylolabs); la precisión depende del nivel elegido y de la configuración de llama.cpp empleada.
- El modelo base requiere hardware de gran escala (8xH100, 4xH200, 2xB200 o 2xB300); esta cuantización reduce el requisito de memoria pero no elimina la necesidad de configuraciones multi-GPU o memoria unificada de más de 120 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantización estándar del mismo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-gsq-rco-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
- Benchmarks detallados: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio de Hugging Face)
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
