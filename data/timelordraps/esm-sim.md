# TimeLordRaps/esm-sim

## Resumen

ESM-Sim es un artefacto de investigación que extrae funciones de energía de distograma a partir de checkpoints congelados de ESMFold2.1 de Biohub, sin reentrenamiento ni ajuste fino. Cada potencial se define como una energía por pares E(x) = Σ_ij −log p_ij(d_ij(x)) sobre coordenadas Cα, leída directamente de la cabeza de distograma del modelo. Un estructura es un mínimo de E y una mutación es una perturbación de E cuya respuesta es el desplazamiento del mínimo.

El repositorio no contiene pesos de red neuronal en el sentido convencional, sino ficheros `.npz` con logits de distograma (76×76×64) para la ubiquitina (secuencia 1UBQ) en tres configuraciones: ESMFold2.1-Fast con secuencia única, ESMFold2.1 large con secuencia única y ESMFold2.1 large condicionado por MSA (profundidad 16). Incluye además un delta intra-modelo large (MSA menos single) y centros de bins calibrados afínmente.

La relevancia actual reside en que permite ejecutar paisajes de energía en CPU mediante el paquete `esmfold2-simulator`, sin necesidad de GPU para la extracción de potenciales ya publicados. Es un artefacto independiente, no afiliado ni respaldado por Biohub, orientado a simulación y análisis de estabilidad y mutaciones sobre geometría de proteínas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de potenciales extraídos de ESMFold2.1; el modelo base es un modelo de estructura de proteínas) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (dominio biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (logits de distograma 76×76×64, bins, pLDDT); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no entrena ningún modelo: extrae la cabeza de distograma de checkpoints congelados de ESMFold2.1-Fast-Cutoff2025 y ESMFold2.1-Cutoff2025 (cutoff PDB 30 de junio de 2025). El potencial es una suma de energías por pares derivada de los logits del distograma, con 64 bins cuyos centros se calibran de forma afín a partir de geometría secuencial (rango aproximado 1,1–22,8 Å según identificación empírica contra 1UBQ).

La extracción se realiza con `scripts/extract_delta.py`. El delta MSA se calcula como la diferencia intra-modelo large entre la condición MSA (profundidad 16) y secuencia única, y se aplica a los logits Fast para obtener la corrección Fast+Δ. La minimización se efectúa con `minimize_fast` sobre una inicialización MDS clásica con corrección de quiralidad (`fix_handedness`), con un peso de cadena (`chain_weight`) configurable.

## Capacidades

- Lectura de potenciales de energía por pares sobre coordenadas Cα a partir de logits de distograma.
- Minimización de energía para plegamiento y refinamiento estructural en CPU.
- Simulación de mutaciones como perturbaciones del paisaje de energía y análisis del desplazamiento del mínimo.
- Corrección Fast+Δ mediante delta MSA aplicado a logits Fast.
- Cálculo de pLDDT por residuo para cada brazo (Fast, large single, large MSA).
- Calibración de bins y geometría secuencial.
- No soporta tool calling, agentes, multimodalidad ni capacidades lingüísticas.

## Casos de uso

- Análisis de estabilidad de ubiquitina: minimizar el potencial extraído sobre la secuencia 1UBQ para obtener una estructura de mínima energía y comparar con la estructura cristalográfica (RMSD 1,82 Å con Fast+Δ, α=1,0).
- Simulación de mutaciones puntuales: perturbar el potencial y medir el desplazamiento del mínimo para estimar el efecto estructural de una sustitución en un residuo concreto.
- Evaluación de corrección MSA-Δ: aplicar el delta MSA a logits Fast para rescatar defectos de potencial en secuencia única (panel de crambin, TM 0,15 → 0,65).
- Benchmark post-cutoff: evaluar recuperación de pliegues en un conjunto no contaminado (n=30) a TM ≥ 0,5 para estudiar la dependencia topológica de la recuperación.
- Refinamiento estructural en CPU: usar `minimize_fast` sobre inicializaciones MDS para refinar geometría sin GPU.
- Docencia e investigación reproducible: ejecutar paisajes de energía en portátiles o clústeres sin GPU, dado que los potenciales ya están extraídos y publicados.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Ubiquitina, correlación matriz de distancias vs esperada | 0,956 |
| Ubiquitina, RMSD vs cristal 1UBQ (Fast+Δ, α=1,0) | 1,82 Å |
| Benchmark post-cutoff (n=30), recuperación TM ≥ 0,5 | 11/30 |
| Panel crambin, TM secuencia única → con MSA-Δ | 0,15 → 0,65 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia de simulación en CPU: los potenciales publicados no requieren GPU para su extracción.
- GPU: no se especifican requisitos de VRAM en la información disponible; la extracción original de potenciales se realizó a partir de checkpoints ESMFold2.1, pero el artefacto distribuido no incluye pesos de red.
- Consumer GPU: no aplica para la simulación; no se dispone de datos sobre requisitos para re-extracción.
- Despliegue: paquete `esmfold2-simulator` (Python, NumPy) con módulos `energy` y `geometry`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESM-Sim (TimeLordRaps) | Potenciales de distograma extraídos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| ESMFold2.1 (Biohub) | Modelo de estructura de proteínas | No disponible | No disponible | No disponible | Checkpoints referenciados |
| Alternativas de potencial estadístico (p. ej. Rosetta, potentials de distograma) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la información proporcionada no incluye métricas de modelos comparables.

## Limitaciones y advertencias

- Artefacto de investigación independiente, no afiliado ni respaldado por Biohub.
- Solo se publican potenciales para ubiquitina (1UBQ); no es un modelo general de plegamiento.
- La recuperación post-cutoff es topología-dependiente (11/30 a TM ≥ 0,5), por lo que no garantiza resultados en pliegues arbitrarios.
- El delta MSA rescata defectos de potencial en secuencia única pero no fallos a nivel de minimización.
- La calibración de bins es afín y empírica; el checkpoint no expone los bordes de los 64 bins.
- Sin datos de sesgos, alucinación o idioma aplicables (dominio biológico).
- Licencia Apache 2.0 permite uso comercial del artefacto, pero los checkpoints base pueden tener condiciones propias no detalladas aquí.
- No apto para producción como predictor de estructura general sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/TimeLordRaps/esm-sim
- Repositorio del simulador: https://github.com/TimeLordRaps/esmfold2-simulator
- Paper companion: `paper/esm_sim.pdf` en el repositorio del simulador
- Modelo base Fast: https://huggingface.co/biohub/ESMFold2.1-Fast-Cutoff2025
- Modelo base large: https://huggingface.co/biohub/ESMFold2.1-Cutoff2025
