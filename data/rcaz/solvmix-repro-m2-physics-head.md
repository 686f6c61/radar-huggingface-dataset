# RCaz/solvmix-repro-m2-physics-head

## Resumen

solvmix-repro-m2-physics-head es una reproducción a pequeña escala de la mitad predictiva del artículo arXiv:2504.18728, centrada en la predicción de conductividad iónica en electrolitos de batería. Lo desarrolla el usuario RCaz y se publica bajo licencia CC-BY-4.0. No es un modelo de lenguaje: es una cabeza de predicción física ("physics head") que, a partir de una representación de mezcla de disolventes y sal, estima los parámetros de una ecuación empírica tipo Casteel-Amis/Arrhenius.

El modelo emplea atención ponderada por ratio (ratio-weighted attention) sobre una representación de mezcla idéntica a la de "Model 1" del mismo autor, pero en lugar de predecir directamente la conductividad, predice los coeficientes de la ecuación D27 del artículo: ln σ = lnA − ln η_mix + n₁ ln c − (B·c^(−n₂) + D)/(T − T₀). Incluye viscosidades por disolvente aprendibles con mezcla de Arrhenius (término de Walden). El conjunto tiene solo 154.860 parámetros y se entrena de extremo a extremo sobre el dataset RCaz/calisol23-solvmix-repro con semilla 42.

Es relevante como pieza de reproducibilidad: demuestra que una arquitectura minúscula puede ajustar razonablemente la conductividad en régimen aleatorio (log-RMSE de 0,436 en test), aunque falla en extrapolación térmica (log-RMSE 3,134 en temp-OOD) al carecer del preentrenamiento con dinámica molecular que usa el artículo original. Los pesos se distribuyen como checkpoints PyTorch (.pt) para tres regímenes: random, temp_ood y solvent_ood.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención ponderada por ratio y cabeza física (Casteel-Amis/Arrhenius) |
| Parametros totales | 154.860 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints .pt en FP32 por defecto) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints/m2_physics__{random,temp_ood,solvent_ood}.pt) |

## Arquitectura y entrenamiento

La arquitectura combina un bloque de atención ponderada por ratio sobre la representación de mezcla (disolventes + sal + concentración + temperatura) con una cabeza que emite los parámetros de la ecuación empírica D27 del artículo. Las viscosidades por disolvente ηᵢ son parámetros aprendibles y se combinan mediante mezcla de Arrhenius, incorporando el término de Walden (ln η_mix). El modelo predice lnA, n₁, n₂, B, D y T₀, y la conductividad se reconstruye analíticamente a partir de ellos.

El entrenamiento es de extremo a extremo sobre el dataset RCaz/calisol23-solvmix-repro con semilla 42, en tres variantes de partición: random, temp_ood (extrapolación en temperatura) y solvent_ood (extrapolación a disolventes no vistos). No se reporta número de tokens ni composición detallada del dataset, ni uso de RLHF/DPO (no procede en este dominio). La innovación destacable es la parametrización física: el modelo aprende T₀ ≈ 224–230 K, coherente con el rango de transición vítrea, y reproduce un sanity check con EC/DMC/DEC + LiPF₆ a 1 M dando 10,99 mS/cm.

## Capacidades

- Predicción de conductividad iónica (σ) en electrolitos multicomponente a partir de composición de disolventes, sal, concentración y temperatura.
- Predicción de parámetros físicos interpretables: lnA, n₁, n₂, B, D y T₀ de la ecuación Casteel-Amis/Arrhenius.
- Aprendizaje de viscosidades por disolvente con mezcla de Arrhenius (término de Walden).
- Generalización a mezclas de disolventes no vistas (solvent-OOD con log-RMSE 0,493).
- Ajuste preciso en régimen aleatorio (log-RMSE 0,436, el mejor de las 5 variantes comparadas).
- No soporta tool calling, agentes, multimodalidad ni capacidades lingüísticas: es un modelo numérico de dominio específico.

## Casos de uso

- Cribado de formulaciones de electrolitos: dada una combinación de disolventes y sal, el modelo estima la conductividad esperada y permite priorizar candidatos antes de síntesis o simulación costosa.
- Reproducción y validación de resultados científicos: sirve como referencia reproducible del artículo arXiv:2504.18728 para grupos que quieran verificar la mitad predictiva sin reentrenar desde cero.
- Análisis de sensibilidad a temperatura: dentro del rango de entrenamiento, permite explorar cómo varía σ con T mediante los parámetros aprendidos de la ecuación D27.
- Estimación de viscosidad efectiva de mezcla: el término de Walden y las viscosidades por disolvente permiten derivar η_mix como subproducto útil en diseño de electrolitos.
- Docencia y experimentación en ML para química: con 154.860 parámetros y checkpoints pequeños, es un banco de pruebas ligero para estudiar atención ponderada por ratio en dominios físicos.
- Integración en pipelines de materiales: al ser un checkpoint .pt de pequeño tamaño, puede embeberse en flujos de optimización bayesiana o búsqueda de formulaciones como surrogate rápido.
- Comparación de estrategias de generalización: los tres checkpoints (random, temp_ood, solvent_ood) permiten estudiar el comportamiento del modelo bajo distintos tipos de extrapolación.

## Benchmarks y rendimiento

| Partición | log-RMSE (test) | Observaciones |
|---|---|---|
| random | 0,436 | Mejor de las 5 variantes comparadas |
| temp_ood | 3,134 | Falla la extrapolación térmica; sin preentrenamiento MD, a diferencia del artículo |
| solvent_ood | 0,493 | Generaliza razonablemente a disolventes no vistos |

Sanity check reportado: EC/DMC/DEC + LiPF₆ a 1 M → 10,99 mS/cm. T₀ aprendido ≈ 224–230 K. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por no ser aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 154.860 parámetros el checkpoint ocupa del orden de cientos de KB en FP32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU moderna (RTX 3060 o superior) o CPU es suficiente. A100/H100 no aportan ventaja relevante a esta escala.
- Cabe en GPU consumer: sí, en todas; también en CPU y en entornos sin acelerador.
- Opciones de despliegue: PyTorch nativo (carga directa de los .pt), exportación a TorchScript/ONNX para servir en producción, o integración en una demo Gradio como la publicada por el autor.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo se espera latencia de milisegundos en CPU para inferencia por muestra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solvmix-repro-m2-physics-head | 154.860 | no aplica | log-RMSE random 0,436; temp-OOD 3,134; solvent-OOD 0,493 | CC-BY-4.0 | Hugging Face (checkpoints .pt) |
| Model 1 del mismo autor (representación de mezcla) | no disponible | no aplica | no disponible en la información | no disponible | report bucket del autor |
| Artículo original arXiv:2504.18728 (con preentrenamiento MD) | no disponible | no aplica | extrapolación térmica funcional según el artículo | no disponible | publicación científica |

No se dispone de datos suficientes para comparar con otros modelos de predicción de conductividad de electrolitos de terceros; se indica "no disponible".

## Limitaciones y advertencias

- Falla en extrapolación térmica: log-RMSE de 3,134 en temp-OOD, atribuido a la ausencia de preentrenamiento con dinámica molecular presente en el artículo original.
- Entrenado sobre un único dataset (RCaz/calisol23-solvmix-repro) con una sola semilla (42); la robustez estadística no está caracterizada.
- Dominio muy restringido: solo electrolitos del espacio químico cubierto por el dataset; no debe usarse fuera de él sin validación.
- Riesgo de predicciones no físicas fuera del rango de entrenamiento (concentración, temperatura o disolventes no vistos), aunque el solvent-OOD es aceptable.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos y citar al autor y el artículo.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; cualquier uso conversacional es inadecuado.
- Sin pipeline declarado en Hugging Face y con 0 descargas/likes: ecosistema de validación externa prácticamente inexistente.
- El sanity check (10,99 mS/cm) es un único punto de validación física; no sustituye a una validación experimental amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/solvmix-repro-m2-physics-head
- Dataset de entrenamiento: https://huggingface.co/datasets/RCaz/calisol23-solvmix-repro
- Demo (Space): https://huggingface.co/spaces/RCaz/solvmix-repro-demo
- Report bucket con comparativa completa: https://huggingface.co/buckets/RCaz/solvmix-repro
- Artículo de referencia: https://arxiv.org/abs/2504.18728
