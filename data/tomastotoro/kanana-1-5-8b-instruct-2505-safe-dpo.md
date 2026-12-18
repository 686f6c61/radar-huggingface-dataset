# tomastotoro/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

`tomastotoro/kanana-1.5-8b-instruct-2505-Safe-DPO` es un checkpoint de 8.030.285.824 parÃ¡metros (~8,03 B) subido al Hub de Hugging Face por el usuario `tomastotoro`. Se presenta como un ajuste fino del modelo `tomastotoro/kanana-1.5-8b-instruct-2505-Safe-DPO` (el propio repositorio se referencia a sÃ­ mismo como `base_model`), entrenado con Unsloth y la librerÃ­a TRL de Hugging Face, que segÃºn la model card permite entrenar "2x mÃ¡s rÃ¡pido". La arquitectura declarada en las etiquetas es tipo LLaMA y el pipeline es `text-generation`.

El repositorio ocupa 16,1 GB, lo que corresponde a pesos en precisiÃ³n bf16/fp16 (8,03 B Ã— 2 bytes â‰ˆ 16,06 GB) mÃ¡s ficheros auxiliares. La licencia es Apache 2.0 y el Ãºnico idioma declarado es inglÃ©s (`en`). El modelo no registra descargas ni "likes" en el momento de la consulta (0 y 0), y la model card no incluye informaciÃ³n sobre datos de entrenamiento, contexto, benchmarks ni detalles del ajuste DPO mÃ¡s allÃ¡ del nombre.

Su relevancia es limitada y de carÃ¡cter experimental: se trata de un derivado comunitario de la familia Kanana 1.5 de 8 B, con un ajuste orientado a seguridad (el sufijo "Safe-DPO" sugiere optimizaciÃ³n por preferencias directa sobre un modelo alineado para seguridad), pero sin documentaciÃ³n tÃ©cnica que permita validar el proceso. Debe tratarse como un artefacto a evaluar antes de cualquier uso en producciÃ³n.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (segÃºn etiqueta `llama` del Hub); detalles internos no disponibles |
| Parametros totales | 8.030.285.824 (~8,03 B) |
| Parametros activos | No aplica (no es MoE segÃºn la informaciÃ³n disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene pesos safetensors en precisiÃ³n completa (16,1 GB) |
| Idiomas soportados | InglÃ©s (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librerÃ­a `transformers`) |
| TamaÃ±o del repositorio | 16,1 GB |
| Pipeline | text-generation |
| Modelo base declarado | `tomastotoro/kanana-1.5-8b-instruct-2505-Safe-DPO` (autorreferencia) |
| Etiquetas | transformers, safetensors, llama, text-generation, text-generation-inference, unsloth, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La informaciÃ³n disponible indica Ãºnicamente que se trata de un modelo de arquitectura LLaMA (tag `llama`) con 8,03 B de parÃ¡metros totales, orientado a generaciÃ³n de texto conversacional. El ajuste se realizÃ³ con Unsloth y la librerÃ­a TRL de Hugging Face, segÃºn la propia model card, que menciona un entrenamiento "2x mÃ¡s rÃ¡pido" gracias a Unsloth. No se especifican el nÃºmero de tokens de entrenamiento, la composiciÃ³n del dataset, el mÃ©todo exacto de ajuste (aunque el nombre "Safe-DPO" apunta a DPO, *Direct Preference Optimization*) ni hiperparÃ¡metros como tasa de aprendizaje, LoRA o rango de adaptadores.

No hay informaciÃ³n sobre innovaciones tÃ©cnicas adicionales (decodificaciÃ³n especulativa, atenciÃ³n lineal, mezcla de expertos, etc.). El campo `base_model` del repositorio apunta al propio repositorio, lo que sugiere un error de configuraciÃ³n en los metadatos o una subida de un checkpoint derivado de otro modelo no identificado. La falta de documentaciÃ³n sobre el proceso de alineaciÃ³n impide verificar quÃ© comportamientos de seguridad se han reforzado ni con quÃ© datos.

## Capacidades

- GeneraciÃ³n de texto conversacional en inglÃ©s (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste orientado a seguridad segÃºn el nombre del checkpoint ("Safe-DPO"); el alcance real de esta alineaciÃ³n no estÃ¡ documentado.
- Compatible con `text-generation-inference` y `transformers`, segÃºn las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible en la informaciÃ³n proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingÃ¼es: limitadas al inglÃ©s segÃºn el campo `language: en`.
- Capacidades especiales (modo thinking, visiÃ³n, audio): no disponibles.

## Casos de uso

- **EvaluaciÃ³n comparativa de alineaciÃ³n en seguridad**: el checkpoint puede usarse en experimentos controlados para medir cÃ³mo un ajuste DPO sobre un modelo de 8 B altera las tasas de rechazo y la utilidad en prompts sensibles, comparÃ¡ndolo con el modelo base original.
- **Prototipado conversacional en inglÃ©s**: al ser un modelo de 8 B con pesos safetensors y licencia Apache 2.0, es adecuado para montar un chatbot de pruebas en local con `transformers` o `text-generation-inference` antes de decidir si se adopta en producciÃ³n.
- **InvestigaciÃ³n acadÃ©mica sobre ajuste fino eficiente**: al haberse entrenado con Unsloth y TRL, sirve como referencia reproducible para estudiar el impacto de LoRA/DPO en modelos de 8 B con recursos de GPU limitados.
- **GeneraciÃ³n de texto asistida en pipelines de datos**: puede integrarse en tareas de resumen, reescritura o clasificaciÃ³n de textos en inglÃ©s mediante la API de `transformers`, siempre que se valide la calidad frente a alternativas mÃ¡s documentadas.
- **Base para nuevos ajustes comunitarios**: su licencia Apache 2.0 y su tamaÃ±o (8 B) permiten reutilizarlo como punto de partida para ajustes especÃ­ficos de dominio en inglÃ©s, con un coste de inferencia moderado.
- **Banco de pruebas de seguridad en LLM**: el sufijo "Safe-DPO" lo hace candidato para pruebas de robustez frente a *jailbreaks* y prompts adversarios, midiendo si el ajuste de preferencias reduce respuestas inseguras sin degradar la utilidad general.
- **Despliegue en entornos con GPU de gama media**: con 8,03 B de parÃ¡metros, puede ejecutarse cuantizado en GPUs consumer (ver secciÃ³n de hardware) para demos internas o entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, y el repositorio no aporta mÃ©tricas de ningÃºn tipo.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en bf16/fp16 (~16 GB), se necesitan aproximadamente 16-18 GB de VRAM para cargar el modelo completo sin cuantizar. En cuantizaciÃ³n de 8 bits (int8/FP8) bajarÃ­a a ~8-9 GB, y en 4 bits (GPTQ/AWQ/GGUF Q4) a ~5-6 GB, aunque el repositorio no publica versiones cuantizadas.
- **GPU recomendadas**: A100 40 GB, H100 80 GB o L40S para precisiÃ³n completa con margen para contexto largo; A10G 24 GB o RTX 4090 24 GB para bf16 con contexto moderado.
- **Cabe en GPU consumer**: sÃ­, en RTX 4090 (24 GB) en bf16; en RTX 3090 (24 GB) o RTX 4080 (16 GB) requerirÃ­a cuantizaciÃ³n a 8 o 4 bits.
- **Opciones de despliegue**: `transformers` (librerÃ­a declarada), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente `llama.cpp`/Ollama/vLLM si se generan conversiones GGUF o cuantizaciones, aunque el repo no las incluye.
- **Latencia y throughput**: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| tomastotoro/kanana-1.5-8b-instruct-2505-Safe-DPO | 8,03 B | No disponible | Apache 2.0 | Minima (model card generica de Unsloth) | Hub, 0 descargas |
| Kanana 1.5 8B Instruct (familia original, Kakao) | ~8 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| Llama 3.1 8B Instruct (Meta) | 8,03 B | 128 K | Llama 3.1 Community License | Extensa, con benchmarks | Amplia |
| Mistral 7B Instruct v0.3 | 7,24 B | 32 K | Apache 2.0 | Extensa, con benchmarks | Amplia |

La comparativa se limita a referencias de la misma categorÃ­a (modelos densos de 7-8 B orientados a instrucciones): el checkpoint de `tomastotoro` carece de contexto declarado, benchmarks y documentaciÃ³n de alineaciÃ³n, por lo que no es posible una comparaciÃ³n cuantitativa rigurosa. La familia Kanana original no dispone de datos verificados en la informaciÃ³n proporcionada para esta ficha.

## Limitaciones y advertencias

- **DocumentaciÃ³n insuficiente**: la model card es la plantilla automÃ¡tica de Unsloth; no hay informaciÃ³n sobre datos de entrenamiento, contexto, alineaciÃ³n ni evaluaciones.
- **Base autorreferenciada**: el campo `base_model` apunta al propio repositorio, lo que indica metadatos inconsistentes y dificulta rastrear el linaje real del modelo.
- **Riesgo de alucinaciÃ³n**: no evaluado; al no haber benchmarks ni anÃ¡lisis de calidad, se desconoce la fiabilidad factual del modelo.
- **Sesgos conocidos**: no documentados. Al derivar de un ajuste DPO orientado a seguridad, puede presentar rechazos excesivos (*over-refusal*) en prompts legÃ­timos, aunque no hay evidencia publicada.
- **Idioma**: solo inglÃ©s declarado; el rendimiento en castellano u otros idiomas no estÃ¡ garantizado.
- **Contexto**: no disponible; no se debe asumir una ventana larga sin verificaciÃ³n empÃ­rica.
- **Licencia**: Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base original (Kanana 1.5) no imponga restricciones adicionales no reflejadas en este repositorio.
- **AdopciÃ³n**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento.
- **ProducciÃ³n**: no recomendado sin evaluaciÃ³n previa de calidad, seguridad y latencia; el repositorio no incluye versiones cuantizadas ni scripts de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tomastotoro/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (repositorio de la librerÃ­a de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face (librerÃ­a mencionada en la model card): https://github.com/huggingface/trl
- No se han encontrado otros enlaces (paper, blog, demo) en la informaciÃ³n proporcionada.
