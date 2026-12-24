# wolframko/dota-world-model

## Resumen

Dota World Model (también denominado `dota-world` v4 Frontier y `DotaSim-v4`) es un modelo del mundo causal de código abierto para Dota 2 desarrollado por el usuario `wolframko`. Su objetivo es modelar la evolución del estado de una partida de Dota 2 a partir de repeticiones nativas de Source 2 (`PBDEMS2`), incluyendo la información parcial que un jugador percibe (fog of war), y predecir eventos futuros como la probabilidad de victoria, muertes de héroes, objetivos o trayectorias de unidades enemigas.

El sistema combina un conjunto de modelos Transformer entidad-temporal con arquitectura JEPA (Joint Embedding Predictive Architecture) de 58,45M y 101,42M de parámetros, ensamblados en una versión "Deep Ensemble" de 218,3M de parámetros, junto con una pila nativa en Rust y kernels Triton/CUDA para el parseo de repeticiones y la carga de datos. Se entrenó sobre repeticiones profesionales y de pubs de alto MMR de los parches 7.35 a 7.42 (2024-2026) y se valida con una partición estricta temporal: entrenamiento hasta el parche 7.41 y evaluación en el 7.42.

Su relevancia actual radica en que propone un simulador neuronal condicionado por acciones (`DotaSim-v4`) con capacidad de planificación táctica estilo MuZero y demuestra, mediante descomposición epistémica/aleatoria, que más del 99,5% de la incertidumbre restante corresponde al límite bayesiano de los sensores de 16 canales, lo que lo convierte en una referencia metodológica para modelos del mundo con observabilidad parcial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entity-Temporal Transformer (JEPA) con U-Net de atención cruzada multi-escala (`16×16` + `8×8`) y cabeza de simulación condicionada por acciones (`DotaSim-v4`) |
| Parametros totales | 58,45M y 101,42M (variantes Frontier); 218,3M en el ensamble profundo de 3 modelos |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo orientado a ventanas temporales de fotogramas a 4 Hz; objetivos a +5s/+15s/+60s/+120s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; modela estado de partidas de Dota 2) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 5,6 GB; pila PyTorch + extensiones Rust/Triton) |

## Arquitectura y entrenamiento

El modelo se apoya en una tubería propia de procesamiento de repeticiones. El crate `dota-parser` (`DWM2`, 1.920 bytes por fotograma) implementa un parser nativo en Rust basado en `source2-demo 0.6.2` que convierte `.dem.bz2`, `.dem.zst` y `.tar` en registros `FrameRecordV2` alineados a 64 bytes, con microcinemática de héroes a 4 Hz (posición, orientación, visibilidad, estado vivo, teletransporte, humo y runas), oleadas de súbditos en tres carriles, pings de radar por muertes de súbditos en la propia línea a 8 por segundo, 10 mensajeros, 16 sectores neutrales de 4×4, 36 edificios, 16 centinelas, Roshan y órdenes de jugador-espectador. El parser procesa una repetición completa de 41 minutos en 0,88 s. El crate `dota-loader` proporciona un DataLoader con `mmap` sin GIL que construye un radar submarino de 16 canales a 64×64 con exclusiones de visibilidad a 10 s y 30 s, muertes de súbditos en intervalos 0-5s, 6-15s y 16-30s, rastros de mensajeros enemigos a 12 s, puntos calientes del reloj de objetivos (runas, loto, sabiduría, atormentador, acumulaciones), trayectorias de aproximación enemigas con último avistamiento a 8 s y potencial de humo/teletransporte. La fuga de información cero se verifica con `cargo test --release` (50/50 comprobaciones idénticas bit a bit).

El modelo `DotaWorldModelV4` integra un Transformer entidad-temporal con `d=512/640`, un codificador de parche VDF anclado a los parches 7.35-7.42, una U-Net conjunta de 5 enemigos con atención cruzada dual (`16×16` y `8×8`) sobre los 16 canales, mediana geométrica de Weiszfeld, una cabeza causal de proximidad de combate para muertes a +15 s, el simulador neuronal `DotaSim-v4` condicionado por acciones y un `PatchLoRA` equilibrado 50/50 entre profesionales y pubs a lo largo de 7 días. Los kernels Triton 3.8 para `sm_120` implementan atención de entidades con sesgo de distancia por pares fusionada y regularizador `SIGReg` (LeJEPA) fusionado. El entrenamiento se realizó en NVIDIA RTX PRO 6000 Blackwell con una utilización media de GPU del 93,5-94,1% (p50 del 96%). No se detalla el número total de tokens ni la composición exacta del dataset, aunque se citan los datasets `wolframko/dota2-parsed-v2`, `wolframko/dota2-pubs-raw` y `wolframko/dota2-replays-raw`.

## Capacidades

- Predicción de probabilidad de victoria calibrada (`P(win)`) por estado de partida, superando a GBDTs externos como LightGBM, XGBoost y CatBoost.
- Predicción de trayectorias y ocupación de unidades enemigas bajo niebla de guerra (radar submarino de 16 canales) con mapas de credibilidad del 80% de área entre el 8,98% y el 9,38% y captura empírica del 82,1-84,9%.
- Simulación neuronal condicionada por acciones (`DotaSim-v4`) a +5 s y +15 s con despliegues autorregresivos de 3 pasos.
- Predicción de muertes de héroes a +15 s (AUC 0,9499; 0,9442 para vivos) y de objetivos Roshan a +60 s (AUC 0,9596-0,9635) y a +120 s (AUC 0,9331-0,9395).
- Intervenciones causales contrafactuales: `do(BKB)` reduce el riesgo de muerte en el 99,8% y eleva `P(win)` en el 92,4%; un choque de -30% de oro neto reduce `P(win)` en el 100,0%; una emboscada de 3 enemigos a 200 unidades eleva el riesgo de muerte a +15 s en el 99,9% (+58,6% de salto de probabilidad).
- Planificación táctica de acciones de equipo estilo MuZero que encuentra una política estrictamente mejor a 15 s en el 95,7% de las peleas de equipo.
- Descomposición epistémica/aleatoria de la incertidumbre, útil para distinguir error de modelo de ruido irreducible.
- Generación de un informe HTML interactivo con entrenador estilo Stockfish y radar submarino a partir de una única orden sobre un `.dem`/`.dem.bz2`/`.dem.zst`.
- No se documentan capacidades de generación de texto libre, código, matemáticas ni multilingüismo: es un modelo del mundo específico de dominio.

## Casos de uso

- Análisis postpartida automatizado: procesar una repetición con el parser Rust y el modelo para obtener probabilidades de victoria por estado, mapas de calor de ocupación enemiga bajo niebla de guerra y eventos predichos (muertes, Roshan), sustituyendo revisiones manuales.
- Entrenador interactivo para jugadores: la CLI `dota_coach_cli.py` convierte una repetición completa en un HTML con entrenador estilo Stockfish y radar submarino en torno a 1,05 s de extremo a extremo, permitiendo revisar decisiones en contexto.
- Planificación táctica en tiempo real (estudio): usar `DotaSim-v4` como simulador neuronal para evaluar políticas de acción a 15 s en peleas de equipo con búsqueda tipo MuZero, aplicable a investigación en agentes y videojuegos.
- Evaluación de estrategias de apuestas y mercados de predicción: las probabilidades calibradas de victoria alcanzan un ROI fraccional Kelly del +10,42% en profesionales 7.42 (n=290 partidas) y +14,66% en pubs de alto MMR (n=884), útil como referencia para validar modelos probabilísticos.
- Investigación en modelos del mundo con observabilidad parcial: el radar submarino de 16 canales y la demostración del límite bayesiano (99,56% de la entropía total es irreducible) sirven de banco de pruebas para métodos JEPA y de descomposición epistémica/aleatoria.
- Desarrollo de asistentes de espectador en directo: el modelo consume repeticiones en bruto a 37.292 pasos de héroe por segundo (unas 310 veces el tiempo real por lote) y puede alimentar visualizadores HTML con despliegues de imaginación de peleas a +15 s.
- Detección de jugadas anómalas o errores de posicionamiento: las trayectorias predichas y las cabezas de muerte a +15 s permiten señalar estados de alto riesgo en revisiones de equipo.
- Pipeline de análisis de parches: con `PatchLoRA` y la partición temporal estricta se pueden estudiar cambios de meta entre los parches 7.35 y 7.42.

## Benchmarks y rendimiento

| Evaluacion | Resultado Dota World Model v4 | Referencia comparable |
|---|---|---|
| Log-loss `P(win)` profesional 7.42 (5.355 estados pares) | 0,6285 (AUC 0,6814; LL_all 0,4948) | LightGBM 0,6410; XGBoost GPU 0,6410; CatBoost GPU 0,6425 |
| Log-loss `P(win)` pubs alto MMR 7.42 (1.080 partidas) | 0,6613 | LightGBM: -0,0087 frente al modelo |
| ROI fraccional Kelly profesional (n=290, vig 2%) | +10,42% (60,0% de acierto, 1,83× banca, p=0,0158) | no disponible |
| ROI fraccional Kelly pubs (n=884, vig 2%) | +14,66% (57,5% de acierto, 6,91× banca, p<0,00025) | no disponible |
| Error de mapa bajo niebla (ventana 10-30 s, ensamble 218,3M) | 1.870,9 u pubs / 1.981,4 u profesionales | Filtro de partículas bayesiano físico de 16 canales: 2.698,0 u / 2.783,9 u |
| Área de mapa creíble al 80% | 8,98-9,38% (captura empírica 82,1-84,9%) | 31,6% (filtro de partículas bayesiano) |
| Descomposición epistémica | JSD epistémica 0,0272 nats (0,44% de la entropía total) | no disponible |
| Simulación +5 s (`DotaSim-v4`) | Error de posición 7,83 u (6,23 u en 101,4M XL), MAE de HP 3,42%, MAE de oro neto 106 g, AUC de muerte 0,9948 | no disponible |
| Simulación +15 s (3 pasos autorregresivos) | Error de posición 21,76 u, MAE de HP 6,82%, MAE de oro neto 210 g | no disponible |
| AUC de muerte de héroe a +15 s | 0,9499 (0,9442 para vivos) | no disponible |
| AUC Roshan | +60 s: 0,9596-0,9635; +120 s: 0,9331-0,9395 | no disponible |
| Rendimiento en NVIDIA RTX PRO 6000 Blackwell | 93,5-94,1% de uso medio de GPU en entrenamiento; 79,3 ms núcleo con CUDA Graph; 183,2 ms inferencia completa de 4 cabezas sobre repetición de 45 min; 0,88 s parseo + 169,7 ms inferencia en CLI | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje natural, dado que el modelo no es un LLM generalista.

## Requisitos de hardware

- El modelo se entrenó y evaluó en NVIDIA RTX PRO 6000 Blackwell (`sm_120`) con CUDA Graph y kernels Triton específicos para esa arquitectura; no se proporcionan requisitos mínimos de VRAM para las variantes de 58,45M, 101,42M o 218,3M.
- VRAM estimada para inferencia: no disponible.
- GPUs recomendadas: no disponible; se cita la RTX PRO 6000 Blackwell como plataforma de entrenamiento y se depende de `sm_120` para los kernels Triton personalizados, por lo que GPU consumer con esa arquitectura no están verificadas en la documentación.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la vía indicada es la pila propia Rust + Triton/CUDA y el script `scripts/dota_coach_cli.py`.
- Latencia y throughput estimados: 79,3 ms de núcleo con CUDA Graph y 183,2 ms para inferencia completa de 4 cabezas sobre una repetición de 45 minutos; CLI de extremo a extremo en 1,05 s; 37.292 pasos de héroe por segundo en GPU (unas 310 veces el tiempo real por lote).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dota World Model v4 (este) | 58,45M / 101,42M / 218,3M (ensamble) | Ventanas temporales a 4 Hz; objetivos +5s a +120s | Log-loss `P(win)` 0,6285 en profesionales 7.42; error de radar 1.870,9 u; AUC muerte +15 s 0,9499 | Apache 2.0 | Hugging Face (`wolframko/dota-world-model`) |
| Filtro de partículas bayesiano físico de 16 canales | no disponible (no neuronal) | 10-30 s sin observación | 2.698,0 u pubs / 2.783,9 u profesionales; 31,6% de área | no disponible | Referencia interna de la documentación |
| LightGBM | no disponible (GBDT) | Estado tabular | Log-loss 0,6410 | no disponible | Línea base de comparación |
| XGBoost GPU | no disponible (GBDT) | Estado tabular | Log-loss 0,6410 | no disponible | Línea base de comparación |
| CatBoost GPU | no disponible (GBDT) | Estado tabular | Log-loss 0,6425 | no disponible | Línea base de comparación |

No se han localizado en la documentación modelos comparables publicados de terceros para esta tarea concreta; las únicas referencias disponibles son las líneas base internas del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el modelo está sesgado por construcción al dominio de Dota 2 y a las versiones 7.35-7.42, por lo que su validez fuera de ese rango de parches es incierta.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones de trayectoria y eventos son estimaciones probabilísticas; en ventanas de 10-30 s sin observación persiste un 0,44% de incertidumbre epistémica y el 99,56% restante es irreducible, de modo que las predicciones no deben tratarse como observaciones reales.
- Limitaciones de contexto e idioma: no es un modelo de lenguaje; no procesa texto libre ni tiene capacidades multilingües documentadas. No se especifica la longitud máxima de secuencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el entrenamiento se basa en repeticiones de partidas de Dota 2, cuyo uso está sujeto a los términos de Valve; conviene revisar esa dependencia antes de comercializar.
- Caveats para producción: el repositorio pesa 5,6 GB y las dependencias del parser son específicas de Source 2 (`source2-demo 0.6.2`), lo que acopla la tubería a los formatos de repetición y a los cambios de parche. Los kernels Triton están especializados en `sm_120` y su portabilidad a otras GPU no está demostrada. El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de mantenimiento continuado. No se documentan cuantizaciones, formatos de pesos estándar ni soporte de servidores de inferencia comunes, lo que complica su integración en infraestructuras ajenas a la pila del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/dota-world-model
- Datasets citados: https://huggingface.co/datasets/wolframko/dota2-parsed-v2
- Datasets citados: https://huggingface.co/datasets/wolframko/dota2-pubs-raw
- Datasets citados: https://huggingface.co/datasets/wolframko/dota2-replays-raw
- Informe v4 Frontier Scaling Laws, Bayes Proof y DotaSim-v4: `docs/research/09-v4-frontier-scaling-and-simulator.md` (dentro del repositorio del modelo)
- Informe v3 5-Judge: `docs/research/08-v3-sota-world-model.md` (dentro del repositorio del modelo)
- Informe v1: `docs/research/07-final-results.md` (dentro del repositorio del modelo)
- Benchmark público congelado 7.42: `benchmarks/dota2_benchmark_742.parquet` (dentro del repositorio del modelo)
- Visualizador HTML del despliegue de pelea a +15 s de DotaSim-v4: `reports/dotasim_v4_teamfight_rollout.html` (dentro del repositorio del modelo)
- No se ha encontrado paper, blog externo ni repositorio independiente en la búsqueda web.
