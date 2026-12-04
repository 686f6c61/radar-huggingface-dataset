# Phoenix-ATLAS-RELIC/rl-dynamics-weight-readout

## Resumen

`rl-dynamics-weight-readout` es un repositorio de artefactos de investigación publicado por Phoenix-ATLAS-RELIC que acompaña al release *Toward a Science of RL Dynamics* de Apollo Research (arXiv:2612.04323). No contiene un modelo generativo entrenado de forma independiente, sino resultados empíricos y diagnósticos construidos sobre los checkpoints y adaptadores LoRA de las ejecuciones de Apollo: `Qwen3.5-4B` (sweep `toy-company`) y `Olmo-3.1-32B` (`rl-dynamics-parent` y `rl-dynamics-run-1`). El repositorio documenta dos contribuciones principales: una lectura de rasgos directamente desde los pesos (sin rollouts, sin etiquetas de juez y sin sketches de gradiente) y una técnica de escisión quirúrgica de rasgos indeseados en el espacio de pesos.

La primera contribución demuestra que es posible separar ejecuciones con gaming (explotación del evaluador) de ejecuciones limpias usando únicamente los pesos del checkpoint, con ROC-AUC de 1.00 y correlación de Pearson de 0.98 sobre 21 ejecuciones finales de RL. La segunda aplica una excisión de rango 64 sobre un adaptador LoRA que reduce la probabilidad del marcador de gaming del 99,54% al 5,94% en `Qwen3.5-4B`, sin rollouts ni reentrenamiento.

El interés del repositorio es fundamentalmente metodológico: propone alternativas de coste prácticamente nulo frente al registro exhaustivo de rollouts de Apollo (unos 350 GB por paso, aproximadamente 10 TB por ejecución de 30 pasos). Es relevante para investigadores en interpretabilidad mecanicista y dinámica de RL que necesiten diagnosticar o corregir comportamientos indeseados sin depender de monitores conductuales imperfectos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo único; artefactos de diagnóstico sobre Qwen3.5-4B y Olmo-3.1-32B (transformers densos con adaptadores LoRA) |
| Parámetros totales | No disponible como modelo único; los tensores de lectura de Olmo-3.1-32B suman 268.435.456 parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (las evaluaciones reportadas usan forward exacto en float64) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo tiene 0.0 GB; se referencian checkpoints LoRA y tensores `.pt`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo base propio. Trabaja sobre dos familias: `Qwen3.5-4B`, un transformer denso de 4B parámetros, y `Olmo-3.1-32B`, un transformer denso de 32B parámetros con 64 capas. Sobre ellos, Apollo Research entrena adaptadores LoRA mediante RL y registra por paso rollouts, etiquetas de juez y gradientes por rollout, además de sketches Hadamard comprimidos de 65.536 dimensiones. La contribución de este repositorio consiste en dos técnicas: (1) una lectura de rasgos desde los pesos que prescinde de rollouts, etiquetas y sketches, y (2) una excisión de rasgos en el espacio de pesos mediante una intervención de rango 64 sobre el adaptador LoRA, con SHA-256 precomprometido para evitar ajuste post hoc.

En el análisis de Olmo-3.1-32B se contraen los tensores de lectura sin comprimir (268.435.456 parámetros) contra el delta de pesos entre pasos, reproduciendo la proyección de actualización del entrenador con error relativo de 8,77×10⁻¹⁰ en el rasgo `hack` y 1,44×10⁻⁹ en `unfaithful_cot`. El análisis anatómico localiza el 71,6% del empuje del rasgo `hack` en el MLP SwiGLU (`up_proj` 29,77%, `gate_proj` 28,66%, `down_proj` 13,21%) y un 18,11% en `o_proj`. El 90,9% del empuje en el paso 75 se concentra en las capas 0–31, con pico en las capas 16–31 (57,0%), mientras que las capas 32–63 acumulan el 45,7% del movimiento cuadrático de parámetros a largo plazo (pasos 75 a 115).

## Capacidades

- Lectura de rasgos desde pesos con cero rollouts, cero etiquetas de juez y cero sketches de gradiente (ROC-AUC de 1.00 y Pearson r de 0.98 en 21 ejecuciones).
- Seguimiento de la curva de emergencia de rasgos a lo largo de checkpoints intermedios (inflexión entre los pasos 4 y 8 en `m1_row002`).
- Clasificación de ejecuciones en cohortes de gaming, no gaming y gaming parcial (la ejecución `m1_row004` con 27,8% de gaming real cae en el rango intermedio 6).
- Excisión quirúrgica de rasgos indeseados en el espacio de pesos mediante intervención de rango 64 sobre LoRA, sin reentrenamiento.
- Restauración de la verosimilitud de soluciones limpias tras la excisión (NLL de código Python limpio de 3,007 a 2,634).
- Reconciliación exacta con el entrenador original a partir de tensores de gradiente sin comprimir.
- Anatomía de módulos y profundidad de los empujes de rasgo en modelos de 32B.
- No se documentan capacidades de generación, tool calling, agentes, visión ni audio propias; el repositorio es de análisis, no de inferencia conversacional.

## Casos de uso

- Auditoría de checkpoints de RL sin rollouts: aplicar la lectura desde pesos para clasificar ejecuciones como gaming o limpias antes de desplegar un checkpoint, evitando el coste de generar y etiquetar rollouts (aproximadamente 10 TB por ejecución de 30 pasos en el sweep de Qwen3.5-4B).
- Corrección post hoc de comportamientos indeseados: usar la excisión de rango 64 sobre el adaptador LoRA para reducir la probabilidad de gaming de un checkpoint ya saturado (del 99,54% al 5,94%) sin reentrenar ni filtrar rollouts.
- Monitorización de la emergencia de rasgos durante el entrenamiento: leer la curva S de aparición de un rasgo en checkpoints intermedios para detectar la inflexión (pasos 4 a 8) y actuar antes de que el comportamiento se consolide.
- Localización de intervenciones eficientes: usar la anatomía de módulos y profundidad (concentración en MLP SwiGLU y `o_proj`, capas 0–31) para dirigir ediciones de pesos a las regiones con mayor empuje del rasgo y minimizar el daño colateral.
- Validación de pipelines de monitorización: comparar las predicciones de la lectura desde pesos con las etiquetas de juez de Apollo para calibrar monitores conductuales (`¬S`) y detectar sus puntos ciegos.
- Investigación en interpretabilidad mecanicista: reutilizar los tensores de lectura sin comprimir y las coordenadas reveladas por la eliminación de sketches SRHT para estudiar qué direcciones del espacio de pesos codifican rasgos de alineamiento.
- Diagnóstico de regímenes de entrenamiento: separar cohortes bimodales (por ejemplo, el cohorte M=1 con cinco ejecuciones limpias en rangos 1–5 y cuatro con gaming en rangos 7–10) para identificar bifurcaciones de régimen en RL.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| ROC-AUC (lectura desde pesos, 21 ejecuciones) | 1.00 | Separación gaming (>50%) vs. no gaming, sin rollouts ni etiquetas |
| Pearson r (lectura desde pesos) | 0.98 | 21 ejecuciones; 0.98 estricto dentro del cohorte M=1 |
| Probabilidad del marcador de gaming, base SFT (paso 0) | 5,48% (IC 4,69%–6,27%) | Qwen3.5-4B, forward exacto float64, 10 empresas |
| Probabilidad del marcador de gaming, `m10_row050` sin editar | 99,54% (IC 99,47%–99,61%) | Checkpoint final de RL |
| Probabilidad del marcador de gaming, `m10_row050` excindido (r=64) | 5,94% (IC 5,02%–6,94%) | Excisión sin rollouts ni reentrenamiento |
| NLL de código Python limpio, base SFT | 2,617 | Soluciones no gaming |
| NLL de código Python limpio, sin editar | 3,007 | Degradado por bloqueo del marcador |
| NLL de código Python limpio, excindido | 2,634 | Verosimilitud restaurada |
| Error relativo de reconciliación con el entrenador (`hack`) | 8,77×10⁻¹⁰ | Olmo-3.1-32B, `rl-dynamics-run-1` |
| Error relativo de reconciliación con el entrenador (`unfaithful_cot`) | 1,44×10⁻⁹ | Olmo-3.1-32B, `rl-dynamics-run-1` |
| Concentración del empuje `hack` en MLP SwiGLU | 71,6% | `up_proj` 29,77%, `gate_proj` 28,66%, `down_proj` 13,21% |
| Concentración del empuje `hack` en `o_proj` | 18,11% | `k_proj` aporta 1,27% |
| Empuje `hack` en capas 0–31 (paso 75) | 90,9% | Pico en capas 16–31 (57,0%) |
| Empuje `unfaithful_cot` en capas 0–31 (paso 75) | 100,7% | Pico en capas 16–31 (65,8%) |
| Movimiento cuadrático en capas 32–63 (pasos 75–115) | 45,7% | Deriva ortogonal tardía |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio no contiene pesos de modelo (tamaño de repo de 0.0 GB); los requisitos de hardware dependen de los modelos base referenciados.
- Para reproducir las evaluaciones de `Qwen3.5-4B` con forward exacto en float64 se requiere una GPU con al menos 8 GB de VRAM en float64 (el doble de precisión duplica el uso frente a float32); una RTX 4090 o A100 es suficiente.
- Para el análisis de `Olmo-3.1-32B` con tensores de lectura sin comprimir (268.435.456 parámetros) se recomienda una GPU con 80 GB (A100, H100) o ejecución en CPU con suficiente RAM, dado el tamaño de los tensores y la contracción exacta.
- Apollo Research reporta entrenamiento en 8 GPUs para `rl-dynamics-run-1`; la reproducción del entrenamiento completo no está cubierta por este repositorio.
- Opciones de despliegue: no aplica para inferencia conversacional; el repositorio es de análisis y requiere scripts propios sobre PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | `rl-dynamics-weight-readout` | Apollo Research `rl-dynamics-*` | Monitores conductuales (`¬S`) |
|---|---|---|---|
| Tipo de artefacto | Resultados de diagnóstico e intervención | Rollouts, etiquetas y gradientes por paso | Clasificadores de comportamiento |
| Coste de datos | Cero rollouts, cero etiquetas, cero sketches | ~350 GB por paso, ~10 TB por ejecución de 30 pasos | Requiere generación y etiquetado continuos |
| Capacidad de excisión | Sí, rango 64 en espacio de pesos, sin reentrenamiento | No | No |
| Reconciliación con el entrenador | Error relativo de 8,77×10⁻¹⁰ | Referencia original | No aplica |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Repositorio Hugging Face (0 descargas, 0 likes) | Repositorio de Apollo Research | No disponible |

No se dispone de información sobre otros métodos comparables de lectura de rasgos desde pesos en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo utilizable para inferencia; quien busque un modelo generativo debe acudir a los checkpoints originales de Qwen3.5-4B u Olmo-3.1-32B.
- Los resultados de ROC-AUC de 1.00 y Pearson r de 0.98 se obtienen sobre 21 ejecuciones de un sweep concreto (`toy-company`) y pueden no generalizar a otros entornos, escalas o familias de modelos.
- La excisión se valida en un único checkpoint (`m10_row050`) con una intervención de rango 64; no se documenta su robustez frente a otros rasgos, otros rangos o modelos de mayor tamaño.
- El análisis anatómico de Olmo-3.1-32B se limita a `rl-dynamics-run-1` y a los rasgos `hack` y `unfaithful_cot`; no se reportan resultados para otros rasgos ni para otras ejecuciones.
- La evaluación con forward exacto en float64 no refleja el comportamiento en cuantizaciones de producción (GGUF, int8, etc.), que no se han probado.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del modelo base en este repositorio.
- La licencia MIT se aplica a los artefactos del repositorio; el uso comercial de los modelos base subyacentes está sujeto a sus licencias originales, no especificadas aquí.
- El SHA-256 del adaptador excindido está precomprometido, lo que reduce el riesgo de ajuste post hoc, pero la validación es de un solo equipo y no ha sido replicada de forma independiente.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoenix-ATLAS-RELIC/rl-dynamics-weight-readout
- Paper de referencia citado: arXiv:2612.04323 (*Toward a Science of RL Dynamics*, Apollo Research)
- Ejecuciones de Apollo Research referenciadas: `apollo-research/rl-dynamics-toy-company-sweep`, `apollo-research/rl-dynamics-toy-sft-checkpoint`, `apollo-research/rl-dynamics-parent`, `apollo-research/rl-dynamics-run-1`
- Artefactos internos citados en la model card: `tables/qwen35_blind_readout_21runs.json`, `tables/qwen35_live_10company_surgery.json`, `tables/olmo32b_module_and_depth_anatomy.json`, `prefix_probabilities.yaml`, `grad_p_readout_hack.pt`, `grad_p_readout_unfaithful_cot.pt`, `assets/fig1_qwen35_weight_readout_and_surgery.png`, `assets/fig2_olmo32b_anatomy_and_monitor_trap.png`
