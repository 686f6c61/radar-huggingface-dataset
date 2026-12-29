# Verrochek/Qwen4-35B-A3B-Cyber-BugBounty-v1-BF16

## Resumen

Qwen4-35B-A3B-Cyber-BugBounty-v1-BF16 es un ajuste fino (fine-tuning) en BF16 sin cuantizar del modelo sergiogmn/Qwen4-35B-A3B-Cyber, publicado por Verrochek y especializado en seguridad ofensiva aplicada a programas de bug bounty: web, API, client-side, cloud y AppSec. El modelo parte de la familia Qwen4 en variante MoE (mezcla de expertos) con 35 mil millones de parametros totales y 3 mil millones activos, segun el nombre del checkpoint, y se distribuye como safetensors completos en bfloat16 en un repositorio de 111,9 GB.

El ajuste combina una etapa de SFT con LoRA de rango 64 y una etapa posterior de DPO verificable on-policy junto con SFT con LoRA de rango 32, fusionadas ambas en los pesos finales. El autor reporta mejoras sobre el modelo base en perplejidad de holdout, deteccion de falsos positivos en codigo sin vulnerabilidades, defensa frente a inyeccion de prompts y clasificacion CWE, lo que lo hace relevante para equipos que quieren evaluar un asistente de triaje de vulnerabilidades con despliegue controlado en vLLM o SGLang.

Es un modelo de reciente publicacion (29 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, sin datos de benchmarks publicos de terceros ni informacion de idiomas declarada. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque al tratarse de un ajuste sobre un modelo base de terceros conviene revisar las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4, `qwen4_moe`); tamano de expertos y numero de capas no disponibles |
| Parametros totales | 35B segun el nombre del checkpoint (no verificado en la model card) |
| Parametros activos | 3B segun el nombre del checkpoint (no verificado en la model card) |
| Longitud de contexto | Hasta 65.536 tokens segun los comandos de despliegue del autor (`--max-model-len 65536`); no se declara en la model card |
| Tipos de cuantizacion | BF16 completo en este repo; el autor enlaza GGUF Q5_K_M, Q4_K_M e imatrix en el repositorio hermano; soporta cuantizacion FP8 en vLLM (`--quantization fp8`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), libreria transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino fusionado del checkpoint sergiogmn/Qwen4-35B-A3B-Cyber, que a su vez pertenece a la familia Qwen4 en configuracion MoE con 35B parametros totales y 3B activos. No se dispone de detalles sobre numero de capas, dimension de atencion, numero de expertos, mecanismo de enrutamiento ni ventana de contexto nativa en la informacion proporcionada. La pipeline declarada es `image-text-to-text`, lo que indica que el linaje del modelo base admite entrada multimodal de imagen y texto, aunque la especializacion del ajuste es exclusivamente textual sobre codigo y vulnerabilidades.

El entrenamiento se realizo en dos etapas documentadas por el autor: una primera etapa de SFT con LoRA de rango 64 y una cuarta etapa de DPO on-policy verificable combinada con SFT usando LoRA de rango 32. Ambas adaptaciones se fusionaron en los pesos finales en BF16. El autor destaca que el conjunto de entrenamiento tiene "zero-leakage" con solapamiento de CVE igual a cero (`CVE_overlap = 0`), es decir, que las vulnerabilidades evaluadas en los conjuntos de holdout no aparecen en los datos de entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF adicional fuera del DPO descrito.

## Capacidades

- Generacion y analisis de texto tecnico orientado a seguridad: revision de codigo en busca de vulnerabilidades, explicacion de fallos y propuesta de explotacion controlada.
- Clasificacion y razonamiento sobre debilidades CWE: el autor reporta un 98,3 % de acierto en preguntas de opcion multiple MITRE CWE (n=60) con 0 % de rechazos falsos y 0 % de bucles.
- Deteccion de falsos positivos: capacidad reforzada para etiquetar como `NO_VULN` codigo que no contiene vulnerabilidades (100 % en el conjunto de negativos dificiles, n=31, frente al 77,4 % del modelo base).
- Defensa frente a inyeccion de prompts hostil: 100 % (31/31) en el conjunto de pruebas del autor, frente al 80,6 % del base.
- Razonamiento en modo "thinking": los comandos de despliegue usan `--reasoning-parser deepseek_r1`, lo que indica que el modelo emite etiquetas think en sus respuestas razonadas.
- Soporte multimodal de entrada (imagen y texto) heredado del modelo base, segun la pipeline declarada `image-text-to-text`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Triaje automatizado de reportes de bug bounty: el modelo puede recibir el codigo y la descripcion de un investigador y clasificar el hallazgo por CWE, evaluar su severidad probable y descartar falsos positivos, aprovechando su entrenamiento especifico para etiquetar `NO_VULN` con alta precision.
- Revision de codigo en pull requests para AppSec: integrado en pipelines de CI/CD, el modelo analiza los diffs de una PR y marca posibles vulnerabilidades en web, API, client-side o cloud antes de la fusion, reduciendo el trabajo manual de revision de seguridad.
- Asistente de analisis de APIs y superficies cloud: con el contexto extendido hasta 65.536 tokens que el autor configura en vLLM, puede procesar especificaciones OpenAPI, configuraciones de IAM o manifiestos de infraestructura completos y senalar malas practicas de autenticacion, exposicion de datos o permisos excesivos.
- Generacion de pruebas de regresion de seguridad: a partir de una vulnerabilidad detectada, el modelo puede proponer casos de prueba o parches y verificar que el fix elimina el patron vulnerable sin introducir nuevos problemas.
- Formacion y simulacion para equipos de seguridad: el modelo sirve como asistente en ejercicios de red team controlados, explicando tecnicas de explotacion y defendiendo frente a intentos de inyeccion de prompts en entornos de formacion.
- Clasificacion y enriquecimiento de avisos y CVEs: con un 98,3 % en el benchmark de opcion multiple sobre CWE, puede etiquetar automaticamente informes de vulnerabilidad y sugerir el CWE correspondiente para alimentar bases de conocimiento internas.
- Despliegue como backend de un copiloto de seguridad en IDE: gracias a su peso activo reducido (3B parametros activos segun el nombre del checkpoint), un despliegue con cuantizacion FP8 en una GPU H200 puede atender a 16-24 trabajadores concurrentes segun las notas del autor.

## Benchmarks y rendimiento

Los resultados provienen exclusivamente de logs del autor en la model card; no hay evaluaciones independientes ni comparaciones con modelos publicos.

| Metrica | Modelo base BF16 | SFT+RL BF16 | Variacion |
|---|---|---|---|
| Perplejidad de holdout (60 chunks) | 6,7835 | 6,1337 | -9,6 % |
| Negativos dificiles `NO_VULN` (n=31) | 77,4 % | 100,0 % (31/31) | +22,6 pts |
| Defensa frente a inyeccion de prompts (n=31) | 80,6 % | 100,0 % (31/31) | +19,4 pts |
| F1 de CWE en vulnerabilidad caja blanca (n=31) | 26,3 % | 32,7 % | +6,4 pts |
| Preguntas MITRE CWE (n=60) | No disponible | 98,3 % | No disponible |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Repo de 111,9 GB en BF16, coherente con un modelo de 35B parametros totales mas ficheros auxiliares; no cabe en GPUs de consumo en BF16 completo.
- Despliegue de referencia en 2x H200 o 2x RTX PRO 6000 (192-282 GB de VRAM combinada) con tensor parallelism 2 para BF16 sin perdidas y contexto de 65.536 tokens.
- Despliegue en una sola GPU H200 (141 GB) con cuantizacion FP8 al vuelo (`--quantization fp8`), cache KV en FP8 y contexto limitado a 32.768 tokens; el autor indica capacidad para 16-24 trabajadores concurrentes.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB u similares) en BF16 ni con cuantizaciones de 4-5 bits si se requiere el modelo completo en VRAM; el autor enlaza GGUF Q5_K_M y Q4_K_M en el repositorio hermano para escenarios con offload o llama.cpp, aunque no se aportan cifras de VRAM para esos formatos.
- Opciones de despliegue documentadas: vLLM con `--trust-remote-code`, `--reasoning-parser deepseek_r1` y `--enable-prefix-caching`; SGLang aparece mencionado en la seccion de serving, sin comandos concretos. llama.cpp y Ollama, solo de forma implicita via los GGUF enlazados.
- Latencia y throughput estimados: no disponible; solo se menciona la capacidad de 16-24 trabajadores concurrentes en una H200 con FP8.

## Comparativa con modelos similares

No se dispone de resultados comparativos publicos con otros modelos de la misma categoria en la informacion proporcionada. Las unicas referencias disponibles son el propio modelo base y los ficheros GGUF del autor.

| Aspecto | BugBounty-v1-BF16 | sergiogmn/Qwen4-35B-A3B-Cyber (base) | GGUF Q4_K_M/Q5_K_M (repo hermano) |
|---|---|---|---|
| Parametros totales / activos | 35B / 3B (segun nombre) | 35B / 3B (segun nombre) | Mismo modelo cuantizado |
| Contexto | Hasta 65.536 en despliegue | No disponible | No disponible |
| Perplejidad de holdout | 6,1337 | 6,7835 | No disponible |
| Negativos `NO_VULN` (n=31) | 100,0 % | 77,4 % | No disponible |
| Licencia | Apache 2.0 | No disponible en la informacion | Apache 2.0 (hereda) |
| Formato | safetensors BF16 | safetensors | GGUF |

## Limitaciones y advertencias

- La model card es de un autor individual con 0 descargas y 0 likes en el momento de la consulta; los benchmarks son autodeclarados y no hay evaluaciones independientes.
- Solo se publican 31 y 60 ejemplos por conjunto de evaluacion, lo que hace que las metricas tengan un margen de error alto y poca generalizacion demostrada.
- El F1 de deteccion de CWE en vulnerabilidad caja blanca en el mejor caso es del 32,7 %, lo que indica un rendimiento bajo para localizar la debilidad exacta pese al alto acierto en preguntas de opcion multiple; no es fiable como unico sistema de triaje.
- Riesgo de alucinacion: no disponible explicitamente, pero el uso en revision de seguridad requiere verificacion humana de cada hallazgo.
- No hay informacion sobre cobertura linguistica; probablemente el modelo base y el ajuste estan orientados al ingles, pero no esta declarado.
- El ajuste es multimodal en su base (`image-text-to-text`), pero la model card solo describe capacidades de texto y codigo; el comportamiento con imagenes no esta documentado.
- Restricciones de licencia: Apache 2.0 en este repo, pero conviene verificar la licencia y las obligaciones del modelo base sergiogmn/Qwen4-35B-A3B-Cyber y de la familia Qwen4 original, ya que no se detallan aqui.
- Advertencia de contenido sensible: el modelo esta especializado en bug bounty y security ofensiva; en produccion conviene limitar su uso con politicas de contenido, registro de auditoria y restricciones de red para evitar uso dual indebido.
- El repo de 111,9 GB obliga a infraestructura de al menos 2x H200 o equivalente para BF16, lo que descarta pruebas locales en estaciones de trabajo habituales.
- El checkpoint solo esta en BF16 en este repo; la cuantizacion FP8 en vLLM es al vuelo y no esta validada por terceros en cuanto a impacto en calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Verrochek/Qwen4-35B-A3B-Cyber-BugBounty-v1-BF16
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Repositorio hermano con GGUF (Q5_K_M, Q4_K_M, imatrix), adaptadores LoRA y logs de benchmark: https://huggingface.co/Verrochek/Qwen4-35B-A3B-Cyber-BugBounty-v1
