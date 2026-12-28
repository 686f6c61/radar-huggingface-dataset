# wrlengo/NMRTrans-Audit

## Resumen

NMRTrans-Audit es un conjunto de checkpoints de PyTorch Lightning para el backbone NMRTrans, un transformer T5-small con atención de conjuntos (set-attention) orientado a la elucidación estructural de moléculas orgánicas a partir de espectros de resonancia magnética nuclear: desplazamientos químicos de 13C y listas de picos de 1H, junto con la fórmula molecular. Lo publica el usuario wrlengo como material reproducible del artículo "A Reproducible Audit Protocol and Complementary Ensemble Value of Peak-Coupling Attention in NMR Structure Elucidation" (Wang y Li, 2026).

El repositorio no es un modelo nuevo desde cero, sino una auditoría del NMRTrans original (Yang et al., KDD 2026): corrige una máscara de padding invertida presente en el checkpoint oficial, compara un control softmax reparado frente a variantes con acoplamiento VIA en el bloque `mab1` y evalúa un ensamble greedy de tres miembros con reordenación de candidatos beam. El mejor resultado publicado es 46,16 % Top-1 en test con reordenación por probabilidad logarítmica (46,32 % con ranking por confianza), frente al 43,38 % del checkpoint legacy.

Es relevante porque documenta de forma explícita que parte de la mejora atribuida al mecanismo de atención de acoplamiento procede en realidad de la reordenación entre modelos y no de la búsqueda beam en sí, y porque publica todos los checkpoints y comandos de reproducción para que otros grupos puedan verificar los números.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer T5-small con set-attention (bloques `mab1`, atención de picos) |
| Parámetros totales | No disponible de forma explícita (backbone T5-small; el repo ocupa 4,5 GB con seis checkpoints) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada basada en conjuntos de picos NMR, no en secuencias de texto) |
| Tipos de cuantización | No disponible (checkpoints en precisión de entrenamiento PyTorch Lightning) |
| Idiomas soportados | No aplica (modelo químico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

El modelo parte del backbone NMRTrans: un T5-small adaptado con atención de conjuntos que procesa de forma permutación-invariante la lista de picos de 1H, los desplazamientos de 13C y la fórmula molecular, y genera la estructura como una secuencia de SMILES con un tokenizador regex propio de vocabulario de 73 tokens. La auditoría introduce dos modificaciones: la corrección de la máscara de padding (`MASK_PADDING=true`) y, en las variantes VIA, un bloque de acoplamiento en `mab1` configurado mediante `configs/new_via_shift.yaml`.

El entrenamiento y la evaluación usan el split oficial del corpus NMRSpec (`SA-MolNMR-SI-240K`, publicado como `little1d/NMRTrans-Data`): 169.863 moléculas de entrenamiento, 21.279 de validación y 21.298 de test. Cada ejemplo contiene SMILES canónico, fórmula molecular, lista de picos de 1H y desplazamientos de 13C. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO. Los resultados de ensamble son post-hoc y de una sola semilla, y el propio autor advierte de que el modelo VIA individual no supera al control softmax reparado.

## Capacidades

- Predicción de estructura molecular (SMILES) a partir de espectros NMR experimentales.
- Procesamiento conjunto de múltiples modalidades de entrada: 1H NMR, 13C NMR y fórmula molecular (seleccionables por flags como `--features c_nmr,h_nmr,formula`).
- Generación de múltiples candidatos estructurales mediante búsqueda beam (hasta beam=10 en los ejemplos publicados).
- Reordenación de candidatos por probabilidad logarítmica cruzada entre modelos del ensamble.
- Evaluación reproducible con protocolo de auditoría y métricas derivadas (Top-1, filtrado válido).
- No dispone de tool calling, capacidades de agente, visión, audio ni soporte multilingüe: es un modelo de dominio específico para química estructural.

## Casos de uso

- **Elucidación asistida de estructuras en laboratorio**: dado un espectro de 1H y 13C de una molécula desconocida, el modelo propone SMILES candidatos que el químico puede contrastar con el espectro experimental, acelerando la asignación frente a la interpretación manual.
- **Verificación de estructuras propuestas**: en control de calidad de síntesis, se compara la estructura esperada con la predicción del modelo para detectar discrepancias entre el espectro medido y la molécula declarada.
- **Priorización de candidatos isómeros**: la búsqueda beam genera hasta 10 estructuras alternativas y la reordenación por log-probabilidad permite ordenar isómeros constitucionales o estereoisómeros plausibles.
- **Investigación reproducible en química computacional**: los checkpoints y comandos del repositorio permiten replicar el protocolo de auditoría y comparar variantes de atención sin reentrenar desde cero.
- **Generación de datasets etiquetados**: el modelo puede anotar espectros simulados o no etiquetados con estructuras candidatas, alimentando pipelines de curación de datos químicos.
- **Estudio de atribución de mejoras arquitectónicas**: el conjunto de checkpoints legacy, control reparado y variante VIA constituye un banco de pruebas para medir cuánto aporta cada componente (máscara de padding, acoplamiento VIA, ensamble) de forma aislada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial (21.298 moléculas):

| Checkpoint / sistema | Descripción | Test Top-1 |
|---|---|---|
| `official_legacy.ckpt` | Checkpoint oficial con máscara de padding invertida | 43,38 % |
| `base_cont_e119.ckpt` | Control softmax reparado, mejor validación en época 119 | 43,10 % |
| `avgbase1.ckpt` | Media de `base-cont` e119 + e139 | 43,65 % |
| `avgbcc.ckpt` | Media de `base-cont` e119 + `base_cont_cont` e99 | 44,16 % |
| `off_hyper_e59.ckpt` | Mejor VIA individual con warm-start | 42,99 % |
| `avgvia.ckpt` | Media VIA `via_shift` e39 + e99 | No disponible (miembro de ensamble) |
| Ensamble de tres modelos + reordenación beam | `avgbase1` + `avgbcc` + `avgvia` | 46,16 % (46,32 % con ranking por confianza) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje generalista. Tampoco hay comparativa numérica con otros modelos de elucidación estructural en el material proporcionado.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Al tratarse de un backbone T5-small con entrada en forma de conjunto de picos, la huella de memoria es muy inferior a los 4,5 GB del repositorio completo, que incluye seis checkpoints.
- **GPU recomendadas**: no documentadas en la información disponible. Por tamaño del backbone, cualquier GPU con al menos 8-16 GB de VRAM debería ser suficiente para inferencia en precisión nativa.
- **GPU de consumo**: previsiblemente cabe en GPUs consumer (RTX 3090, RTX 4090), aunque el autor no publica medidas de memoria.
- **Opciones de despliegue**: el flujo documentado es PyTorch Lightning con scripts propios (`src/eval_beam_candidates.py`), sobre un checkout de `little1d/NMRTrans` con el código de auditoría superpuesto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de entrada química.
- **Latencia y throughput**: no disponibles. Los comandos de ejemplo usan `--batch_size 32 --threads 8` con beam=10, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Backbone | Entrada | Test Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NMRTrans-Audit (ensamble, beam + reranking) | T5-small set-attention | 1H, 13C, fórmula | 46,16 % | MIT | Checkpoints en HF + código en GitHub |
| NMRTrans-Audit (`avgbcc`, mejor single) | T5-small set-attention | 1H, 13C, fórmula | 44,16 % | MIT | Checkpoints en HF |
| NMRTrans oficial (legacy) | T5-small set-attention | 1H, 13C, fórmula | 43,38 % | No disponible | Código en `little1d/NMRTrans` |
| Otros modelos de elucidación NMR | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Rendimiento moderado**: incluso el mejor sistema del ensamble acierta la estructura exacta en menos de la mitad de las moléculas de test (46,16 % Top-1); no es apto para elucidación totalmente automática sin revisión experta.
- **Ensamble post-hoc y de una sola semilla**: los resultados de ensamble no proceden de un protocolo pre-registrado y no se ha evaluado la variabilidad entre semillas.
- **Dependencia de la reordenación**: la ganancia del ensamble se debe principalmente a la reordenación por log-probabilidad entre modelos, no a la búsqueda beam; la contribución marginal del bloque VIA depende de la regla de filtrado aplicada.
- **Sin datos de sesgo**: no se documentan sesgos del dataset NMRSpec ni su composición química detallada (cobertura de grupos funcionales, elementos, tamaño molecular).
- **Riesgo de alucinación estructural**: como modelo generativo de SMILES, puede producir estructuras químicamente válidas pero incorrectas; se recomienda validación con quimioinformática (RDKit u equivalente) y contraste con el espectro.
- **Entrada restringida**: requiere fórmula molecular y listas de picos NMR; no procesa texto libre ni otros tipos de espectros (IR, MS) según la información disponible.
- **Licencia MIT**: permite uso comercial sin restricciones adicionales, pero el backbone NMRTrans original tiene su propia licencia no detallada en la información disponible; conviene verificar antes de uso comercial.
- **Documentación incompleta**: no se publican parámetros totales exactos, requisitos de hardware, latencia ni resultados de benchmarks externos.

## Enlaces

- Hugging Face: https://huggingface.co/wrlengo/NMRTrans-Audit
- Paper PDF (Hugging Face): https://huggingface.co/wrlengo/NMRTrans-Audit/blob/main/paper/Audit_Protocol_Peak_Coupling_NMR.pdf
- Paper PDF (GitHub): https://github.com/wrlengo/NMRTrans-Audit/blob/main/paper/Audit_Protocol_Peak_Coupling_NMR.pdf
- Código de auditoría y resultados: https://github.com/wrlengo/NMRTrans-Audit
- Código base NMRTrans: https://github.com/little1d/NMRTrans
- Dataset NMRTrans-Data: https://huggingface.co/datasets/little1d/NMRTrans-Data
- Artículo base NMRTrans (Yang et al., KDD 2026): doi:10.1145/3770855.3818935
