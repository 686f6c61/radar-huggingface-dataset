# oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Ora-GGUF es una versión cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollada por Ora Computing a partir del modelo base de Meta Models. El modelo original tiene 27.854.794.240 parámetros (unos 27,9B) y está diseñado para tareas de razonamiento, uso de herramientas y procesamiento de imagen y texto (image-text-to-text).

Su relevancia actual radica en la drástica reducción de tamaño que logra la cuantización v2 de Ora Computing: las variantes de 3,1 y 2,5 bits por peso ocupan 10,74 GB y 8,88 GB respectivamente, frente a los 55,71 GB del original en BF16. Según la model card, la variante de 3,1 bpw conserva el 99,5 % de la precisión media en benchmarks, y la de 2,5 bpw conserva el 98,9 %, lo que permite ejecutar un modelo de casi 28B parámetros en hardware de consumo.

Los pesos están publicados bajo licencia Apache 2.0 y el repositorio acumula 198.772 descargas y 367 likes en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text) |
| Parámetros totales | 27.854.794.240 (~27,9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF de 3,1 bpw (v2) y 2,5 bpw (v2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamaño repo | 41,1 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (BF16, 55,71 GB) |

## Arquitectura y entrenamiento
No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base (tipo transformer, MoE, SSM o híbrido), ni sobre el número de tokens de entrenamiento, la composición del dataset o si se empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detalla la arquitectura del codificador de visión, salvo que se distribuye como fichero separado y no forma parte de este repositorio de cuantizaciones.

En cuanto a la innovación técnica de esta versión, se documenta una cuantización en dos variantes (v2) con objetivos de bits por peso: 3,08 bpw en la de 3,1 y 2,55 bpw en la de 2,5. La model card indica que la variante de 3,1 bpw tiene una divergencia KL de 0,049 (un 26 % inferior a Unsloth UD-IQ2_XXS), un 17 % menos de KL en ingeniería de software y trazas de razonamiento matemático entre un 4 y un 9 % más cortas que en la v1. La variante de 2,5 bpw reproduce resultados de nivel BF16 en codificación agéntica de largo horizonte, con 74,2 % en Terminal-Bench 2.1 y 68,1 % en DeepSWE v1.1.

## Capacidades
- Generación de texto y razonamiento, con énfasis declarado en razonamiento matemático y científico (AIME26, GPQA Diamond en los benchmarks).
- Generación de código y resolución de problemas de programación (MBPP+, LiveCodeBench v6).
- Soporte de tool calling y function calling (BFCL single-turn y multi-turn, tau2-bench retail).
- Razonamiento agéntico multi-paso y de largo horizonte (Terminal-Bench 2.1, DeepSWE v1.1).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), con la salvedad de que el codificador de visión se distribuye en un fichero aparte.
- Modo conversacional (etiqueta conversational).
- Etiquetas think para razonamiento explícito, según la model card del modelo base citada en la documentación.

## Casos de uso
- Asistente de programación en local: con 8,88–10,74 GB de pesos es viable ejecutar el modelo en una GPU de consumo, integrándolo en editores o extensions que requieren suggest/complete code y explicación técnica offline, gracias a sus resultados cercanos al BF16 en MBPP+ (92,1–93,7 %) y LiveCodeBench v6 (90,0–90,6 %).
- Agentes de automatización de tareas de terminal: el modelo obtiene 74,2 % en Terminal-Bench 2.1 y 68,1 % en DeepSWE v1.1 en la variante de 2,5 bpw, lo que lo hace apto para pipelines agénticos que ejecutan comandos, editan ficheros y depuran errores en entornos aislados.
- Atención al cliente con tool calling: el uso de herramientas y la gestión de diálogo multi-turno (BFCL multi-turn y tau2-bench retail con 83,6–84,2 %) lo sitúan como candidato para bots que consultan APIs de pedidos, facturación o devoluciones.
- Razonamiento matemático y científico en entornos sin conexión: AIME26 (95,4–97,5 %) y GPQA Diamond (86,9–88,6 %) permiten usarlo como tutor o asistente en investigación con datos sensibles que no pueden salir de la máquina local.
- Análisis de documentos con imagen y texto: al soportar image-text-to-text (con el codificador de visión adicional) se puede usar para extraer información de capturas, formularios o diagramas combinados con contexto textual en pipelines internos.
- Generación de código en CI/CD con soporte de function calling: además de completar código, el modelo puede emitir llamadas a herramientas estructuradas, lo que facilita integrarlo en pasos automáticos de revisión o generación de parches en pipelines de integración continua.
- Despliegue en portátiles o estaciones de trabajo con llama.cpp: los GGUF permiten ejecutar el modelo con CPU+GPU mixto o solo CPU en equipos con 16–32 GB de RAM, algo imposible con el original de 55,71 GB.

## Benchmarks y rendimiento
Los datos están extraídos de la model card del repositorio de cuantización y comparan el original BF16, dos GGUF similares en tamaño de terceros y las dos cuantizaciones de Ora Computing. Valores en porcentaje; mayor es mejor. La model card aclara que la retención de precisión se calcula como media de cada benchmark dividida por la del original sobre los ocho benchmarks.

| Benchmark | Original BF16 (55,71 GB) | Unsloth UD-IQ2_XXS (10,74 GB) | ISTA GSQ-RCO IQ2_XS (10,99 GB) | Ora 3,1 bpw v2 (10,74 GB) | Ora 2,5 bpw v2 (8,88 GB) |
|---|---|---|---|---|---|
| IFEval (prompt-level strict) | 89,5 | 90,4 | 88,5 | 89,3 | 91,1 |
| MBPP+ (pass@1) | 94,2 | 92,6 | 90,7 | 93,7 | 92,1 |
| AIME26 (avg@8) | 97,9 | 97,1 | 94,2 | 97,5 | 95,4 |
| GPQA Diamond (avg@8) | 90,1 | 89,7 | 87,3 | 88,6 | 86,9 |
| LiveCodeBench v6 (avg@4) | 89,6 | 90,4 | 88,7 | 90,6 | 90,0 |
| tau2-bench retail (avg@4) | 86,8 | 84,4 | 84,0 | 84,2 | 83,6 |
| BFCL single-turn | 79,1 | 79,7 | 77,4 | 77,9 | 78,9 |
| BFCL multi-turn | (no disponible en el texto extraído) | — | — | — | — |

Métricas adicionales declaradas en la model card: retención media de precisión del 99,5 % para 3,1 bpw y 98,9 % para 2,5 bpw; KL de 0,049 en 3,1 bpw (26 % menor que Unsloth UD-IQ2_XXS); 74,2 % en Terminal-Bench 2.1 y 68,1 % en DeepSWE v1.1 para la variante de 2,5 bpw.

## Requisitos de hardware
- VRAM para los pesos: ~10,74 GB para GGUF 3,1 bpw y ~8,88 GB para 2,5 bpw (solo el modelo de lenguaje). Hay que sumar el codificador de visión (en fichero aparte, tamaño no disponible en la información proporcionada) y la caché KV, cuyo tamaño depende del contexto configurado.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM (RTX 3060 12 GB, RTX 4070/4080, RTX 4090, A10, L4, A100, H100) para las cuantizaciones de 2,5–3,1 bpw con contexto moderado.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM para las cuantizaciones de 2,5 y 3,1 bpw; en tarjetas de 8 GB haría falta descarga parcial a CPU o reducir el contexto de la caché KV.
- Despliegue: llama.cpp como runtime principal (el repo declara library_name: gguf), con posibilidad de usar servidor llama.cpp o bindings; también encaja en herramientas compatibles con GGUF (Ollama, LM Studio, text-generation-webui) aunque la model card solo cita llama.cpp. No se cita soporte directo de vLLM o TGI, que en general no cargan GGUF de forma nativa.
- Latencia y throughput: no disponible en la información proporcionada.
- Se recomienda verificar en la model card del base si existe un fichero de visión separado y sus requisitos, porque este repositorio no lo incluye.

## Comparativa con modelos similares
La comparativa más directa se hace con cuantizaciones GGUF de tamaño comparable del mismo modelo base (datos tomados de la tabla de benchmarks):

| Modelo | Formato y tamaño | Retención de precisión | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | BF16, 55,71 GB | 100 % (referencia) | Apache 2.0 | Hugging Face (meta-models/Muse-Glimmer-1.5-30B) |
| Unsloth UD-IQ2_XXS | GGUF, 10,74 GB | algo menor que 3,1 bpw v2; inferior en tau2-bench retail y AIME26, superior en IFEval y BFCL single-turn | Apache 2.0 (según etiqueta del repo) | huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF |
| ISTA-DASLab GSQ-RCO IQ2_XS | GGUF, 10,99 GB | inferior en casi todos los benchmarks frente a 3,1 bpw v2 | Apache 2.0 (según etiqueta del repo) | huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |
| Muse-Glimmer-1.5-30B-Ora-2.5bpw v2 | GGUF, 8,88 GB (~2 GB menor que las dos anteriores) | 98,9 % medio | Apache 2.0 | Hugging Face (oracomputing) |

No se dispone de comparación con otros modelos (de otros proveedores) en la información proporcionada.

## Limitaciones y advertencias
- La información proporcionada no detalla sesgos conocidos del modelo base; no hay documentación accesible en este repositorio sobre composición del dataset ni evaluación de sesgos.
- Riesgo de alucinación no cuantificado en la model card: al ser una cuantización que conserva ~99 % de benchmarks, el riesgo es comparable al del original, pero los benchmarks no miden alucinación ni factuality abierta.
- Idiomas: no se declara la lista de idiomas soportados; los benchmarks citados son principalmente en inglés y no hay evaluación multilingüe.
- Longitud de contexto: no disponible; cualquier configuración debe validarse empíricamente y ajustar la caché KV en VRAM.
- Limitación multimodal: el codificador de visión no está en este repositorio; hay que obtenerlo aparte para usar image-text-to-text, y la calidad de la cuantización de visión no está documentada.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar los términos del repo base y de las dependencias.
- Las variantes de 2,5 bpw muestran caídas más pronunciadas en tareas matemáticas y científicas (AIME26 95,4 frente a 97,5 de 3,1 bpw, y GPQA Diamond 86,9 frente a 88,6); para uso intensivo en razonamiento es preferible la variante de 3,1 bpw.
- Debe respetarse la convención de etiquetas think al integrarlo en aplicaciones que hagan parsing de las respuestas, para separar razonamiento y respuesta final.
- En producción conviene validar el rendimiento con prompts propios porque las cifras de la model card provienen del autor del repo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Cuantización de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto de Ora Computing: https://www.oracomputing.com/en/contact
