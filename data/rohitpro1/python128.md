# Rohitpro1/Python128

## Resumen
Python128 es un prototipo de investigación de generación de código Python entrenado desde cero por el autor Rohitpro1, con el objetivo a largo plazo de abordar también comprensión en el dominio de ciberseguridad. El modelo tiene 128.216.832 parámetros, embeddings atados (tied embeddings), una longitud de contexto de 1.024 tokens y se distribuye en el formato de librería `transformers` con pesos en `safetensors`.

El repositorio no es un modelo único fusionado, sino un archivo de cuatro checkpoints verificados con SHA-256: `v1-base-320m` (pretraining inicial, ~320M tokens), `sft-50k` (fine-tuning supervisado sobre 50.000 pares instrucción/código), `v2` (continuación de pretraining y SFT sobre el corpus Python de Fase 3, ~39,84M tokens) y `v2-algorithmic-sft` (SFT algorítmico a partir de V2).

Es relevante ahora como caso de estudio reproducible de evaluación estricta en generación de código a escala pequeña (eductado con iniciales): los resultados publicados son muy bajos en corrección funcional (4,24%-5,54% en pass@1 estricto combinado), pero el autor documenta protocolos, diagnósticos y artefactos de auditoría que permiten auditar cómo se mide un modelo pequeño de código, incluyendo tasas de validez sintáctica (84%-94%) frente a corrección estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings atados; detalles internos (nº de capas, dimensión, cabezas) no disponibles |
| Parametros totales | 128.216.832 (~128M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan variantes GGUF/quantizadas) |
| Idiomas soportados | Inglés (código Python) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
Python128 es un transformer pequeño (128.216.832 parámetros) con embeddings atados y ventana de contexto de 1.024 tokens, entrenado desde pesos aleatorios. El entrenamiento se organiza en fases documentadas en la model card: pretraining inicial (V1) con aproximadamente 320M tokens de exposición de un corpus Python (colección Fases 1 y 2); un SFT sobre 50.000 pares instrucción/solución filtrados con pruebas de proveedor y cribado de solapamiento; y V2, que continúa el pretraining y aplica SFT sobre el corpus Python curado de Fase 3 (110.731 registros: 74.874 de implementación, 4.566 de tests, 20.918 de Q&A y 10.373 de ajuste por instrucciones, con 131 checksums de shards verificados; aproximadamente 39,84M tokens de exposición). Existe además un checkpoint `v2-algorithmic-sft` derivado de V2 con SFT algorítmico.

No se han empleado en estos checkpoints la línea base congelada de Fase 4 (106.243 registros, ~40,93M tokens de referencia), ejemplos algorítmicos verificados por ejecución, datos de razonamiento ni candidatos de ciberseguridad, que el autor declara como líneas futuras. La model card no detalla optimizadores, tasas de aprendizaje, composición exacta del dataset ni si se aplicó RLHF o DPO; el protocolo de evaluación documentado es decodificación greedy con penalty de repetición 1.0, máximo 384 tokens nuevos sujetos al contexto de 1.024 y sin reparación de prompts ni de nombres de función. Las pérdidas de validación reportadas pasan de 1.707 a 1.644 en pretraining continuado y de 0.657 a 0.398 en SFT.

## Capacidades
- Generación de código Python a partir de instrucciones o firmas de función, con formato de código sintácticamente válido en un porcentaje alto de casos (84,76%-94,80% en HumanEval/MBPP según suite).
- Evaluación estricta en benchmarks de generación de código: HumanEval, HumanEval+, MBPP, MBPP+, suites propias Custom100, SkillSuite120 y Required10.
- Cumplimiento básico de instrucciones tras el ajuste supervisado (SFT-50K y V2 SFT).
- Generación greedy determinista y reproducible bajo protocolo fijo (maximum 384 tokens nuevos, contexto 1.024).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multietapa, visión, audio ni modo thinking.
- Capacidad multilingüe: solo inglés (el corpus y las instrucciones están en inglés; no se documentan otros idiomas).
- Cumplimiento del protocolo EOS: tasa de 92,99% en la evaluación de V2 (indica que en ~7% de generaciones no se emite el token de fin de secuencia).

## Casos de uso
- Evaluación reproducible de modelos de código pequeños: el repositorio permite reproducir la medición estricta pass@1 sobre 542 tareas (HumanEval+ y MBPP+) con protocolo descrito (greedy, 384 tokens nuevos, verificación con CPython/WASI aislado) y comparar checkpoints entre sí.
- Estudio de la brecha entre validez sintáctica y corrección funcional: los datos del autor (HumanEval 84,76% sintácticamente válido frente a 7/164 estrictos) sirven para analizar por qué un modelo pequeño produce código compilable pero incorrecto.
- Investigación de la evolución por fases de entrenamiento: los cuatro checkpoints (V1, SFT-50K, V2, V2-algorithmic-SFT) permiten trazar cómo cambia la calidad de generación al ampliar pretraining y SFT.
- Banco de pruebas de pipelines de verificación: la evaluación con ejecución aislada y resource-bounded CPython/WASI puede usarse como plantilla para construir evaluadores propios de código.
- Desarrollo de prototipos de generación de funciones Python cortas: en tareas sencillas con contexto corto (<1.024 tokens), el modelo puede proponer esqueletos de función y sintaxis correcta para revisión humana.
- Línea de investigación en ciberseguridad (objetivo declarado por el autor, no implementado en estos checkpoints): el modelo sirve como línea base para futuros modelos de comprensión de código con aplicación en seguridad.
- Análisis del impacto de la longitud de contexto: con 1.024 tokens queda limitado a fragmentos cortos, útil para experimentos de inferencia sobre funciones pequeñas en GPU de bajo consumo (T4: 190,26 tokens/s agregados, 478 MiB de VRAM pico en la evaluación reportada).

## Benchmarks y rendimiento
Resultados publicados en la model card (greedy, pass@1 estricto, una muestra por tarea):

| Benchmark | Tareas | SFT-50K | V2 |
|---|---:|---:|---:|
| HumanEval+ | 164 | 7 (4,27%) | 9 (5,49%) |
| MBPP+ | 378 | 16 (4,23%) | 21 (5,56%) |
| Combinado | 542 | 23 (4,24%) | 30 (5,54%) |

Evaluación adicional de SFT-50K (31 de diciembre de 2026):

| Suite | Tareas | Validez sintáctica | Estricto correcto |
|---|---:|---:|---:|
| HumanEval | 164 | 84,76% | 7/164 |
| HumanEval+ | 164 | 84,76% | 7/164 |
| MBPP | 500 | 94,80% | 16/500 |
| MBPP+ | 378 | 93,12% | 16/378 |
| Custom100 | 100 | 87,00% | 18/100 |
| SkillSuite120 | 120 | 90,00% | 19/120 |
| Required10 | 10 | 90,00% | 8/10 |

Notas del autor: las suites base y plus comparten generaciones y no son tareas independientes; la limpieza diagnóstica y el aliasing de funciones alcanzaron 42/542 (7,75%), no la puntuación estricta; no se midió pass@5 ni pass@10. En V2, la validez sintáctica fue del 93,91% y la tasa de EOS del 92,99%; la prueba de McNemar pareada da p=0,210, por lo que el autor no establece mejora generalizadora estadísticamente significativa. V1 no tiene puntuación estricta comparable verificada. No es un resultado oficial del leaderboard de EvalPlus. No se han publicado resultados de benchmarks en la información disponible para modelos comparables.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita en la documentación; en la evaluación de V2 en una T4 se registró un pico de 478 MiB de memoria GPU (inferencia en una sola T4 con el protocolo de benchmark). Para un modelo de ~128M parámetros en safetensors (repo de 2,6 GB, presumiblemente por los cuatro checkpoints), la inferencia en precisión de entrenamiento cabrá con holgura en GPUs de consumo; las cifras exactas por cuantización no están documentadas.
- GPU recomendadas: no especificadas por el autor; la única referencia empírica es NVIDIA T4 (180,93 s para 34.423 tokens generados en 542 generaciones, 190,26 tokens/s agregados en la evaluación de V2).
- GPU de consumo: dado el tamaño (~128M parámetros) y el pico medido de 478 MiB en T4, cabe previsiblemente en GPUs de consumo (RTX 3060, RTX 4090, etc.), aunque no hay confirmación empírica en la documentación.
- Opciones de despliegue: librería transformers con pesos safetensors; se incluyen config, tokenizer y checksums en cada carpeta de checkpoint. No documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 190,26 tokens/s agregados en T4 (34.423 tokens en 180,93 s) durante el benchmark; el autor advierte de que no es una medida universal de latencia.

## Comparativa con modelos similares
No hay datos de modelos comparables publicados en la información disponible. Los benchmarks ofrecidos por el autor no incluyen comparaciones contra otros modelos de la misma categoría (por ejemplo, otros modelos de código de ~100-500M de parámetros). Por tanto, no disponible.

## Limitaciones y advertencias
- Corrección funcional muy baja: 4,24%-5,54% pass@1 estricto combinado; la alta validez sintáctica (hasta 94,80%) no implica corrección.
- El autor documenta debilidades en selección de algoritmos y valores de retorno, no solo en sintaxis.
- La mejora de V2 sobre SFT-50K no es estadísticamente significativa (p=0,210 con McNemar).
- La puerta de validación canónica de V2 está matizada: 14 pruebas de referencia requirieron reintentos por recursos o diagnósticos de subconjunto obligatorios, fallados por ambos candidatos; el resultado no es oficial de EvalPlus.
- Contexto muy limitado (1.024 tokens) y máximo de 384 tokens nuevos por generación: no apto para archivos o funciones largas.
- Solo inglés y código Python; no se documentan otros lenguajes o dominios.
- El cribado AST exacto no es prueba de descontaminación semántica completa; los conjuntos base/plus comparten generaciones.
- Licencia no disponible: no se aclaran los derechos de uso comercial ni redistribución.
- El repositorio archiva checkpoints, no un modelo fusionado; los derechos de los recursos privados enlazados (Google Drive) no se implican por los enlaces.
- La línea de ciberseguridad es un objetivo futuro; no hay datos ni capacidades de seguridad implementados en estos checkpoints.
- Riesgo de alucinación en APIs, firmas y semántica de librerías dado el entrenamiento limitado y el bajo rendimiento estricto.

## Enlaces
- Hugging Face: https://huggingface.co/Rohitpro1/Python128
- Checkpoint V1 base: https://huggingface.co/Rohitpro1/Python128/tree/main/v1-base-320m
- Checkpoint SFT-50K: https://huggingface.co/Rohitpro1/Python128/tree/main/sft-50k
- Checkpoint V2: https://huggingface.co/Rohitpro1/Python128/tree/main/v2
- Checkpoint V2 algorithmic SFT: https://huggingface.co/Rohitpro1/Python128/tree/main/v2-algorithmic-sft
- Corpus Fase 1: https://drive.google.com/drive/folders/1YczVk_kKUy0-14BdbrFG4IKp6OkW8JJv
- Corpus Fase 2: https://drive.google.com/drive/folders/1IBDtMdwwXrKe4p6-LsxLJqc2LHF-BFFt
- Corpus Fase 3: https://drive.google.com/drive/folders/1vl3ELfXSLfedLeLCxWCr99DZQvraVBaS
- Índice del dataset e investigación: https://drive.google.com/drive/folders/1EaBW2wdTULVmzFzSQraI0uBf8VXcZtOm
- Archivo de benchmarks SFT-50K: https://drive.google.com/drive/folders/1G2O3bfV0jS5VWmd40vUyz6SOiwnmpbQK
- Archivo de benchmarks V2: https://drive.google.com/drive/folders/1bFu7PU0FM7F-YismS068n3PX1Wsdcxtc
- Informe auditado final de V2: https://drive.google.com/file/d/1QH1mfaLjxpVYB6-u_7TQovFRdW0sPF3A/view
