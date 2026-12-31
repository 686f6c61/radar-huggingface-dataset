# pgodlews/neve-evening-frost

## Resumen

Névé Evening Frost es un modelo de predicción de heladas primaverales nocturnas desarrollado por el usuario pgodlews, diseñado para viticultura y agricultura. Su propósito es responder a una pregunta concreta: dado lo que ya se sabe a las 18:00, 21:00 o 23:00 UTC de una tarde de primavera (curva de enfriamiento del termómetro, meteorología regional hasta esa hora y opcionalmente memoria de 14 noches de la primavera anterior), ¿helará antes del amanecer? El modelo produce la temperatura mínima prevista al amanecer, una banda de incertidumbre (`sigma`) y probabilidades de helada por debajo de 0 °C y de −2 °C.

Técnicamente es un modelo de series temporales con arquitectura de red neuronal causal que procesa secuencias de variables del termómetro, datos ERA5, terreno y contexto histórico, con predicción conforme calibrada. Se publica en formato safetensors con seis checkpoints diferenciados por hora de emisión y conjunto de entradas. Su relevancia radica en que mejora la extrapolación lineal de la curva del termómetro en 0,50–0,76 °C de MAE a las 18:00 UTC y más que duplica la detección del 5 % superior de heladas en Inglaterra (34 → 89), además de incluir un experimento fallido documentado como resultado negativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal causal para series temporales (detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (secuencias de entrada: `ev_seq` de 6 features, `era_seq` de 11 features, `prior_ctx` de 14 noches × 7 features) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo procesa cinco bloques de entrada definidos en `config.json`: `ev_seq_6_features` (secuencia `(B, L_ev, 6)` desde las 15 UTC hasta la hora de emisión), `scalar_13_features` (`(B, 13)`), `era_seq_11_features` (`(B, L_era, 11)` desde las 09 UTC hasta la hora de emisión), `stat_day_22_features` (`(B, 22)`) y `prior_ctx_7_features` (`(B, 14, 7)`). La causalidad estricta está verificada mediante 12 tests automatizados de causalidad bit-idéntica, de modo que ninguna entrada posterior a la hora de emisión influye en la predicción. Incluye calibración conforme (split conformal) y recalibración Platt en la evaluación anidada 2024–2026.

El entrenamiento utiliza los datasets `pgodlews/neve-era5` y `pgodlews/neve-cosmos-uk`. El protocolo de evaluación es validación cruzada espacial de 5 pliegues sobre celdas no vistas y años futuros (2023–2026), con 37.600 noches y 160 estaciones en Inglaterra, Francia y Tirol del Sur. Los checkpoints publicados se reentrenaron sobre todas las estaciones de 2020–2022 para cobertura de despliegue. Se incluye un checkpoint entrenado exclusivamente con datos de Francia e Italia (`b1_synoptic_fr_it_zeroshot_21utc`) como prueba de transferencia entre países.

## Capacidades

- Predicción de la temperatura mínima al amanecer, en resolución horaria y en reloj sub-horario nativo.
- Estimación de incertidumbre mediante `sigma` y probabilidades de helada por debajo de 0 °C y de −2 °C.
- Nowcasting con tres horas de emisión: 18 UTC (6 pm), 21 UTC (9 pm) y 23 UTC (11 pm).
- Uso de curva de enfriamiento del termómetro local desde las 15 UTC.
- Integración de meteorología regional causal (viento, nubosidad, punto de rocío/humedad, temperatura del suelo) desde las 09 UTC.
- Memoria opcional de 14 noches de la primavera anterior en el mismo emplazamiento (`b3_full_*`).
- Funcionamiento sin historial previo para emplazamientos nuevos (`b1_synoptic_21utc`).
- Transferencia entre países demostrada con el checkpoint entrenado solo en Francia e Italia.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni agentes.

## Casos de uso

- Decisión de activación de sistemas antihelada en viñedos: a las 18 UTC el modelo predice la mínima al amanecer con 0,50–0,76 °C menos de MAE que la extrapolación lineal del termómetro, lo que permite decidir antes de la noche si encender ventiladores, aspersores o velas.
- Alertas tempranas para cooperativas y aseguradoras agrícolas: las probabilidades de helada por debajo de 0 °C y −2 °C permiten priorizar avisos por parcela y estimar exposición al riesgo con antelación de hasta 12 horas.
- Despliegue en emplazamientos nuevos sin historial: el checkpoint `b1_synoptic_21utc` funciona con curva del termómetro y meteorología regional sin necesitar las 14 noches de la primavera anterior, adecuado para parcelas recién instrumentadas.
- Transferencia a nuevas regiones vitícolas: el checkpoint `b1_synoptic_fr_it_zeroshot_21utc`, entrenado solo con Francia e Italia, supera en MAE a la línea base `F148` en los tres horizontes, lo que respalda su uso en países sin datos de entrenamiento propios.
- Investigación en predicción conforme aplicada: el modelo publica intervalos con cobertura bilateral del 88,3–91,8 % al 90 % nominal y anchuras 0,77–1,00 °C más estrechas que `F148`, útil como referencia para métodos de incertidumbre en series temporales.
- Evaluación de arquitecturas para predicción meteorológica local: el resultado negativo `ablation_a2_logger_only_21utc` documenta que una red neuronal solo con termómetro pierde frente a una ecuación lineal de cuatro números en probabilidades de helada sin calibrar, evitando repetir ese enfoque.

## Benchmarks y rendimiento

Resultados de validación cruzada espacial de 5 pliegues sobre 2023–2026 (37.600 noches, 160 estaciones), a las 21 UTC salvo indicación:

| País (noches) | Modelo (21 UTC) | MAE (°C) | Brier (<0 °C) | Brier nativo | MAE 18 UTC (°C) |
|---|---|---:|---:|---:|---:|
| Inglaterra (6.328) | `F148_trend` / `F149` (lineal) | 1,707 | 0,02490 | 0,02597 | 2,584 |
| | `ablation_a2_logger_only` (negativo) | 1,633 | 0,02686 (peor) | 0,02818 | — |
| | `GBDT_synoptic_pooled` | 1,445 | 0,02321 | 0,02403 | — |
| | `b1_synoptic` | 1,429 | 0,02219 | 0,02286 | — |
| | `b3_full` | 1,419 | 0,02191 | 0,02230 | 1,821 |
| Francia (22.542) | `F148_trend` / `F149` (lineal) | 1,663 | 0,01981 | 0,02202 | 2,541 |
| | `ablation_a2_logger_only` (negativo) | 1,624 | 0,02120 (peor) | 0,02340 | — |
| | `GBDT_synoptic_pooled` | 1,342 | 0,01983 | 0,02152 | — |
| | `b3_full` | 1,362 | 0,01857 | 0,02042 | 1,799 |
| Tirol del Sur (8.730) | `F148_trend` / `F149` (lineal) | 1,447 | 0,02552 | 0,02744 | 1,993 |
| | `GBDT_synoptic_pooled` | 1,150 | 0,02407 | 0,02480 | — |
| | `b3_full` | 1,141 | 0,02357 | 0,02465 | 1,497 |

Notas de significación estadística publicadas en `results/bootstrap_f153.csv`: las victorias bootstrap del 100 % de `F153` para `b3_full` a 21 UTC se refieren a MAE de temperatura frente a `F148_trend` (−0,288 °C en Inglaterra, −0,302 °C en Francia, −0,306 °C en Tirol del Sur, con intervalos de confianza al 95 % estrictamente negativos). En Brier de helada frente a `F149` las mejoras puntuales son positivas en los tres países (92,2 % Inglaterra, 93,2 % Francia, 87,1 % Tirol del Sur en victorias bootstrap), pero los intervalos al 95 % cruzan cero. Frente a `GBDT_synoptic_pooled` el modelo está estadísticamente empatado en conjunto: gana en Brier en los tres países y queda ligeramente por detrás en MAE en Francia (1,362 frente a 1,342 °C). En recalibración Platt anidada 2024–2026 con conformal split, `b3_full` supera a `F151` en Brier en todos los países con cobertura bilateral del 88,3–91,8 % al 90 % nominal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y no se publican recuentos de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio y la naturaleza de modelo de series temporales, es probable que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: pesos en safetensors con librería pytorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo numérico de forecasting).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos públicos comparables de predicción de heladas nocturnas con calibración conforme. La comparativa disponible en la documentación del propio modelo es frente a líneas base internas:

| Modelo | Tipo | MAE Inglaterra 21 UTC (°C) | Brier (<0 °C) Inglaterra | Licencia |
|---|---|---:|---:|---|
| `b3_full` | Red neuronal causal + ERA5 + historial | 1,419 | 0,02191 | cc-by-4.0 |
| `b1_synoptic` | Red neuronal causal + ERA5 | 1,429 | 0,02219 | cc-by-4.0 |
| `GBDT_synoptic_pooled` | Gradient boosting | 1,445 | 0,02321 | no disponible |
| `F148_trend` / `F149` | Extrapolación lineal | 1,707 | 0,02490 | no disponible |
| `ablation_a2_logger_only` | Red neuronal solo termómetro | 1,633 | 0,02686 | cc-by-4.0 |

## Limitaciones y advertencias

- El checkpoint `ablation_a2_logger_only_21utc` es un resultado negativo: pierde frente a una ecuación lineal de cuatro números en probabilidades de helada sin calibrar y no debe usarse en producción.
- Los pesos publicados se reentrenaron sobre todas las estaciones de 2020–2022, por lo que las métricas de `config.json` corresponden a evaluación temporal 2023–2026 en la misma red, no a la validación cruzada espacial completa de la tabla principal (salvo Inglaterra con el checkpoint zero-shot franco-italiano).
- Las mejoras en Brier de helada frente a `F149` tienen intervalos de confianza bootstrap que cruzan cero en los tres países; el modelo está estadísticamente empatado con `GBDT_synoptic_pooled` en conjunto y pierde en MAE en Francia.
- Depende de disponibilidad de datos ERA5 y de una estación o logger local; no se documenta comportamiento ante sensores ausentes o mal calibrados.
- Cobertura geográfica de entrenamiento limitada a Inglaterra, Francia y Tirol del Sur; el rendimiento fuera de esas regiones no está verificado salvo la prueba de transferencia entre Francia e Italia.
- Licencia CC BY 4.0: permite uso comercial con atribución; no se documentan restricciones adicionales.
- No se publican recuentos de parámetros, requisitos de hardware ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-evening-frost
- Dataset ERA5: https://huggingface.co/datasets/pgodlews/neve-era5
- Dataset COSMOS-UK: https://huggingface.co/datasets/pgodlews/neve-cosmos-uk
- Resultados de bootstrap (referenciado en la model card): `results/bootstrap_f153.csv`
- Resultados completos (referenciado en la model card): carpeta `results/`
- Configuración de entradas (referenciado en la model card): `config.json`
