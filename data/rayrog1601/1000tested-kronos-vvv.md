# rayrog1601/1000tested-kronos-vvv

## Resumen

`rayrog1601/1000tested-kronos-vvv` es un punto de control de investigación derivado por ajuste fino de `NeoQuasar/Kronos-base`, un modelo de series temporales. El autor, rayrog1601, lo publica como notas de estudio sobre la adaptación temporal de Kronos al par VVV-USD, comparando el ajuste con velas horarias frente a mezclas de velas de 15 minutos, una hora y cuatro horas, además de ejecuciones con una sola temporalidad.

La relevancia es limitada: el propio autor indica que la distribución de los pesos está en pausa a la espera de una revisión de permisos de datos y que el repositorio no contiene pesos, datos de mercado ni paquete de inferencia. Se trata, por tanto, de documentación metodológica y no de un artefacto desplegable.

El resultado retrospectivo del estudio no alcanzó el umbral fijado para iniciar una prueba prospectiva, y la escasez de historial de precios limita las conclusiones. No hay evidencia de rendimiento futuro ni señales de negociación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base Kronos-base no detalla su arquitectura en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna del modelo base ni de este ajuste, salvo la etiqueta `time-series` y la ascendencia declarada `NeoQuasar/Kronos-base` (etiqueta `base_model:finetune`). El procedimiento descrito en la model card es un ajuste fino sobre Kronos-base con datos de velas del par VVV-USD: una ejecución comparó adaptación horaria con una mezcla de 15 minutos, una hora y cuatro horas, y dos ejecuciones adicionales usaron una única temporalidad (15 minutos o cuatro horas).

No se especifican el número de tokens, la composición del dataset, si hubo RLHF o DPO, ni innovaciones técnicas particulares. El estudio es retrospectivo.

## Capacidades

- Modelado y predicción sobre series temporales financieras (velas de precio en múltiples temporalidades: 15 minutos, una hora y cuatro horas).
- Adaptación a un activo concreto (VVV-USD) mediante ajuste fino del modelo base.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo, por tratarse de un modelo de series temporales.
- No hay paquete de inferencia ni pesos publicados en el repositorio, por lo que las capacidades descritas no son ejecutables directamente.

## Casos de uso

- Investigación metodológica en modelado de series temporales: el repositorio sirve como registro del diseño experimental de comparación entre temporalidades para otros investigadores.
- Revisión de protocolos de evaluación retrospectiva: documenta umbrales de decisión y criterios para pasar de estudio retrospectivo a prueba prospectiva.
- Auditoría de permisos de datos: el aviso de pausa por revisión de permisos puede servir de referencia sobre buenas prácticas de trazabilidad.
- Reproducción conceptual del ajuste fino de Kronos-base sobre activos ilíquidos o con historial corto, evaluando el efecto de mezclar temporalidades.
- Estudio de limitaciones por historial reducido: análisis de cómo la escasez de datos de mercado afecta a la generalización entre regímenes.
- No es adecuado, con la información disponible, para despliegues de producción, generación de señales de trading ni integración en sistemas automatizados, dado que no hay pesos ni paquete de inferencia y el autor descarta rendimiento futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el resultado retrospectivo quedó por debajo del umbral para una prueba prospectiva, sin cifras.

## Requisitos de hardware

- VRAM estimada: no disponible; no se publican pesos ni tamaño del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el autor declara que no hay paquete de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| rayrog1601/1000tested-kronos-vvv | Series temporales (ajuste fino) | no disponible | no disponible | no disponible | No (repositorio sin pesos) |
| NeoQuasar/Kronos-base | Series temporales (modelo base) | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| rayrog1601/1000tested-kronos-top50 | Series temporales (ajuste fino relacionado) | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para comparar rendimiento, licencia o disponibilidad con alternativas externas.

## Limitaciones y advertencias

- El repositorio no contiene pesos, datos de mercado ni paquete de inferencia; la distribución de puntos de control está en pausa por revisión de permisos de datos.
- Los resultados son retrospectivos y no alcanzaron el umbral para una prueba prospectiva; no establecen rendimiento futuro ni constituyen señales de trading.
- El historial de precios corto limita la inferencia entre distintos regímenes de mercado.
- Licencia no especificada: no puede asumirse uso comercial ni redistribución.
- Sesgos conocidos: no disponibles, aunque el ajuste a un único activo (VVV-USD) implica un fuerte sesgo de dominio y temporal.
- Riesgo de alucinación y limitaciones de idioma no aplican en el sentido habitual por ser un modelo de series temporales, pero no hay información sobre calibración o incertidumbre de predicciones.
- El autor menciona donaciones voluntarias sin derechos de propiedad ni retorno financiero; no debe interpretarse como oferta de producto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rayrog1601/1000tested-kronos-vvv
- Modelo base: https://huggingface.co/NeoQuasar/Kronos-base
- Experimentos 1000tested: https://1000tested.ryumega.shop/
- Modelo relacionado (Top50): https://huggingface.co/rayrog1601/1000tested-kronos-top50
- Página de apoyo al proyecto: https://1000tested.ryumega.shop/support.html
