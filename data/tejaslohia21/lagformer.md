# Tejaslohia21/LagFormer

## Resumen

LagFormer es un modelo de regresion de periodo para series temporales dispersas e irregularmente muestreadas, desarrollado por Tejas Lohia, Matthew Graham, Andrew Drake y Ashish Mahabal (Caltech) y publicado en ICLR 2027 (arXiv:2612.01103). Su dominio de aplicacion principal son las curvas de luz astronomicas, concretamente las del Zwicky Transient Facility (ZTF), aunque el planteamiento es generico para cualquier serie muestreada de forma no uniforme.

El modelo aborda un problema clasico: estimar el periodo de un objeto variable sin recurrir a una rejilla de frecuencias de prueba ni a interpolacion previa. LagFormer usa un encoder transformer que convierte cada observacion en un token, un correlograma exacto que agrupa cada par de tokens por su diferencia temporal en un eje log-lag y un peine armonico que recoge los multiplos de cada periodo candidato para producir una distribucion sobre el log-periodo. Una segunda etapa refina la estimacion dentro del armonico seleccionado.

El repositorio (0,6 GB) contiene los pesos de la primera etapa para tres semillas de entrenamiento (42, 43 y 44), el refinador de segunda etapa y un script de ejemplo. Es relevante ahora porque elimina la dependencia de metodos como Lomb-Scargle o PDM sobre rejillas densas, con una mejora medible en la tasa de acierto dentro del 10 % del periodo verdadero sobre datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con correlograma exacto en eje log-lag y peine armonico; refinador de segunda etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 1.536 observaciones por serie |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico sobre series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `best.pt` (carga con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

LagFormer consta de dos etapas. En la primera, un encoder transformer convierte cada observacion `(t, y, err)` en un token; a continuacion se calcula un correlograma exacto que agrupa cada par de tokens segun su diferencia temporal sobre un eje log-lag, y un peine armonico recolecta los multiplos de cada periodo candidato. La red produce una distribucion sobre el log-periodo, con ajuste de logits mediante la prior de etiquetas `log_prior.npy` derivada del conjunto de entrenamiento. El rango de salida cubre periodos de 0,01 a 120 unidades de tiempo. La segunda etapa (`stage2/refiner`) aplica una contraccion aprendida que refina la estimacion dentro del armonico seleccionado.

El entrenamiento se realizo exclusivamente sobre series sinteticas que replican el muestreo y el ruido de curvas de luz reales de ZTF. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no disponibles). Tampoco se documentan innovaciones adicionales fuera del correlograma exacto y el peine armonico descritos en el paper.

## Capacidades

- Estimacion de periodo sobre series temporales muestreadas de forma irregular, sin rejilla de frecuencias ni interpolacion.
- Regresion de periodo en el rango 0,01–120 unidades de tiempo (escala reescalable por el usuario).
- Procesamiento de hasta 1.536 observaciones por serie.
- Acepta observaciones con columna de error opcional (`t`, `y`, `err`).
- Dos etapas: estimacion inicial y refinado dentro del armonico seleccionado.
- Soporte de ajuste de logits mediante prior de etiquetas de entrenamiento.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes.

## Casos de uso

- Analisis de curvas de luz astronomicas del ZTF: el modelo estima directamente el periodo de estrellas variables y objetos transitorios a partir de series con muestreo irregular, evitando el coste computacional de barrer una rejilla densa de frecuencias con Lomb-Scargle o PDM. Es adecuado porque se entreno sobre series sinteticas que replican el ruido y el muestreo reales de ZTF.
- Procesamiento masivo de catalogos: con hasta 1.536 observaciones por serie y una salida directa de distribucion sobre log-periodo, se puede aplicar en lote sobre miles de objetos para priorizar candidatos que revisar manualmente.
- Deteccion temprana de periodos en alertas de transitorios: la reestimacion rapida sin interpolacion permite obtener un periodo aproximado antes de disparar seguimiento, como complemento a los pipelines de alerta.
- Validacion cruzada de periodos publicados: en series reales donde LagFormer coincide con el periodo publicado en el mismo multiplo, su estimacion produce un plegado mas compacto en el 51,9 % de los casos, util para refinar catalogos existentes.
- Investigacion sobre metodos de regresion de periodo: el codigo y los pesos permiten reproducir ablaciones y comparar contra metodos clasicos en conjuntos propios, al ser Apache-2.0.
- Filtrado de falsos positivos: la distribucion sobre log-periodo puede usarse como senal de confianza para descartar objetos sin periodicidad clara antes de un analisis mas costoso.
- Aplicaciones genericas sobre series temporales irregulares (sensores, telemetria) siempre que los periodos esperados se reescalen al rango 0,01–120 unidades de tiempo.

## Benchmarks y rendimiento

Resultados del paper sobre 60.227 series sinteticas de test:

| Metodo | Dentro del 10 % del periodo verdadero |
|---|---:|
| Lomb–Scargle periodogram | 69,3 % |
| PDM | 85,0 % |
| LagFormer (seed 42) | 90,2 % |

En 17.129 series reales reservadas, entre aquellos casos en que LagFormer y el periodo publicado seleccionan el mismo multiplo, la estimacion de LagFormer produce un plegado mas compacto en el 51,9 % de los casos. Las tablas completas, lineas base aprendidas y ablaciones estan en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0,6 GB, lo que sugiere que el conjunto de pesos cabe en GPU consumidoras.
- GPU recomendadas: no disponibles; por tamano de repositorio, se espera ejecucion en GPU de gama media o consumidora.
- Cabe en GPU consumidora: probablemente si, segun el tamano de 0,6 GB, aunque no hay datos explicitos.
- Opciones de despliegue: PyTorch con safetensors; el script `example.py` imprime estimacion de primera etapa, refinada y periodo pulido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (sintetico, 10 %) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| LagFormer | Transformer con correlograma exacto | 1.536 obs. | 90,2 % | Apache-2.0 | Hugging Face + GitHub |
| Lomb–Scargle | Periodograma clasico | Serie completa | 69,3 % | Segun implementacion | Estandar astronomico |
| PDM | Periodograma clasico | Serie completa | 85,0 % | Segun implementacion | Estandar astronomico |
| Lineas base aprendidas del paper | Modelos neuronales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con series sinteticas que reproducen ZTF; el comportamiento en otros dominios o instrumentos no esta validado.
- El rango de salida 0,01–120 unidades de tiempo obliga a reescalar la serie temporal; periodos fuera de ese rango no se estiman.
- La mayoria de errores son armonicos: medio periodo es el error mas comun en test sintetico y doble periodo en datos reales de survey.
- Limite de 1.536 observaciones por serie.
- No se documentan sesgos especificos ni riesgo de alucinacion, aunque la distribucion sobre log-periodo puede producir picos erroneos en armonicos.
- Licencia Apache-2.0: sin restricciones conocidas para uso comercial.
- El modelo es de investigacion y no se reportan pruebas de produccion ni latencias medidas; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Tejaslohia21/LagFormer
- Paper: https://arxiv.org/abs/2612.01103
- Codigo: https://github.com/AshishMahabal/LagFormer
- Project page: https://tejaslohia21.github.io/lagformer/
