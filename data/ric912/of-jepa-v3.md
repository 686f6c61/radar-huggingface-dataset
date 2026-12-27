# ric912/of-jepa-v3

## Resumen

OF-JEPA v3.0 (identificador `ric912/of-jepa-v3`) es una familia de checkpoints y manifiestos de arquitectura para un modelo de mundo visual latente —*world model*— orientado a robótica y física, desarrollado por el autor rich912 (repositorio GitHub `richardcheam/OF-JEPA`). El trabajo no publica un modelo fundacional al uso, sino un estudio empírico pre-registrado en dos regímenes que compara, sobre un backbone visual `ViT-Tiny` con regularización `SIGReg + SADL`, la adaptación en tiempo de test en forma cerrada mediante Recursive Least Squares (RLS) frente a la adaptación basada en gradientes (`JEPA-TTT` y `AdaJEPA`).

La aportación central es el descubrimiento de una inversión de régimen: en el escenario abierto de fuerzas ocultas en N cuerpos (Track A, un episodio), un adaptador RLS explícito de Sherman–Morrison de 2 KB de estado online obtiene la mejor relación rendimiento/coste (+16,25 % en OOD con H=10, 17,69 µs por paso, aproximadamente 88 veces más rápido que `JEPA-TTT`). En el escenario de empuje planar en bucle cerrado (Track B, múltiples episodios con CEM), ese ranking se invierte y `JEPA-TTT` con repetición densa persistente (61,5 MB de estado) es el único método con mejora significativa global, a costa de una deriva del 41,80 % en el régimen nominal.

Es relevante ahora porque demuestra que en modelos de mundo latentes no siempre es necesaria la adaptación online por gradientes: un adaptador de rango bajo de 2 KB con estado recalculado en forma cerrada puede competir con entrenamiento en tiempo de test, lo que reduce drásticamente el coste computacional (todo el estudio se ejecutó en 10,12 GPU-h, unos 7,41 USD sobre una sola NVIDIA L4) y abre la puerta a adaptación online en robots con presupuesto de cómputo muy limitado. El repositorio de Hugging Face ocupa 0,1 GB y no registra descargas ni «me gusta» en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de mundo latente visual sobre backbone `ViT-Tiny` con regularización `SIGReg + SADL` y adaptador de rango bajo `LowRankOFJEPAAdapter` (RLS de Sherman–Morrison) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (se describe como episodios visuales; el Track A usa horizontes H=10 y H=25 y el Track B H=12) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`, cargados con `torch.load`) y manifiestos de arquitectura |

## Arquitectura y entrenamiento

El modelo es un modelo de mundo latente visual: un backbone `ViT-Tiny` produce representaciones latentes `z_t` que alimentan un predictor autoregresivo `ARPredictor` de siguiente estado latente (`z_nom_pred`). Sobre esa predicción nominal se acopla un adaptador de rango bajo, `LowRankOFJEPAAdapter(d_z=192, p=128, r=16, lam=1.0, gamma=0.95)`, que estima y corrige el residuo `z_next - z_nom_pred` mediante Recursive Least Squares en forma cerrada, acumulando una matriz `Sigma` y una matriz `P` de 2.048 bytes de estado online. El coste de cómputo de todo el estudio es de 10,12 GPU-h (aproximadamente 7,41 USD) repartidos en 13 recibos SHA-256 verificados.

El entrenamiento se estructura en dos pistas pre-registradas: el Track A, de fuerzas ocultas en N cuerpos en bucle abierto (`t_eval=22`, `t_adapt=20`, 50 episodios por ley física), compara el predictor estático, `JEPA-TTT`, un transformer de contexto completo, `OF-JEPA v1 Arm D` (`r=16`, conjunto) y `Mesa-JEPA` v2/v2.1 de 36 KB de estado. El Track B, de empuje planar en bucle cerrado con Cross-Entropy Method (`C3_pure_H12_macro`, 20 episodios por régimen), compara `AdaJEPA`, `JEPA-TTT`, `OF-JEPA` episódico y `OF-JEPA` persistente. No se detalla en la información disponible el volumen de tokens o episodios de entrenamiento del backbone, ni si se empleó RLHF o DPO. La innovación técnica destacable es el uso de RLS en forma cerrada (Sherman–Morrison) como alternativa exacta y barata a la adaptación test-time por gradientes, junto con el control del número de condición `max κ` del adaptador (18,05 en Track A y hasta 32,47 en Track B).

## Capacidades

- Predicción de dinámicas físicas en el espacio latente visual (fuerzas ocultas en N cuerpos y empuje planar de objetos).
- Adaptación en tiempo de test sin gradientes mediante RLS con estado online de 2 KB y coste de 17,69 µs por paso en Track A.
- Planificación en bucle cerrado por CEM sobre el modelo latente (Track B), con horizonte H=12.
- Estado persistente entre episodios (`OF-JEPA` persistente) que retiene información de la distribución de tareas desplazadas.
- Corrección del residuo de predicción del predictor autoregresivo nominal `ARPredictor`.
- Interfaz programática en PyTorch con métodos `init_state`, `compute_phi`, `rls_step` y `predict_residual`.
- No se dispone de información sobre capacidades conversacionales, de generación de texto, de código, multilingües, de visión general o de tool calling: el modelo está confinado al dominio robótico y físico descrito.

## Casos de uso

- Robótica de manipulación con empuje planar: el modelo aprende en línea la dinámica de deslizamiento de objetos sobre una superficie a partir de observaciones visuales, y el adaptador RLS de 2 KB corrige la predicción nominal cuando cambia el coeficiente de fricción o la orientación del objeto (régimen `action_rotation`, donde `OF-JEPA` persistente sube de 0,0044 a 0,0514).
- Planificación de trayectorias en robots con presupuesto de cómputo reducido: la planificación CEM en Track B sobre el modelo latente evita entrenar en el robot un modelo físico explícito; la variante `OF-JEPA` con estado persistente y 1.995,5 µs por paso es adecuada cuando la latencia de control está acotada a milisegundos.
- Simulación rápida de dinámicas de N cuerpos para evaluación de controladores: el Track A con OF-JEPA v1 Arm D reduce el error OOD H=10 de 0,2361 a 0,1977 con 17,69 µs por paso, lo que permite iterar sobre leyes físicas sintéticas sin reentrenar el backbone.
- Adaptación online en sistemas con deriva de sensores o calibración: el estado RLS (`Sigma`, `P`) puede reiniciarse o persistirse entre episodios para compensar cambios de cámara o de iluminación, aprovechando el bajo número de condición del adaptador (`max κ` entre 18 y 32).
- Investigación en modelos de mundo latentes: los checkpoints y recibos SHA-256 permiten reproducir los experimentos de inversión de régimen entre adaptación en forma cerrada y basada en gradientes, útil como banco de pruebas para comparar `JEPA-TTT`, `AdaJEPA` y RLS en nuevas tareas.
- Control en bucle abierto de corto horizonte (H=10) en entornos de física sintética: el coste de 17,69 µs por paso permite ejecutar la adaptación dentro del bucle de control sin GPU dedicada, integrándose en el mismo hilo de inferencia del `ViT-Tiny`.
- Estudio comparativo de deriva nominal frente a ganancia en distribución desplazada: el modelo sirve como referencia cuantitativa (`-41,8 %` de deriva nominal para `JEPA-TTT` frente a `-17,5 %` para `OF-JEPA` persistente) para decidir métodos de adaptación en producción robótica.

## Benchmarks y rendimiento

Track A: N-body visual en bucle abierto (`t_eval=22`, `t_adapt=20`, 50 episodios por ley).

| Brazo | ID H=10 | OOD H=10 (Δ frente a estático, IC 95 %) | OOD H=25 | OOD CF25 | Latencia (µs/paso) | Estado online | max κ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Static `ARPredictor` (Arm 1) | 0,0804 | 0,2361 (base) | 0,7791 | 0,9132 | — | 0 B | — |
| `JEPA-TTT` (Arm 2) | 0,1877 | 0,3774 (-59,88 % [-70,99; -49,91]) | 0,9697 | 1,0888 | 1.562,66 | 3,15 MB | — |
| Full-Ctx Transformer (Arm T) | 0,0540 | 0,2558 (-8,37 % [-14,32; -2,67]) | 0,9636 | 1,0814 | 4,12 | 184 KB | — |
| **OF-JEPA v1 Arm D (`r=16`, joint)** | 0,0698 | **0,1977 (+16,25 % [+13,43; +19,05])** | **0,7026** | **0,8410** | 17,69 | **2.048 B** | 18,05 |
| `Mesa-JEPA` v2 (Arm M) | **0,0525** | 0,2259 (+4,32 % [-0,31; +8,84]) | 0,8046 | 0,9920 | 131,48 | 36.864 B | 13,87 |
| Res-Mesa v2.1 (Arm R1, congelado) | 0,0657 | 0,2118 (+10,29 % [+7,34; +13,04]) | 0,7656 | 0,8817 | 173,85 | 36.864 B | 17,93 |

Track B: empuje planar en bucle cerrado (`C3_pure_H12_macro`, 20 episodios por régimen).

| Brazo | Nominal (deg %) | `action_rot` (60°) | `contact_rot` (45°) | `spatial_wave` | `harmonic_field` | Media desplazada (IC 95 % vs. estático) | Adapt (µs/paso) | Estado | max κ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Arm 1: Static | 0,3703 (0,0 %) | 0,0044 | 0,1070 | 0,0603 | 0,0023 | 0,0435 | 0,0 | 0 B | 1,00 |
| Arm 2: `AdaJEPA` | 0,3405 (-8,1 %) | 0,0024 | 0,1355 | 0,0514 | 0,0023 | 0,0479 [-0,0178; +0,0313] | 11.315,1 | 57,9 MB | 1,00 |
| **Arm 3: `JEPA-TTT`** | 0,2155 (-41,8 %) | **0,2073** | **0,1511** | 0,0567 | **0,0405** | **0,1139 [+0,0269; +0,1197]** | 16.640,0 | 61,5 MB | 1,00 |
| Arm 4a: `OF-JEPA` Ep. | 0,3153 (-14,9 %) | 0,0101 | 0,1077 | 0,0192 | 0,0023 | 0,0348 [-0,0276; +0,0085] | 2.003,6 | **2.048 B** | 19,27 |
| Arm 4b: `OF-JEPA` Per. | 0,3054 (-17,5 %) | 0,0514 | 0,1188 | 0,0200 | 0,0023 | 0,0481 [-0,0210; +0,0322] | 1.995,5 | **2.048 B** | 32,47 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible: las métricas anteriores son específicas del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El repositorio ocupa 0,1 GB, y el backbone es `ViT-Tiny`, por lo que la inferencia cabe holgadamente en GPU de consumo; no se publica una cifra de VRAM medida.
- GPU recomendadas: el estudio completo se ejecutó en una sola NVIDIA L4 (10,12 GPU-h). Dada la naturaleza `ViT-Tiny` y el adaptador RLS de rango 16, es ejecutable en GPU de gama media y en CPU (`torch.device("cpu")` aparece en el ejemplo de la model card).
- Cabe en GPU de consumo: sí (el paquete total pesa 0,1 GB), aunque no se detallan modelos concretos como RTX 4090 o RTX 3060.
- Opciones de despliegue: PyTorch nativo mediante `LowRankOFJEPAAdapter` y `torch.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 17,69 µs por paso para el adaptador RLS en Track A (frente a 1.562,66 µs de `JEPA-TTT`, ~88 veces más rápido); entre 1.995,5 y 2.003,6 µs por paso en Track B; 4,12 µs por paso para el transformer de contexto completo en Track A.

## Comparativa con modelos similares

| Modelo | Tipo de adaptación | Estado online | Latencia Track A (µs/paso) | OOD H=10 (Δ vs. estático) | OOD H=25 | Licencia |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| OF-JEPA v1 Arm D | RLS en forma cerrada | 2.048 B | 17,69 | 0,1977 (+16,25 %) | 0,7026 | MIT |
| `Mesa-JEPA` v2 | Adaptación por capas | 36.864 B | 131,48 | 0,2259 (+4,32 %) | 0,8046 | No disponible |
| Res-Mesa v2.1 | Adaptación por capas congelada | 36.864 B | 173,85 | 0,2118 (+10,29 %) | 0,7656 | No disponible |
| `JEPA-TTT` | Gradientes en tiempo de test | 3,15 MB | 1.562,66 | 0,3774 (-59,88 %) | 0,9697 | No disponible |
| Full-Ctx Transformer | Contexto completo | 184 KB | 4,12 | 0,2558 (-8,37 %) | 0,9636 | No disponible |

En Track B, `JEPA-TTT` es el único método con mejora significativa en la media desplazada (0,1139 [+0,0269; +0,1197]) pero con un 41,8 % de deriva nominal; `OF-JEPA` persistente iguala a `AdaJEPA` en media desplazada (0,0481 frente a 0,0479) con un estado 28.000 veces menor (2.048 B frente a 57,9 MB). No se dispone de modelos comparables fuera del propio estudio.

## Limitaciones y advertencias

- El escenario de empuje planar en bucle cerrado (Track B) muestra que `OF-JEPA` persistente no logra una mejora global significativa (IC 95 % [-0,0210; +0,0322]) y activa la barra de `KILL` pre-registrada de la fase 1; su ganancia se limita al régimen `action_rotation`.
- La deriva nominal de `OF-JEPA` es relevante (-14,9 % episódico, -17,5 % persistente), y `JEPA-TTT` pierde un 41,8 % en el régimen nominal, lo que desaconseja su uso directo en escenarios con distribución cercana al entrenamiento.
- El número de condición del adaptador crece hasta `max κ = 32,47` en persistente; valores altos indican inestabilidad numérica potencial en episodios largos o con deriva fuerte.
- El modelo está confinado a tareas de dinámica física visual (N-cuerpos y empuje planar); no se documentan capacidades de lenguaje, visión general ni uso fuera de esos dominios, y no hay datos sobre sesgos.
- No se detalla el corpus de entrenamiento ni la composición del dataset, por lo que no puede evaluarse el riesgo de alucinación o generalización más allá de los regímenes medidos.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero el proyecto se presenta como estudio empírico con checkpoints; la fiabilidad de los beneficios reportados depende de la reproducción de los recibos SHA-256 (13 en total, cuatro de ellos listados en la model card).
- No hay cuantizaciones publicadas (GGUF, AWQ, etc.), de modo que el despliegue está limitado a PyTorch y al formato `.pt`.
- Solo se ejecutó sobre una NVIDIA L4 en 10,12 GPU-h; no hay mediciones de throughput en producción ni de estabilidad en hardware distinto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ric912/of-jepa-v3
- Repositorio de código e informe completo: https://github.com/richardcheam/OF-JEPA (etiqueta `v3.0-complete-closeout`)
- Recibos SHA-256 verificados citados en la model card: Track A Base `e21839593db1bb5f5c9f2c64cbf5498312795352c81f0f16920f72d1eec4ab0a`; Track A `OF-JEPA v1 Arm D` `6cce319abaf77ae91197415f26b69b653312461910a27a54e58b5738e2389773`; Track B `H=12` Base + 4D Cost Head `ba40dcd86f0ebfcafbd45b6967a6912e306fced0129b2a8859532653728c29c1`; Track B Nominal-Only `OF-JEPA` Basis `456997d65d8675b45fec6f7dac5958c3953cdb7c391d657a9a74850467deb2c1`
- No se han facilitado enlaces a papers, blogs ni demos adicionales en la información disponible.
