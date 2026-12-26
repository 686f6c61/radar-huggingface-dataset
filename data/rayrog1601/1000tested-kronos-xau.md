# rayrog1601/1000tested-kronos-xau

## Resumen

`1000tested-kronos-xau` es un repositorio de investigación de rayrog1601 que documenta un ajuste fino del modelo base `NeoQuasar/Kronos-base`, dedicado a series temporales, sobre datos de oro y plata con velas horarias. El estudio adaptó por separado la cabeza de predicción y los dos últimos bloques transformer para cada metal, empleando particiones cronológicas para evitar fugas temporales.

La relevancia actual del repositorio es metodológica más que práctica: el autor explica que ninguna estrategia intradía de 24 horas superó la fase de desarrollo y que los diez candidatos de mayor horizonte seleccionados para evaluación posterior fallaron el test reservado. Además, la distribución de pesos está en pausa a la espera de revisar los permisos de datos, por lo que el repositorio no contiene actualmente pesos, datos de mercado ni paquete de inferencia.

Por tanto, se trata de una ficha con información muy limitada: no hay licencia declarada, no hay idiomas especificados, no hay pipeline declarado y no hay benchmarks publicados. Cualquier uso en producción queda descartado por la ausencia de artefactos distribuibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de NeoQuasar/Kronos-base; solo se detalla la adaptacion de la cabeza de prediccion y de los dos ultimos bloques) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; distribucion en pausa) |

## Arquitectura y entrenamiento

El modelo parte de `NeoQuasar/Kronos-base`, un modelo de series temporales. Según la model card, el ajuste consistió en adaptar separadamente la cabeza de predicción y los dos últimos bloques transformer para oro y para plata, a partir de velas horarias y con particiones cronológicas del histórico. No se detalla el volumen de tokens, la composición del dataset, ni si hubo fases de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

El autor no publica hiperparámetros, número de pasos, tamaño del conjunto de entrenamiento ni función de pérdida. Tampoco se especifica si el ajuste congeló el resto del modelo base o si se entrenaron capas adicionales. La información disponible se limita al diseño experimental y a los resultados negativos reportados: ninguna estrategia de 24 horas pasó el desarrollo y los diez candidatos de horizonte largo fallaron el test reservado.

## Capacidades

- Predicción sobre series temporales financieras (velas horarias de oro y plata) según el diseño del estudio.
- Adaptación específica de cabeza de predicción y dos bloques transformer finales por activo.
- Evaluación retrospectiva con particiones cronológicas.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta capacidad multilingüe (el modelo no es de lenguaje natural).
- No consta modo de razonamiento explícito (etiquetas think), visión, audio ni otras capacidades especiales.
- No hay paquete de inferencia publicado, por lo que las capacidades no son ejecutables en la práctica.

## Casos de uso

- Reproducción metodológica de experimentos de series temporales: el repositorio describe el protocolo (particiones cronológicas, adaptación de cabeza y dos bloques) y permite replicar el diseño para evaluar modelos tipo Kronos sobre otros activos.
- Evaluación de protocolos anti-fuga: sirve como ejemplo de uso de validación cronológica en lugar de aleatoria en forecasting financiero.
- Documentación de resultados negativos: útil como referencia de que ninguna estrategia de 24 horas pasó desarrollo y diez candidatos de horizonte largo fallaron el test.
- Auditoría de permisos de datos: el caso ilustra la práctica de suspender la distribución de pesos hasta revisar los permisos de los datos de mercado empleados.
- Referencia para estudios comparativos sobre Kronos-base: el enlace al repositorio Top50 de descargas permite contextualizar otros experimentos del mismo autor.
- Formación y divulgación técnica: el diseño separado por metal (oro y plata) sirve como ejemplo de ajuste por activo sobre un mismo backbone.

No se recomienda ningún uso en producción: no hay pesos distribuibles, ni licencia declarada, ni resultados que respalden rendimiento fuera de la muestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados cualitativos del estudio: ninguna estrategia primaria de 24 horas superó la fase de desarrollo y los diez candidatos de horizonte largo fallaron el test reservado. El autor indica explícitamente que estas son observaciones retrospectivas y que no establecen rendimiento futuro ni constituyen señales de trading.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni configuración de cuantización).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible, al no existir artefactos descargables.
- Opciones de despliegue: no disponible; el autor indica que el repositorio no contiene paquete de inferencia.
- Latencia y throughput: no disponibles.
- Restricción operativa: la distribución de checkpoints está en pausa a la espera de revisar los permisos de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rayrog1601/1000tested-kronos-xau | no disponible | no disponible | Negativo en desarrollo y test (sin métricas numéricas) | no disponible | Sin pesos; distribución en pausa |
| NeoQuasar/Kronos-base (modelo base) | no disponible | no disponible | No disponible en esta ficha | no disponible | Repositorio de referencia del backbone |
| rayrog1601/1000tested-kronos-top50 | no disponible | no disponible | No disponible | no disponible | Repositorio relacionado del mismo autor |

La comparativa no puede ser cuantitativa porque no se han publicado parámetros, contexto ni métricas de ninguno de los modelos citados en la información disponible.

## Limitaciones y advertencias

- No hay pesos publicados: la distribución está en pausa por revisión de permisos de datos, por lo que el modelo no es descargable ni ejecutable.
- No hay licencia declarada, lo que impide cualquier uso comercial con garantías jurídicas.
- Los resultados del estudio son negativos: ninguna estrategia de 24 horas superó desarrollo y los diez candidatos de horizonte largo fallaron el test reservado.
- Riesgo de sobreajuste por particiones cronológicas en datos financieros de alta frecuencia; el propio diseño experimental reconoce la naturaleza retrospectiva.
- Las observaciones no constituyen señales de trading ni garantizan rendimiento futuro.
- No se documentan sesgos, cobertura idiomática (no aplica a series temporales), longitud de contexto ni cuantizaciones disponibles.
- Cualquier uso en producción debe considerarse inviable con la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rayrog1601/1000tested-kronos-xau
- Modelo base: https://huggingface.co/NeoQuasar/Kronos-base
- Experimentos 1000tested: https://1000tested.ryumega.shop/
- Repositorio Top50 de descargas: https://huggingface.co/rayrog1601/1000tested-kronos-top50
- Página de apoyo al proyecto: https://1000tested.ryumega.shop/support.html
