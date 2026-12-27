# tablinum/aion-small

## Resumen

AION-Small (`tablinum/aion-small`) es un ensemble de predicción probabilística de series temporales en modo zero-shot desarrollado por Tablinum. Forma parte de la familia AION, disponible en cinco tamanos (`tiny`, `mini`, `small`, `base` y `large`), publicada bajo licencia Apache-2.0. El modelo no es una red neuronal única con pesos propios en el repositorio: es un ensemble que ancla su predicción en `amazon/chronos-3-small` y combina dinámicamente expertos abiertos (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y líneas base estadísticas) mediante una compuerta causal evaluada sobre el prefijo retenido de las propias series del usuario.

El problema que resuelve es la selección de experto en previsión de series temporales sin reentrenamiento: en lugar de asumir que un único modelo de fundación es óptimo para todas las series, AION pondera cada experto solo cuando este supera al ancla en el tramo causal observado. Esto permite obtener ganancias de skill medibles frente al modelo ancla publicado sin ajuste fino y sin fuga de información futura.

Su relevancia inmediata radica en los resultados declarados por el autor sobre tres benchmarks oficiales de la fase 116: MASE Skill del 36,664 % en GIFT-Eval (97 tareas), 43,814 % en fev-bench (100 tareas) y 37,823 % en TIME (98 tareas), con mejoras declaradas del +5,05 %, +4,57 % y +0,33 % respectivamente frente a la model card de Chronos-3 small. El repositorio ocupa 0,0 GB porque solo almacena `config.json`, la model card y metadatos de evaluación; los pesos de cada experto se descargan de sus repositorios originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos de fundación de series temporales con compuerta causal; ancla en `amazon/chronos-3-small` y expertos abiertos (Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y líneas base estadísticas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales; la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Configuración `config.json` y metadatos; los pesos de los expertos se descargan de sus repositorios originales en Hugging Face (pool completo ~14 GB) |

## Arquitectura y entrenamiento

AION-Small es un ensemble de previsión probabilística zero-shot. Su componente ancla es `amazon/chronos-3-small`, y sobre él se evalúan expertos abiertos de la familia de modelos de fundación para series temporales: Chronos-2, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 y líneas base estadísticas. La evaluación de cada experto se realiza de forma estrictamente causal sobre el prefijo retenido de las series proporcionadas por el usuario, de modo que solo recibe peso aquel que supera al ancla en ese tramo observado. El peso final por experto queda expuesto en `pipeline.last_weights`.

El repositorio no contiene pesos entrenados propios: almacena la configuración del ensemble, la model card y los metadatos de evaluación. Los pesos de los expertos se descargan automáticamente desde sus repositorios Apache-2.0 en Hugging Face en el primer uso (el pool `full` ronda los 14 GB). El paquete Python `aion-forecast` ofrece dos niveles de expertos: `core` (ancla Chronos-3, Chronos-2 y dos expertos estadísticos) y `full` (pool de diez expertos, requiere Python 3.12 o 3.13). La model card no documenta número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, dado que el modelo no entrena una red nueva sino que compone modelos existentes.

## Capacidades

- Previsión probabilística de series temporales en modo zero-shot, con salida por cuantiles (los cuantiles deben estar entre 0,1 y 0,9).
- Previsión puntual mediante la mediana y evaluación con métricas MASE, WQL, SQL y CRPS.
- Selección causal y dinámica de expertos por llamada, con trazabilidad de los pesos aplicados (`pipeline.last_weights`).
- Procesamiento por lotes: requiere al menos 6 series relacionadas en una llamada para que la compuerta causal juzgue a los expertos; con menos, devuelve la predicción del ancla Chronos-3 sin modificar.
- Integración con AutoGluon-TimeSeries mediante `AionAutoGluonModel`.
- Interfaz de línea de comandos (`aion-forecast input.csv --horizon 24 --output forecast.csv --model small --experts core`).
- No soporta covariables futuras conocidas (`future_df`) en la API del paquete independiente.
- No dispone de capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso: es un modelo exclusivamente numérico de series temporales.

## Casos de uso

- Planificación de demanda en retail: el ensemble selecciona los expertos que mejor predicen cada familia de productos sobre el prefijo histórico, y devuelve cuantiles entre 0,1 y 0,9 para dimensionar stock de seguridad y pedidos.
- Previsión de carga eléctrica y demanda energética: con al menos 6 series relacionadas (por subestación o por cliente), la compuerta causal pondera expertos como TimesFM-2.5 o Chronos-2 según el patrón horario o subdiario.
- Monitorización de infraestructura y capacidad: predicción de métricas de CPU, memoria o tráfico con horizontes cortos y cuantiles para disparar alertas y autoescalado.
- Previsión financiera y de tesorería: generación de intervalos de predicción para flujos de caja o volumen de transacciones por sucursal, aprovechando la evaluación causal sobre el histórico propio.
- Integración en pipelines de AutoGluon-TimeSeries: uso como hiperparámetro `AionAutoGluonModel` dentro de `TimeSeriesPredictor` con métrica MASE, compitiendo con otros modelos del predictor.
- Evaluación comparativa de modelos de fundación: uso del pool `full` de diez expertos como banco de pruebas reproducible sobre GIFT-Eval, fev-bench o TIME para medir qué experto domina en un dominio concreto.
- Previsión de series subdiarias en entornos de producción ligera: la variante de configuración `S7_subdaily` que reporta el autor obtiene 43,814 % de MASE Skill en fev-bench, adecuada para series con alta frecuencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en la fase 116:

| Benchmark (tareas) | Metrica | Valor AION-Small | Card Chronos-3 small | Diferencia vs. card | Diferencia vs. Chronos-3 emparejado |
|---|---|---|---|---|---|
| GIFT-Eval (97, `fb={}`) | MASE Skill (%) | 36,664 | 34,9 | +5,05 % | +2,77 % |
| GIFT-Eval (97, `fb={}`) | WQL Skill (%) | 56,982 | no disponible | no disponible | +2,45 % |
| fev-bench (100) | MASE Skill (%) | 43,814 | 41,9 | +4,57 % | +3,22 % |
| fev-bench (100) | SQL Skill (%) | 53,915 | no disponible | no disponible | +2,77 % |
| TIME (98, `fb={}`) | MASE Skill (%) | 37,823 | 37,7 | +0,33 % | +0,21 % |
| TIME (98, `fb={}`) | CRPS Skill (%) | 48,248 | no disponible | no disponible | +0,29 % |

Comparativa dentro de la familia AION (MASE Skill declarado por el autor):

| Tamano | Ancla | GIFT-Eval (97) | fev-bench (100) | TIME (98) |
|---|---|---|---|---|
| tiny | chronos-3-tiny | 34,668 % (+7,33 %) | 41,588 % (+7,19 %) | 36,936 % (+3,75 %) |
| mini | chronos-3-mini | 35,486 % (+5,93 %) | 42,595 % (+5,69 %) | 37,267 % (+1,54 %) |
| small | chronos-3-small | 36,664 % (+5,05 %) | 43,814 % (+4,57 %) | 37,823 % (+0,33 % card / +0,21 % emparejado) |
| base | chronos-3-base | 37,834 % (+6,28 %) | 44,286 % (+3,96 %) | no disponible en la informacion proporcionada |

## Requisitos de hardware

- El repositorio de AION-Small ocupa 0,0 GB: solo contiene configuración y metadatos. El espacio en disco depende de los expertos descargados.
- Pool `core` (ancla Chronos-3, Chronos-2 y dos expertos estadísticos): requisitos de VRAM no disponibles en la model card; el autor no publica cifras de memoria.
- Pool `full` (diez expertos): ~14 GB de descarga en disco; VRAM de inferencia no disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; depende del experto cargado y de su cuantizacion, no documentada.
- Opciones de despliegue: paquete Python `aion-forecast` (instalacion `pip install aion-forecast` o `aion-forecast[full]`, Python 3.12/3.13 para el pool completo), CLI `aion-forecast` e integracion con AutoGluon-TimeSeries (`pip install "aion-forecast[autogluon]"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de integracion: AutoGluon-TimeSeries requiere `chronos-forecasting` 2.x, por lo que dentro de AutoGluon el ancla pasa a ser `amazon/chronos-2` y todos los tamanos (`tiny`–`large`) producen la misma prediccion.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tablinum/aion-small | Ensemble con compuerta causal | no disponible | no disponible | MASE Skill 36,664 % en GIFT-Eval; 43,814 % en fev-bench; 37,823 % en TIME | Apache-2.0 | Hugging Face, PyPI, Space interactivo |
| amazon/chronos-3-small | Ancla del ensemble | no disponible | no disponible | MASE Skill 34,9 % en GIFT-Eval; 41,9 % en fev-bench; 37,7 % en TIME (card publicada) | Apache-2.0 (segun la model card de AION) | Hugging Face |
| amazon/chronos-2 | Experto y ancla alternativa en AutoGluon | no disponible | no disponible | no disponible | Apache-2.0 (segun la model card de AION) | Hugging Face |
| TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0 | Expertos del pool | no disponible | no disponible | no disponible | Apache-2.0 (segun la model card de AION) | Hugging Face |

## Limitaciones y advertencias

- Todos los resultados de benchmarks estan marcados como `verified: false`: son cifras declaradas por el autor y no verificadas de forma independiente.
- La compuerta causal necesita al menos 6 series relacionadas por llamada; con menos, el modelo devuelve la prediccion de Chronos-3 sin ponderacion y la ganancia frente al ancla desaparece.
- Los cuantiles solicitados deben estar entre 0,1 y 0,9; fuera de ese rango no hay soporte documentado.
- No se soportan covariables futuras conocidas (`future_df`) en la API del paquete independiente, lo que limita escenarios con calendario, promociones o festivos conocidos.
- El repositorio no contiene pesos: sin acceso a los repositorios de los expertos en Hugging Face no hay inferencia posible, y el pool completo exige ~14 GB de descarga y Python 3.12/3.13.
- Dentro de AutoGluon-TimeSeries el ancla cambia a `amazon/chronos-2` y los cinco tamanos producen la misma prediccion, por lo que la eleccion de tamano deja de tener efecto.
- La mejora frente a Chronos-3 en TIME es marginal (+0,33 % frente a la card, +0,21 % frente al emparejado), dentro de un rango que puede no ser relevante en produccion.
- No se documentan sesgos, idiomas, ni comportamiento del modelo en series con valores atipicos, huecos o frecuencias irregulares.
- Licencia Apache-2.0: permite uso comercial, pero las condiciones de cada experto descargado dependen de su propio repositorio, que la model card declara Apache-2.0 o MIT.
- El proyecto se creo el 23 de diciembre de 2026 y la model card corresponde a codigo de investigacion de la fase 116: no hay evidencia publicada de estabilidad en produccion.
- El nombre "tablinum" coincide con terminos de arquitectura romana y con un sitio de investigacion no relacionado (`tablinum.co`); las busquedas web no aportan informacion tecnica adicional sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/aion-small
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Paquete PyPI: https://pypi.org/project/aion-forecast/
- Ancla: https://huggingface.co/amazon/chronos-3-small
- Repositorios de la familia: https://huggingface.co/tablinum/aion-tiny , https://huggingface.co/tablinum/aion-mini , https://huggingface.co/tablinum/aion-base
- Dataset GIFT-Eval: Salesforce/GiftEval
- Dataset fev-bench: autogluon/fev_datasets
- Benchmark TIME: TIME-Benchmark
- Sitio de Tablinum: https://tablinum.co/
