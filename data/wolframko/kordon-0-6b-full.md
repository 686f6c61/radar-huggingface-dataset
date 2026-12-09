# wolframko/Kordon-0.6B-Full

## Resumen

Kordon-0.6B-Full es un modelo de detección de información personal identificable (PII) y secretos, desarrollado por Roman Khomutov en el contexto de la infraestructura de IA de producción de Winvestor. Se trata de un ajuste fino completo de una arquitectura Qwen3.5 Hybrid bidireccional de 12 capas, compuesta por 6 bloques GatedDeltaNet y 6 bloques de atención GQA, con 239,3 millones de parámetros no de embedding, a la que se añade una capa lineal de decodificación BIOES-CRF. El modelo se ha destilado 1:1 a partir de un ensemble profesor de 9B con tres arquitecturas distintas (Kordon-3Ens), lo que permite trasladar la precisión de un sistema grande a un detector compacto apto para CPU.

La relevancia del modelo reside en su perfil de despliegue: alcanza un 97,70 % de Macro AnyF1 en GPU con BF16 calibrado y un 97,28 % en CPU con cuantización Q8_G128 (480 MiB), con latencias de 22,3 ms por documento a 32 hilos y un throughput de 2.023 tokens por segundo en 20 núcleos Broadwell. Esto lo sitúa como una alternativa práctica para guardrails de privacidad en entornos sin GPU, donde otros detectores basados en transformers grandes resultan inviables por coste o latencia.

El modelo forma parte de una familia más amplia (Kordon-Probe-12M, Kordon-Shared128, Kordon-MoE-GRPO, entre otros) y se apoya en el corpus bilingüe ruso/inglés Kordon-Corpus-159K, con 167.230 documentos y 18 clases de PII etiquetadas con 73 etiquetas BIOES. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 Hybrid bidireccional (6 GatedDeltaNet + 6 GQA) + capa lineal BIOES-CRF |
| Parametros totales | 239,3 M no de embedding (12 capas); tamano de repo 1,9 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_G128 (480 MiB), Q4_G128 (366 MiB); formatos propietarios `.pplxbin` para CPU |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB) y `.pplxbin` para el motor KordonCPU |
| Modelo base | perplexity-ai/pplx-embed-v2-late-0.6b |
| Tarea | token-classification (NER / detección de PII y secretos) |
| Dataset de entrenamiento | wolframko/Kordon-Corpus-159K (167.230 documentos, 18 clases PII, 73 etiquetas BIOES) |

## Arquitectura y entrenamiento

El modelo parte de `perplexity-ai/pplx-embed-v2-late-0.6b`, un encoder híbrido que combina 6 capas de GatedDeltaNet (atención lineal con estado recurrente) y 6 capas de atención GQA. Sobre esa base se realiza un ajuste fino completo y se añade una cabeza CRF lineal con esquema BIOES para la decodificación de secuencias de etiquetas, lo que impone coherencia estructural en las entidades detectadas (evita transiciones inválidas entre etiquetas). El resultado es un detector bidireccional de 239,3 M de parámetros no de embedding.

El entrenamiento se basa en destilación 1:1 desde un ensemble profesor de 9B con tres arquitecturas (Kordon-3Ens), compuesto por Kordon-Teacher-9B (pplx-9b Hybrid con LoRA r=64 y CRF), Kordon-Teacher-BGE (BAAI/bge-m3 con CRF) y un tercer componente ponderado. El corpus Kordon-Corpus-159K se describe como un conjunto bilingüe RU/EN "curado por LLM" con protocolo de estricta no filtración (Strict 0-leakage). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición precisa del dataset más allá de las 18 clases de PII y las 73 etiquetas BIOES.

La innovación técnica destacable es la combinación de arquitectura híbrida (DeltaNet + GQA) con CRF y un motor de inferencia CPU propio (KordonCPU) con kernels AVX2, que permite servir el modelo sin VRAM. El autor advierte que el ajuste fino completo pierde 2,63 puntos porcentuales bajo cuantización ingenua de 4 bits (95,07 %), por lo que recomienda Q8_G128 o el modelo Kordon-Probe-12M Q4 para producción en 4 bits.

## Capacidades

- Detección de PII en texto: identificación de 18 clases de entidades personales (nombres, direcciones, identificadores, etc.) con etiquetado BIOES.
- Detección de secretos: claves, tokens y credenciales, con resultados reportados de 98,6 % de F1 y 0,0 % de falsos positivos en el conjunto eGemma Secrets.
- Reconocimiento de entidades nombradas (NER) bilingüe ruso/inglés.
- Clasificación a nivel de token con decodificación CRF, que garantiza secuencias de etiquetas válidas.
- Modo de calibración para reducir falsos positivos (Macro CleanFPR del 1,38 % en modo raw sin calibrar).
- Inferencia en CPU sin VRAM mediante el motor KordonCPU con kernels AVX2.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente discriminativo de etiquetado de tokens.

## Casos de uso

- Guardrail de privacidad en pipelines de LLM: el modelo se interpone entre el usuario y el modelo generativo para enmascarar o bloquear PII antes de enviar el prompt a un proveedor externo; su latencia de 22,3 ms por documento a 32 hilos lo hace viable en línea.
- Redacción de documentos antes de almacenamiento: se aplica sobre logs, tickets de soporte o correos para anonimizar nombres, direcciones e identificadores antes de persistirlos, cumpliendo requisitos de protección de datos.
- Detección de fugas de secretos en repositorios y CI/CD: se ejecuta como paso de pre-commit o en el pipeline para bloquear commits que contengan claves o tokens, con 0,0 % de FPR reportado en el conjunto de secretos.
- Cumplimiento normativo en atención al cliente: análisis de conversaciones multi-turno en ruso e inglés para localizar datos personales y generar informes de exposición, desplegado en CPU sin coste de GPU.
- Enmascaramiento en bases de datos y exportaciones: procesamiento por lotes de grandes volúmenes de documentos (167.230 documentos en el corpus de referencia) con cuantización Q8 en servidores sin acelerador.
- Moderación y auditoría de contenido generado: revisión de salidas de modelos para detectar PII filtrada antes de publicarlas, con el modo calibrado para minimizar falsos positivos en producción.
- Procesamiento en el borde o entornos air-gapped: al caber en 366-480 MiB y funcionar sin GPU, puede desplegarse en contenedores ligeros o dispositivos con CPU AVX2 donde no hay acceso a aceleradores.

## Benchmarks y rendimiento

| Precisión / modo | Huella | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| BF16 GPU (raw) | 942 MB | 99,0 / 8,2 / 0,0 | 98,6 / 2,8 / 0,0 | 95,9 / 8,6 / 0,3 | 91,4 / 16,9 / 5,2 | 96,22 % (1,38 % FPR) |
| BF16 GPU (calibrado) | 942 MB | 99,7 / 0,5 / 5,0 | 98,6 / 2,1 / 0,0 | 97,6 / 4,0 / 1,6 | 94,9 / 6,1 / 8,6 | 97,70 % (94,38 % Strict) |
| Q8_G128 CPU | 480 MiB | 99,7 / 0,5 / 5,0 | 98,6 / 2,1 / 0,0 | 97,5 / 4,1 / 1,6 | 93,3 / 11,1 / 11,7 | 97,28 % (−0,42 pp) |
| Q4_G128 CPU | 366 MiB | 98,1 / 11,4 / 12,5 | 98,3 / 2,8 / 0,0 | 94,8 / 9,8 / 2,9 | 89,1 / 22,3 / 11,3 | 95,07 % (−2,63 pp) |

Cada celda de los conjuntos de evaluación muestra precisión / recall / FPR según la model card. Latencias CPU reportadas: 22,3 ms a 32 hilos, 31,9 ms a 64 hilos y 63,3 ms a 128 hilos, con 2.023 tokens por segundo en 20 núcleos Broadwell.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 942 MB de pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte BF16 (RTX 30xx/40xx, A100, H100); no requiere memoria significativa.
- CPU sin GPU: modo 0-VRAM con el motor KordonCPU y kernels AVX2; Q8_G128 ocupa 480 MiB y Q4_G128 366 MiB en RAM.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 4 GB o más, e incluso en CPU de servidor estándar.
- Opciones de despliegue: motor propietario KordonCPU (`.pplxbin`), y en GPU el stack estándar de transformers con los pesos safetensors; no se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,3 ms por documento a 32 hilos en CPU AVX2; 2.023 tok/s en 20 núcleos Broadwell.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Huella | Macro AnyF1 | Licencia | Despliegue |
|---|---|---|---:|---:|---|---|
| Kordon-0.6B-Full | Qwen3.5 Hybrid + CRF | 239,3 M act. | 480 MiB Q8 | 97,70 % (BF16) / 97,28 % (Q8) | Apache 2.0 | GPU / CPU AVX2 |
| Kordon-Probe-12M | pplx-0.6b congelado + BiGRU+CRF | 12,5 M cabeza | 372 MiB Q4 | 97,80 % (BF16) / 97,55 % (Q4) | Apache 2.0 | GPU compartida / CPU |
| Kordon-MoE-GRPO | MoE disperso + GRPO | 50 M activos | 1.016 MiB Q4_0 | 97,03 % solo / 97,10 % híbrido | Apache 2.0 | CPU 0-VRAM |
| Kordon-Teacher-9B | pplx-9b Hybrid LoRA + CRF | 9B (adaptador 307 MB) | no disponible | 97,73 % | Apache 2.0 | GPU (profesor) |

Dentro de la familia Kordon, el modelo Full ofrece la menor latencia CPU (22,3 ms) a costa de una huella mayor que Probe-12M y una precisión ligeramente inferior en Q4. No se dispone de comparación con detectores PII externos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se documenta soporte para castellano ni otras lenguas.
- Es un modelo discriminativo de etiquetado de tokens: no genera texto ni razona, por lo que no sirve para tareas generativas.
- La cuantización ingenua a 4 bits degrada la precisión en 2,63 pp (95,07 %); para producción en 4 bits el autor recomienda Q8_G128 o Kordon-Probe-12M Q4.
- El modo raw sin calibrar presenta un FPR de hasta el 5,2 % en RedMadRobot; es necesario aplicar la calibración para reducir falsos positivos.
- No se detalla la composición exacta del corpus de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos de dominio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la detección de entidades, especialmente en dominios distintos a los de evaluación (CastelStudio, eGemma, Hivetrace, RedMadRobot).
- El despliegue en CPU depende del motor propietario KordonCPU y de kernels AVX2; no hay soporte documentado para runtimes estándar como llama.cpp u Ollama.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones de los datos de entrenamiento.
- El modelo se publicó en diciembre de 2026 con 0 descargas y 0 likes, por lo que carece de validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Paper técnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Winvestor: https://winvestor.ru/
