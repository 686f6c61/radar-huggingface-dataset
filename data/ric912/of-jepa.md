# ric912/of-jepa

## Resumen

OF-JEPA es un artefacto de investigación publicado por el autor `ric912` en Hugging Face que contiene los checkpoints verificados en PyTorch, los operadores base nominales y los manifiestos de arquitectura de un estudio empírico preregistrado sobre adaptación en tiempo de test en modelos del mundo latentes visuales. El núcleo del estudio compara dos regímenes: una adaptación cerrada mediante mínimos cuadrados recursivos (RLS) de Sherman–Morrison con estado en línea de 2 KB, y la adaptación por gradiente (`JEPA-TTT`, `AdaJEPA`), sobre una arquitectura de tipo `ViT-Tiny` con las regularizaciones `SIGReg` y `SADL`.

El hallazgo principal es una inversión entre regímenes. En el Track A (N-Body visual en lazo abierto), el adaptador RLS de 2 KB (`OF-JEPA v1 Arm D`) obtiene la mejor mejora fuera de distribución (+16,25 % en el horizonte `H=10`, IC al 95 % [+13,43 %, +19,05 %]) con 17,69 µs por paso, aproximadamente 88 veces más rápido que `JEPA-TTT`. En el Track B (empuje planar visual en lazo cerrado con CEM multi-episodio), la clasificación se invierte: `JEPA-TTT` es el único método con mejora significativa en planificación desplazada (0,0435 a 0,1139), mientras que `OF-JEPA` persistente empata con `AdaJEPA` usando 28.000 veces menos estado.

Es relevante ahora porque aporta una comparativa reproducible (13 recibos SHA-256 verificados, 10,12 GPU-h en una NVIDIA L4) sobre una pregunta abierta en robótica basada en modelos del mundo: cuándo conviene una adaptación en tiempo de test barata y en forma cerrada frente a un ajuste por gradiente con memoria densa. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model latente visual con backbone ViT-Tiny y regularizaciones `SIGReg` + `SADL`; adaptador opcional `LowRankOFJEPAAdapter` (rango r=16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se evalúan horizontes de predicción H=10, H=12 y H=25) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión/robótica, sin modalidad de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`torch.load`, `.pt`), con `adapter_state_dict` y manifiestos de arquitectura |

## Arquitectura y entrenamiento

El modelo base es un modelo del mundo latente visual construido sobre un ViT-Tiny, con las regularizaciones `SIGReg` y `SADL` aplicadas durante el entrenamiento. Sobre ese backbone se añade un adaptador de bajo rango `LowRankOFJEPAAdapter` (dimensión latente `d_z=192`, `p=128`, rango `r=16`, `lam=1.0`, `gamma=0.95`) que mantiene un estado en línea de 2.048 bytes (`Sigma`, `P`) y aplica actualizaciones RLS de Sherman–Morrison sobre el residuo entre la predicción nominal y el siguiente estado latente observado. El repositorio incluye además los operadores base nominales y dos cabezas de coste 4D para el Track B.

La evaluación se organiza en dos regímenes. El Track A mide predicción en lazo abierto de fuerzas ocultas en problemas N-Body visuales, con `t_eval=22`, `t_adapt=20` y 50 episodios por ley, comparando `OF-JEPA`, `JEPA-TTT`, un transformer de contexto completo y `Mesa-JEPA` v2/v2.1. El Track B mide planificación en lazo cerrado de empuje planar visual con CEM (`C3_pure_H12_macro`, 20 episodios por régimen) bajo cuatro desplazamientos: rotación de acción, rotación de contacto, onda espacial y campo armónico. El cómputo total declarado es de 10,12 GPU-horas (aproximadamente 7,41 dólares en una NVIDIA L4), con 13 recibos SHA-256 verificados que cubren los checkpoints de los dos tracks.

## Capacidades

- Predicción de estados latentes futuros en entornos visuales de física (N-Body, empuje planar).
- Adaptación en tiempo de test en forma cerrada mediante RLS de Sherman–Morrison, con estado en línea de 2 KB y latencia de 17,69 µs por paso en el Track A.
- Planificación en lazo cerrado con CEM en el Track B, con cabeza de coste 4D.
- Perturbaciones de dominio controladas: rotación de acción y de contacto, onda espacial y campo armónico.
- No dispone de generación de texto, tool calling, function calling, capacidades de agente, visión general ni audio: es un artefacto experimental acotado a robótica y física.
- Sin mode think ni etiquetas de razonamiento.

## Casos de uso

- Investigación reproducible en adaptación en tiempo de test: el repositorio sirve como base verificada (con recibos SHA-256) para reproducir la comparativa entre RLS cerrado y ajuste por gradiente en modelos del mundo latentes.
- Predicción de dinámicas en N-Body visual: el adaptador `LowRankOFJEPAAdapter` puede aplicarse sobre un backbone ya entrenado para corregir residuos de predicción fuera de distribución con un coste de estado de 2 KB, adecuado para inferencia embebida.
- Estudios de planificación en lazo cerrado con CEM: los checkpoints del Track B y la cabeza de coste 4D permiten evaluar política de empuje planar bajo desplazamientos de dominio.
- Referencia de arquitectura para modelos del mundo en robótica: los manifiestos y operadores nominales permiten reutilizar la combinación ViT-Tiny + SIGReg + SADL en experimentos propios con licencia MIT.
- Análisis de escalabilidad memoria–latencia: los datos comparativos de `JEPA-TTT` (61,5 MB, 16,6 ms por paso), `AdaJEPA` (57,9 MB) y `OF-JEPA` (2 KB, 2,0 ms por paso en Track B) permiten dimensionar el presupuesto de adaptación en tiempo de test.
- Docencia y validación de operadores RLS: la implementación `LowRankOFJEPAAdapter` con `init_state`, `compute_phi`, `rls_step` y `predict_residual` es directamente ejecutable en CPU (`map_location="cpu"`).
- Auditoría de resultados experimentales: los recibos SHA-256 permitidos de verificar la integridad de checkpoints y manifiestos antes de reutilizarlos.

## Benchmarks y rendimiento

Track A: N-Body visual en lazo abierto (`t_eval=22`, `t_adapt=20`, 50 episodios por ley).

| Brazo | ID H=10 | OOD H=10 (Δ vs. Static, IC 95 %) | OOD H=25 | OOD CF25 | Latencia (µs/paso) | Estado en línea | max κ |
|---|---|---|---|---|---|---|---|
| Static `ARPredictor` (Arm 1) | 0,0804 | 0,2361 (referencia) | 0,7791 | 0,9132 | — | 0 B | — |
| `JEPA-TTT` (Arm 2) | 0,1877 | 0,3774 (-59,88 % [-70,99, -49,91]) | 0,9697 | 1,0888 | 1.562,66 | 3,15 MB | — |
| Full-Ctx Transformer (Arm T) | 0,0540 | 0,2558 (-8,37 % [-14,32, -2,67]) | 0,9636 | 1,0814 | 4,12 | 184 KB | — |
| `OF-JEPA v1 Arm D` (r=16, joint) | 0,0698 | **0,1977** (+16,25 % [+13,43, +19,05]) | **0,7026** | **0,8410** | 17,69 | **2.048 B** | 18,05 |
| `Mesa-JEPA` v2 (Arm M) | **0,0525** | 0,2259 (+4,32 % [-0,31, +8,84]) | 0,8046 | 0,9920 | 131,48 | 36.864 B | 13,87 |
| Res-Mesa v2.1 (Arm R1, congelado) | 0,0657 | 0,2118 (+10,29 % [+7,34, +13,04]) | 0,7656 | 0,8817 | 173,85 | 36.864 B | 17,93 |

Track B: empuje planar visual en lazo cerrado (`C3_pure_H12_macro`, 20 episodios por régimen).

| Brazo | Nominal (Deg %) | action_rot (60°) | contact_rot (45°) | spatial_wave | harmonic_field | Media desplazada (IC 95 % vs. Static) | Adapt (µs/paso) | Estado | max κ |
|---|---|---|---|---|---|---|---|---|---|
| Arm 1: Static | 0,3703 (0,0 %) | 0,0044 | 0,1070 | 0,0603 | 0,0023 | 0,0435 | 0,0 | 0 B | 1,00 |
| Arm 2: `AdaJEPA` | 0,3405 (-8,1 %) | 0,0024 | 0,1355 | 0,0514 | 0,0023 | 0,0479 [-0,0178, +0,0313] | 11.315,1 | 57,9 MB | 1,00 |
| Arm 3: `JEPA-TTT` | 0,2155 (-41,8 %) | **0,2073** | **0,1511** | 0,0567 | **0,0405** | **0,1139 [+0,0269, +0,1197]** | 16.640,0 | 61,5 MB | 1,00 |
| Arm 4a: `OF-JEPA` Ep. | 0,3153 (-14,9 %) | 0,0101 | 0,1077 | 0,0192 | 0,0023 | 0,0348 [-0,0276, +0,0085] | 2.003,6 | 2.048 B | 19,27 |
| Arm 4b: `OF-JEPA` Per. | 0,3054 (-17,5 %) | 0,0514 | 0,1188 | 0,0200 | 0,0023 | 0,0481 [-0,0210, +0,0322] | 1.995,5 | 2.048 B | 32,47 |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra directa; el repositorio completo ocupa 0,1 GB en disco y el adaptador en línea requiere 2.048 bytes de estado más el backbone ViT-Tiny. El entrenamiento y la evaluación se ejecutaron en una única NVIDIA L4 (10,12 GPU-horas totales).
- GPU recomendadas: NVIDIA L4 es la plataforma de referencia declarada; por tamaño del artefacto es razonable esperar que quepa en cualquier GPU consumer con unos pocos GB de VRAM, aunque no se publica la cifra exacta.
- Opciones de despliegue: inferencia PyTorch nativa; el ejemplo de inicio rápido carga el checkpoint en CPU (`map_location="cpu"`, `weights_only=False`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo del mundo de visión).
- Latencia y throughput: adaptación RLS a 17,69 µs por paso en Track A y 1.995,5 a 2.003,6 µs por paso en Track B; `JEPA-TTT` a 1.562,66 µs y 16.640,0 µs por paso respectivamente; transformer de contexto completo a 4,12 µs por paso en Track A.

## Comparativa con modelos similares

| Modelo / brazo | Estado en línea | Latencia (µs/paso) | Mejora OOD H=10 (Track A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `OF-JEPA v1 Arm D` | 2.048 B | 17,69 | +16,25 % | MIT | Hugging Face + GitHub |
| `JEPA-TTT` | 3,15 MB (Track A) / 61,5 MB (Track B) | 1.562,66 / 16.640,0 | -59,88 % | no disponible | dentro del mismo estudio |
| `AdaJEPA` | 57,9 MB | 11.315,1 | no evaluado en Track A | no disponible | dentro del mismo estudio |
| `Mesa-JEPA` v2 / Res-Mesa v2.1 | 36.864 B | 131,48 / 173,85 | +4,32 % / +10,29 % | no disponible | dentro del mismo estudio |
| Full-Ctx Transformer | 184 KB | 4,12 | -8,37 % | no disponible | dentro del mismo estudio |

No se identifican modelos externos comparables en la información disponible; la comparativa se limita a los brazos del propio estudio.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente más allá de los recibos SHA-256 declarados por el autor.
- Los resultados provienen de dos configuraciones de evaluación muy concretas (N-Body visual con horizontes H=10/H=25 y empuje planar con CEM); no se documenta generalización a otras tareas de robótica ni a otros backbones.
- En el Track B, `OF-JEPA` persistente activa la barra de parada `KILL` preregistrada ([-0,0210, +0,0322]) y su max κ llega a 32,47, señal de condicionamiento numérico elevado.
- `JEPA-TTT` sufre una deriva nominal del -41,80 % en el Track B, por lo que su mejora en planificación desplazada tiene un coste claro en el régimen nominal.
- `JEPA-TTT` colapsa en el Track A (-59,88 % en OOD H=10), lo que limita su uso en predicción en lazo abierto.
- No se especifican sesgos, idiomas ni comportamiento en dominios fuera de física 2D/N-Body; no es un modelo de propósito general.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero no hay garantías de soporte ni de mantenimiento del repositorio.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de predicciones latentes erróneas fuera del dominio de entrenamiento; el adaptador RLS puede sobreajustar al residuo local si la dinámica cambia bruscamente.

## Enlaces

- Hugging Face: https://huggingface.co/ric912/of-jepa
- Código y informe completo: https://github.com/richardcheam/OF-JEPA (tag `v3.0-complete-closeout`)
