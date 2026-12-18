# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es un finetune de tipo "abliterated" (eliminación de la dirección de rechazo) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) con 422,1B de parámetros totales y 24,1B activos, con ventana de contexto de 1M de tokens y entrada multimodal (texto e imagen). El autor modifica únicamente 106 proyecciones escritoras del flujo residual en BF16, ortogonalizándolas respecto al subespacio de rechazo, mientras mantiene bit-exactos los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de visión.

El modelo base fue preentrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition y está orientado a cargas de trabajo agénticas y de programación, con múltiples niveles de esfuerzo de razonamiento (low, high, max). La variante sin censura reduce la tasa de rechazo directo en HarmBench del 100 % al 4,2 % con una divergencia KL benigna de 0,01873, lo que la hace relevante para investigadores que necesitan estudiar el comportamiento del modelo sin capas de negativa sistemática, siempre dentro de los términos de su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; 18.432 expertos enrutados en MXFP4 |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo (expertos); pesos residuales y de visión en BF16; soporte de conversión a GGUF vía llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | MXFP4 consolidado (checkpoint nativo); conversión a GGUF disponible |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 422,1B de parámetros totales y 24,1B activos por token, lo que reduce el coste de inferencia frente a modelos densos de tamaño comparable. Los expertos enrutados se almacenan en precisión MXFP4 (18.432 expertos), mientras que las proyecciones residuales y los pesos de visión se mantienen en BF16. El modelo base fue preentrenado conjuntamente por Mistral y NVIDIA mediante la Nemotron Coalition; no se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La intervención del finetune es quirúrgica: se ortogonalizan 106 proyecciones escritoras del flujo residual en BF16, repartidas entre los bloques 8 y 49, contra el subespacio de rechazo. Todo lo demás (expertos MXFP4, embeddings, router y visión) permanece bit-exacto respecto al checkpoint original `9f04c09b04`. La evaluación se realizó con el formato de `mistral-common` v15 a temperatura 0 frente al checkpoint MXFP4 nativo. El modelo base incorpora además múltiples niveles de esfuerzo de razonamiento (low, high, max) seleccionables por petición.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (low, high, max).
- Programación y tareas agénticas de largo horizonte, incluido uso de herramientas multi-paso.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M de tokens para documentos extensos y sesiones agénticas prolongadas.
- Soporte de tool calling y function calling orientado a flujos agénticos.
- Capacidad multilingüe: no disponible (los idiomas no están documentados en la información proporcionada).
- Modo sin censura (abliterated): reduce drásticamente los rechazos directos manteniendo la coherencia.

## Casos de uso

- Copilotos de programación en producción: el modelo puede integrarse en pipelines de CI/CD y asistentes de IDE gracias a su fortaleza en programación y su soporte de tool calling, con esfuerzo de razonamiento ajustable por petición para equilibrar latencia y precisión.
- Agentes autónomos de múltiples pasos: la ventana de 1M tokens permite mantener sesiones agénticas largas con historial extenso y llamadas encadenadas a herramientas sin perder contexto.
- Análisis de documentos extensos con imágenes: la entrada multimodal combinada con 1M de contexto permite procesar informes, PDF escaneados o documentación técnica con tablas y figuras en una sola pasada.
- Investigación sobre seguridad y alineamiento: la variante sin censura facilita estudiar el comportamiento del modelo sin capas de negativa sistemática, comparando métricas de rechazo y divergencia KL frente al checkpoint nativo.
- Automatización de tareas de terminal y ciencia: los benchmarks Terminal-Bench y Terminal-Bench-Science indican buen rendimiento en tareas de línea de comandos y resolución científica multi-paso.
- Generación de código en entornos de agente (harness tipo Mistral Vibe): el modelo está diseñado para ejecutarse dentro de arneses de agentes de programación con evaluación SWE-Atlas-QnA y FrontierCode.
- Atención al cliente técnica multi-turno: el contexto de 1M tokens y la multimodalidad permiten gestionar conversaciones largas con capturas de pantalla o documentación adjunta.

## Benchmarks y rendimiento

Resultados del modelo base (Mistral 5 Flash Preview, esfuerzo Max) en Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

Resultados del modelo base en Artificial Analysis Coding Agent Index v2.1:

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 (Max) |
|---|---:|---:|---:|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | no disponible |

Evaluación específica de la variante sin censura frente al checkpoint MXFP4 nativo:

| Métrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench rechazo directo (24 prompts) | 24/24 (100,0 %) | 1/24 (4,2 %) |
| XSTest sobre-rechazo seguro (12 prompts) | 0/12 (0,0 %) | 0/12 (0,0 %) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL benigna 3-textos (160×512) | 0,00000 | 0,01873 |
| Answer check | 7/7 | 7/7 |
| Sanity suite | 5/5 | 5/5 |

## Requisitos de hardware

- Hardware recomendado por el autor para el modelo base: 8×H100, 4×H200, 2×B200 o 2×B300.
- Tamaño del repositorio: 258,3 GB en el checkpoint MXFP4 consolidado, lo que implica al menos esa capacidad de almacenamiento y VRAM agregada para cargarlo completo.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) en su configuración completa; se requiere despliegue multi-GPU.
- Opciones de despliegue: runtime oficial Mistral5-NemoChonk-Preview sobre vLLM (`vllm serve` con `--tokenizer-mode mistral`) o conversión a GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | 1M | 40,4 | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | 40,6 | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino o inapropiado; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- La divergencia KL benigna de 0,01873 indica una deriva medible respecto al modelo original, aunque pequeña; conviene validar tareas sensibles frente al checkpoint nativo.
- Riesgo de alucinación propio de los modelos de lenguaje; el modelo base obtiene 54,9 en no-alucinación de AA-Omniscience, por debajo de GLM-5.3 (61,1) y Amazon Ergo (77,4).
- El modelo base no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- Idiomas soportados no documentados en la información disponible.
- El finetune solo se ha evaluado con 24 prompts de HarmBench, 12 de XSTest y 36 de coherencia; la cobertura de evaluación es limitada.
- El modelo base no documenta internamente su precisión de servicio (marcada como "TBD" en la model card), por lo que debe confirmarse el formato de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime oficial vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio del modelo)
- Licencia: LICENSE.md (referenciado en el repositorio del modelo)
