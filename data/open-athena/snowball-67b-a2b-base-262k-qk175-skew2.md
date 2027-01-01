# open-athena/snowball-67b-a2b-base-262k-qk175-skew2

## Resumen

Snowball 67B-A2B es un modelo de lenguaje base de tipo Mixture of Experts (MoE) desarrollado por open-athena, exportado en BF16 a partir del step 157.000 de la serie de comparativas de contexto largo de Snowball dentro del proyecto Marin. Cuenta con 67.078.882.816 parámetros totales y aproximadamente 2.000 millones de parámetros activos por token, lo que lo sitúa en la categoría A2B (active 2B) pese a su tamaño total.

El modelo incorpora 26 capas, 256 expertos con cuatro seleccionados por token, un vocabulario de 128.256 tokens y una ventana de contexto extendida hasta 262.144 tokens, lograda mediante una fase de extensión entre los steps 156.000 y 157.000 con `qk_mult=1.75` y un sobremuestreo 2× de documentos de contexto largo. Es relevante ahora precisamente por ese contexto de 256K tokens y por su arquitectura MoE con routing Grug, orientada a la eficiencia computacional en inferencia.

Se trata de un artefacto de investigación sin ajuste de instrucciones (base model), pensado para ser servido con el fork de vLLM de Marin que registra `GrugMoeForCausalLM` / `grug_moe`. No es un modelo listo para uso conversacional ni para producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Grug (`GrugMoeForCausalLM` / `grug_moe`), 26 capas, 256 expertos con 4 seleccionados por token |
| Parametros totales | 67.078.882.816 (67B) |
| Parametros activos | ~2B por token (A2B) |
| Longitud de contexto | 262.144 tokens (262K), extendida con `qk_mult=1.75` y sobremuestreo 2× de documentos largos |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (export BF16, repo de 134,2 GB) |

## Arquitectura y entrenamiento

Snowball 67B-A2B emplea una arquitectura Mixture of Experts con 26 capas y 256 expertos, de los cuales se activan cuatro por token, lo que reduce el coste de inferencia a unos 2.000 millones de parámetros activos. El vocabulario es de 128.256 tokens y el modelo se sirve con tensor parallelism 1, data parallelism 8 y expert parallelism porque cuenta con cinco cabezas KV. Los pesos derivan del step 157.000 del entrenamiento de la comparativa de contexto largo de Snowball, y la extensión de contexto se realizó entre los steps 156.000 y 157.000 con `qk_mult=1.75`, sobremuestrando 2× los documentos largos durante dicha fase.

El export aplica los sesgos pendientes del router QB (router biases) antes de la conversión y excluye el estado del optimizador. No se especifican en la información disponible el número de tokens totales de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un base model no hay ajuste de instrucciones documentado. El manifiesto `export-manifest.json` registra tamaños, checksums SHA-256, la revisión del exportador y la revisión verificada de los pesos en el Hub.

## Capacidades

- Generación de texto por completado (modelo base, no entrenado para instrucciones ni para rol de chat).
- Contexto largo de hasta 262.144 tokens, apto para documentos largos y tareas que requieren memoria extensa.
- Arquitectura MoE con ~2B parámetros activos, orientada a inferencia eficiente frente a un denso de 67B.
- Routing Grug con `qk_mult=1.75` para el manejo de atención en contexto largo.
- Vocabulario amplio de 128.256 tokens (mayor cobertura de subpalabras que vocabularios estándar).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades visuales, de audio o modo de razonamiento (thinking): no disponibles.

## Casos de uso

- Procesamiento de documentos largos: el contexto de 262.144 tokens permite cargar libros, informes o expedientes completos en una sola ventana y obtener continuaciones o resúmenes a partir de completados, sin troceado previo.
- Investigación en arquitecturas MoE: el modelo es útil como referencia para estudiar routing Grug, la relación entre `qk_mult` y el rendimiento en contexto largo, o la eficiencia de 256 expertos con 4 activos.
- Generación de código a partir de contexto extenso: puede completar código cuando se le proporciona un repositorio o una suite de ficheros larga dentro de los 262K tokens, aunque sin ajuste de instrucciones la salida debe controlarse con prompts muy específicos.
- Experimentación en extensiones de contexto: sirve como base para reproducir o comparar la fase de extensión de 156.000 a 157.000 steps con distintos valores de `qk_mult`.
- Benchmarks académicos de modelos base: evaluación de perplejidad, tareas de language modeling y pruebas de contexto largo en inglés.
- Prototipado de pipelines de serving: validar el fork de vLLM de Marin con `GrugMoeForCausalLM` en configuraciones de 8 GPUs y expert parallelism antes de mover cargas a otros modelos.
- Fine-tuning posterior: al ser un checkpoint base, puede servir como punto de partida para ajuste con datos propios en dominios concretos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no ha sido evaluado adecuadamente y que el export solo valida nombres de tensores, dtype BF16, config, tamaños y checksums, sin pruebas de generación ni de paridad numérica.

## Requisitos de hardware

- VRAM estimada: en BF16, los 67B parámetros implican aproximadamente 134 GB de pesos, a los que hay que sumar memoria para KV cache y buffers de expertos; la configuración de serving documentada emplea 8 GPUs H100, por lo que no cabe en una GPU consumer.
- GPUs recomendadas: 8× H100 según la configuración de referencia (tensor parallelism 1, data parallelism 8, expert parallelism).
- Cabida en GPU consumer: no; ni siquiera en RTX 4090 (24 GB) ni en configuraciones multi-GPU de gama consumer por el reparto de pesos y el tamaño total.
- Opciones de despliegue: marín vLLM fork (obligatorio, registra `GrugMoeForCausalLM` / `grug_moe`); no se documenta soporte en llama.cpp, Ollama, TGI ni cuantizaciones GGUF oficiales.
- Latencia y throughput: no disponibles; no se han publicado métricas de rendimiento para este upload.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snowball 67B-A2B (este modelo) | 67B / ~2B | 262.144 | OpenMDW 1.1 | Hub de HF, requiere fork de vLLM de Marin |
| Alternativas de referencia | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con datos verificables de parámetros, contexto o benchmarks, por lo que no se incluye una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo base: no está ajustado para instrucciones ni para diálogo; el template de chat incluido en el tokenizer no indica ajuste por instrucciones y debe usarse en modo completado.
- Solo inglés: el soporte multilingüe no está documentado y el tag de idioma es únicamente `en`.
- Artefacto de investigación: la model card advierte explícitamente de que no ha sido probado ni evaluado adecuadamente y de que puede no ser seguro; su uso en producción es bajo responsabilidad del usuario.
- Sin pruebas de generación ni de paridad numérica para este upload: la validación se limita a nombres de tensores, dtype, config, tamaños y checksums SHA-256.
- Licencia OpenMDW 1.1: conviene revisar los términos de atribución y restricciones antes de un uso comercial.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al no haber evaluación, no hay evidencia sobre su comportamiento cualitativo.
- Requiere un fork específico de vLLM: no funciona con la versión estándar sin el soporte de `grug_moe`.
- Infraestructura exigente: el despliegue documentado exige 8× H100, con el coste y complejidad operativa que ello implica.
- Ventana de contexto de 262K: aunque soportada, no se han publicado pruebas de calidad en los extremos de la ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew2
- Manifiesto de exportación: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew2/blob/main/export-manifest.json
- Licencia OpenMDW 1.1: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew2/blob/main/LICENSE
- Issue de la comparativa de contexto largo (Marin): https://github.com/marin-community/marin/issues/8977
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- Registro de serving y evaluación: https://github.com/marin-community/marin/issues/8702
