# QiushiSun/PrismaCoder-35B-A3B

## Resumen

PrismaCoder-35B-A3B es un modelo de lenguaje publicado por QiushiSun en Hugging Face el 13 de octubre de 2026, con identificador de arquitectura `qwen3_5_moe` y 35.107.181.936 parámetros en los pesos. Por la nomenclatura y el identificador, se trata de una variante de tipo Mixture of Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, orientada a tareas de generación de código.

El problema que aborda es el de ofrecer un modelo de codificación con una huella de cómputo por token reducida (alrededor del 8,5 % de los parámetros activados en cada paso) manteniendo la capacidad de un modelo denso de mayor tamaño. Es relevante para desarrolladores que despliegan inferencia en clústeres modestos o en GPUs de consumo con cuantizaciones de 4 bits, donde la memoria necesaria depende del total de parámetros pero la latencia depende de los parámetros activos.

La información pública disponible es muy limitada: la model card no contiene descripción técnica, no se han publicado datos de contexto, idiomas, benchmarks ni receta de entrenamiento, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_moe` (transformer MoE, segun el identificador de arquitectura del Hub) |
| Parametros totales | 35.107.181.936 (35,1 B) |
| Parametros activos | 3 B (inferido de la nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se publican variantes GGUF ni GPTQ/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 70,2 GB |
| Pipeline del Hub | no disponible |
| Fecha de creacion | 2026-10-13 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

El identificador de arquitectura del Hub apunta a `qwen3_5_moe`, lo que indica una familia de tipo transformer con capas de mezcla de expertos, coherente con el sufijo "35B-A3B" (35.000 millones de parámetros totales, 3.000 millones activos por token). El tamaño del repositorio, 70,2 GB, es consistente con pesos en precisión reducida (aproximadamente bf16 para ~35 B de parámetros) más los ficheros auxiliares de tokenizador y configuración. No se dispone del número de expertos, la estrategia de enrutamiento, el número de capas ni la dimensión de atención, porque la model card no incluye descripción arquitectónica.

No hay información publicada sobre el corpus de entrenamiento: ni número de tokens, ni composición del conjunto de datos, ni si se emplearon métodos de alineación como RLHF, DPO o entrenamiento por refuerzo con validadores de ejecución (habitual en modelos de código). Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Todo ello debe considerarse no disponible y no verificable a partir de la documentación existente.

## Capacidades

- Generación de código: es la función implícita en el nombre y la etiqueta del modelo, aunque no hay evaluación pública que la respalde.
- Generación de texto general: capacidad esperable en un modelo de base de 35 B, no documentada.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles; el Hub no declara idiomas para este repositorio.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Visión o audio: no disponibles; el pipeline no está declarado y el identificador de arquitectura no corresponde a un modelo multimodal.

## Casos de uso

- Asistente de autocompletado y generación de código en IDE: el modelo puede exponerse mediante un servidor compatible con la API de OpenAI (por ejemplo vLLM) y consumirse desde extensiones de editor; la ventaja de un MoE de 3.000 millones de parámetros activos es que la latencia por token es más cercana a la de un modelo de 3 B que a la de uno denso de 35 B, siempre que la memoria alcance para cargar los pesos completos.
- Revisión de código en pipelines de integración continua: con cuantización de 4 bits y una GPU de 24 GB puede desplegarse un servicio que analice diffs y sugiera correcciones; conviene validar el rendimiento real antes de usarlo en bloqueos de merge, dado que no hay benchmarks publicados.
- Migración y refactorización de bases de código: el modelo puede recibir fragmentos largos y proponer cambios equivalentes en otro lenguaje o estilo; la longitud de contexto máxima es desconocida, por lo que hay que medirla empíricamente antes de dependender de ella.
- Generación de pruebas unitarias: dado un módulo y su firma, el modelo puede producir casos de prueba que luego se ejecutan en el mismo pipeline; el bucle de verificación por ejecución compensa el riesgo de alucinación de APIs inexistentes.
- Despliegue on-premise con requisitos de licencia permisiva: la licencia MIT permite uso comercial, modificación y redistribución sin cláusulas de umbral de usuarios, lo que lo hace apto para productos propietarios que no quieran depender de licencias con restricciones.
- Generación de documentación técnica y comentarios: el modelo puede resumir funciones y generar documentación a partir del código fuente en tareas por lotes, aprovechando el bajo coste por token activo.
- Evaluación comparativa interna: al ser un MoE de nueva publicación y con documentación mínima, sirve como candidato para pruebas ciegas frente a otros modelos de código del mismo rango, siempre validando resultados con benchmarks propios de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, MBPP, GSM8K ni de cualquier otra evaluación, y el Hub no muestra métricas asociadas al repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 70 GB en bf16/fp16 (coherente con el tamaño del repositorio de 70,2 GB); unos 35 GB en cuantización FP8; unos 18-20 GB en cuantización de 4 bits. Al ser MoE, la memoria se determina por los parámetros totales, no por los activos.
- GPU recomendadas: H100 80 GB o A100 80 GB para bf16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización FP8; RTX 4090 24 GB o RTX A6000 48 GB con cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/L40S con cuantización de 4 bits, y en GPUs de 48 GB incluso en FP8; en GPUs de 24 GB con 8 bits no cabe.
- Opciones de despliegue: vLLM y SGLang son las opciones naturales para un MoE de esta familia con safetensors; llama.cpp u Ollama requerirían convertir los pesos a GGUF, tarea que el autor no publica. TGI es compatible si la arquitectura `qwen3_5_moe` está soportada por la versión desplegada.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas; en un MoE 35B-A3B es esperable un throughput mucho mayor que en un denso de 35 B con el mismo hardware, pero sin datos verificables no se puede cuantificar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de PrismaCoder-35B-A3B, por lo que la comparativa se limita a características publicadas de modelos de código de la misma familia de tamaño y arquitectura MoE.

| Modelo | Parametros totales / activos | Contexto | Licencia | Benchmark publicado | Disponibilidad |
|---|---|---|---|---|---|
| PrismaCoder-35B-A3B | 35,1 B / 3 B (inferido) | no disponible | MIT | no | Hugging Face, 0 descargas |
| Qwen3-Coder-30B-A3B | 30 B / 3 B | no disponible en esta ficha | Apache 2.0 (segun documentacion del autor) | Si, publicado por el autor | Hugging Face |
| Qwen2.5-Coder-32B | 32 B densos | no disponible en esta ficha | Apache 2.0 (segun documentacion del autor) | Si, publicado por el autor | Hugging Face |
| DeepSeek-Coder-V2-Lite | 15,7 B / 2,4 B | no disponible en esta ficha | Licencia especifica del autor | Si, publicado por el autor | Hugging Face |

La ventaja diferencial de PrismaCoder es la licencia MIT, mas permisiva que las licencias con restricciones de uso de algunos modelos de código; su desventaja es la ausencia total de documentación y evaluaciones, mientras que los modelos comparables publican benchmarks y guías de despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al no haber información sobre el corpus de entrenamiento no se puede evaluar el sesgo lingüístico, de dominio ni de representación.
- Riesgo de alucinación: no evaluado. En modelos de código, el fallo típico es la invención de APIs y firmas inexistentes; sin benchmarks no hay evidencia de mitigación.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada y los idiomas soportados no están declarados; hay que medirlo antes de usarlo en producción.
- Restricciones de licencia: la licencia MIT no impone restricciones de uso comercial, pero no incluye garantías ni cláusulas de responsabilidad; el usuario las asume íntegramente.
- Popularidad y soporte: el repositorio tiene 0 descargas y 0 likes, no hay pipeline declarado y la model card está vacía salvo la licencia; no existe evidencia de mantenimiento ni de comunidad.
- Compatibilidad de herramientas: el soporte de la arquitectura `qwen3_5_moe` depende de la versión de vLLM, transformers o SGLang; sin un fichero de configuración documentado puede el despliegue fallar en herramientas desactualizadas.
- Verificación obligatoria: antes de integrarlo en cualquier flujo automatizado, conviene ejecutar evaluaciones propias de código (por ejemplo HumanEval o MBPP con ejecución real) y medir latencia y consumo en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/QiushiSun/PrismaCoder-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/QiushiSun
