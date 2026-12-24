# wolframko/Kordon-Teacher-9B

## Resumen

Kordon-Teacher-9B es un adaptador LoRA de rango 64 con una cabeza BIOES-CRF que implementa detección de PII (información personal identificable) y de secretos sobre el modelo base `perplexity-ai/pplx-embed-v2-late-9b`. El modelo lo desarrollan Roman Khomutov (Winvestor, DSTU) y Artem Parshin (DSTU), dentro de los proyectos de infraestructura de IA de producción de Winvestor, y forma parte de la familia Kordon.

Su función dentro del sistema es la de "teacher" principal del ensamblado de tres arquitecturas Kordon-3Ens, con un peso de 0,45 en la combinación. El adaptador ocupa 307 MB y se entrenó sobre el corpus bilingüe ru/en Kordon-Corpus-159K (167 230 documentos, 18 clases de PII y 73 etiquetas BIOES), con un protocolo de evaluación estricto de cero fugas.

Es relevante porque demuestra que un teacher de 9B puede reducir drásticamente los falsos positivos en datos limpios (FPR macro de 1,90 % en cuatro holdouts) y alcanzar un 100,0 % de AnyF1 en el conjunto CastelStudio RU, lo que permite destilar después ese comportamiento a detectores de menos de 30 ms en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid transformer sobre `perplexity-ai/pplx-embed-v2-late-9b` con adaptador LoRA r=64 y cabeza BIOES-CRF Triton fusionada |
| Parametros totales | Modelo base de 9B (tamaño exacto no disponible en la informacion proporcionada); adaptador LoRA de 307 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repositorio ocupa 0,3 GB) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 (modelo base bajo MIT) |
| Formato de pesos | Adaptador LoRA compatible con el modelo base; el repositorio ocupa 0,3 GB (formatos exactos no disponibles) |

## Arquitectura y entrenamiento

Kordon-Teacher-9B combina dos piezas: un adaptador LoRA de rango 64 aplicado sobre el modelo híbrido `perplexity-ai/pplx-embed-v2-late-9b` de 9B, y una cabeza de etiquetado secuencial BIOES-CRF implementada en Triton con complejidad `O(T·L)`. El ajuste fino se realizó sobre el corpus `Kordon-Corpus-159K`, un dataset curado con curaciones asistidas por LLM que contiene 167 230 documentos bilingües ru/en y 73 etiquetas BIOES correspondientes a 18 clases de PII.

La evaluación sigue un protocolo estricto de cero fugas entre entrenamiento y los cuatro conjuntos de validación sin tocar (CastelStudio RU, eGemma, Hivetrace y RedMadRobot). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la integración del adaptador LoRA con la cabeza CRF Triton fusionada, lo que permite acoplar el modelo de 9B al pipeline de inferencia secuencial a coste operativo reducido.

## Capacidades

- Detección de PII y secretos en texto bilingüe ruso e inglés, con etiquetado BIOES en 18 clases y 73 etiquetas.
- Token classification secuencial mediante cabeza CRF, lo que garantiza consistencia en las etiquetas BIOES.
- Recuerdo semántico alto en nombres rusos de personas sueltos: 97 % de recall en `PERSON_PARTIAL` sobre RedMadRobot.
- Control de falsos positivos especialmente bajo: 0,0 % de CleanFPR en Castel, 0,0 % en eGemma, 0,3 % en Hivetrace y 7,3 % en RedMadRobot.
- Función de teacher en Kordon-3Ens con peso 0,45, junto con Kordon-Teacher-BGE (peso 0,30) y Kordon-0.6B-Base (peso 0,25), combinación que alcanza 98,40 % de Macro AnyF1 y 95,53 % de StrictF1.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; su pipeline es estrictamente de token classification.

## Casos de uso

- Enmascarado de PII en bases de datos de clientes antes de entrenar modelos: el modelo detecta nombres, identificadores y secretos con FPR macro de 1,90 % y permite aplicar reemplazo selectivo sin ensuciar el dataset.
- Cumplimiento de RGPD en pipelines de datos rusos y europeos: al soportar ruso e inglés y controlar los falsos positivos en documentos limpios, reduce la tasa de bloqueos legítimos en cribado.
- Higiene de seguridad en repositorios de código y ficheros de configuración: detecta secretos embebidos con el mismo pipeline por token, integrándose en un pre-commit o en un job de CI.
- Redacción de documentos médicos o jurídicos: el formato BIOES y la cabeza CRF facilitan la anonimización completa de entidades, evitando entidades partidas o mal etiquetadas.
- Generación de datos supervisados sintéticos con alta calidad: actúa como teacher principal para destilar etiquetas a modelos pequeños tipo Kordon-Probe-12M o Kordon-0.6B-Full, que luego se despliegan en CPU.
- Auditoría retrospectiva de logs de aplicaciones: se puede usar para señalizar entidades de PII y secretos a escala de lote antes de almacenar o compartir los logs.
- Evaluación de calidad de detectores propios: sirve de referencia con 100,0 % de AnyF1 en CastelStudio RU para calibrar el recall y el FPR de otros detectores.

## Benchmarks y rendimiento

| Conjunto / metrica | Resultado |
|---|---|
| CastelStudio RU | 100,0 % AnyF1, 0,0 % Leak, 0,0 % CleanFPR |
| Media de los 4 holdouts (Macro AnyF1) | 97,73 % |
| Macro CleanFPR en los 4 holdouts | 1,90 % |
| CleanFPR por holdout | Castel: 0,0 %; eGemma: 0,0 %; Hivetrace: 0,3 %; RedMadRobot: 7,3 % |
| Recall `PERSON_PARTIAL` (RedMadRobot) | 97 % |
| Kordon-3Ens (ensamblado de tres arquitecturas) | 98,40 % Macro AnyF1, 95,53 % StrictF1 |

Referencia: Kordon-Probe-12M obtiene 97,80 % (BF16) / 97,55 % (CPU Q4) de Macro AnyF1 en los cuatro holdouts; Kordon-0.6B-Full obtiene 97,70 % (BF16) / 97,28 % (CPU Q8); Kordon-MoE-GRPO obtiene 97,03 % en solitario y 97,10 % en modo híbrido; Kordon-Teacher-BGE obtiene 97,90 % con 94,9 % en RedMadRobot; Kordon-Shared128 obtiene 96,83 % con base 0,6B y 95,80 % con 9B zero-shot.

## Requisitos de hardware

- VRAM: el adaptador pesa 307 MB, pero la inferencia necesita cargar el modelo base de 9B. En BF16, tal como se presentan los resultados, la estimación estándar para un modelo de 9B es de aproximadamente 18-20 GB de VRAM; en cuantización de 8 bits (si está disponible) rondaría 9-10 GB; y en 4 bits (si está disponible), 6-7 GB. Estos rangos son estimaciones por tamaño y no van confirmados en la información proporcionada.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S para inferencia en BF16 a producción; RTX 4090 (24 GB) puede alojar el modelo en BF16, y GPUs con 12-24 GB pueden alojar versiones cuantizadas si se publican.
- Consumer GPU: cabe en RTX 4090 en BF16, y en GPUs con 16 GB o más si existe cuantización de 8 bits o 4 bits.
- Despliegue: al ser un adaptador LoRA con cabeza CRF, el uso esperado es vLLM, TGI o un servidor PyTorch con el modelo base y la cabeza Triton; llama.cpp u Ollama no funcionan directamente con la cabeza CRF Triton fusionada.
- Latencia y throughput: no disponibles para este modelo concreto. Como referencia, Kordon-Probe-12M opera en CPU AVX2 en 26,8-59,7 ms y Kordon-0.6B-Full en 22,3 ms con 2 023 tok/s en CPU; estos datos son de modelos distintos.

## Comparativa con modelos similares

| Modelo | Parametros / rol | Contexto | Rendimiento (4 holdouts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Kordon-Teacher-9B** | 9B + LoRA r=64 + BIOES-CRF | No disponible | 97,73 % Macro AnyF1; 100,0 % CastelRU; 1,90 % FPR | Apache-2.0 (base MIT) | Hugging Face (repositorio de 0,3 GB) |
| Kordon-Teacher-BGE | XLM-R 568M + BIOES-CRF | No disponible | 97,90 % Macro AnyF1; 94,9 % RedMadRobot | Apache-2.0 (base MIT) | Hugging Face, 1 083 MB |
| Kordon-0.6B-Full | 12-layer Qwen3.5 Hybrid 239M activos + CRF | No disponible | 97,70 % BF16; 97,28 % CPU Q8 | Apache-2.0 | Hugging Face, 480 MiB Q8 / 366 MiB Q4 |
| Kordon-Probe-12M | `pplx-0.6b` congelado + BiGRU+CRF | No disponible | 97,80 % BF16; 97,55 % CPU Q4 | Apache-2.0 | Hugging Face, 12,5 MB cabeza |
| Kordon-MoE-GRPO | MoE disperso 50M activos + GRPO | No disponible | 97,03 % solo; 97,10 % híbrido | Apache-2.0 | Hugging Face, 1 016 MiB Q4_0 |

## Limitaciones y advertencias

- Sesgos: no constan desgloses de sesgos por grupo demográfico ni evaluaciones de paridad; el FPR más alto se observa en RedMadRobot (7,3 %), lo que indica que los datos limpios de este dominio disparan falsos positivos.
- Alucinación: al ser un modelo de token classification, no genera texto y no alucina en el sentido habitual; sin embargo, puede etiquetar erróneamente entidades como PII (falsos positivos) o dejar sin detectar entidades reales (falsos negativos).
- Contexto e idiomas: solo se declara soporte para ruso e inglés; no se especifica la longitud máxima de entrada y el comportamiento en otros idiomas o en texto mixto no está documentado.
- Licencia: Apache-2.0 en el adaptador, con base MIT; por la sección 4(d) de Apache-2.0 las redistribuciones deben conservar LICENSE y NOTICE, y la model card pide atribución explícita a Roman Khomutov y Artem Parshin.
- Producción: la cabeza CRF está implementada en Triton, por lo que depende de GPU NVIDIA para el pipeline completo; quien no disponga de CUDA necesitaría reimplementar la cabeza o combinar el adaptador con una cabeza CRF alternativa. No hay datos publicados sobre estabilidad en longitudes largas, deriva con el tiempo ni sobre el impacto de dominios fuera del corpus.
- Cita obligatoria recomendada: khomutov2026kordon, con institución Winvestor y DSTU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Colección Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Paper tecnico (PDF): https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Winvestor: https://winvestor.ru/
- Perfil del autor: https://huggingface.co/wolframko
- Perfil del coautor: https://huggingface.co/apararti
