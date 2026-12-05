# socialprescribing/quantumkrump

## Resumen

QKMLM (Quantum Krump Machine Learning Model) es un clasificador tabular híbrido cuántico-clásico desarrollado por el usuario socialprescribing, orientado al análisis de kinesiología de danza urbana (krump) y a la denominada "IA física". El modelo combina un codificador clásico de características biomecánicas de 8 dimensiones con un circuito cuántico variacional (VQC) de 4 qubits y tres cabezas decodificadoras clásicas multi-tarea. No es un modelo de lenguaje: se publica con el pipeline `tabular-classification` y su función es clasificar movimientos de baile, identificar fenotipos de bailarín y estimar energía de clímax.

La relevancia del proyecto es fundamentalmente metodológica y pedagógica. El propio autor documenta en la model card que las ablaciones clásicas igualan o superan al componente cuántico, y declara explícitamente que no reclama ninguna ventaja de precisión ni de latencia atribuible al circuito cuántico en datos de 8 dimensiones. El VQC actúa como puente de compilación inspeccionable hacia circuitos Guppy/HUGR y OpenQASM 2.0.

El repositorio tiene un tamaño de 0,0 GB (solo tarjetas, PDF y recibos de auditoría), 130 descargas y 1 like en el momento de la consulta. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador afín clásico + VQC de 4 qubits (3 capas variacionales, 36 ángulos entrenables) + 3 cabezas decodificadoras MLP con GELU |
| Parametros totales | 1.175 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo no contiene pesos; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura parte de un vector de 8 características biomecánicas: Laban Weight, Time, Space y Flow, pico de fuerza de reacción del suelo normalizada (F_z/BW), jerk torácico (k m/s³), ángulo de fase musical (θ/π) y sincronía neuromuscular CHRNA1. Una capa afín clásica (W_enc x + b_enc) proyecta estas features a 4 ángulos en [-π, π]. El circuito cuántico aplica compuertas R_Y y R_Z por qubit, entrelazamiento monoidal DisCoPy con anillo CZ y cross-swaps σ_{0,2} y σ_{1,3}, y tres capas variacionales. Se miden 8 observables de Pauli (⟨Z_i⟩ y correlaciones ⟨Z_i Z_j⟩) que alimentan tres cabezas clásicas: clasificación de fundamento de movimiento (5 clases), fenotipo de bailarín (5 clases) y energía de clímax como escalar continuo en [0, 1].

El entrenamiento se ejecutó en Modal Cloud sobre 2.500 muestras cinemáticas sintéticas con base biophysical (2.000 de entrenamiento, 500 de test, split estratificado). No se documenta en la información disponible el número de tokens ni un proceso de RLHF/DPO, algo esperable al no tratarse de un modelo de lenguaje. La innovación técnica declarada es el uso de cross-swaps de Frobenius en DisCoPy para el entrelazamiento y la reducción de profundidad SU(2) de 2 qubits mediante Haiqu (de 43 a 6 capas, 86,05%).

## Capacidades

- Clasificación de fundamento de movimiento en 5 clases: STOMP, JAB, CHEST POP, ARM SWING y KILL-OFF.
- Identificación de fenotipo de bailarín en 5 clases: Brawler, Flash, BigHomie, Flow y Hype.
- Regresión de energía de clímax de resonancia como escalar continuo en [0, 1].
- Codificación de telemetría biomecánica (fuerza de reacción, jerk, fase musical, sincronía neuromuscular) en ángulos de circuito cuántico.
- Exportación de vectores de esfuerzo cinemático a circuitos Guppy/HUGR y OpenQASM 2.0.
- Escalabilidad evaluada de 4 a 10 qubits con mitigación de barren plateaus.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidad multilingüe: no disponible (solo inglés en metadatos).

## Casos de uso

- Análisis de técnica en entrenamiento de krump: el modelo clasifica el fundamento ejecutado (STOMP, JAB, etc.) a partir de telemetría inercial, permitiendo feedback automatizado al bailarín con latencia de milisegundos.
- Evaluación biomecánica de riesgo de lesión: el uso de pico de fuerza de reacción normalizada y jerk torácico como entradas permite monitorizar cargas articulares en sesiones de danza de alta intensidad.
- Investigación en pedagogía de la danza: el paper companion de 15 páginas y la demo en Hugging Face Space permiten usar el modelo como material didáctico para enseñar VQC y computación cuántica aplicada.
- Prototipado de pipelines cuánticos: el VQC exportable a OpenQASM 2.0 sirve como bloque de compilación para probar entrelazamiento monoidal DisCoPy en hardware de Quantinuum o simuladores Haiqu.
- Clasificación tabular de bajo parámetro en entornos serverless: con 1.175 parámetros y latencia p50 de 4,962 ms en Modal, es viable para endpoints de inferencia con restricciones de memoria.
- Investigación sobre barren plateaus: los resultados de escalado de 4 a 10 qubits documentados permiten estudiar la mitigación de mesetas áridas en circuitos variacionales pequeños.
- Benchmarking de ablaciones clásicas: el recibo de auditoría sellado facilita replicar comparativas entre VQC, MLP de rango 2, GBDT y baselines lineales sobre el mismo split.

## Benchmarks y rendimiento

| Metrica | Resultado | Umbral | Estado |
|---|---|---|---|
| Precisión clasificación de fundamento | 98,60% | ≥ 90,0% | PASS |
| Precisión identificación de fenotipo | 89,40% | ≥ 80,0% | PASS |
| RMSE energía de clímax | 0,0326 | ≤ 0,080 | PASS |
| Latencia serverless p50 | 4,962 ms | < 5,0 ms | PASS |
| Latencia serverless p99 | 4,754 ms | < 10,0 ms | PASS |
| Reducción de profundidad SU(2) Haiqu | 86,05% (43 → 6 capas) | ≥ 80,0% | PASS |
| Solapamiento de puerta de auditoría G_QKMLM | F = 0,9992 | ≥ 0,990 | PASS |

Ablaciones clásicas sobre el mismo split (2.000/500):

| Arquitectura | Params | Fundamento | Fenotipo | RMSE | CPU p50 |
|---|---|---|---|---|---|
| Híbrido QKMLM (VQC 4 qubits) | 1.175 | 98,60% | 89,40% | 0,0326 | 1,31 ms |
| Identity bypass (sin VQC) | 1.139 | 99,60% | 90,40% | 0,0307 | 0,03 ms |
| MLP clásico rango 2 equiparado | 1.175 | 99,80% | 88,60% | 0,0336 | 0,04 ms |
| MLP clásico directo (8→24→cabezas) | 1.067 | 99,80% | 86,40% | 0,0219 | 0,02 ms |
| GBDT de Scikit-Learn | — | 99,00% | 89,60% | 0,0221 | 0,67 ms |
| Baseline lineal (LogReg + Ridge) | 99 | 99,20% | 58,60% | 0,0207 | 0,05 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 1.175 parámetros el modelo es despreciable en memoria (kilobytes), pero el repositorio no incluye pesos.
- GPU recomendadas: no se requiere GPU para el componente clásico; el VQC puede simularse en CPU o ejecutarse en hardware de Quantinuum o simuladores Haiqu.
- Cabe en cualquier GPU consumer e incluso en CPU; la latencia local reportada es de 1,31 ms p50 en CPU para el híbrido.
- Opciones de despliegue: Modal Cloud (usado por el autor), simulación local de OpenQASM 2.0, Guppy/HUGR de Quantinuum, Haiqu para reducción de profundidad. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: p50 de 4,962 ms y p99 de 4,754 ms en inferencia serverless sobre Modal; 1,31 ms p50 en CPU local para el híbrido completo.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QKMLM | VQC híbrido tabular | 1.175 | No aplica | 98,60% / 89,40% / 0,0326 | Apache 2.0 | Hugging Face, demo Space |
| MLP clásico rango 2 | Red clásica tabular | 1.175 | No aplica | 99,80% / 88,60% / 0,0336 | No disponible | Ablación interna del paper |
| GBDT Scikit-Learn | Árboles gradient boosting | No disponible | No aplica | 99,00% / 89,60% / 0,0221 | BSD (Scikit-Learn) | Biblioteca estándar |
| Baseline lineal | LogReg + Ridge | 99 | No aplica | 99,20% / 58,60% / 0,0207 | No disponible | Ablación interna del paper |

No se dispone de comparación con otros VQC públicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara cero ventaja de precisión o latencia del componente cuántico: las ablaciones clásicas igualan o superan al híbrido con latencias 30-50 veces menores en CPU local.
- Los datos de entrenamiento son sintéticos (2.500 muestras generadas con base biophysical), no capturados de bailarines reales; la generalización a telemetría del mundo real no está validada.
- El repositorio no contiene pesos publicados (tamaño 0,0 GB), solo documentación, PDF y recibos de auditoría; la reproducibilidad depende de reentrenar o de la demo Space.
- Riesgo de alucinación no aplicable al no ser un modelo generativo, pero sí hay riesgo de sobreajuste a la distribución sintética y de clasificaciones erróneas fuera del vocabulario de 5 clases por cabeza.
- Idioma: metadatos solo en inglés; la documentación del portal está en 10 idiomas, pero el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Las referencias arXiv incluidas en los tags (1904.03278, 2406.10454, 2410.21229, 2609.16089, 2604.03999, 2503.04613) no están verificadas en la información disponible; algunas fechas de identificador son posteriores a la creación del repositorio y deben tratarse con cautela.
- Escalado a más de 10 qubits no evaluado; los resultados de mitigación de barren plateaus se limitan al rango 4-10.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/socialprescribing/quantumkrump
- Demo interactiva (Space): https://huggingface.co/spaces/socialprescribing/quantumkrump
- Portal del proyecto: https://arunnadarasa.github.io/quantumkrump/
- Monografía de referencia (56 pp.): quantum-krump-preprint.pdf (en el repositorio)
- Paper de pedagogía (15 pp.): quantum-krump-pedagogy-paper.pdf (en el repositorio)
- Paper de KrumpRobot Physical AI (12 pp.): krumprobot-physical-ai-paper.pdf (en el repositorio)
- Recibo de ablación y auditoría estadística: deep_review_ablation_receipt_20261111.json (en el repositorio)
- Skill OpenClaw en ClawHub: https://clawhub.ai/arunnadarasa/skills/quantumkrump
- Referencias arXiv citadas en los tags: arxiv.org/abs/1904.03278, arxiv.org/abs/2406.10454, arxiv.org/abs/2410.21229, arxiv.org/abs/2609.16089, arxiv.org/abs/2604.03999, arxiv.org/abs/2503.04613
