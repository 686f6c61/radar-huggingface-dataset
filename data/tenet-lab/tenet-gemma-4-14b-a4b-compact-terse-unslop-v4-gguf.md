# tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF es una versión comprimida y cuantizada del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el colectivo tenet-lab. El modelo aplica una técnica propia de compactación de mezcla de expertos (MoE) denominada REAP, que reduce los expertos enrutados de 128 a 72 en las 30 capas del transformer, pasando de 25,81B a 15,81B parámetros totales (una reducción del 38,74%) manteniendo la topología de 4B parámetros activos por token (A4B). Sobre esa base se aplica una destilación forward-KL desde el profesor original con top-64 de expertos.

El resultado se distribuye exclusivamente en formato GGUF, con cuantizaciones calibradas específicamente para la tarea (CKA-GGUF) y un proyector de visión multimodal intacto en F16. La propuesta es clara: ofrecer un modelo con licencia Apache-2.0, apto para gobernanza empresarial en EE. UU. y la UE, que quepa en GPUs de 12-16 GB y en Macs con Apple Silicon de 16 GB, sin necesidad de offload por PCIe.

La relevancia actual del modelo reside en su doble enfoque: por un lado, la compactación de un MoE grande para llevarlo a hardware de consumo; por otro, el ajuste fino "terse-unslop" orientado a reducir rechazos falsos y respuestas excesivamente verbosas, con aplicaciones declaradas en coding, AppSec y DevSecOps. El repositorio acumula 2026 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Gemma-4, con proyector de visión multimodal |
| Parametros totales | 15.236.790.926 (15,81B según model card; 14B en el nombre comercial) |
| Parametros activos | Aproximadamente 4B por token (top-8 expertos activos, denominación A4B) |
| Longitud de contexto | No disponible de forma explícita; los ejemplos de despliegue usan `-c 16384` |
| Tipos de cuantizacion | CKA-Q4_K_M (9,66 GiB) y CKA-IQ3_M (7,37 GiB); routers en F32 y MLP densos paralelos en Q8_0; proyector de visión en F16 (1,11 GiB) |
| Idiomas soportados | Inglés (en); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer MoE multimodal con 30 capas, 128 expertos enrutados por capa y una topología de 4B parámetros activos por token. La compactación REAP (Zero-Padding Activation-Calibrated) reduce los expertos enrutados de 128 a 72 en todas las capas, guiada por un perfil de activación empírico (`reap_activation_profile.json`). Sobre el checkpoint compactado se aplica una destilación forward-KL pura desde el profesor original usando el top-64 de expertos, lo que preserva el comportamiento del modelo base en las tareas objetivo. Los routers (`router.proj`, `per_expert_scale`, `ffn_gate_inp`) se mantienen en F32 y las proyecciones MLP densas paralelas en Q8_0 para no degradar el enrutamiento ni la calidad de las capas densas.

La cuantización es "task-matched CKA-GGUF": se genera una matriz de importancia (`imatrix.dat`) calibrada para las tareas declaradas, lo que explica que la variante IQ3_M rinda igual o mejor que Q4_K_M en los benchmarks reportados. El ajuste fino "terse-unslop" está orientado a respuestas concisas y a la calibración de rechazos falsos (low-overrefusal, false-refusal-calibration), un comportamiento relevante en entornos de seguridad y DevSecOps donde un rechazo innecesario rompe el flujo de trabajo. El proyector de visión multimodal se conserva intacto en F16.

## Capacidades

- Generación de texto conversacional multi-turno con modo "terse" (respuestas concisas) y modo de razonamiento desactivable (`--reasoning off`).
- Razonamiento matemático: 95,00% en GSM8K 0-shot con Q4_K_M y 96,67% con IQ3_M (datos del autor).
- Generación de código: 96,67% pass@1 en HumanEval con ambas cuantizaciones (datos del autor).
- Capacidades multimodales de imagen a texto: pipeline image-text-to-text con proyector de visión F16 incluido.
- Enrutamiento MoE con top-8 expertos activos por token, lo que mantiene el coste de inferencia en el rango de un modelo de 4B activos.
- Orientación declarada a AppSec, DevSecOps y auditoría de repositorios en entornos air-gapped.
- Calibración de rechazos: el ajuste "unslop" busca reducir negativas innecesarias sin eliminar el filtrado de seguridad.
- Soporte de tool calling y function calling: no declarado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no declaradas explícitamente en la información disponible.
- Multilingüismo: limitado al inglés según la model card.

## Casos de uso

- Asistencia de código en local para equipos con GPUs de 12-16 GB: el modelo cabe en Q4_K_M (9,66 GiB) y ofrece 96,67% pass@1 en HumanEval, por lo que puede usarse como copiloto de programación sin enviar código a la nube, algo crítico en entornos con requisitos de confidencialidad.
- Auditoría de seguridad de repositorios en entornos air-gapped: el ajuste "terse-unslop" y la calibración de rechazos permiten analizar código sospechoso sin que el modelo rechace peticiones legítimas de revisión de vulnerabilidades, y el despliegue con llama.cpp no requiere conexión externa.
- Procesamiento de documentación técnica con capturas de pantalla: gracias al proyector de visión F16, el modelo puede extraer información de diagramas de arquitectura, capturas de paneles de error o imágenes de logs y combinarla con el texto de la consulta.
- Razonamiento matemático y verificación de cálculos en pipelines de datos: con 95-96% en GSM8K, es adecuado para validar transformaciones numéricas, comprobar fórmulas o generar tests con valores esperados en un pipeline de CI/CD.
- Despliegue en estaciones de trabajo con Apple Silicon de 16 GB: la cuantización IQ3_M (7,37 GiB) permite ejecutar el modelo en Macs con memoria unificada de 16 GB mediante Ollama o LM Studio, sin GPU dedicada.
- Generación de respuestas concisas para interfaces de chat o asistentes embebidos: el modo "terse" reduce la verbosidad, lo que baja el coste por consulta y mejora la latencia percibida en aplicaciones de atención al usuario con presupuesto de tokens ajustado.
- Prototipado rápido de aplicaciones multimodales en el borde: al mantener visión y un tamaño de 9,66 GiB, sirve para validar casos de uso de imagen-texto en hardware de gama media antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), medidos con llama.cpp CUDA, `temp=0` y `--reasoning off`:

| Modelo / cuantización | GSM8K (0-shot) | HumanEval (pass@1) | Media macro | Throughput (H200, 1 slot) |
|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B Q4_K_M | 95,00% | 96,67% | 95,83% | 50,5 tok/s |
| Tenet-Gemma-4-14B-A4B IQ3_M | 96,67% | 96,67% | 96,67% | 47,4 tok/s |

No se han publicado en la información disponible resultados de MMLU, MMLU-Pro, GPQA ni de benchmarks multimodales para este modelo.

## Requisitos de hardware

- VRAM estática estimada: 9,66 GiB para Q4_K_M y 7,37 GiB para IQ3_M; añadir 1,11 GiB si se usa el proyector de visión F16.
- GPUs recomendadas: H200 para el throughput de referencia (50,5 tok/s en un solo slot); cualquier GPU con 12-16 GB de VRAM es suficiente para Q4_K_M, y 8-10 GB para IQ3_M.
- Cabe en GPUs de consumo: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), RTX 4060 Ti (16 GB) y RTX 3090 (24 GB). En GPUs de 8 GB solo entra IQ3_M con margen ajustado.
- Apple Silicon: Macs con 16 GB de memoria unificada pueden ejecutar IQ3_M; Q4_K_M requiere al menos 16 GB y deja poco margen para el sistema.
- Opciones de despliegue: Ollama (`ollama run hf.co/...:Q4_K_M`), llama.cpp (`llama-server -hf ... -ngl 99 -c 16384 --reasoning off`), LM Studio, y CLI `tenet-lab` para inspección de VRAM y salud de cuantización.
- Latencia y throughput: 50,5 tok/s (Q4_K_M) y 47,4 tok/s (IQ3_M) en H200 con un solo slot; no se han publicado cifras para GPUs de consumo.
- El autor declara cero offload por PCIe en el rango de 12-16 GB, lo que evita la penalización de latencia asociada al intercambio de pesos entre CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B (este) | 15,81B | ~4B | No disponible (ejemplos a 16K) | 95,00-96,67% | 96,67% | Apache-2.0 | GGUF |
| google/gemma-4-26B-A4B-it (base) | 25,81B | ~4B | No disponible | No disponible | No disponible | Apache-2.0 | Safetensors |
| Gemma-2-9B-it | 9B | 9B (denso) | 8K | No disponible | No disponible | Gemma license | Safetensors, GGUF |

La comparación directa con el modelo base es la más relevante: la compactación reduce un 38,74% los parámetros totales manteniendo los activos en ~4B, lo que abarata el almacenamiento y el ancho de banda de pesos sin cambiar el coste computacional por token. Frente a modelos densos de tamaño similar (9-14B), la ventaja del MoE es que activa solo ~4B parámetros por token, lo que se traduce en mayor throughput a igual VRAM. No se dispone de datos de benchmarks del modelo base en la información proporcionada para cuantificar la pérdida exacta por compactación y destilación.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse como orientativos.
- El modelo solo declara soporte de inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- La compactación de 128 a 72 expertos implica una pérdida de capacidad respecto al modelo base que no está cuantificada en la información disponible; tareas fuera de GSM8K y HumanEval pueden degradarse más.
- La cuantización IQ3_M es agresiva (3 bits); aunque los benchmarks reportados sean buenos, el riesgo de degradación en tareas de razonamiento abierto o generación larga es mayor que en Q4_K_M.
- El ajuste "unslop" y la calibración de rechazos pueden aumentar la probabilidad de que el modelo responda a peticiones que el modelo base rechazaría; en producción conviene mantener una capa de filtrado externa.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado de forma específica según la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Gemma-4; conviene revisar los términos de la licencia Gemma original por si imponen condiciones adicionales sobre el modelo base.
- El repositorio no tiene likes ni verificación de la comunidad; la trazabilidad de los resultados depende de los informes Zenodo enlazados.
- No se declaran capacidades de tool calling ni de agente; si se necesitan, habría que validarlas empíricamente antes de usarlas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub de tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web de Tenet Lab: https://tenet-lab.org
- Colección Tenet v4 en Hugging Face: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- AppSec Pro Pack: https://tenet-lab.org/?buy=pro_pack&utm_source=hf_card#pricing
