# pgodlews/neve-evening-frost

## Resumen
Névé Evening Frost es un conjunto de modelos neuronales para la predicción de heladas primaverales nocturnas (nowcasting de mínima al amanecer) a partir de datos disponibles en la tarde-noche previa: curva de enfriamiento de un termómetro o logger de campo entre las 15 UTC y las 18, 21 o 23 UTC, variables meteorológicas regionales de ERA5 restringidas causalmente a horas anteriores a la emisión y, opcionalmente, un histórico de 14 noches de la primavera anterior en la misma ubicación. Lo desarrolla el usuario pgodlews bajo el identificador de proyecto "neve", orientado a viticultura y agricultura.

El modelo resuelve una decisión operativa concreta: un viticultor con un sensor barato debe decidir antes de acostarse si la temperatura caerá por debajo de 0 °C o de −2 °C al amanecer. Devuelve la mínima predicha al amanecer (en resolución horaria y en reloj subhorario nativo), una banda de incertidumbre (`sigma`) y probabilidades de helada. El aviso principal es a las 18 UTC (seis de la tarde), donde el modelo reduce el error de mínima al amanecer entre 0,50 y 0,76 °C frente a extrapolar la tendencia del termómetro.

El paquete incluye checkpoints para distintos horizontes (18, 21 y 23 UTC), variantes sin histórico previo para emplazamientos nuevos, una variante entrenada solo con Francia e Italia para demostrar transferencia transfronteriza y una ablación negativa publicada de forma explícita. El repositorio indica un tamaño de 0,0 GB y no se han registrado descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en PyTorch, descrita como "ensemble" en el código de inferencia; el modelo card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; ventanas de entrada concretas: secuencia de logger de 7 pasos horarios (15–21 UTC), secuencia ERA5 de 13 pasos horarios (09–21 UTC) y hasta 22 rasgos estáticos de terreno y meteorología diurna |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo numérico de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (inferencia con PyTorch) |

## Arquitectura y entrenamiento
El modelo es un predictor de series temporales entrenado en PyTorch que consume cuatro bloques de entrada: una secuencia del logger de campo (forma `(1, 7, 6)` en el ejemplo del README, correspondiente a 15–21 UTC), un vector escalar (forma `(1, 13)`) con tendencias de enfriamiento, calendario y país, una secuencia ERA5 causal (forma `(1, 13, 11)`, correspondiente a 09–21 UTC) y un bloque estático de 22 rasgos con terreno y meteorología diurna hasta las 17 UTC. La salida incluye mínima predicha al amanecer en resolución horaria y en reloj subhorario nativo, desviación `sigma` y probabilidades de helada por debajo de 0 °C y de −2 °C.

La exigencia de causalidad es central: el autor indica que se verificó con 12 tests automatizados de causalidad bit a bit que el modelo no emplea ningún dato posterior a la hora de emisión. El histórico opcional de 14 noches de la primavera anterior (`b3_full_*`) se usa como memoria previa del emplazamiento. Parte del entrenamiento integra recalibración de Platt y predicción conformal por split, con intervalos de cobertura bilateral objetivo del 90 %. No se detalla en la información disponible el número de tokens, la composición completa del conjunto de datos ni si se empleó RLHF o DPO; los conjuntos referenciados son `pgodlews/neve-era5` y `pgodlews/neve-cosmos-uk`.

## Capacidades
- Predicción de la temperatura mínima al amanecer a partir de observaciones de la tarde-noche, con salida en resolución horaria y en reloj subhorario nativo.
- Estimación de incertidumbre mediante `sigma` e intervalos conformales con cobertura empírica del 88,3 % al 91,8 % para un objetivo del 90 % en recalibración 2024–2026.
- Probabilidades de helada para dos umbrales: por debajo de 0 °C y por debajo de −2 °C.
- Predicción causal estricta: no emplea información posterior a la hora de emisión.
- Tres horizontes de emisión: 18 UTC (seis de la tarde), 21 UTC (nueve de la noche) y 23 UTC (once de la noche).
- Modo con histórico de 14 noches previas de la pasada primavera y modo sin histórico para emplazamientos nuevos.
- Transferencia geográfica demostrada con una variante entrenada solo en Francia e Italia (sin datos del Reino Unido).
- Evaluación publicada de una ablación negativa (red neuronal solo con termómetro).

## Casos de uso
- Aviso temprano de helada en viñedos a las 18 UTC: el checkpoint `b3_full_18utc` reduce el error de mínima al amanecer entre 0,50 y 0,76 °C frente a la extrapolación de la tendencia del termómetro, lo que permite activar aspersores, velas o ventiladores con cinco horas más de antelación que un aviso a medianoche.
- Gestión de costes en protección antirroselada: con probabilidades calibradas de helada por debajo de 0 °C y −2 °C, el productor puede condicionar el encendido de sistemas de calefacción de combustión a un umbral de probabilidad, evitando noches de operación innecesaria.
- Emplazamientos de nueva plantación sin histórico previo: el checkpoint `b1_synoptic_21utc` funciona sin la memoria de 14 noches y obtiene 1,429 °C de MAE en Inglaterra, frente a 1,419 °C de `b3_full`, por lo que es adecuado cuando no existe pasada primavera registrada.
- Transferencia entre países: la variante `b1_synoptic_fr_it_zeroshot_21utc`, entrenada solo con Francia e Italia, supera en MAE al modelo entrenado en Reino Unido (`F148`) en los tres horizontes, útil para desplegar en regiones sin datos locales etiquetados.
- Integración en un sistema de registro de campo con sensores de bajo coste: las entradas se limitan a la curva del logger y a variables ERA5 y de terreno, de modo que un flujo nocturno por lotes puede procesar decenas de miles de noches (la evaluación cubre 37 600 noches en 160 estaciones) sin hardware especializado.
- Investigación en predicción de series temporales con incertidumbre: el repositorio publica los CSV de resultados en `results/`, la recalibración y los intervalos conformales, y sirve como referencia reproducible para comparar enfoques solo-termómetro frente a enfoques con meteorología regional.
- Auditoría metodológica de modelos meteorológicos: la inclusión deliberada de la ablación negativa permite evitarla como base de un producto y documenta que una red neuronal sin contexto sinóptico puede perder frente a una regresión lineal de cuatro variables.

## Benchmarks y rendimiento
Los resultados proceden de evaluación fuera de muestra en 37 600 noches de 2023 a 2026 en 160 estaciones, con años futuros retenidos y celdas ERA5 no vistas.

| País | n noches | Modelo (21 UTC) | MAE (°C) | Brier (<0 °C) | Brier nativo | MAE 18 UTC (°C) |
|---|---:|---|---:|---:|---:|---:|
| Inglaterra | 6 328 | F148_trend / F149 (lineal) | 1,707 | 0,02490 | 0,02597 | 2,584 |
| Inglaterra | 6 328 | ablation_a2_logger_only (negativo) | 1,633 | 0,02686 (peor) | 0,02818 | — |
| Inglaterra | 6 328 | GBDT_synoptic_pooled | 1,445 | 0,02321 | 0,02403 | — |
| Inglaterra | 6 328 | b1_synoptic | 1,429 | 0,02219 | 0,02286 | — |
| Inglaterra | 6 328 | b3_full | 1,419 | 0,02191 | 0,02230 | 1,821 |
| Francia | 22 542 | F148_trend / F149 (lineal) | 1,663 | 0,01981 | 0,02202 | 2,541 |
| Francia | 22 542 | ablation_a2_logger_only (negativo) | 1,624 | 0,02120 (peor) | 0,02340 | — |
| Francia | 22 542 | GBDT_synoptic_pooled | 1,342 | 0,01983 | 0,02152 | — |
| Francia | 22 542 | b3_full | 1,362 | 0,01857 | 0,02042 | 1,799 |
| Tirol del Sur | 8 730 | F148_trend / F149 (lineal) | 1,447 | 0,02552 | 0,02744 | 1,993 |
| Tirol del Sur | 8 730 | GBDT_synoptic_pooled | 1,150 | 0,02407 | 0,02480 | — |
| Tirol del Sur | 8 730 | b3_full | 1,141 | 0,02357 | 0,02465 | 1,497 |

Otros datos de rendimiento declarados: `b3_full` a 21 UTC obtiene 100 % de victorias en bootstrap de F153 en Inglaterra, Francia e Italia; a 23 UTC obtiene 1,12 °C de MAE en Inglaterra, 1,11 °C en Francia y 0,92 °C en Italia. En recalibración de Platt anidada 2024–2026 con predicción conformal por split, `b3_full` supera el Brier de F151 en todos los países, con cobertura bilateral del 90 % entre el 88,3 % y el 91,8 % e intervalos entre 0,77 y 1,00 °C más estrechos que F148. A 18 UTC, el modelo captura más del doble de eventos de helada del 5 % más extremo en Inglaterra (34 frente a 89). No se han publicado benchmarks de tipo MMLU, HumanEval o GSM8K porque el modelo no es un LLM.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El formato de entrada es pequeño (secuencias de 7 y 13 pasos y vectores de 11 a 22 rasgos), lo que sugiere requisitos muy bajos, pero no hay datos de tamaño de pesos ni de memoria.
- GPU recomendadas: no disponibles. No hay indicaciones de GPU objetivo en la model card.
- Ejecución en GPU de consumo: previsiblemente viable dado el tamaño de las entradas y el hecho de que no se documenta necesidad de aceleración especial, pero no hay confirmación en la información disponible.
- Opciones de despliegue: inferencia en PyTorch con la clase `EveningFrostEnsemble` de `modeling_evening_frost` y carga de checkpoints safetensors mediante `from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores estándar de LLM, que no serían aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La evaluación procesa 37 600 noches en modo offline, pero no se publica tiempo por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | MAE 21 UTC EN (°C) | MAE 21 UTC FR (°C) | MAE 21 UTC IT (°C) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| b3_full (este repo) | Red neuronal con logger, ERA5 causal, terreno e histórico de 14 noches | 1,419 | 1,362 | 1,141 | MIT | Hugging Face |
| b1_synoptic | Red neuronal con logger y ERA5 causal, sin histórico | 1,429 | no disponible | no disponible | MIT | Hugging Face (mismo repo) |
| GBDT_synoptic_pooled | Árboles con refuerzo de gradiente sobre variables sinópticas | 1,445 | 1,342 | 1,150 | no disponible | no disponible |
| F148_trend / F149 | Línea base lineal de tendencia del termómetro | 1,707 | 1,663 | 1,447 | no disponible | no disponible |
| ablation_a2_logger_only | Red neuronal solo con termómetro (resultado negativo) | 1,633 (Brier peor) | 1,624 (Brier peor) | no disponible | MIT | Hugging Face (mismo repo) |

No se han encontrado en la información proporcionada modelos externos comparables de nowcasting de helada publicados en Hugging Face.

## Limitaciones y advertencias
- No usar `ablation_a2_logger_only_21utc` para probabilidades de helada: el propio autor lo documenta como experimento fallido, con Brier de 0,02686 en Inglaterra y 0,02120 en Francia, peor que una ecuación lineal de cuatro variables. Un GBDT solo con termómetro también rindió peor (0,02759 en Inglaterra y 0,02208 en Francia).
- La ventaja de `b3_full` sobre la línea base lineal es mayor en el horizonte de 18 UTC (reducción de 0,50 a 0,76 °C de MAE) y se estrecha a 21 y 23 UTC; a 18 UTC el MAE absoluto sigue siendo de 1,821 °C en Inglaterra, 1,799 °C en Francia y 1,497 °C en Tirol del Sur.
- En Francia, `GBDT_synoptic_pooled` obtiene mejor MAE (1,342 °C) que `b3_full` (1,362 °C), aunque `b3_full` gana en Brier; conviene no asumir dominancia en todas las métricas.
- Cobertura geográfica limitada a los países evaluados (Inglaterra, Francia y Tirol del Sur); el rendimiento fuera de esas regiones no está verificado.
- La cobertura conformal empírica (88,3 %–91,8 % para un objetivo del 90 %) implica una ligera infracobertura en algunos casos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos; el riesgo relevante es de error de predicción, cuantificado con MAE y Brier en las tablas anteriores.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de copyright y no existe garantía de idoneidad para decisiones agronómicas críticas.
- Uso en producción: la decisión de activar protección antirroselada debe combinar la probabilidad del modelo con umbrales operativos propios y no depender únicamente de la salida del modelo.
- El repositorio tenía 0 descargas y 0 "likes" en el momento de la consulta, por lo que no existe validación independiente por parte de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-evening-frost
- Conjunto de datos ERA5: https://huggingface.co/datasets/pgodlews/neve-era5
- Conjunto de datos COSMOS-UK: https://huggingface.co/datasets/pgodlews/neve-cosmos-uk
- Recursos gráficos citados en la model card: `assets/evening_21utc_comparison.svg`, `assets/evening_calibration_2024_26.svg`, `assets/evening_f153_bootstrap.svg`
- Resultados en CSV: carpeta `results/` del repositorio
- Código de inferencia: `modeling_evening_frost` (clase `EveningFrostEnsemble`)
