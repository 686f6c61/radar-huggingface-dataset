# sallamsaka/M31-Coding-Test

## Resumen

M31-Coding-Test (publicado internamente como `ens_lr_gbdt_tx`) es un modelo de clasificación tabular orientado a la predicción de diagnósticos futuros sobre registros de historia clínica electrónica (EHR) sintéticos. Lo desarrolla el usuario de Hugging Face `sallamsaka` como ejercicio de selección para una práctica de investigación (take-home) de M31. No es un modelo de lenguaje: es un ensamblado de tres clasificadores independientes (regresión logística, árboles con boosting de gradiente y un transformer ligero sobre secuencias de eventos) combinados en espacio logit y calibrados por etiqueta con escalado de Platt.

El problema que resuelve es concreto: dado un paciente con eventos estructurados registrados estrictamente antes de una fecha ancla, predecir cuáles de 40 condiciones clínicas se diagnosticarán por primera vez en los cinco años posteriores al ancla. El conjunto de datos procede de Synthea (datos sintéticos), con 3.514 pacientes divididos en 2.791 de entrenamiento, 365 de validación y 358 de prueba.

Su relevancia es metodológica más que de producto: documenta de forma explícita los controles de fuga de información, el esquema de validación cruzada y una limitación estructural del propio diseño de la tarea (el ancla derivada de la última visita correlaciona con el final del registro vital). Es un artefacto reproducible, no un modelo listo para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado: regresión logística + GBDT + transformer (1 capa, anchura 64, 2 cabezas) con codificación Time2Vec; fusión en logit y calibración Platt por etiqueta |
| Parametros totales | no disponible (el transformer es de 1 capa y anchura 64; el resto son modelos tabulares) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de un token por evento del paciente, sin límite declarado |
| Tipos de cuantizacion | no disponible (artefactos joblib y pesos PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no procesa texto libre; entrada tabular y de eventos) |
| Licencia | MIT |
| Formato de pesos | `model_lr.joblib`, `model_gbdt.joblib`, `model_transformer.joblib`, `transformer_seed300.pt` / `301.pt` / `302.pt`, `platt_params.npz`, `submission_manifest.joblib`, `vocab.json` |

## Arquitectura y entrenamiento

El ensamblado combina tres familias de modelo sobre 3.320 características tabulares derivadas de los eventos EHR. La salida final es `sigmoid((logit(LR) + logit(GBDT) + logit(transformer)) / 3)`, con calibración Platt por etiqueta ajustada fuera de pliegue (out-of-fold) para cada una de las 40 condiciones. La rama transformer procesa la secuencia de eventos del paciente (un token por evento) con una codificación Time2Vec del tiempo hasta el ancla y de la edad del paciente en cada evento, y fusiona las características tabulares en la lectura final. Se promedian tres semillas (300, 301, 302) en espacio logit.

El entrenamiento se realizó exclusivamente sobre datos sintéticos de Synthea. La validación reportada es validación cruzada de 5 pliegues sobre los 2.791 pacientes de entrenamiento, con el conjunto de validación usado solo para elegir la época de parada del transformer. El autor documenta controles de fuga: se rechazan en carga `DEATHDATE`, `HEALTHCARE_EXPENSES` y `HEALTHCARE_COVERAGE`; se excluyen duraciones derivadas de `STOP` porque los organizadores borraron los stops posteriores al ancla en el split de prueba; y toda estadística ajustada (vocabulario, cuantiles, escaladores) se ajusta solo con pacientes de entrenamiento. Hay 145 comprobaciones automatizadas, incluida una prueba de grep que verifica que ningún módulo fuera de la utilidad temporal parsea marcas de tiempo.

## Capacidades

- Clasificación multietiqueta tabular: predice 40 condiciones objetivo de forma independiente con probabilidad calibrada por etiqueta.
- Modelado de secuencias de eventos clínicos con información temporal (Time2Vec sobre tiempo al ancla y edad al evento).
- Manejo explícito de pacientes prevalentes: quienes ya tenían el diagnóstico antes del ancla se tratan como negativos estructurales y se reportan por separado.
- Reproducción determinista de predicciones: los artefactos publicados regeneran `predictions.csv` sin reentrenar, con tolerancia de coincidencia de 1e-5 (diferencia observada de 7,40e-08).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- No es multilingüe: no consume lenguaje natural.

## Casos de uso

- Evaluación de pipelines de riesgo clínico sobre datos sintéticos: sirve como referencia reproducible para comparar arquitecturas tabulares (lineal, boosting, transformer) bajo el mismo esquema de validación y calibración.
- Docencia y formación en ML sanitario: el repositorio incluye 145 comprobaciones de fuga y un script de reproducción, lo que lo hace útil para enseñar controles de leakage en EHR.
- Prototipado de sistemas de predicción de incidencia a cinco años: el modelo produce probabilidades calibradas por condición que pueden alimentar un análisis de coste-beneficio antes de invertir en datos reales.
- Auditoría de sesgos de diseño de tareas: la documentación del sesgo "fin de registro" permite estudiar cómo la definición del ancla infla métricas aparentes, un caso práctico de análisis de validez.
- Benchmark interno de calibración: la combinación de tres familias con calibración Platt fuera de pliegue es un patrón reutilizable para comparar estrategias de calibración en clasificación multietiqueta desbalanceada.
- Base para transferencia a dominios con datos tabulares y series de eventos: la rama transformer con Time2Vec es adaptable a otros dominios con marcas temporales (telemetría, logs de sistemas, historial de transacciones).

## Benchmarks y rendimiento

Resultados de validación cruzada de 5 pliegues sobre 2.791 pacientes de entrenamiento (media ± desviación típica). El conjunto de prueba real no tiene resultados públicos.

| Modelo | Macro AUROC | Macro AP |
|---|---|---|
| Regresión logística | 0,7595 ± 0,0056 | 0,2077 ± 0,0192 |
| Árboles con boosting de gradiente | 0,7640 ± 0,0081 | 0,2260 ± 0,0185 |
| Transformer (3 semillas) | 0,7661 ± 0,0065 | 0,2203 ± 0,0157 |
| Ensamblado calibrado (enviado) | 0,7755 ± 0,0028 | 0,2435 ± 0,0220 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del transformer (1 capa, anchura 64) y los modelos tabulares, la huella es muy reducida y cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento e inferencia son viables en CPU para el volumen de datos descrito (3.514 pacientes, 3.320 características).
- Cabe en GPU de consumo: sí, con cualquier GPU con al menos unos pocos GB de VRAM; también en CPU.
- Opciones de despliegue: ejecución directa con Python 3.13 y las dependencias del repositorio (`pip install -r requirements.txt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el script de reproducción procesa 358 pacientes × 40 condiciones en una sola ejecución.

## Comparativa con modelos similares

No hay modelos comparables publicados en la información disponible. Las alternativas internas evaluadas por el propio autor son las tres ramas del ensamblado (regresión logística, GBDT y transformer), cuyos resultados aparecen en la tabla de benchmarks. No se dispone de comparación con otros modelos de clasificación tabular de terceros ni con modelos de lenguaje.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos de Synthea: no hay evidencia de validez sobre datos clínicos reales.
- Sesgo estructural de la tarea: el ancla se define como la última visita menos cinco años, de modo que para el 42,9% de los pacientes con fecha de fallecimiento la ventana de predicción coincide con sus últimos cinco años de vida, y el 100% de esas muertes cae a menos de 30 días del final de la ventana. Buena parte de la señal aprendida es "¿está este registro a punto de terminar?", una propiedad del diseño y no de la predicción clínica.
- El propio autor advierte que esto acota la interpretación de los resultados, aunque no constituye fuga porque la misma regla generó las anclas de prueba.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es sobreconfianza en probabilidades calibradas sobre una distribución sintética.
- Contexto e idioma: no procesa lenguaje natural ni texto libre; la entrada es exclusivamente tabular y de eventos estructurados.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no está validado para uso clínico y su uso en decisiones sanitarias sería inapropiado sin validación externa.
- Los archivos publicados no incluyen los datos de pacientes: la reproducción requiere el dataset del take-home de M31, lo que limita la verificación independiente.
- El conjunto de prueba no tiene resultados públicos; todas las métricas proceden de validación cruzada sobre entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sallamsaka/M31-Coding-Test
- Repositorio de código: https://github.com/Sallamsaka/M31-Coding-Test
