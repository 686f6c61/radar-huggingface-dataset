# Ravenqh/pixelpa

## Resumen

PixelPA es un conjunto de modelos subrogados (surrogate models) basados en redes neuronales PyTorch para el diseno inverso de redes de adaptacion (matching networks) de amplificadores de potencia de radiofrecuencia y microondas. Lo desarrolla Ravenqh y se publica bajo licencia Apache-2.0. El modelo no procesa lenguaje natural: es un sustituto diferenciable de simulaciones electromagneticas (ADS Momentum) y de balance armonico (HB) que permite buscar geometrias de mascaras de cobre pixeladas a partir de objetivos de eficiencia y potencia de salida.

La familia PixelPA-C2, PixelPA-C3 y PixelPA-C4 son ensamblados de tres miembros cada uno. La variante C4 emplea una arquitectura compacta de 1.618.917 parametros por miembro e inferencia con media compleja. El modelo empareja un checkpoint pasivo (prediccion de parametros S de la red de adaptacion) con un nucleo activo de banda estrecha para el dispositivo CG2H40010F, y devuelve mascaras de entrada (IMN) y salida (OMN) junto con curvas de sistema predichas.

Su relevancia radica en que sustituye busquedas iterativas de simulacion EM por inferencia neuronal, reduciendo el coste computacional del diseno de PAs. El repositorio ocupa 0,5 GB e incluye pesos, guias de uso, guias de diseno inverso y de aprendizaje activo, y un informe de auditoria ciega con 30 disenos verificados en ADS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de redes neuronales PyTorch: encoder convolucional/residual para mascaras de cobre y cabezal racional de polos compartidos con residuo aprendido (variante TopoRing); MLP residual para el nucleo activo |
| Parametros totales | 1.618.917 por miembro en C4 (ensamblado de 3 miembros); C2 y C3 no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion sobre tensores, no de secuencia de texto) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | Ingles (documentacion); el modelo no procesa lenguaje |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo pasivo se entrena con datos simulados de ADS Momentum sobre mascaras de cobre de 8x8 sobre sustrato RO4350B nominal de 20 mil (permitividad relativa 3,66), con pixeles de cobre de 1,80 mm, paso de 1,72 mm y extension de parche de 13,84 mm excluyendo alimentaciones. Se emplean simetrias de layout con aumento de datos consciente del puerto. La variante TopoRing incorpora caracteristicas topologicas de regiones cerradas y caminos conductivos, un encoder residual y un cabezal racional de polos compartidos con residuo aprendido. La calibracion de perdidas anade terminos de ganancia, eficiencia y reflexion compleja post-polarizacion al objetivo de parametros S.

Las predicciones pasivas tienen forma `(batch, 80, 6)` con canales `Re(S11), Im(S11), Re(S21), Im(S21), Re(S22), Im(S22)` sobre una rejilla uniforme de 0,5 a 12 GHz. El bipuerto es reciproco, por lo que S12 se reconstruye a partir de S21. La agregacion del ensamblado combina media compleja de fase y magnitud RMS, con proyeccion de pasividad. Los ensamblados MLP residuales del nucleo activo se entrenaron con etiquetas de simulacion HB source/load-pull para un modelo de dispositivo CG2H40010F concreto y su red de estabilizacion; las entradas incluyen frecuencia, potencia de entrada disponible, reflexion de fuente en fundamental y segundo armonico, y reflexion de carga en los tres primeros armonicos. Las salidas son potencia entregada, potencia DC, potencia neta de entrada y reflexion compleja de entrada.

## Capacidades

- Prediccion de parametros S complejos de redes de adaptacion pixeladas a partir de mascaras de cobre.
- Diseno inverso: busqueda de mascaras IMN y OMN para objetivos de eficiencia (PAE) y potencia de salida especificados.
- Modelado del nucleo activo de un PA de banda estrecha (CG2H40010F) mediante MLP residual entrenado con etiquetas HB.
- Cascada circuito: mapeo de predicciones del nucleo activo a metricas de puerto externo del PA completo.
- Aprendizaje activo: seleccion de candidatos, generacion de etiquetas independientes y reentrenamiento de un ensamblado C4.
- Soporte de banda ultra ancha (0,5-4 GHz) mediante checkpoints pasivos y activos especificos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Diseno de redes de adaptacion de PAs: dado un objetivo de PAE y potencia de salida, el modelo busca mascaras de cobre de entrada y salida, sustituyendo barridos EM iterativos por inferencia neuronal.
- Exploracion de espacio de diseno: el ensamblado C4 genera candidatos que se filtran con reglas automaticas y se enrutan a verificacion HB, reduciendo el numero de simulaciones costosas.
- Aprendizaje activo en laboratorio: seleccion de candidatos prometedores, generacion de etiquetas independientes y ajuste fino de un nuevo ensamblado C4 para la siguiente ronda de diseno.
- Verificacion de disenos: exportacion de mascaras IMN/OMN y curvas de sistema predichas para confirmacion con simulaciones Momentum/HB independientes.
- Screening de banda ancha: el checkpoint `uwb_0p5_4g/surrogate_v5_uwb_0p5_4g.pt` permite cribar PAs hibridos en 0,5-4 GHz antes de simulacion completa.
- Investigacion en sustitutos EM: la arquitectura TopoRing y la calibracion de perdidas sirven como base para desarrollar modelos subrogados de estructuras planas en microondas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MAE complejo de parametros S, 60 mascaras retenidas, 0,5-4 GHz | 0,0336 |
| MAE complejo de parametros S, 60 mascaras retenidas, 3-4 GHz | 0,0699 |
| MAE de PAE_avs en nucleo activo UWB (1.597 puntos HB retenidos) | 0,3103 puntos porcentuales |
| MAE de potencia entregada en nucleo activo UWB | 0,0479 dB |
| MAE de curva PAE_avs en C4, 29 dBm, 6 frecuencias (2,2-2,7 GHz) | 1,458 puntos porcentuales |
| Auditoria ciega Step 8 (30 disenos, ADS) | 18 aprobados; 6 aceptados automaticamente (todos cumplen objetivo), 19 enrutados a HB, 5 rechazados |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB por miembro del ensamblado C4 (1,6 M de parametros); el ensamblado completo de tres miembros y el nucleo activo caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la practica el cuello de botella es la CPU y el almacenamiento de los checkpoints.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con soporte PyTorch.
- Opciones de despliegue: scripts Python del repositorio fuente (`pixels_momentum/surrogate/design_narrowband.py`, `predict_em.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste dominante del flujo de diseno es la verificacion externa con ADS Momentum/HB, no la inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos subrogados comparables en la documentacion proporcionada. Las alternativas habituales en el dominio (sustitutos EM basados en CNN o GNN para estructuras planas) no se detallan en la model card, por lo que la comparativa cuantitativa figura como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PixelPA C4 | 1.618.917 por miembro | No aplica | Apache-2.0 | Hugging Face + GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta especializado en un dispositivo concreto (CG2H40010F) y una red de estabilizacion especifica; no es transferible directamente a otros transistores sin reentrenamiento.
- Las predicciones pasivas se limitan al stack-up y geometria descritos (RO4350B de 20 mil, pixeles de 1,80 mm, paso de 1,72 mm); fuera de ese espacio de diseno la validez no esta garantizada.
- La auditoria ciega reporta 18 de 30 candidatos aprobados en ADS, lo que implica una tasa de exito del 60 %; los candidatos requieren verificacion independiente con Momentum/HB antes de fabricacion.
- Riesgo de error en la prediccion de eficiencia: MAE de 1,458 puntos porcentuales en la curva PAE_avs de C4, que puede ser critico en objetivos ajustados.
- No procesa lenguaje natural ni soporta tareas de NLP, codigo, vision o agentes; su uso esta acotado al diseno de RF.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero ADS, software puente, PDKs de dispositivos y fabricacion son dependencias externas con sus propias licencias.
- La documentacion esta solo en ingles y no se han publicado datos de sesgo, alucinacion o comportamiento fuera de distribucion mas alla de los limites de evaluacion citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ravenqh/pixelpa
- Repositorio de codigo fuente: https://github.com/Raven49963/pixelpa
- Revision de codigo correspondiente: https://github.com/Raven49963/pixelpa/tree/430e41229bc5d027fa1e17177fed9f6a1d9316bc
- Guia de usuario y parametros: https://huggingface.co/Ravenqh/pixelpa/blob/main/docs/USER_GUIDE.md
- Guia de diseno inverso: https://huggingface.co/Ravenqh/pixelpa/blob/main/docs/INVERSE_DESIGN.md
- Guia de aprendizaje activo: https://huggingface.co/Ravenqh/pixelpa/blob/main/docs/ACTIVE_LEARNING.md
- Registro de checksums de pesos: https://huggingface.co/Ravenqh/pixelpa/blob/main/docs/weights.json
- Galeria de figuras: https://huggingface.co/Ravenqh/pixelpa/blob/main/docs/GALLERY.md
- Resumen de auditoria ciega Step 8: https://huggingface.co/Ravenqh/pixelpa/blob/main/benchmarks/step8_final_ads_verify_summary.json
