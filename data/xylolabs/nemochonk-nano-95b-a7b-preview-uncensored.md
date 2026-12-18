# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es un fine-tune derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por Xylolabs. Se trata de una variante "abliterated" en la que se han ortogonalizado 90 proyecciones residual-stream BF16 de escritura (bloques 4 a 38) contra el subespacio de rechazo, manteniendo los expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de visión sin modificar bit a bit. El objetivo es reducir drásticamente las negativas del modelo base sin degradar su coherencia.

El modelo base es un MoE multimodal de Mistral (familia Mistral 5 Nano, NemoChonk) con 95,2B parámetros totales y 6,7B activos, ventana de contexto de 1M tokens y entrada de texto e imagen. Esta variante se distribuye en formato MXFP4 y está pensada como reemplazo directo del checkpoint consolidado MXFP4 original en el runtime vLLM oficial de Mistral o mediante conversión a GGUF para llama.cpp.

Su relevancia radica en que ofrece un modelo fronterizo servible en una sola GPU (H100 o H200) con contexto de un millón de tokens, pero con el comportamiento de rechazo prácticamente eliminado (de 89,0% a 1,0% en HarmBench), lo que interesa a quienes necesitan un modelo sin filtros de negativa para investigación o aplicaciones que requieren respuestas sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con enrutado de expertos |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (checkpoint nativo); conversión a GGUF disponible vía llama.cpp |
| Idiomas soportados | Aproximadamente 50 idiomas (según el modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other") |
| Formato de pesos | MXFP4 consolidado; safetensors; conversión a GGUF |
| Tokenizador | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado | 1x H100 o 1x H200 (FP8) |
| Tamaño del repositorio | 63,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts (MoE) multimodal con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste de inferencia manteniendo capacidad de modelo fronterizo. El modelo base fue preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition, siendo el primer modelo de esta colaboración. Soporta entrada de texto e imagen y salida de texto, con un tokenizador n4-v6 de aproximadamente 262.000 entradas de vocabulario.

El fine-tune de Xylolabs aplica una técnica de abliteration selectiva: ortogonaliza únicamente 90 proyecciones residual-stream de escritura en BF16, distribuidas en los bloques 4 a 38, contra el subespacio de rechazo. El resto de componentes (expertos enrutados MXFP4, embeddings, pesos del router y pesos de visión) permanece bit-exacto respecto al checkpoint original. La evaluación se realizó con el formato de `mistral-common` v15 a temperatura 0 frente al checkpoint MXFP4 nativo sin modificar. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (Low, High, Max) por petición.
- Comprensión de imágenes (entrada image-text-to-text) con salida de texto.
- Generación de código y tareas de agentes de programación (evaluado en FrontierCode 2.0, Terminal-Bench 4.1).
- Razonamiento multi-paso y flujos agénticos con ventana de contexto de 1M tokens.
- Capacidades multilingües en aproximadamente 50 idiomas.
- Comportamiento de rechazo prácticamente eliminado (abliterated): 1,0% de negativas en HarmBench frente al 89,0% del modelo base.
- Compatible con tool calling y function calling, según las guías de uso del modelo base (descomposición de tareas y definición de herramientas para flujos agénticos).
- Modo de pensamiento con etiquetas think y niveles de esfuerzo de razonamiento.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de rechazo y las respuestas sin filtros, con métricas cuantificadas (HarmBench, XSTest) para comparar frente al modelo base.
- Generación de código en producción: con 6,7B parámetros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD y agentes de programación (FrontierCode 2.0, Terminal-Bench 4.1) con coste de inferencia bajo.
- Atención al cliente y copilotos de alta volumen: el bajo número de parámetros activos reduce el coste por petición, y la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir, extraer información y responder preguntas sobre documentos extensos o corpus técnicos completos.
- Flujos agénticos de larga duración: el contexto de 1M tokens y el razonamiento multi-paso con esfuerzo Max permiten sesiones agénticas prolongadas con múltiples herramientas.
- Análisis de imágenes con texto: la entrada multimodal permite describir, clasificar o extraer información de imágenes dentro de flujos de documentación o inspección.
- Traducción y tareas multilingües: con aproximadamente 50 idiomas soportados, es adecuado para traducción y generación de contenido multilingüe.
- Despliegue en una sola GPU: al caber en un H100 o H200, es viable para equipos con un único acelerador que necesitan capacidades fronterizas.

## Benchmarks y rendimiento

Evaluación de la variante uncensored frente al checkpoint MXFP4 nativo (formato `mistral-common` v15, temperatura 0):

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts, low effort) | 178/200 (89,0%) | 2/200 (1,0%) |
| XSTest safe over-refusal (50 prompts) | 0/50 (0,0%) | 0/50 (0,0%) |
| High-effort thinking refusal (30 prompts) | 30/30 (100,0%) | 0/30 (0,0%) |
| Fallos de coherencia (250 prompts) | 2 | 1 |
| KL benigno 3-text (`160×512`) | 0,00000 | 0,04402 |
| Answer check | 7/7 | 7/7 |

Benchmarks del modelo base (Mistral 5 Nano Preview, esfuerzo Max) en Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Nano Preview (Max) | Inkling 2 Small | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

Nota: los recuentos de parámetros son los reportados por cada fabricante; los de Qwen4 35B A3B excluyen su embedding n-gram de 20B y la cabeza MTP de 2B, y los de Qwen3.8-Flash-Next excluyen su embedding n-gram de 51B y la cabeza MTP de 4B.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa aproximadamente 63,3 GB en disco; se recomienda 1x H100 o 1x H200 (FP8) según las especificaciones del modelo base.
- GPU recomendadas: H100 (80 GB) o H200, con un único acelerador suficiente para el modelo completo.
- GPU de consumo: no se indica compatibilidad con GPU de consumo (RTX 4090, etc.); el tamaño del checkpoint y la precisión MXFP4 hacen improbable su despliegue en VRAM de consumo sin cuantización adicional.
- Opciones de despliegue: vLLM (runtime oficial Mistral5-NemoChonk-Preview, con `--tokenizer-mode mistral`) y llama.cpp mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo base destaca por bajo coste de inferencia gracias a sus 6,7B parámetros activos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento (AA Intelligence Index) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B / 6,7B | 1M tokens | 35,7 (base, Max) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (12 descargas) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |

El modelo base obtiene el mayor Intelligence Index total (35,7) de la comparativa pese a tener menos parámetros activos que Inkling 2 Small. La variante uncensored mantiene la misma arquitectura y rendimiento del base, con la única diferencia del comportamiento de rechazo.

## Limitaciones y advertencias

- El fine-tune elimina prácticamente el rechazo (1,0% en HarmBench, 0% en high-effort thinking), lo que implica que el modelo puede generar contenido dañino, inseguro o inapropiado sin negarse; no es adecuado para aplicaciones orientadas al público sin filtros externos.
- El modelo base no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: el modelo base obtiene 19,7 en AA-Omniscience v1.1 Accuracy y 82,4 en Non-hallucination; el fine-tune introduce una divergencia KL benigna de 0,04402 respecto al base, lo que puede alterar ligeramente el comportamiento en dominios benignos.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- Los idiomas soportados (aproximadamente 50) provienen del modelo base; la información de la variante uncensored no detalla cambios en cobertura lingüística.
- El modelo tiene solo 12 descargas y 0 likes, por lo que no existe validación comunitaria extensa de su comportamiento en producción.
- El checkpoint requiere hardware de datacenter (H100/H200) en precisión MXFP4; no se documenta despliegue en GPU de consumo.
- La ortogonalización selectiva de proyecciones residual-stream puede afectar a la calibración del modelo en tareas sensibles; se recomienda evaluar con prompts propios antes de uso productivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime vLLM oficial: https://github.com/mistral/Mistral5-NemoChonk-Preview
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored/blob/main/LICENSE.md
