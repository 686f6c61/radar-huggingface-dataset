# rickybrent/GLM-5.3-Flash-HYPERFLARE-TP2

## Resumen

GLM-5.3-Flash-HYPERFLARE-TP2 es un paquete de ejecución preparado para servir el modelo GLM-5.3-Flash, un modelo multimodal de tipo image-text-to-text, sobre dos tarjetas RTX PRO 6000 Blackwell (GB202, SM120, 96 GB cada una) en configuración de paralelismo tensorial TP2. El paquete lo publica el usuario rickybrent a partir del checkpoint de NVIDIA `nvidia/GLM-5.3-Flash-FP4-Local`, cuantizado en FP4 (NVFP4) y orientado a despliegues locales de gran contexto. El autor declara explícitamente que no reclama autoría sobre el modelo, el runtime ni los kernels, sino que empaqueta y publica trabajo upstream.

El interés del paquete reside en que permite servir el modelo con una ventana de contexto completa de 1.048.576 tokens, visión y decodificación especulativa MTP (multi-token prediction) sobre hardware de gama profesional con memoria de 96 GB por GPU. Incluye además una caché KV precargada de 1.405.952 tokens repartida en 54 slots compartidos, con un presupuesto de 9,6 GiB, y captura de 71 grafos CUDA y 5.664 kernels para reducir la latencia en inferencia.

El paquete no es un modelo entrenado de cero ni un fine-tune: es un artefacto de despliegue reproducible que requiere el runtime Hyperflare (antes `spark-local-inference`), con ABI de ejecución 6 y contrato de modelo preparado 3. Su utilidad está en reproducir exactamente el entorno de serving validado por el autor, incluyendo firma de editor y verificación de identidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del checkpoint base no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantización | FP4 / NVFP4 (checkpoint base en FP4-Local) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (license: other) |
| Formato de pesos | safetensors (paquete preparado Hyperflare, ~180,3 GB) |

## Arquitectura y entrenamiento

El paquete envuelve el checkpoint `nvidia/GLM-5.3-Flash-FP4-Local` en la revisión `76348ddb`, que es la que la receta GLM incluida en el árbol de Hyperflare cualifica. La arquitectura interna del modelo base no se detalla en la información disponible; el pipeline declarado es image-text-to-text, lo que implica un transformer multimodal con torre de visión y proyector hacia el decodificador de texto. El checkpoint está cuantizado en FP4 (NVFP4) para hardware SM120 (GB202), lo que explica el tamaño de ~165 GiB descargados durante la preparación y el payload empaquetado de ~180,3 GB.

El paquete incorpora decodificación especulativa mediante MTP (multi-token prediction) con 5 tokens draft por defecto (anchos configurables de 1 a 6) y verificación adaptativa. La preparación se realizó a partir de la rama local `glm53-prs` (`d2b5c5f3` más los PRs de preparación #217, #218 y #231, no fusionados y solo necesarios en la fase de preparación). El runtime requiere Hyperflare con ABI de ejecución 6 y contrato de modelo preparado 3, compilado desde `NVIDIA/hyperflare-inference` en el commit `68bbd6dd` (2026-11-08) o posterior. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO, por lo que esa información no está disponible.

## Capacidades

- Generación de texto y razonamiento conversacional con ventana de contexto de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con prueba de imagen validada correctamente en el paquete.
- Tool calling / function calling: la batería de validación reporta 6/6 llamadas a herramientas correctas.
- Decodificación especulativa MTP con verificación adaptativa, anchos de 1 a 6 tokens draft.
- Recuperación en contextos muy largos: validación cold de 70K ×3 (3/3 correctas), 350K y ~960K con recuperación correcta.
- Concurrencia preparada de 4 peticiones simultáneas y prefill chunk de 4.096 tokens.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes técnicos o expedientes de cientos de miles de tokens en una sola petición gracias a la ventana de 1M de tokens y a la caché KV precargada de 1.405.952 tokens con 54 slots compartidos, lo que evita recompilar contexto entre peticiones relacionadas.
- Asistentes sobre repositorios de código: con tool calling validado (6/6) y contexto largo, puede integrarse en flujos de revisión de código, explicación de parches y navegación de monorepos completos sin trocear el contexto.
- Atención al cliente con historial largo: la concurrencia preparada de 4 y el prefill chunk de 4.096 permiten gestionar conversaciones multi-turno con historial extenso en un despliegue local sobre dos GPUs.
- Procesamiento de imágenes con texto asociado: al ser image-text-to-text, sirve para extracción de información de capturas, documentos escaneados o interfaces, combinando visión y razonamiento textual en el mismo modelo.
- Recuperación aumentada sobre corpus masivos: la validación de retrieval a 350K y ~960K tokens lo hace adecuado para sistemas RAG donde se prefiere inyectar grandes bloques de contexto en lugar de recuperar fragmentos pequeños.
- Despliegue local con soberanía de datos: al ejecutarse íntegramente sobre dos RTX PRO 6000 Blackwell con el runtime Hyperflare y sin dependencia de Python en serving, encaja en entornos con requisitos de confidencialidad y sin acceso a APIs externas.
- Evaluación y benchmarking de inferencia: el paquete incluye runs crudos en `bench/` y métricas de prefill y decode, útil para reproducir comparativas de rendimiento en hardware GB202.

## Benchmarks y rendimiento

Rendimiento de prefill medido el 2026-11-08 con el banco LIL (celdas de 30 s):

| Prefill | 8K | 16K | 64K | 128K |
|---|---:|---:|---:|---:|
| tok/s | 3.965 | 4.094 | 4.160 | 4.019 |

Decode agregado (tok/s) por concurrencia y contexto:

| Decode, tok/s agregados | C1 | C2 | C4 |
|---|---:|---:|---:|
| 0K | 185,7 | 319,4 | 364,8 |
| 16K | 184,6 | 307,3 | 377,2 |
| 128K | 194,0 | 293,5 | 386,1 |

Comparado con el mismo paquete preparado desde upstream `68bbd6dd` sin los PRs, C2 mejoró +15,0% / +10,2% / +2,8% en 0K/16K/128K; C1 varió +0,6% / +1,1% / +8,1% y C4 −2,4% / −2,6% / +2,9%. La ganancia en C2 a 0K se produce con menor longitud de aceptación (2,152 → 1,813) y mayor tasa de aceptación (0,705 → 0,769), es decir, rondas más rápidas y no suerte de muestreo.

Validación del paquete: batería especulativa en caché con 3 correctas + 1 vecina y 0 corruptas; cold 70K ×3 con 3/3 correctas; retrieval a 350K y ~960K correcto; 36 sondas de texto con 0 `[gMASK]` y 0 starvation de presupuesto; tool calls 6/6; prueba de imagen correcta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: dos GPUs con 96 GB cada una; carga medida de 88,94–88,97 GiB por GPU más 4,82–4,88 GiB de presupuesto de caché.
- GPU requeridas: exactamente 2 × RTX PRO 6000 Blackwell (GB202, SM120). El replay exige la misma arquitectura sobre la que se preparó el paquete; no es portable a otras GPUs.
- Consumer GPU: no cabe en tarjetas de consumo convencionales (RTX 4090, 5090); requiere el perfil profesional de 96 GB.
- Despliegue: runtime Hyperflare (binario `flare`) compilado desde `NVIDIA/hyperflare-inference` en `68bbd6dd` o posterior; serving sin Python. API compatible con OpenAI en `http://127.0.0.1:8000/v1/chat/completions`.
- Carga en frío: ~43 s, de los cuales 35,7 s corresponden a la lectura del paquete.
- Throughput: prefill ~4.000 tok/s en el rango 8K–128K; decode agregado de 185,7 tok/s (C1, 0K) a 386,1 tok/s (C4, 128K).
- Almacenamiento: payload de ~180,3 GB; se recomienda descarga resumible vía Xet con `hf download --revision gb202`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-HYPERFLARE-TP2 (este paquete) | no disponible | 1.048.576 | nvidia-open-model-agreement | Hugging Face, requiere Hyperflare y 2 × RTX PRO 6000 Blackwell |
| nvidia/GLM-5.3-Flash-FP4-Local (checkpoint base) | no disponible | no disponible | nvidia-open-model-agreement | Hugging Face |
| Alternativas comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El paquete solo se reproduce sobre GB202 (RTX PRO 6000 Blackwell, SM120) y exactamente dos rangos; no es portable a otras arquitecturas ni a un número distinto de GPUs.
- Requiere Hyperflare con ABI de ejecución 6; builds anteriores rechazan el paquete antes del replay.
- La licencia `nvidia-open-model-agreement` condiciona el uso comercial; es necesario revisar los términos del acuerdo de NVIDIA antes de desplegar en producción.
- La carga online verifica `publisher.json` en cada arranque; el arranque desatendido exige `--dangerously-approve-key` y `--dangerously-accept-publisher`, lo que traslada la responsabilidad de confianza al operador.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- La validación reportada es del autor del paquete (baterías de pruebas propias), no una evaluación independiente ni benchmarks académicos.
- El checkpoint base se sirve en FP4, lo que puede degradar precisión frente a versiones de mayor precisión; no se documentan comparativas de calidad FP4 vs. BF16.
- El tamaño de 180,3 GB y la caché KV de 9,6 GiB implican requisitos de almacenamiento y memoria considerables; la concurrencia preparada es de solo 4 peticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rickybrent/GLM-5.3-Flash-HYPERFLARE-TP2
- Checkpoint base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Acuerdo de licencia: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Fichero de identidad del editor: https://huggingface.co/rickybrent/GLM-5.3-Flash-HYPERFLARE-TP2/blob/main/publisher.json
