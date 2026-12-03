# orcarouter/Qwen3.8-Flash-Next-Uncensored-FP8

## Resumen
Qwen3.8-Flash-Next-Uncensored-FP8 es una variante cuantizada en FP8 con bloques (block-FP8) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario orcarouter en Hugging Face. Se trata de un modelo de lenguaje y vision de tipo Mixture of Experts (MoE) con aproximadamente 180.000 millones de parametros totales, derivado de la familia Qwen y orientado a tareas multimodales de imagen-a-texto, razonamiento, function calling y generacion de codigo. La modificacion principal respecto al modelo base es la eliminacion de los mecanismos de rechazo o alineacion restrictiva (abliteration), lo que da lugar a una version "uncensored" pensada explicitamente para red-teaming y evaluacion de seguridad de IA.

El modelo conserva la licencia Apache 2.0 del base y se distribuye en formato safetensors con pesos FP8, lo que reduce el espacio en disco a 185,6 GB frente a los aproximadamente 360 GB que ocuparia en BF16. Incorpora soporte para decodificacion especulativa mediante multi-token prediction (MTP) y esta preparado para servirse con vLLM. Su publicacion es relevante porque combina un modelo MoE multimodal de gran escala con una cuantizacion FP8 lista para produccion, aunque su naturaleza "uncensored" y el acceso restringido (gated) condicionan fuertemente su uso.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face; no se ha proporcionado documentacion tecnica adicional, resultados de benchmarks ni detalles sobre el dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, transformer con vision-language (etiqueta `qwen4_exp`, `moe`) |
| Parametros totales | 179.999.981.459 (~180 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con block-FP8 (pesos publicados); no se documentan otras variantes en el repo |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (block-FP8), compatible con transformers y vLLM |

## Arquitectura y entrenamiento
El modelo es una variante del Qwen3.8-Flash-Next, un MoE multimodal de ~180.000 millones de parametros totales segun los datos de safetensors. La etiqueta `qwen4_exp` y la nomenclatura "Flash-Next" sugieren una generacion experimental dentro de la familia Qwen, con soporte de vision (pipeline `image-text-to-text`) y de decodificacion especulativa mediante multi-token prediction (MTP), tal como indica la etiqueta `mtp`. La cuantizacion aplicada es FP8 por bloques (block-FP8), un esquema que reduce el peso a 185,6 GB manteniendo precision numerica suficiente para inferencia en GPUs con soporte FP8 (H100, H200, B200 y similares).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre las etapas de RLHF, DPO o alineacion del modelo base. La modificacion "uncensored" (abliterated) implica la eliminacion o supresion de las capas o direcciones de activacion asociadas al rechazo de peticiones, pero no se detalla la metodologia concreta empleada por orcarouter. Tampoco se documenta el proceso de calibracion de la cuantizacion FP8.

## Capacidades
- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento (etiqueta `reasoning`).
- Comprension de imagenes y respuesta texto-a-imagen-texto (pipeline `image-text-to-text`).
- Function calling y tool calling (etiqueta `function-calling`), apto para integracion en agentes.
- Generacion de codigo y matematicas (capacidades habituales de la familia Qwen; no verificadas con benchmarks en la informacion disponible).
- Decodificacion especulativa mediante multi-token prediction (MTP), orientada a mejorar el throughput.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Comportamiento sin rechazo (uncensored/abliterated): responde a peticiones que el modelo base declinaria.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue en vLLM.

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo, al estar abliterado, permite generar respuestas que el base rechazaria, lo que lo hace util para construir conjuntos de datos de ataques, probar filtros de moderacion y auditar la robustez de sistemas de IA frente a prompts adversarios.
- Investigacion sobre alineacion y rechazo: comparar las respuestas del modelo uncensored con las del base Qwen3.8-Flash-Next permite estudiar que direcciones de activacion codifican el comportamiento de rechazo y como afecta la abliteration a la utilidad general.
- Procesamiento multimodal de documentos: con soporte image-text-to-text, puede extraer informacion de capturas, diagramas o formularios combinando vision y contexto textual, aunque la longitud de contexto no esta documentada.
- Agentes con tool calling: la etiqueta `function-calling` y el soporte de razonamiento multi-paso permiten integrarlo en pipelines de automatizacion que consultan APIs, bases de datos o servicios externos.
- Generacion de codigo en entornos controlados: puede emplearse en asistentes de programacion o generacion de tests, siempre que el equipo asuma el riesgo de contenido sin filtrar y lo confine a entornos aislados.
- Despliegue en produccion con vLLM: la cuantizacion block-FP8 y el soporte de MTP lo hacen adecuado para servir en GPUs Hopper o Blackwell con mayor throughput y menor huella de memoria que la version BF16.
- Generacion de datos sinteticos para entrenamiento: al no rechazar peticiones, puede producir corpus diversos para tareas de destilacion o aumento de datos, con revision humana posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 180 GB, por lo que se necesita al menos 192 GB de VRAM para cargar el modelo completo sin offloading; con overhead de KV cache y activaciones, se recomienda 256 GB o mas.
- GPU recomendadas: H100 80 GB x4 (o x8 para mayor margen), H200 141 GB x2, B200 180 GB x2; configuraciones multi-GPU con NVLink para evitar cuellos de botella.
- No cabe en GPUs de consumo: una RTX 4090 (24 GB) o RTX 5090 (32 GB) no puede alojar los pesos FP8; seria necesario cuantizar a 4 bits (no disponible en este repo) o usar offloading a RAM/CPU, con latencia muy elevada.
- Opciones de despliegue: vLLM (soporte nativo de block-FP8 y MTP segun las etiquetas), transformers con safetensors; no se documenta soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; la presencia de MTP sugiere mejoras de throughput frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| orcarouter/Qwen3.8-Flash-Next-Uncensored-FP8 | ~180 B (MoE) | no disponible | Apache 2.0 | safetensors FP8 | Variante uncensored, acceso gated |
| Qwen/Qwen3.8-Flash-Next (base) | ~180 B (MoE) | no disponible | Apache 2.0 | safetensors (BF16 presumiblemente) | Modelo original con alineacion estandar |
| Otros MoE multimodales de ~100-200 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks y contexto del modelo base no se han facilitado.

## Limitaciones y advertencias
- Modelo "uncensored": la eliminacion de rechazos implica que puede generar contenido nocivo, ilegal o inseguro; no debe exponerse directamente a usuarios finales sin filtros adicionales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribucion y automatizacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin validacion previa.
- Riesgo de alucinacion: inherente a los modelos de ~180 B, agravado por la falta de benchmarks publicados que permitan estimar su fiabilidad.
- Sesgos: no se documenta el proceso de mitigacion de sesgos del modelo base ni el impacto de la abliteration sobre ellos.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin alineacion puede incumplir politicas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- Requiere hardware de datacenter (multi-GPU Hopper/Blackwell); no es viable en entornos de consumo.
- No se documenta la calibracion FP8, por lo que puede haber degradacion de calidad respecto al base en tareas sensibles a la precision numerica.

## Enlaces
- Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales.
