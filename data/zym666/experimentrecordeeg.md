# ZYM666/ExperimentRecordEEG

## Resumen

ExperimentRecordEEG es un repositorio de Hugging Face publicado por el usuario ZYM666 que funciona como archivo estructurado y reproducible de experimentos de investigación sobre modelos fundacionales de EEG e iEEG bajo el paraguas del proyecto NeuroFoundry. No se trata de un modelo generativo de texto, sino de un paquete de artefactos experimentales: configuraciones congeladas, métricas auditadas, gráficas de diagnóstico y checkpoints en formato safetensors de encoders preentrenados sobre señales neuronales.

El repositorio documenta una convención propia (`neurofoundry-experiment-record-v1`) en la que cada experimento se organiza en una carpeta con README, metadatos, configuraciones, métricas y checkpoints. Los experimentos registrados comparan enfoques de preentrenamiento (VQ discreto frente a MAE y JEPA continuos), estrategias de tokenización topológicamente agnósticas, mezcla EEG/iEEG a distinta resolución y variantes de entrenamiento por etapas (v3 y v4) frente a referencias como REVE o CodeBrain.

Su relevancia es metodológica: el repositorio hace trazables y auditables experimentos de modelos fundacionales sobre señales cerebrales, un dominio donde la reproducibilidad es escasa. El tamaño del repositorio (91 GB) se explica por los múltiples checkpoints safetensors almacenados, no por un único modelo de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders de señales EEG/iEEG (variantes VQ, MAE y JEPA); arquitectura exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (señales EEG/iEEG, no texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (señales neuronales); idiomas de texto no disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 91.0 GB |
| Pipeline | No disponible |
| Etiquetas | eeg, ieeg, foundation-model, neurofoundry, experiment-records, region:us |

## Arquitectura y entrenamiento

El repositorio agrupa múltiples variantes de encoder preentrenado sobre señales EEG e iEEG. Las variantes documentadas incluyen `labram-vq-nsp`, `codebrain-tfdual-vq`, `discrete_vq`, `continuous_mae`, `continuous_jepa`, `jepa_v2`, `jepa_topology_agnostic`, `cross_res_jepa` y las familias `v3-mix`, `v3-eegonly` y `v4-mix8020` en distintos presupuestos de entrenamiento (20k, 25k, 30k, 50k y 100k pasos o unidades equivalentes). La model card no detalla la arquitectura interna (número de capas, dimensión de embedding, mecanismo de atención) ni el volumen total de tokens o segmentos de señal usados en el preentrenamiento.

El entrenamiento se organiza por experimentos comparativos con protocolos de evaluación de tipo linear probing (LP) y fine-tuning (FT) sobre conjuntos de tareas de clasificación (8, 11, 21 y 24 tareas según el experimento). Se comparan objetivos discretos (vector quantization) frente a continuos (masked autoencoding y joint embedding predictive architecture), así como mezclas EEG/iEEG a distinta resolución (`naive_mixed` frente a `cross_res_jepa`). No se mencionan detalles de RLHF, DPO ni datos de texto; el dominio es exclusivamente neurofisiológico.

## Capacidades

- Representación de señales EEG e iEEG para tareas downstream de clasificación mediante linear probing y fine-tuning.
- Preentrenamiento con objetivos discretos (VQ) y continuos (MAE, JEPA).
- Tokenización topológicamente agnóstica (`jepa_topology_agnostic`), pensada para montajes de electrodos variables.
- Mezcla cross-resolution de EEG e iEEG (`cross_res_jepa`).
- Evaluación multi-tarea (hasta 24 tareas de clasificación en el experimento `exp023`).
- No es un modelo de generación de texto ni soporta tool calling, agentes, visión, audio ni capacidades multilingües.
- No se describe modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de modelos fundacionales EEG: el repositorio incluye configuraciones congeladas, métricas auditadas y checkpoints safetensors, lo que permite replicar exactamente cada experimento registrado.
- Investigación en interfaces cerebro-computadora (BCI): los encoders preentrenados pueden usarse como extractores de características para clasificación de señales en tareas como detección de eventos o decodificación de estados.
- Comparación de objetivos de preentrenamiento: los experimentos `exp002` y `exp005` permiten contrastar VQ, MAE y JEPA, o enfoques de mezcla EEG/iEEG, con protocolos idénticos.
- Auditoría metodológica: la convención `neurofoundry-experiment-record-v1` sirve como plantilla para archivar experimentos con trazabilidad de commit, hardware y presupuesto de datos.
- Desarrollo de encoders topológicamente agnósticos: la variante `jepa_topology_agnostic` es útil cuando los montajes de electrodos cambian entre estudios.
- Benchmarking frente a modelos de referencia: los experimentos `exp023`, `exp024` y `exp025` comparan las variantes propias con REVE y CodeBrain en conjuntos de tareas bloqueados.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tareas primarias; LP = linear probing, FT = fine-tuning, BA = balanced accuracy):

| Experimento | Variante | Metrica | Valor |
|---|---|---|---|
| exp001 | labram-vq-nsp | 8-Task Mean Primary | 0.5335 |
| exp001 | codebrain-tfdual-vq | 8-Task Mean Primary | 0.5373 |
| exp002 | discrete_vq | LP / FT | 0.4162 / 0.5335 |
| exp002 | continuous_mae | LP / FT | 0.3854 / 0.5010 |
| exp002 | continuous_jepa | LP / FT | 0.4710 / 0.5098 |
| exp003 | jepa_v2 | LP BA / FT BA | 49.59% / 54.01% |
| exp004 | jepa_topology_agnostic | LP BA / FT BA | 49.56% / 55.60% |
| exp005 | eeg_only | LP BA / FT BA | 49.56% / 55.60% |
| exp005 | naive_mixed | LP BA / FT BA | 49.02% / 53.34% |
| exp005 | cross_res_jepa | LP BA / FT BA | 48.43% / 54.80% |
| exp022 | v4-mix8020-25k | 11-Task MP Best | 0.4911 |
| exp022 | V3-100k vs REVE | Ref FT test | 0.6273 vs 0.6634 |
| exp023 | REVE / EEG-only / Mix | 24-Task Locked FT | 0.6623 / 0.6250 / 0.6127 |
| exp024 | v4-30k / REVE / V3-mix | 21-Task HB-Val | 0.5911 (best 0.6298) / 0.6300 / 0.5519 |
| exp025 | v4-50k L3 / REVE / V3-mix | 21-Task Fair 4L | 0.6295 / 0.6300 / 0.5519 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de cada encoder y del presupuesto de señal de entrada, no especificados.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI); los checkpoints se distribuyen como safetensors para carga en frameworks de deep learning.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 91 GB, por lo que el almacenamiento local necesario para clonarlo completo es considerable.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (referencia en exp023/exp024) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExperimentRecordEEG (v3/v4) | Encoders EEG/iEEG | No disponible | 0.6127–0.6295 en 21–24 tareas | No disponible | Hugging Face (ZYM666) |
| REVE | Encoder EEG de referencia | No disponible | 0.6623 / 0.6300 | No disponible | Usado como referencia en los experimentos |
| LaBraM | Encoder EEG (VQ-NSP) | No disponible | 0.5335 en 8 tareas | No disponible | Referencia en exp001 |
| CodeBrain | Encoder EEG (TF-dual VQ) | No disponible | 0.5373 en 8 tareas | No disponible | Referencia en exp001 |

## Limitaciones y advertencias

- El repositorio no es un modelo listo para uso en producción: es un archivo de experimentos con múltiples variantes y estados (`completed` e `in_progress`).
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- No hay información sobre sesgos, dominios de datos de entrenamiento ni cobertura de montajes de electrodos.
- Los resultados son sensibles al protocolo de evaluación (LP frente a FT, número de capas, conjunto de tareas); las comparaciones entre experimentos no son directamente equivalentes.
- El experimento `exp022` figura como `in_progress`, por lo que sus métricas pueden cambiar.
- No hay documentación de arquitectura interna, tamaño de parámetros ni requisitos de cómputo, lo que dificulta estimar costes de inferencia.
- El modelo no procesa texto ni imágenes; cualquier expectativa de uso como LLM o modelo multimodal es incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/ZYM666/ExperimentRecordEEG
- Experimentos referenciados en la model card (rutas relativas al repositorio):
  - `experiments/2026-11-24_exp001_labram_vs_codebrain/README.md`
  - `experiments/2026-11-24_exp002_discrete_vs_continuous/README.md`
  - `experiments/2026-11-25_exp003_jepa_v2_baseline/README.md`
  - `experiments/2026-11-25_exp004_topology_agnostic_jepa/README.md`
  - `experiments/2026-11-25_exp005_eeg_ieeg_cross_resolution/README.md`
  - `experiments/2026-12-08_exp022_gate3_v4_midtrain_multilayer/README.md`
  - `experiments/2026-12-07_exp023_gate3_v3_locked_test_24task/README.md`
  - `experiments/2026-12-08_exp024_gate3_v4_30k_full21_hbval/README.md`
  - `experiments/2026-12-08_exp025_gate3_v4_50k_full21_fair4layer_hbval/README.md`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
