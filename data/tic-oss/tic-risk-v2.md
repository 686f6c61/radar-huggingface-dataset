# tic-oss/tic-risk-v2

## Resumen

TIC Risk Open (tic-risk-v2) es un modelo de predicción de riesgo crediticio y quiebra para empresas de responsabilidad limitada suecas, desarrollado por tic-oss (The Intelligence Company). A diferencia de los modelos de lenguaje generativos, es un modelo de clasificación tabular-temporal que procesa el historial de eventos de cada empresa como una secuencia: informes anuales, tasas por presentación tardía, registros fiscales, deudas de ejecución, cambios de consejo (sin nombres) y empresas relacionadas. Con 232 millones de parámetros, predice cinco resultados con horizontes de 12 y 24 meses, cada uno con probabilidad calibrada e intervalo de predicción del 90%.

El modelo resuelve un problema concreto del sector financiero: estimar la probabilidad de quiebra y de incidencias regulatorias en pymes, donde los conjuntos de datos son altamente desbalanceados y la información relevante es secuencial y dispersa en el tiempo. Su relevancia actual radica en que se publica con pesos abiertos, licencia permisiva y una arquitectura híbrida poco habitual (capas recurrentes gated delta-net combinadas con atención completa), además de servir como referencia metodológica para construir modelos equivalentes en otros países.

La evaluación se realizó sobre un 10% de empresas excluidas del entrenamiento, puntuadas en 12 fechas mensuales, con métricas de AUC, PR-AUC, calibración y cobertura en el decil de mayor riesgo. El modelo se distribuye con una CLI que funciona offline en CPU y verifica la integridad de los ficheros mediante SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas, hidden size 768; tres de cada cuatro capas son gated delta-net (recurrentes) y cada cuarta es atención completa |
| Parametros totales | 232 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de eventos por empresa; sin cifra publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) |
| Licencia | dual MIT o Apache-2.0, a elección; los metadatos indican Apache-2.0 |
| Formato de pesos | safetensors (checkpoint con manifest y vocabulario; directorios model, calibration y bands) |

## Arquitectura y entrenamiento

El modelo transforma cada evento del historial de una empresa en un token: los códigos parten de un embedding de texto de la descripción del código, los importes se escalan logarítmicamente y cada token incorpora su fecha. La arquitectura consta de 18 capas con tamaño oculto de 768, donde tres de cada cuatro capas son gated delta-net (recurrentes) y cada cuarta es atención completa. Esta combinación busca capturar dependencias temporales largas con menor coste que una atención completa en todas las capas. El modelo solo ve eventos conocidos en la fecha de puntuación, lo que evita filtración de información futura.

Los datos de entrenamiento provienen de registros públicos de todas las empresas limitadas de Suecia: registro mercantil, agencia tributaria, autoridad de ejecución y oficina de estadística. No se emplean datos personales; cuando una persona ocupa un cargo, el modelo solo observa que el rol existe. Se incluyen empresas propietarias y firmas de auditoría, además de hasta 24 empresas relacionadas, y 26 series económicas nacionales (desempleo, PIB, precios, precios de vivienda y tipos de interés). La salida es una probabilidad para cada uno de los próximos 24 meses, calibrada sobre empresas reservadas del entrenamiento, con intervalos de predicción derivados de los errores en esas mismas empresas. No se documenta en la información disponible el uso de RLHF, DPO ni el volumen exacto de tokens de entrenamiento.

## Capacidades

- Predicción de quiebra a 12 y 24 meses (`bankruptcy_12m`, `bankruptcy_24m`) con probabilidad calibrada e intervalo del 90%.
- Predicción de nueva deuda de ejecución o incremento de la existente a 12 meses (`enforcement_debt_12m`).
- Predicción de revocación del registro fiscal por conducta indebida a 12 meses (`fskatt_revoked_12m`).
- Predicción de presentación tardía del informe anual a 12 meses (`report_overdue_12m`).
- Clasificación de riesgo en cinco clases (1 = mayor riesgo, 5 = menor) y puntuación de 0 a 100 (100 = menor riesgo) para la quiebra a 12 meses.
- Procesamiento de secuencias de eventos heterogéneos con dimensión temporal explícita.
- Incorporación de contexto macroeconómico mediante 26 series nacionales.
- Inclusión de empresas relacionadas (propietarias, auditoras y hasta 24 adicionales).
- Ejecución offline en CPU mediante la CLI `tic-risk`, con verificación de checksums SHA-256.
- Posibilidad de entrenar adaptadores LoRA sobre empresas y resultados propios.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Evaluación de riesgo de contraparte en pymes: una entidad financiera puede puntuar a una empresa sueca concreta y obtener la probabilidad de quiebra a 12 y 24 meses junto con su clase de riesgo, útil para decidir límites de crédito o condiciones de financiación.
- Monitorización de cartera de clientes: al puntuar periódicamente el histórico de cada empresa, el equipo de crédito puede detectar deterioros (por ejemplo, aumento de deuda de ejecución o informe anual retrasado) antes de que se materialice el impago.
- Suscripción de seguros de crédito: la probabilidad calibrada y el intervalo del 90% permiten fijar primas y reservas con una medida explícita de incertidumbre, algo que los modelos sin calibración no ofrecen.
- Cumplimiento normativo y KYC reforzado: la predicción de revocación del registro fiscal por conducta indebida (`fskatt_revoked_12m`, AUC 0,951) sirve como señal temprana en procesos de alta de proveedores o de revisión periódica.
- Gestión de riesgo en cadenas de suministro: una empresa puede puntuar a sus proveedores suecos para anticipar disrupciones por quiebra o por incidencias regulatorias y planificar proveedores alternativos.
- Investigación académica y reproducción metodológica: el paper y los pesos permiten replicar el enfoque y adaptarlo a otros países o tipos societarios, comparando con TabICL sobre las mismas características.
- Ajuste fino con LoRA: un usuario con datos propios de empresas y resultados puede entrenar un adaptador y compararlo con el modelo base para un sector o región concreta.

## Benchmarks y rendimiento

Evaluación sobre el 10% de empresas excluidas de todo el entrenamiento, puntuadas en 12 fechas mensuales:

| Prediccion | Tasa de positivos | AUC | PR-AUC | Capturadas en el 10% de mayor riesgo | Error de calibracion |
|---|---|---|---|---|---|
| Quiebra, 12 meses | 0,91% | 0,924 | 0,254 | 76% | 0,0009 |
| Quiebra, 24 meses | 1,85% | 0,890 | 0,201 | 64% | 0,0007 |
| Deuda de ejecucion, 12 meses | 5,22% | 0,891 | 0,508 | 64% | 0,0051 |
| Registro fiscal revocado, 12 meses | 0,65% | 0,951 | 0,195 | 87% | 0,0017 |
| Informe anual retrasado, 12 meses | 3,83% | 0,894 | 0,396 | 64% | 0,0030 |

Comparación con TabICL sobre 605 características construidas con los mismos datos y el mismo conjunto de test:

| Prediccion | AUC | AUC TabICL | PR-AUC | PR-AUC TabICL |
|---|---|---|---|---|
| Quiebra, 12 meses | 0,924 | 0,913 | 0,254 | 0,256 |
| Quiebra, 24 meses | 0,890 | 0,853 | 0,201 | 0,149 |
| Deuda de ejecucion, 12 meses | 0,891 | 0,884 | 0,508 | 0,520 |
| Registro fiscal revocado, 12 meses | 0,951 | 0,952 | 0,195 | 0,243 |
| Informe anual retrasado, 12 meses | 0,8944 | 0,8936 | 0,396 | 0,400 |

TIC Risk obtiene mayor AUC en cuatro de las cinco predicciones. TabICL obtiene mayor PR-AUC en cuatro, en parte porque la calibración asigna la misma probabilidad a grupos de empresas, lo que reduce más la PR-AUC que la AUC.

## Requisitos de hardware

- Inferencia en CPU: la CLI `tic-risk` está diseñada para ejecutarse offline en CPU, sin GPU.
- VRAM estimada: no aplica para el flujo de uso previsto; no se publica una estimación de VRAM para ejecución en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada; el modelo se distribuye para ejecución en CPU.
- Opciones de despliegue: CLI oficial `tic-risk` (binario firmado para Windows o binario estático para Linux) y descarga de pesos con `hf download tic-oss/tic-risk-v2 --local-dir tic-risk-model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | AUC quiebra 12m | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TIC Risk Open (tic-risk-v2) | 232 M | no disponible | Secuencia de eventos con capas recurrentes y atención híbrida | 0,924 | MIT o Apache-2.0 | Pesos abiertos en Hugging Face |
| TabICL | no disponible en la informacion | no disponible | Clasificación tabular sobre 605 características | 0,913 | no disponible en la informacion | Referencia de comparación en el paper |
| Modelos de riesgo crediticio propietarios | no disponible | no disponible | Variable; habitualmente gradient boosting sobre características tabulares | no disponible | Propietaria | No públicos |

La comparación directa disponible se limita a TabICL, que es el único modelo con el que el autor publica resultados sobre el mismo conjunto de test. Para alternativas de boosting (XGBoost, LightGBM) no se aportan cifras en la información disponible.

## Limitaciones y advertencias

- Cobertura restringida a empresas de responsabilidad limitada suecas; no cubre otros tipos societarios ni otros países.
- Las probabilidades calibradas vienen en escalones, por lo que empresas similares pueden recibir exactamente la misma probabilidad; esto penaliza la PR-AUC.
- El modelo solo procesa eventos conocidos en la fecha de puntuación; cualquier retraso en la disponibilidad de los registros públicos afecta a la predicción.
- No se documentan análisis de sesgos por sector, tamaño o región; la ausencia de datos personales elimina ciertos riesgos, pero no garantiza equidad entre segmentos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente fuera de la distribución temporal de entrenamiento (por ejemplo, crisis macroeconómicas no representadas).
- El uso comercial está permitido bajo MIT o Apache-2.0, pero conviene revisar el fichero LICENSE del repositorio para confirmar la elección de licencia.
- Para producción se recomienda validar la calibración sobre datos propios y monitorizar la deriva, dado que las series económicas y los registros cambian con el tiempo.
- La información disponible no detalla el periodo temporal de entrenamiento ni el volumen de empresas, lo que limita la evaluación de la cobertura temporal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tic-oss/tic-risk-v2
- Repositorio y CLI: https://github.com/the-intelligence-company/tic-risk
- Paper (PDF): https://github.com/the-intelligence-company/tic-risk/blob/main/paper/tic-risk-v2.pdf
- Documentación de la API TIC LENS para entrada del modelo: https://docs.tic.io/api-lens/risk-model-input
