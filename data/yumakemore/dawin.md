# yumakemore/DAWIN

## Resumen

DAWIN (Damped Atomic Wave Integration Neurons) es una primitiva neuronal de tiempo continuo, agnóstica a la arquitectura, diseñada para aprendizaje espacio-temporal sobre datos muestreados de forma irregular. Ha sido desarrollada por Byunggu Yu y Justin Kim (University of the District of Columbia) y presentada en el artículo arXiv:2611.30025. El repositorio de Hugging Face `yumakemore/DAWIN` aloja un checkpoint preentrenado (`dawin_oscillator.pt`) junto con la implementación de referencia.

El problema que resuelve es el de las series temporales con intervalos de muestreo no uniformes (Δt variables), donde los modelos discretos convencionales requieren interpolación o rejilla fija. DAWIN modela el estado interno de cada neurona como un paquete de ondas espacio-temporales amortiguadas con evolución exponencial en forma cerrada sobre cualquier Δt ≥ 0, evitando solvers ODE iterativos y errores de truncamiento por tamaño de paso.

Su relevancia actual radica en que combina precisión en datos irregulares con eficiencia computacional: formula la propagación de estado como una recurrencia monoidal asociativa exacta, lo que permite ejecución paralela O(log L) mediante un kernel Triton fusionado, con hasta 2.620× de aceleración frente a recurrencias seriales y hasta 97,6% menos VRAM pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Primitiva neuronal de tiempo continuo basada en paquetes de ondas amortiguadas; agnóstica a la arquitectura (MLP, Transformer, GNN temporal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`) |

## Arquitectura y entrenamiento

DAWIN define el estado interno de cada neurona como un paquete de ondas espacio-temporales amortiguadas que evoluciona mediante una función de amortiguación exponencial en forma cerrada sobre intervalos Δt arbitrarios y no uniformes. A diferencia de Neural CDE u otros modelos de tiempo continuo, no requiere solvers ODE numéricos iterativos, lo que elimina errores de truncamiento por paso. La propagación de estado se formula como una recurrencia monoidal asociativa exacta, habilitando un scan paralelo O(log L) implementado en un kernel Triton fusionado. La arquitectura garantiza estabilidad BIBO uniforme (γₘ > 0) e invarianza de fase de módulo unitario frente a valores atípicos en la entrada espacial.

La primitiva se integra como reemplazo directo de `nn.Linear` + activación en MLPs (`DAWINMLP`), Transformers (`DAWINTransformer`) y GNN temporales (`DAWINGNN`). El checkpoint publicado (`dawin_oscillator.pt`) se carga mediante `DAWINMLP` desde el repositorio de Hugging Face. Los benchmarks de la versión v1.0.8 / arXiv v3 se verificaron con `--strict-real-data` sobre 10 semillas en PhysioNet Challenge 2012, ETH/UCY + JAAD y MuJoCo `Walker2d-v5`. No se detalla en la información disponible el número de tokens ni la composición del dataset de entrenamiento del checkpoint.

## Capacidades

- Modelado de series temporales irregulares con Δt arbitrarios sin interpolación ni rejilla fija.
- Evolución de estado en forma cerrada mediante integración analítica de ondas armónicas amortiguadas.
- Scan asociativo paralelo O(log L) con kernel Triton fusionado (despacho automático en CUDA, fallback a PyTorch en CPU).
- Predicción espacio-temporal en tareas de forecasting, clasificación y dinámica física.
- Penalización de curvatura espacio-temporal en forma cerrada (`laplacian_penalty`).
- Integración como primitiva drop-in en MLPs, Transformers y GNN temporales.
- Soporte de modo `quad` (cuadraturas real/imaginaria emparejadas) y modo `real` (paridad exacta).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización clínica con datos irregulares: el modelo procesa series fisiológicas de PhysioNet Challenge 2012 con muestreo no uniforme, donde alcanza el primer puesto en la tarea Dense (NRMSE 0,9126 ± 0,0007) y el segundo en Mortalidad (AUROC 0,7800 ± 0,0104), siendo adecuado para predicción de deterioro con registros hospitalarios incompletos.
- Predicción de trayectorias peatonales: sobre ETH/UCY + JAAD, DAWIN modela el movimiento espacio-temporal de agentes con intervalos de captura variables, útil en sistemas de evitación de colisiones y análisis de flujo peatonal.
- Control y robótica con dinámica física: evaluado en MuJoCo `Walker2d-v5`, puede integrarse en bucles de control donde las observaciones llegan con Δt irregulares por latencia variable de sensores.
- Forecasting de sensores industriales: sustituye bloques `nn.Linear` + activación en redes existentes para predecir magnitudes de procesos con muestreo asíncrono, aprovechando la penalización de curvatura para regularizar.
- Modelado de tráfico y movilidad: como primitiva en GNN temporales (`DAWINGNN`) para grafos espacio-temporales con marcas de tiempo no uniformes.
- Investigación en modelos de tiempo continuo: referencia reproducible con suite de 11 tareas y benchmarks verificados para comparar frente a Neural CDE, S5 y Mamba.
- Procesamiento de eventos asíncronos: aplicable a flujos de datos con marcas de tiempo irregulares (eventos de sensores, logs) donde la causalidad física de Δt está verificada (degradación de +36,6% a +77,4% al barajar Δt).

## Benchmarks y rendimiento

Resultados publicados en la model card (v1.0.8 / arXiv v3, NVIDIA B200 BF16, 10 semillas):

| Tarea / Metrica | Resultado DAWIN | Comparativa |
|---|---|---|
| PhysioNet-12 (Dense), NRMSE | 0,9126 ± 0,0007 | 1.º puesto, 10/10 semillas ganadas |
| PhysioNet-12 (Mortality), AUROC | 0,7800 ± 0,0104 | 2.º puesto |
| Tareas con paridad de parámetros (11) | — | Supera a Neural CDE en 11/11 y a ReLU-MLP en 9/11 |
| Causalidad física de Δt | Degradación +36,6% a +77,4% al barajar Δt | +0,06% en control Δt-irrelevante |
| Aceleración scan Triton | Hasta 2.620× vs recurrencia serial | 21,7× vs S5, 58,3× vs Mamba, 802,1× vs Neural CDE |
| VRAM pico | Hasta 97,6% menor | Frente a los modelos comparados |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card indica hasta 97,6% menos VRAM pico que S5, Mamba y Neural CDE en los benchmarks.
- GPU recomendadas: los benchmarks se ejecutaron en NVIDIA B200 en BF16; el kernel Triton se despacha automáticamente en CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el fallback a PyTorch en CPU permite ejecución sin GPU.
- Opciones de despliegue: paquete PyPI `dawin` (v1.0.8), implementación de referencia en GitHub, checkpoint `.pt` cargable con `torch.load` y `DAWINMLP`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: aceleraciones relativas publicadas (hasta 2.620× vs recurrencia serial; 21,7× vs S5; 58,3× vs Mamba; 802,1× vs Neural CDE); valores absolutos no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DAWIN | Primitiva tiempo continuo (ondas amortiguadas) | No disponible | No disponible | Supera a Neural CDE en 11/11 tareas; 21,7× más rápido que S5, 58,3× que Mamba, 802,1× que Neural CDE | MIT | Hugging Face, PyPI, GitHub |
| Neural CDE | ODE neuronal de tiempo continuo | No disponible | No disponible | Inferior a DAWIN en 11/11 tareas; 802,1× más lento | No disponible | No disponible |
| S5 | State Space Model | No disponible | No disponible | 21,7× más lento que DAWIN | No disponible | No disponible |
| Mamba | State Space Model selectivo | No disponible | No disponible | 58,3× más lento que DAWIN | No disponible | No disponible |
| ReLU-MLP | MLP discreto | No disponible | No disponible | Inferior a DAWIN en 9/11 tareas | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües.
- El repositorio de Hugging Face tiene 0 descargas y 2 likes, con tamaño de repo 0,0 GB en la metadata; la madurez y el soporte de la comunidad son limitados.
- El checkpoint publicado es un único archivo (`dawin_oscillator.pt`); no se documentan variantes, cuantizaciones ni tamaños alternativos.
- La verificación de causalidad Δt y los benchmarks dependen de la suite `--strict-real-data` del repositorio; resultados fuera de esas tareas no están garantizados.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre datos de entrenamiento del checkpoint.
- El rendimiento del kernel Triton está medido en NVIDIA B200; el comportamiento en GPU de consumo no está documentado.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero la extrapolación fuera de la distribución de Δt o de las dinámicas entrenadas no está garantizada.
- La información disponible no detalla sesgos, composición del dataset de entrenamiento ni límites de longitud de secuencia.

## Enlaces

- Hugging Face: https://huggingface.co/yumakemore/DAWIN
- Paper (arXiv): https://arxiv.org/abs/2611.30025
- Repositorio GitHub: https://github.com/yumakemore/DAWIN
- Paquete PyPI: https://pypi.org/project/dawin/
- Quickstart en Colab: https://colab.research.google.com/github/yumakemore/DAWIN/blob/main/DAWIN_Quickstart.ipynb
- Archivo de software (Zenodo): https://doi.org/10.5281/zenodo.24485896
