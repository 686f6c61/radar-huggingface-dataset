# PINNeAPPle-Labs/lpm-fin

## Resumen

`lpm_fin` es un modelo subrogado de física ("Large Physics Model") desarrollado por PINNeAPPle-Labs para predecir el campo de temperatura en la superficie de un disipador térmico de aletas extruidas. A partir de nueve parámetros de diseño y operación (número de aletas, espesor, paso, altura, dimensiones de la base, potencia, temperatura ambiente y velocidad del aire) el modelo devuelve `t_fin_c`, un campo de temperatura en grados Celsius muestreado sobre 91 puntos de la superficie del cuerpo. Se enmarca en el dominio de refrigeración térmica de electrónica y forma parte del zoo de modelos PINNeAPPle.

Técnicamente es una red neuronal de tipo `LargePhysicsModel` con backbone de atención, 2 capas y 4 cabezas, dimensión latente de 128, código de 32 y 405.206 parámetros totales (341.220 entrenables). No es un modelo de lenguaje: la pipeline declarada es `tabular-regression` y su uso previsto es la evaluación rápida de diseños dentro de un espacio paramétrico acotado, no la generación de texto ni el razonamiento simbólico.

Su relevancia es limitada y debe interpretarse con cautela: la propia model card declara un veredicto de confianza **REJECT** (score 0,33 sobre un mínimo de 0,80), con un error relativo L2 en held-out de 0,222 frente a una tolerancia familiar de 0,05, y el peor diseño de la muestra alcanza 0,703. Se publica como base reproducible experimental, no como modelo verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LargePhysicsModel con backbone de atención (dim 128, código 32, 4 cabezas, 2 capas de atención) |
| Parametros totales | 405.206 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular de 9 variables) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | tabular-regression |
| Libreria | pinneapple |
| Entradas | 9 parámetros de diseño y operación (n_fins, fin_thickness_m, fin_pitch_m, fin_height_m, base_depth_m, base_thickness_m, power_w, t_ambient_c, air_velocity_m_s) |
| Salidas | t_fin_c (campo de temperatura en 91 puntos de superficie, en grados Celsius) |
| Inferencia declarada | false (campo `inference: false` en la model card) |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo implementa un `LargePhysicsModel` configurado con `dim: 2`, `n_fields: 1`, `n_params: 3`, radios multiescala `[0.1, 0.4, 1.2]`, 6 frecuencias, anchura 128, código latente de 32 y backbone de atención con 4 cabezas y 2 capas. La entrada combina geometría y punto de operación; la salida es un campo escalar sobre la superficie del cuerpo, evaluado en 91 puntos por diseño. El entrenamiento se realizó en un dispositivo MPS durante 971,2 segundos con 341.220 parámetros entrenables.

Los datos provienen de la familia `pp_fin` y del dataset `PINNeAPPle-Labs/lpm-fin-heldout`, con esquema `pinneapple.lpm.dataset/1`. El conjunto completo contiene 1.200 diseños sobre 400 geometrías, con 3 condiciones por geometría. El split es aleatorio por geometría con semilla 0 y fracción de held-out de 0,25: 900 diseños de entrenamiento (300 geometrías) y 300 de held-out (100 geometrías), sin split bloqueado. La referencia no es un solver CFD ni datos medidos, sino una solución analítica basada en teoría 1-D de aletas sobre una red de resistencias (Incropera y DeWitt, cap. 3; Elenbaas 1942; Teertstra et al. 1999), con las suposiciones de régimen estacionario, conducción 1-D con corrección de punta adiabática, radiación despreciada y flujo forzado canalizado.

## Capacidades

- Predicción de campos de temperatura superficial en disipadores de aletas extruidas a partir de parámetros geométricos y de operación.
- Regresión tabular multivariante con salida de campo (91 puntos por diseño).
- Evaluación rápida de diseños dentro del rango de validez declarado (n_fins 6-18, potencia 5-80 W, velocidad de aire 0-4 m/s, temperatura ambiente 15-45 °C).
- Capacidad de estimación de incertidumbre mediante dispersión entre cabezas bootstrap (no calibrada según la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No soporta visión, audio ni modo de razonamiento extendido.
- Inferencia desactivada en la model card (`inference: false`).

## Casos de uso

- Exploración de espacio de diseño en refrigeración de electrónica: el modelo permite barrer combinaciones de número de aletas, paso y altura para estimar la temperatura de aleta sin ejecutar una simulación por elemento finito en cada iteración, aunque su error actual limita su uso a cribado preliminar.
- Precribado en optimización multiobjetivo: usar `lpm_fin` como filtro rápido para descartar diseños claramente fuera de régimen antes de lanzar un solver de mayor fidelidad, dado su coste de inferencia bajo (405.206 parámetros).
- Docencia y demostración de modelos subrogados físicos: el modelo sirve como ejemplo reproducible de integración de teoría 1-D de aletas en una red de atención, con dataset y métricas publicados.
- Integración en pipelines de CI de simulación: validar que un cambio en la geometría de un disipador no provoca desviaciones térmicas gruesas mediante comparación contra la referencia analítica.
- Generación de datasets sintéticos etiquetados: usar las predicciones como preetiquetado aproximado para entrenar modelos posteriores, siempre con revisión de los puntos donde las comprobaciones físicas fallen.
- Evaluación comparativa de arquitecturas subrogadas: el zoo PINNeAPPle permite contrastar este modelo con otros de la misma familia bajo el mismo esquema de validación y gates de confianza.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| heldout/relative_l2 | 0,2223 |
| heldout/relative_l2_p90 | 0,2780 |
| heldout/absolute_error_p90 | 63,7820 |
| heldout/constant_field_baseline_relative_l2 | 0,5591 |
| heldout/n_designs | 150 |
| campaign/held_out_relative_l2 | 0,2037 |
| campaign/held_out_relative_l2_p90 | 0,2606 |
| campaign/constant_field_baseline_relative_l2 | 0,5848 |
| campaign/n_designs | 300 |
| Peor diseño held-out (150) | 0,7029 frente a tolerancia 0,05 |
| Score de confianza | 0,33 (mínimo exigido 0,80) |
| Veredicto | REJECT |

Las métricas publicadas se recalculan sobre una muestra de 150 diseños del held-out; el número de campaña completa corresponde a 300 diseños. El error relativo L2 supera en más de cuatro veces la tolerancia familiar declarada (0,05) y el peor diseño alcanza 0,70. El baseline de campo constante obtiene 0,559, de modo que el modelo mejora al baseline pero queda lejos del umbral de aceptación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 405.206 parámetros (aproximadamente 1,6 MB en pesos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento original se ejecutó en un dispositivo MPS (Apple Silicon).
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la librería `pinneapple` es la vía natural; al ser un modelo PyTorch con pesos safetensors, puede cargarse con `torch.load` o `safetensors` en un script propio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU.
- La model card declara `inference: false`, por lo que el uso en producción requeriría validación adicional del autor o del integrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Error held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lpm_fin (PINNeAPPle-Labs) | 405.206 | 9 variables tabulares, salida de 91 puntos | relative_l2 0,222 (heldout) / 0,204 (campaña) | Apache 2.0 | Hugging Face, veredicto REJECT |
| Baseline de campo constante | 0 | misma entrada | 0,559 (heldout) / 0,585 (campaña) | no aplica | incluido como referencia en la model card |
| Referencia analítica 1-D de aletas | no aplica (modelo físico) | misma entrada | 0 por definición (es la referencia) | no aplica | `pinneapple_physics.closed_form` |

No se dispone de otros modelos subrogados comparables de la misma familia en la información proporcionada. La comparación principal es contra el baseline de campo constante y contra la solución analítica que actúa como referencia.

## Limitaciones y advertencias

- Veredicto de confianza **REJECT** con score 0,33, por debajo del mínimo de 0,80; el modelo no debe usarse como verificado sin revisión independiente.
- Error relativo L2 en held-out de 0,222, muy por encima de la tolerancia familiar de 0,05; el peor diseño alcanza 0,703.
- La referencia es analítica (teoría 1-D de aletas), no un solver CFD ni datos experimentales; la concordancia con mediciones reales no está demostrada.
- La dispersión entre cabezas bootstrap no está calibrada como intervalo de incertidumbre.
- Comportamiento fuera del rango de validez declarado no garantizado; los parámetros deben respetar los límites publicados.
- Gates de conservación, frontera y residuo no ejecutados; solo el gate de precisión se evaluó y falló.
- La model card declara `inference: false`; el despliegue en producción requiere validación adicional.
- No es un modelo de lenguaje: no soporta texto, código, visión ni tool calling; los tags de idioma no aplican.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y el veredicto REJECT desaconsejan su uso en decisiones de ingeniería sin validación contra solver o datos medidos.
- Las suposiciones físicas de la referencia (radiación despreciada, flujo canalizado, punta adiabática corregida) se heredan como fuente de sesgo sistemático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/lpm-fin
- Dataset de held-out: https://huggingface.co/datasets/PINNeAPPle-Labs/lpm-fin-heldout
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo (Space): https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
