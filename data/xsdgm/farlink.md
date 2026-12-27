# xsdgm/FARLINK

## Resumen

FARLINK (Fast Age- and Reliability-Aware Multi-Hop Relay with Error-Robust ε-RNG-CBF) es una política de control preentrenada para robótica multi-agente, desarrollada por el usuario xsdgm. Concretamente, se trata de un checkpoint de pesos PyTorch (`v92_best.pt`) de la arquitectura `RelayActorCritic` con variante `gat_relay_attention_v8`, entrenada para coordinar una flota de UAV (drones) que actúan como repetidores aéreos seguros para guiar a un UGV (vehículo terrestre no tripulado) en entornos de campo con comunicaciones multi-salto degradadas.

El problema que resuelve es la guía segura de un UGV en escenarios con pérdida de paquetes, retardos, apagones temporales de radio y errores acotados de localización por salto, manteniendo al mismo tiempo una separación mínima entre UAV (15 m) y un rango de comunicación de 95 m. Es relevante ahora porque aborda la robustez comunicacional en robótica cooperativa aire-tierra mediante un grafo cooperativo sin identificadores, atención topológica local acotada (GAT) y una memoria de relay multi-salto con compuertas de fiabilidad basadas en edad, saltos e incertidumbre, todo combinado con un escudo de seguridad distribuido ε-RNG-CBF.

El modelo es extremadamente pequeño (205.128 parámetros y 2,56 MB en disco), lo que lo hace viable en hardware embebido de UAV/UGV, y su licencia MIT facilita su reutilización comercial e investigación. Está entrenado sobre un conjunto sintético de 480 episodios (`v92_mixed_shapes`, 301.191 pasos conjuntos) y evaluado sobre 24 rutas reales suizas con LiDAR aéreo y datos de OSM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `RelayActorCritic` (variante `gat_relay_attention_v8`, `relay_attention="full"`, `actor_input_version=2`, `feature_version=8`) |
| Parametros totales | 205.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre grafo cooperativo y cache de relay multi-salto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pt` en fp32/flotante nativo) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, 2,56 MB, `v92_best.pt`, SHA-256 `2af5147eb76c313e3d514316baea1831708b51e7f8576da4b2a51ad35c768e60`) |

## Arquitectura y entrenamiento

FARLINK emplea una arquitectura actor-crítico (`RelayActorCritic`) pensada para control descentralizado de una flota de N=3 UAV que sirven de repetidores aéreos para un UGV. La política combina tres mecanismos principales: (1) un grafo cooperativo sin identificadores (ID-free), evitando dependencia de IDs de agente que no son estables bajo pérdidas; (2) un módulo GAT (Graph Attention Network, `gat_relay_attention_v8`) con atención topológica local y acotada; y (3) una atención cruzada sobre una memoria de relay multi-salto al estilo TGAT, con compuertas de fiabilidad basadas en edad (age), número de saltos (hop) e incertidumbre. Sobre la salida de la política se aplica un escudo de seguridad distribuido ε-RNG-CBF (Control Barrier Function robusta a errores y retardos), que impone separaciones inter-UAV de 15 m y garantiza rangos de comunicación de 95 m.

El entrenamiento se realizó con MAPPO (Multi-Agent PPO) sobre el conjunto `v92_mixed_shapes`, compuesto por 480 episodios y 301.191 pasos conjuntos en 30 lotes del optimizador (configuración en `v92_config.json`). El checkpoint publicado corresponde al episodio 384 de 480, con puntuación de validación 1010,53 y 24/24 llegadas en validación. No se reporta información sobre datasets externos, RLHF/DPO (no aplica en dominio robótico) ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Control cooperativo multi-UAV para guía segura de un UGV en entornos de campo (off-road).
- Mantenimiento de conectividad multi-salto bajo canales con pérdida (`loss=0.5`), jitter (`6`), ruido de localización (`0.25 m`), retardo (`0.15 s`) y apagones temporales de radio (p. ej. 120 s de blackout entre pasos 80 y 200).
- Política descentralizada con grafo cooperativo sin identificadores, apta para flotas con número variable de UAV.
- Escudo de seguridad ε-RNG-CBF integrado en la inferencia que evita colisiones (15 m entre UAV) y roturas de conectividad (95 m).
- Razonamiento de asignación de relay multi-salto basado en edad, saltos e incertidumbre.
- No es un modelo lingüístico: no realiza generación de texto, código, matemáticas, visión ni tool calling/function calling.

## Casos de uso

- Reconocimiento y guía de una columna de UGV en zona de montaña o bosque con cobertura intermitente: la política despliega 3 UAV como repetidores multi-salto siguiendo la ruta del UGV, manteniendo siempre la conectividad bajo el límite de 95 m por salto.
- Búsqueda y rescate en entornos sin infraestructura de comunicaciones: FARLINK permite que el UGV mantenga enlace con un puesto de mando a través de la cadena UAV-UGV pese a apagones temporales de radio (como el escenario S2 con 120 s de blackout).
- Inspección de líneas eléctricas o vías férreas con UAV rodeando al UGV: la política gestiona la geometría de formación (separación ≥ 15 m) y la calidad del enlace simultáneamente.
- Operaciones de defensa y seguridad con comunicaciones jammeadas o intermitentes: FARLINK está entrenado explícitamente con pérdida de paquetes, jitter y retardos, y supera a baselines (C-ADMM cae al 4,2 % de éxito en S2, frente al 70,8 % de FARLINK).
- Simulación e investigación en seguridad robótica: el checkpoint sirve como referencia para evaluar técnicas CBF (Control Barrier Functions) distribuidas en problemas de guiado aire-tierra.
- Integración en plataformas embebidas: con solo 205.128 parámetros y 2,56 MB de pesos, es viable ejecutar la política en ordenadores de vuelo tipo Jetson Nano o Raspberry Pi en UAV de pequeño tamaño.
- Benchmark de algoritmos multi-agente: el entorno y métricas (SPL, tasa de éxito, violaciones) permiten comparar nuevos métodos MAPPO/GAT frente a FARLINK en las 24 rutas suizas de referencia.

## Benchmarks y rendimiento

Resultados en las 24 rutas reales suizas (Pfannenstiel + Katzensee, 12 cada una) con N=3 UAV y stack de control UGV unificado (`--ugv-mode unified`). Éxito estricto = llegada del UGV sin violaciones de separación (<15 m), sin violaciones de suelo ni roturas de conectividad (>95 m). Episodios con violación reciben SPL=0.

Escenario S0 (comunicación ideal sin restricciones, `comm_range=1500 m`, sin perturbaciones):

| Método | Éxito (%) | Conectividad (%) | Violaciones (pasos) | SPL |
| --- | :---: | :---: | :---: | :---: |
| FARLINK (Ours) | 87,5 (21/24) | 100,0 | 0 | 0,830 |
| CommReg-GAT-MAPPO | 83,3 (20/24) | 100,0 | 0 | 0,787 |
| UGV-IPP | 91,7 (22/24) | 100,0 | 0 | 0,869 |
| C-ADMM | 87,5 (21/24) | 100,0 | 0 | 0,854 |

Escenario S1 (rango de comunicación restringido, `comm_range=95 m`, sin perturbaciones):

| Método | Éxito (%) | Conectividad (%) | Violaciones (pasos) | SPL |
| --- | :---: | :---: | :---: | :---: |
| FARLINK (Ours) | 87,5 (21/24) | 100,0 | 0 | 0,833 |
| CommReg-GAT-MAPPO | 79,2 (19/24) | 100,0 | 0 | 0,744 |
| UGV-IPP | 50,0 (12/24) | 100,0 | 0 | 0,484 |
| C-ADMM | 83,3 (20/24) | 100,0 | 0 | 0,807 |

Escenario S2 (red weak-Net + apagón total de 120 s; `loss=0.5`, `jitter=6`, `noise=0.25 m`, `delay=0.15 s`, `blackout=[80, 200)`):

| Método | Éxito (%) | Conectividad (%) | Violaciones (pasos) | SPL |
| --- | :---: | :---: | :---: | :---: |
| FARLINK (Ours) | 70,8 (17/24) | 100,0 | 0 | 0,679 |
| CommReg-GAT-MAPPO | 41,7 (10/24) | 100,0 | 22 | 0,408 |
| UGV-IPP | 50,0 (12/24) | 98,9 | 120 | 0,476 |
| C-ADMM | 4,2 (1/24) | 99,9 | 268 | 0,042 |

La principal ventaja de FARLINK es su robustez en S2: mantiene 70,8 % de éxito y 100 % de conectividad con cero violaciones, mientras los baselines pierden entre 22 y 268 pasos por violaciones.

## Requisitos de hardware

- Tamaño de pesos: 2,56 MB (PyTorch `.pt`), 205.128 parámetros. No requiere cuantización; el checkpoint ocupa una fracción mínima de VRAM/RAM.
- VRAM estimada para inferencia: menos de 1 GB en GPU. Viable también en CPU y en plataformas embebidas (Jetson Nano, Raspberry Pi con PyTorch).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; no se necesita A100/H100 para la inferencia. Por el tamaño, una CPU también da latencias de milisegundos.
- Cabe en cualquier GPU consumer y en hardware embebido de UAV/UGV.
- Opciones de despliegue: PyTorch nativo (librería `farlink` con `load_policy`); exportación a TorchScript/ONNX viable pero no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se esperan latencias sub-milisegundo por paso en GPU y de pocos milisegundos en CPU.

## Comparativa con modelos similares

FARLINK se compara con tres baselines clásicos de coordinación aire-tierra en el benchmark Wilderness (los mismos que reporta el autor en la model card). Los baselines no son checkpoints liberados en Hugging Face, sino métodos de referencia en el dominio.

| Modelo / método | Parámetros | Tipo | Contexto | Éxito S2 (%) | Licencia | Disponibilidad |
| --- | --- | --- | --- | :---: | --- | --- |
| FARLINK (`v92_best.pt`) | 205.128 | Política MAPPO + GAT + CBF ε-RNG | Grafo cooperativo multi-salto (no aplica contexto textual) | 70,8 | MIT | Hugging Face (xsdgm/FARLINK) |
| CommReg-GAT-MAPPO | no disponible | Baseline MAPPO con GAT | no disponible | 41,7 | no disponible | no disponible |
| UGV-IPP | no disponible | Planificación informativa (IPP) | no disponible | 50,0 | no disponible | no disponible |
| C-ADMM | no disponible | Optimización distribuida ADMM | no disponible | 4,2 | no disponible | no disponible |

No se reportan benchmarks frente a otros modelos de robótica multi-agente publicados (como políticas de RL estándar en PyBullet/Gym o políticas MAPPO genéricas); los únicos datos son los tres baselines del benchmark propio del autor.

## Limitaciones y advertencias

- Dominio muy específico: solo es válido para coordinación aire-tierra con N=3 UAV y un UGV. No es transferible de forma directa a otras tareas robóticas sin reentrenamiento.
- Entrenamiento limitado: 480 episodios y 301.191 pasos conjuntos, con una única configuración (`v92_mixed_shapes`). La generalización fuera del conjunto de rutas suizas (Pfannenstiel + Katzensee) no está demostrada.
- La evaluación se realizó sobre 24 rutas; el tamaño de muestra limita la significancia estadística de las diferencias (p. ej. 1 episodio de diferencia = 4,2 puntos porcentuales).
- Dependencia del escudo ε-RNG-CBF: las garantías de seguridad (15 m entre UAV, 95 m de conectividad) provienen del escudo, no solo de la política; desactivarlo en producción puede degradar drásticamente el rendimiento.
- Licencia MIT: uso comercial permitido, pero sin garantía de idoneidad para aplicaciones críticas (drones tripulados, defensa, aviación civil) sin validación adicional.
- Repositorio recién creado (27 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia comunitaria de reproducibilidad ni de mantenimiento a largo plazo.
- No se publican datos sobre sesgos, robustez adversarial, ni comportamiento bajo canales fuera de la distribución de entrenamiento (por ejemplo, interferencias GPS o ataques maliciosos en la red).
- El autor no publica latencias en hardware real; cualquier uso en tiempo real debe medirse en la plataforma destino.

## Enlaces

- Hugging Face: https://huggingface.co/xsdgm/FARLINK
- Repositorio de código: https://github.com/xsdgm/FARLINK
- Checkpoint principal: `v92_best.pt` (SHA-256 `2af5147eb76c313e3d514316baea1831708b51e7f8576da4b2a51ad35c768e60`)
- Configuración de entrenamiento: `v92_config.json`
- Metadatos de entrenamiento: `progress.json`
- Figura comparativa S0/S1/S2: `fig_s0_s1_s2_comparison.png`
- Otros enlaces (papers, blog, demo): no disponibles en la información proporcionada.
