# tomcupr/Zitra-Core-3.5

## Resumen

Zitra-Core-3.5 es un modelo fundacional de prediccion de series temporales desarrollado por tomcupr, destilado a partir del modelo insignia Zitra-Titan-3.5 (3.520 millones de parametros). Con 255,6 millones de parametros y un checkpoint de 511 MB, el modelo resuelve el problema de generar pronosticos probabilisticos multivariantes con covariables sobre datos historicos sin necesidad de entrenamiento por conjunto de datos, un requisito habitual en los modelos de series temporales tradicionales.

El modelo se distribuye bajo licencia Apache-2.0 sin restricciones comerciales (sin limites de ingresos, sin clausulas de no uso comercial y sin dependencia de API), lo que lo posiciona como una alternativa practica a modelos de mayor tamano que operan bajo licencias mas restrictivas. Segun el autor, responde en 27 ms y escala a 2.255 series por segundo en una unica GPU con un pico de memoria de 1,20 GB.

Su relevancia actual radica en la combinacion de tamano reducido, latencia baja y licencia permisiva, lo que permite desplegarlo en infraestructura modesta para aplicaciones de energia, telemetria de nube, cadena de suministro, finanzas e IoT. La model card declara resultados competitivos en tres suites de referencia (fev-bench, GIFT-Eval y Real-TSF/TIME) sobre un total de 295 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales, destilado) |
| Parametros totales | 255.614.293 (255,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa 512 puntos de contexto y prediccion de 24 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |
| Tamano del checkpoint | 511 MB (repositorio de 0,5 GB) |
| Libreria | zitra-forecast (v0.3.5) |
| Modelo base | theforecastingcompany/t0-gamma (fine-tune) |
| Pipeline | time-series-forecasting |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su naturaleza de modelo fundacional de series temporales para pronostico probabilistico multivariante con covariables. El modelo es el resultado de un proceso de destilacion desde Zitra-Titan-3.5 (3.520 millones de parametros) hacia un modelo de 255,6 millones de parametros, partiendo a su vez de un fine-tune sobre theforecastingcompany/t0-gamma.

La model card indica que el modelo genera pronosticos probabilisticos (medianas y cuantiles, como q10 y q90 en el ejemplo de uso) directamente a partir de datos historicos, sin entrenamiento especifico por conjunto de datos. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de series temporales). Tampoco se detallan innovaciones como decodificacion especulativa o mecanismos de atencion lineal.

El autor declara que ninguna de las 295 tareas de evaluacion utilizo datos de test durante el entrenamiento.

## Capacidades

- Pronostico probabilistico de series temporales: genera medianas y cuantiles (por ejemplo q10 y q90) para cuantificar la incertidumbre del pronostico.
- Pronostico multivariante con covariables: admite series influidas por clima, precios o dias festivos, segun la model card.
- Pronostico sin entrenamiento por conjunto de datos (zero-shot sobre nuevas series).
- Prediccion de horizonte configurable mediante el parametro `prediction_length`.
- Procesamiento por lotes de alta densidad: hasta 2.255 series por segundo en una GPU.
- Integracion mediante SDK de Python (`zitra-forecast`) con carga desde Hugging Face.
- No se documentan capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso, por tratarse de un modelo numerico especializado.

## Casos de uso

- Pronostico de demanda energetica: el modelo puede predecir la carga de una red electrica a partir del historial de consumo incorporando covariables como temperatura o calendario laboral, gracias a su soporte de series influidas por clima y festivos.
- Telemetria de nube y capacidad de infraestructura: permite pronosticar metricas de uso (CPU, memoria, trafico) de cientos de series simultaneamente a 2.255 series/s, adecuado para planificacion de capacidad automatizada.
- Gestion de cadena de suministro: prediccion de demanda por producto y almacen con intervalos de confianza (q10/q90) para dimensionar inventario y reducir roturas o exceso de stock.
- Previsiones financieras de alta frecuencia: generacion de rangos probabilisticos sobre series de precios o volumenes, util para modelos de riesgo que necesitan distribuciones y no solo un valor puntual.
- Mantenimiento predictivo en IoT: pronostico de lecturas de sensores (vibracion, temperatura) con horizonte corto y latencia de 27 ms, lo que permite integrarlo en bucles de monitorizacion casi en tiempo real.
- Planificacion de personal y operaciones: prevision de afluencia o volumen de tickets con cuantiles para escenarios optimista y pesimista, sin entrenar un modelo por unidad de negocio.
- Despliegue en entornos con recursos limitados: con 1,20 GB de pico de memoria y licencia Apache-2.0, puede ejecutarse en infraestructura propia sin costes de API ni restricciones de ingresos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Suite | Metrica | Valor |
|---|---|---|
| fev-bench (100 tareas, instantanea nov. 2026) | Primary Win Rate | 79,64 |
| fev-bench | Primary Skill Score | 0,4964 |
| fev-bench | SQL Win Rate | 79,64 |
| fev-bench | WQL Win Rate | 78,53 |
| fev-bench | MASE Win Rate | 78,13 |
| GIFT-Eval (97 configuraciones, nov. 2026) | Normalized MASE | 0,6574 |
| GIFT-Eval | Normalized CRPS | 0,4479 |
| Real-TSF / TIME (98 tareas, nov. 2026) | Normalized CRPS | 0,5346 |
| Real-TSF / TIME | Normalized MASE | 0,6398 |
| Real-TSF / TIME | Average Rank | 13,26 |

Segun la model card, en fev-bench todos los modelos situados por encima de Zitra-Core-3.5 (salvo el propio Zitra-Titan-3.5) son de uso no comercial, con limite de ingresos, solo por API o ajustados por tarea. En GIFT-Eval, el autor afirma que lidera entre los modelos compactos (menos de 350 M de parametros) con licencia Apache-2.0.

## Requisitos de hardware

- VRAM estimada: 1,20 GB de pico de memoria GPU segun el autor; el checkpoint ocupa 511 MB.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA B300; por tamano, cualquier GPU con al menos 2 GB de VRAM libre deberia ser suficiente, aunque no se confirman cifras en otras GPU.
- GPU de consumo: con 255,6 M de parametros y 511 MB de pesos, cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060 o superiores; no se proporcionan mediciones especificas en estas.
- Opciones de despliegue: SDK oficial `zitra-forecast` v0.3.5 (instalable desde GitHub); la model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje. Existe una demo en ZeroGPU en Hugging Face Spaces.
- Latencia y throughput: 27 ms por peticion y 2.255 series/s en una unica GPU (NVIDIA B300, segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Zitra-Core-3.5 | 255,6 M | Apache-2.0 | no disponible | fev-bench Primary Win Rate 79,64; GIFT-Eval CRPS 0,4479 | Hugging Face, SDK propio |
| Zitra-Titan-3.5 | 3.520 M | no disponible en la informacion | no disponible | superior en fev-bench segun el autor | Hugging Face (tomcupr/Zitra-Titan-3.5) |
| Zitra-Tab-3.5 | no disponible | no disponible | no disponible | no disponible | Hugging Face (tomcupr/Zitra-Tab-3.5) |

La model card menciona que los modelos por encima de Zitra-Core-3.5 en fev-bench son de uso no comercial, con limite de ingresos, solo por API o ajustados por tarea, pero no identifica sus nombres ni ofrece una tabla comparativa detallada. No se dispone de datos de benchmarks de esos competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- No se detalla la arquitectura interna, los datos de entrenamiento ni el proceso de destilacion, lo que dificulta evaluar su robustez fuera de las suites reportadas.
- El modelo es especializado en series temporales; no ofrece capacidades de texto, codigo, vision ni tool calling.
- No se especifican los tipos de cuantizacion soportados ni el rango maximo de contexto; el ejemplo documentado usa 512 puntos de contexto.
- Al ser un modelo probabilistico, los cuantiles generados pueden ser poco fiables en regimenes con cambios estructurales (crisis, cambios de politica de precios) no representados en los datos historicos.
- La destilacion desde un modelo mayor puede implicar perdida de precision en dominios poco representados; no se documenta el analisis de errores por dominio.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte indicados en la informacion disponible.
- Depende de una libreria propia (`zitra-forecast` v0.3.5 instalada desde GitHub), lo que anade un riesgo de mantenimiento frente a frameworks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomcupr/Zitra-Core-3.5
- Modelo insignia Zitra-Titan-3.5: https://huggingface.co/tomcupr/Zitra-Titan-3.5
- Modelo Zitra-Tab-3.5: https://huggingface.co/tomcupr/Zitra-Tab-3.5
- Demo en vivo (ZeroGPU): https://huggingface.co/spaces/tomcupr/zitra-demo
- Repositorio del SDK: https://github.com/tomascupr/zitra-forecast
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Modelo base: https://huggingface.co/theforecastingcompany/t0-gamma
