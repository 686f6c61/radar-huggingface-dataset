# rayrog1601/1000tested-kronos-btc

## Resumen

`rayrog1601/1000tested-kronos-btc` es un repositorio de investigación publicado en Hugging Face que documenta un estudio experimental sobre ajuste fino de series temporales para el trading de swing a corto plazo en velas horarias de BTC-USD. El modelo de partida es `NeoQuasar/Kronos-base`, un modelo de series temporales sobre el que el autor comparó dos estrategias de actualización: reentrenar únicamente la cabeza de predicción frente a reentrenar la cabeza junto con los dos últimos bloques transformer.

Es relevante ahora no por su rendimiento, sino por su estado y sus conclusiones negativas explícitas: el autor indica que ninguna variante cumplió la regla de selección en dos de los tres periodos de desarrollo, que el estudio se detuvo antes de las pruebas prospectivas en papel y que la distribución de pesos está en pausa a la espera de una revisión de permisos de datos. El repositorio no contiene pesos, datos de mercado ni paquete de inferencia.

Se trata, por tanto, de una ficha documental de un experimento fallido o incompleto, sin artefactos desplegables, útil como referencia metodológica y como advertencia sobre la reproducibilidad de estudios de trading basados en modelos de series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de NeoQuasar/Kronos-base; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura de forma independiente: declara `base_model: NeoQuasar/Kronos-base` y una tarea de ajuste fino sobre velas horarias de BTC-USD. La model card menciona explícitamente "the last two transformer blocks", lo que indica que el modelo base emplea bloques transformer, sin que se detalle el número total de capas, dimensión oculta o mecanismo de atención.

El diseño experimental consiste en dos configuraciones comparadas: actualización de la cabeza de predicción (prediction head) frente a actualización conjunta de la cabeza y los dos últimos bloques transformer. Los cortes de entrenamiento ("training cutoffs") variaron entre los distintos periodos de desarrollo. No se proporcionan datos sobre volumen de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni detalles de la función de pérdida. El estudio involucra tres periodos de desarrollo y se detuvo antes de la fase de prueba prospectiva en papel.

## Capacidades

- Predicción sobre series temporales financieras: el objetivo del ajuste es la predicción de velas horarias de BTC-USD.
- Ajuste fino selectivo: el estudio evalúa actualizar solo la cabeza de predicción o la cabeza más los dos últimos bloques transformer.
- No se documentan capacidades de generación de texto, código, matemáticas, visión ni audio.
- No hay información sobre soporte de tool calling, agentes o razonamiento multi-paso.
- No hay información sobre capacidades multilingües.
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Referencia metodológica para ajuste fino parcial: investigadores que quieran evaluar protocolos de congelación de bloques (solo cabeza frente a cabeza más dos bloques) pueden consultar el diseño experimental descrito, sin esperar pesos reutilizables.
- Análisis de reglas de selección en backtesting: los tres periodos de desarrollo y la regla de selección no satisfecha permiten estudiar cómo definir criterios de parada en estudios retrospectivos.
- Documentación de resultados negativos: el repositorio sirve como ejemplo de publicación de resultados que no superan los umbrales, útil para reducir el sesgo de publicación en investigación aplicada a trading.
- Revisión de permisos de datos antes de publicar pesos: el caso ilustra el flujo de trabajo de suspender la distribución de checkpoints hasta aclarar licencias y derechos sobre los datos de mercado empleados.
- Diseño de experimentos de trading con corte temporal: la variación de "training cutoffs" entre periodos de desarrollo puede tomarse como plantilla para evitar fuga de información futura.
- Auditoría de repositorios financieros en Hugging Face: comprobar que un repositorio con etiqueta `time-series` puede no contener pesos ni código de inferencia es relevante antes de integrarlo en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que ninguna variante cumplió la regla de selección en dos de tres periodos de desarrollo y que el estudio se detuvo antes de las pruebas prospectivas en papel, sin ofrecer métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos, por lo que no se puede ejecutar el modelo desde este ID.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se publica paquete de inferencia.
- Latencia y throughput: no disponible.

Para ejecutar el modelo base, habría que consultar la ficha de `NeoQuasar/Kronos-base`, cuyos requisitos de hardware no se incluyen en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | 1000tested-kronos-btc | NeoQuasar/Kronos-base | Otros modelos de series temporales |
|---|---|---|---|
| Tipo | Repositorio de investigación (sin pesos) | Modelo base de series temporales | no disponible |
| Parámetros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Pesos publicados | No | Sí (según el repositorio base) | no disponible |
| Resultado sobre BTC-USD | Criterio de selección no cumplido en 2 de 3 periodos | no disponible | no disponible |

No se dispone de datos numéricos para una comparativa cuantitativa; la única comparación documentada en la información proporcionada es la que el propio autor diferencia de su experimento previo de "BTCUSDT futures comparison", del que no se incluyen resultados.

## Limitaciones y advertencias

- El repositorio no contiene pesos, datos de mercado ni paquete de inferencia: no es utilizable para inferencia directa.
- La distribución de checkpoints está en pausa pendiente de una revisión de permisos de datos.
- El propio autor declara que ninguna variante cumplió la regla de selección en dos de tres periodos de desarrollo y que el estudio se detuvo antes de las pruebas prospectivas en papel.
- Los resultados son observaciones retrospectivas y no establecen rendimiento futuro ni proporcionan señales de trading.
- Licencia no especificada: no se puede asumir ningún permiso de uso comercial.
- Sesgos y riesgo de alucinación no evaluados en la información disponible.
- El modelo se limita a una tarea financiera concreta (velas horarias BTC-USD); no hay evidencia de capacidades generales.
- Descargas y likes a cero y creación en 2026-12-26: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rayrog1601/1000tested-kronos-btc
- Modelo base: https://huggingface.co/NeoQuasar/Kronos-base
- Repositorio relacionado (Top50 model downloads): https://huggingface.co/rayrog1601/1000tested-kronos-top50
- Experimentos 1000tested: https://1000tested.ryumega.shop/
- Apoyo a la investigación: https://1000tested.ryumega.shop/support.html
