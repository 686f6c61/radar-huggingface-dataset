# seabbs/chronos-3-base-nowcast

## Resumen
`seabbs/chronos-3-base-nowcast` es un adaptador LoRA sobre el modelo de series temporales `amazon/chronos-3-base` (Chronos-3, de Amazon), desarrollado por Sam Abbott y colaboradores (Charlotte Holt, Nina Schmid, Samuel P. C. Brand). Su objetivo es el nowcasting y la prediccion a corto plazo de casos de enfermedades infecciosas a partir de triangulos de notificacion: conteos por fecha de evento y fecha de informe, con retrasos de notificacion.

El problema que resuelve es que los conteos mas recientes de un brote casi siempre estan subestimados porque los informes tardan en llegar. El adaptador, dado un triangulo de notificacion, estima mediante cuantiles cual sera el conteo una vez estabilizada la notificacion (nowcast) y hacia donde evoluciona (forecast), sin necesidad de configurar un modelo estadistico especifico. Se ha entrenado exclusivamente sobre brotes simulados con modelos epidemiologicos establecidos.

Es relevante porque aplica un modelo fundacional de series temporales a un dominio aplicado de salud publica con un ajuste muy ligero (LoRA de rango 8), y porque su uso requiere una libreria especifica (`nowcastfoundation`) que aplica sesgos de atencion aprendidos entre series relacionadas. Es un modelo de investigacion, con evaluacion en curso y sin puntuacion todavia sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Chronos-3 (serie temporal, attention de grupo entre series relacionadas); adaptador LoRA sobre el base |
| Parametros totales | No disponible (depende del base `amazon/chronos-3-base`; el adaptador añade LoRA de rango 8, alpha 16) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de series temporales) |
| Licencia | Apache-2.0 (codigo de entrenamiento bajo MIT) |
| Formato de pesos | safetensors (via PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (rank 8, alpha 16) sobre `amazon/chronos-3-base` en la revision `82143e8cca0640097599f53020829e66423e1f20`. Ademas de los pesos LoRA, entrena `series_bias`: sesgos aprendidos sobre la atencion de grupo de Chronos-3 entre series relacionadas (conteo y series de lag de un mismo lugar en ambas direcciones, hijo a padre y padre a hijo), un conjunto por capa del encoder, compartido entre las cabezas y añadido a la mascara de grupo. Estos sesgos solo los aplica el paquete `nowcastfoundation`; usar PEFT por si solo los descarta con una advertencia y produce predicciones incorrectas.

El entrenamiento se realizo sobre el dataset `seabbs/simulated-outbreak-reporting`, que contiene brotes simulados con modelos epidemiologicos establecidos. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo RLHF/DPO (en el contexto de un modelo de series temporales no aplica de forma directa). El horizonte de entrenamiento corresponde al conteo tras el retraso de notificacion del 98% desde la fecha de referencia.

## Capacidades
- Nowcasting de conteos por fecha de evento a partir de triangulos de notificacion (conteos por fecha de referencia y fecha de informe).
- Prediccion a corto plazo (forecast) con cuantiles configurables (por ejemplo 0.1, 0.5, 0.9).
- Manejo de retrasos de notificacion de 0 a varios dias/semanas segun el triangulo.
- Soporte de multiples lugares o series relacionadas mediante los sesgos de atencion entre series.
- Entrada en formato de triangulo (`pandas.DataFrame` indexado por fechas de referencia) con celdas `NaN` para datos no reportados todavia.
- Ejecucion en CPU por defecto; soporte opcional de `cuda` o `mps` mediante parametro `device` o variable de entorno `DEVICE`.
- Compatible con Hugging Face Inference Endpoints (incluye `handler.py`).

## Casos de uso
- Vigilancia de brotes en curso: dado un triangulo de notificacion semanal o diario de un pais o region, el modelo estima los conteos recientes corrigiendo los retrasos de informe, lo que permite a los equipos de salud publica disponer de cifras mas realistas sin modelos estadisticos a medida.
- Comparacion de curvas epidemicas entre localidades: con multiples series relacionadas (lugares), los sesgos de atencion entre series permiten al modelo compartir informacion entre zonas, util para estimar conteos en zonas con notificacion escasa.
- Apoyo a decisiones de respuesta rapida: los cuantiles (0.1, 0.5, 0.9) permiten cuantificar incertidumbre en las estimaciones recientes y priorizar recursos con margenes de seguridad.
- Integracion en pipelines de vigilancia automatizada: la API `chronos_ft.forecast_triangle` acepta un DataFrame y devuelve cuantiles por fecha y horizonte, lo que facilita su inclusion en flujos de datos periodicos.
- Experimentacion metodologica en nowcasting: sirve como referencia o linea base ajustada en estudios que comparan modelos fundacionales de series temporales frente a modelos estadisticos especificos de retrasos de notificacion.
- Demostracion docente o de investigacion: el Space y el video asociados permiten ilustrar el efecto de los retrasos de notificacion y del ajuste en un modelo base.

## Benchmarks y rendimiento
La evaluacion esta en curso. Segun los primeros controles publicados por el autor:

| Metrica | Valor |
|---|---|
| Perdida cuantil ponderada (brotes simulados no vistos en entrenamiento, menor es mejor) | 0,89 (modelo ajustado) frente a 1,87 (Chronos-3 base sin ajustar) |
| Datos reales | No puntuado todavia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; esos benchmarks no aplican a un modelo de series temporales.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende del tamaño del modelo base `amazon/chronos-3-base`).
- GPU recomendadas: no disponible. El modelo puede ejecutarse en CPU por defecto; se puede seleccionar `cuda` o `mps` mediante `device` o la variable de entorno `DEVICE`.
- Cabida en GPU de consumo: no confirmado; al ser un adaptador sobre el base, la memoria dependera del base.
- Opciones de despliegue: `nowcastfoundation` (requerido) con `chronos-forecasting==3.0.0`, `peft>=0.17` y `torch>=2.7`; Hugging Face Inference Endpoints (incluye `handler.py`, aunque segun el autor solo se ha probado en su propia maquina, no todavia en un endpoint). No indicado para vLLM, Ollama, llama.cpp o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
Se compara con el modelo base sobre el que se ajusta:

| Modelo | Relacion | Perdida cuantil ponderada (simulados no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `seabbs/chronos-3-base-nowcast` | Adaptador LoRA sobre Chronos-3 base | 0,89 | Apache-2.0 | Hugging Face Hub + `nowcastfoundation` |
| `amazon/chronos-3-base` (sin ajustar) | Modelo base | 1,87 | Apache-2.0 | Hugging Face Hub + `chronos-forecasting` |

Otros modelos comparables de nowcasting epidemiologico (por ejemplo especificos de retrasos de notificacion) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenado exclusivamente con brotes simulados; la notificacion real puede diferir de lo que produce el simulador.
- No puntuado todavia con datos reales; las cifras de rendimiento son comprobaciones tempranas.
- Las predicciones mas alla del horizonte de entrenamiento y las entradas fuera del formato esperado quedan fuera de alcance.
- No sustituye el juicio epidemiologico en decisiones de salud publica.
- Es imprescindible usar el paquete `nowcastfoundation`; con PEFT solo se descartan los sesgos de atencion aprendidos (con advertencia) y las predicciones resultan incorrectas.
- El despliegue en Inference Endpoints no se ha validado todavia en un endpoint (solo en maquina local).
- Restricciones de licencia: el adaptador es Apache-2.0, igual que el base; el codigo de entrenamiento es MIT. No se recogen restricciones adicionales en la informacion proporcionada.
- Sesgos conocidos y riesgos de alucinacion especificos: no disponibles (modelo numerico de series temporales, no generativo de texto).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/seabbs/chronos-3-base-nowcast
- Modelo base: https://huggingface.co/amazon/chronos-3-base
- Demo (Space): https://huggingface.co/spaces/seabbs/chronos-3-nowcast
- Video de demostracion: https://samabbott.co.uk/bdbv-hub-modelling/demo/
- Repositorio de codigo: https://github.com/seabbs/bdbv-hub-modelling
- Paquete `nowcastfoundation`: https://github.com/seabbs/bdbv-hub-modelling#subdirectory=packages/nowcastfoundation
- Metodologia: https://samabbott.co.uk/bdbv-hub-modelling/methods/finetuned-chronos/
- Borrador del paper: https://samabbott.co.uk/bdbv-hub-modelling/paper/
- Dataset de simulacion: https://huggingface.co/datasets/seabbs/simulated-outbreak-reporting
- Zenodo (software): https://doi.org/10.5281/zenodo.23942616
