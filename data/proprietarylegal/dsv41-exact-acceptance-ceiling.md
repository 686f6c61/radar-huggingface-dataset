# ProprietaryLegal/dsv41-exact-acceptance-ceiling

## Resumen

`ProprietaryLegal/dsv41-exact-acceptance-ceiling` no es un modelo generativo al uso, sino un repositorio metodológico publicado por PLI Labs (el brazo de investigación abierta de Proprietary Legal Intelligence) que documenta cómo medir el techo de aceptación exacto de un borrador (*drafter*) especulativo greedy frente al modelo objetivo DeepSeek-V4.1-Flash-1017. El repositorio contiene únicamente el método y los resultados agregados: no incluye capturas, prompts, tokens, volcados de referencia ni pesos.

El problema que aborda es separar dos causas de una baja tasa de aceptación en decodificación especulativa: la entropía de muestreo del modelo objetivo y el desajuste del borrador. Para ello reproduce, contra el mismo objetivo servido, las logprobs de los prefijos comprometidos y calcula el techo de aceptación de un oráculo greedy frente al borrador capturado. Es relevante como referencia metodológica para quienes evalúan si merece la pena adaptar un borrador a una carga de trabajo concreta, y como ejemplo de análisis con incertidumbre agrupada por petición.

El estado del proyecto es explícitamente **retirado**: PLI Labs retiró DGX sPLIce para DeepSeek-V4.1-Flash-1017 el 5 de noviembre de 2026, y los dos pilotos de autodestilización no cumplieron los criterios de aceptación; el entrenamiento se detuvo el 27 de octubre de 2026 sin adaptador desplegado ni ganancia de serving demostrada. El modelo base declarado es `deepseek-ai/DeepSeek-V4.1-Flash-1017`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo entrenado: repositorio metodológico y de resultados agregados sobre un drafter especulativo greedy y el objetivo DeepSeek-V4.1-Flash-1017 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona un drafter cuantizado capturado, sin detallar el esquema) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (el repositorio no incluye pesos) |

## Arquitectura y entrenamiento

La model card describe un procedimiento de medición, no una arquitectura de red. El drafter de las capturas proponía tokens greedy; a temperatura T = 1, la verificación acepta un token propuesto `d` con probabilidad `p_target(d | prefix)`, de modo que un oráculo target-greedy que proponga `argmax p_target` tendría una probabilidad de aceptación igual a `max p_target` en esa posición. La herramienta `d1/exact_ceiling.py build` reconstruye la secuencia contigua de tokens comprometidos de cada petición capturada y emite una petición de completado con `prompt_logprobs: 20`, que se reproduce contra el mismo objetivo servido, tokenizador y contrato de muestreo.

El scorer promedia, por rondas, sumas suavizadas con un indicador de coincidencia de prefijo (`product_{i<k} 1(x_i = g_i)` para el oráculo y `product_{i<k} 1(x_i = d_i)` para el borrador capturado) para no multiplicar probabilidades marginales medias como si las posiciones fuesen independientes. Se incluye un diagnóstico KL frente a un drafter nativo de referencia en FP32 con teacher forcing, usando el soporte devuelto más un cubo de masa residual, no un KL de vocabulario completo. También se describe un *logit lens* más barato (`d1/ceiling.py`) que aplica la normalización final y la cabeza de salida del objetivo a la entrada de su última capa, con calibración de confianza a temperatura y validación dejando peticiones completas fuera.

En cuanto a entrenamiento, hubo dos pilotos de autodistilización que no alcanzaron los criterios de aceptación; el entrenamiento se detuvo el 27 de octubre de 2026 sin adaptador desplegado. La incertidumbre se estima con bootstrap agrupado por petición (se remuestrean peticiones con reemplazo conservando todas sus observaciones); solo había cuatro peticiones disponibles, por lo que los intervalos agrupados son amplios.

## Capacidades

- Medición del techo de aceptación exacto de un drafter especulativo greedy usando las probabilidades del propio objetivo sobre trayectorias comprometidas.
- Separación entre entropía de muestreo del objetivo y desajuste del borrador como causas de baja aceptación; las posiciones tardías del borrador muestran el mayor desajuste.
- Reconstrucción de secuencias de tokens comprometidos y reproducción de logprobs de siguiente token sobre prefijos comprometidos (`prompt_logprobs: 20`).
- Diagnóstico KL acotado al soporte devuelto más un cubo de masa residual, frente a un drafter nativo FP32 con teacher forcing.
- Estimación mediante *logit lens* sobre la entrada de la última capa del objetivo, con tasas de acierto empíricas y estimaciones condicionadas a supuestos de calibración.
- Intervalos de confianza con bootstrap agrupado por petición y comparación de predictores mediante diferencias pareadas por ronda.
- No incluye generación de texto, tool calling, capacidades de agente, visión, audio ni multilingüismo: no es un modelo de inferencia.

## Casos de uso

- Decidir si merece la pena adaptar un borrador a una carga de trabajo: reproduciendo las capturas propias contra el objetivo servido, el método indica cuánto margen de aceptación queda recuperable antes de invertir en entrenamiento.
- Comparar un drafter con su objetivo sobre el mismo tráfico: permite distinguir si la baja aceptación proviene de la entropía del objetivo o del desajuste del drafter, y en qué posición de la cadena se concentra.
- Auditoría de despliegues de decodificación especulativa: sirve como marco de referencia para justificar o descartar un pipeline antes de pasar a producción, con métricas agregadas por petición.
- Investigación en cuantización y destilación de borradores: el diagnóstico KL acotado al soporte documentado ayuda a caracterizar el impacto de un borrador cuantizado o de un drafter nativo FP32.
- Diseño de evaluaciones con incertidumbre honesta: el esquema de bootstrap agrupado por petición y las diferencias pareadas por ronda son directamente reutilizables para cualquier benchmark de decodificación especulativa con pocas peticiones.
- Reproducción metodológica: el repositorio aporta el arnés de medición (`dsv41-window-harness`), el muestreo de borradores (`dsv41-sampled-drafting`) y el archivo de código del 27 de octubre para que otros grupos repliquen el análisis con sus propias capturas y objetivo.
- Referencia para equipos de infraestructura con DGX Spark / GB10 y RTX 3090: los enlaces al proyecto DGX sPLIce y al reparto de borrador en x86 documentan el contexto de despliegue donde se tomaron las capturas del 22 de octubre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta resultados agregados del propio análisis (techo del oráculo, puntuación de la cadena greedy del borrador capturado y diagnóstico KL), sin cifras numéricas concretas en la información proporcionada.

## Requisitos de hardware

- El repositorio no contiene pesos, por lo que no requiere VRAM para inferencia por sí mismo; contiene scripts de análisis en Python.
- Las capturas de octubre de 2026 se tomaron con el borrador ejecutándose en dos DGX Spark con GB10, según los tags y el contexto del proyecto DGX sPLIce (DGX-Spark sobre 2xDGX-Spark con 2xRTX3090 y offload x86 para el borrador).
- Para repetir el análisis es necesario servir el objetivo DeepSeek-V4.1-Flash-1017 y su tokenizador y contrato de muestreo: es el componente que consume la mayor parte de los recursos, con requisitos de hardware no disponibles en esta información.
- Opciones de despliegue: no disponibles para este repositorio; el proyecto asociado referencia despliegues con offload y tensor paralelo sobre dos DGX Spark, sin detalles de frameworks en la información proporcionada.
- Latencia y throughput: no disponibles; la model card advierte explícitamente de que el techo reportado no es una ganancia de throughput medida.

## Comparativa con modelos similares

| Aspecto | dsv41-exact-acceptance-ceiling | DGX-MegaSpeed-Honeypot (V4.1-Flash-1214) | Repositorios de métodos de decodificación especulativa estándar |
|---|---|---|---|
| Tipo | Metodología y resultados agregados | Metodología y pesos asociados a un despliegue | No disponible |
| Modelo objetivo | DeepSeek-V4.1-Flash-1017 | DeepSeek-V4.1-Flash-1214 | No disponible |
| Parámetros | No disponible | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | apache-2.0 | No disponible | No disponible |
| Disponibilidad | Pública en HF, sin pesos | Indicada como pública («weights») | No disponible |

## Limitaciones y advertencias

- El propio repositorio es advertencia: PLI Labs retiró DGX sPLIce para DeepSeek-V4.1-Flash-1017 el 5 de noviembre de 2026 y no hay adaptador desplegado ni ganancia de serving demostrada; los pilotos de autodistilización no cumplieron los criterios de aceptación.
- El término «exact» se refiere solo a las probabilidades devueltas por el objetivo servido sobre los prefijos registrados; el techo reportado es una estimación de muestra finita para un oráculo target-greedy, no una garantía poblacional ni una ganancia de throughput medida.
- Un borrador capturado ausente del soporte devuelto recibe probabilidad cero, por lo que su puntuación es una cota inferior.
- El diagnóstico KL no es un KL de vocabulario completo: usa el soporte devuelto más un cubo de masa residual, y se compara con el drafter nativo FP32 con teacher forcing, no con el drafter cuantizado capturado.
- El *logit lens* omite la última capa y el colapso de flujo aprendido, por lo que es un proxy; su estimación depende de supuestos de calibración de confianza que la reproducción exacta debe sustituir, no validar.
- Solo había cuatro peticiones disponibles, de modo que los intervalos agrupados por petición son amplios; `exact_ceiling.py` no calcula intervalo de confianza sobre la reproducción exacta.
- No se incluyen capturas, prompts, tokens, volcados de referencia ni pesos; repetir el análisis exige aportar capturas propias y el modelo objetivo correspondiente.
- Licencia Apache 2.0: permite uso comercial del material, pero el repositorio no contiene artefactos de modelo sobre los que inferir, y el estado retirado desaconseja tratarlo como componente de producción.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación porque no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-exact-acceptance-ceiling
- Código y documentación: https://github.com/ProprietaryLegal/dsv41-exact-acceptance-ceiling
- DGX sPLIce (2xDGX-Spark + 2xRTX3090, drafter x86 offload): https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- DGX Megaspeed Honeypot (V4.1-Flash-1214, EXL3, 2xDGX-Spark TP2): https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Pesos del proyecto anterior: https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Colección de entradas: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-two-dgx-sparks
- Archivo de código del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Arnés de medición: https://github.com/ProprietaryLegal/dsv41-window-harness
- Muestreo de borradores: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe de proyecto del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
