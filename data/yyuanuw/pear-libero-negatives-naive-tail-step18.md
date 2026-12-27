# yyuanuw/PEAR-LIBERO-negatives-naive-tail-step18

## Resumen

PEAR-LIBERO-negatives-naive-tail-step18 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face, obtenido mediante un fine-tuning completo en bf16 del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Está diseñado para experimentar con aprendizaje fuera de política (off-policy) a partir de datos negativos, es decir, usar explícitamente los fallos registrados durante las interacciones como señal de entrenamiento en el entorno LIBERO.

El checkpoint corresponde al paso 18 de un entrenamiento cuya parada de colapso registrada estaba en el paso 15. Según la model card, se continuó desde el paso 15 para documentar el colapso: la entropía cruzada sobre los tokens de éxito explota hasta 5,9 en el paso 18, 11,5 en el paso 20 y aproximadamente 55 en el paso 25. El propio autor advierte de que no es una política utilizable más allá del paso 16, por lo que se trata de un artefacto de diagnóstico y no de un modelo destinado a producción.

Su relevancia es metodológica: documenta el comportamiento de una variante concreta del método PEAR (RS más push-down ingenuo con NLL negativa sobre tokens de fallo, en su forma estándar de un solo optimizador) y permite a investigadores reproducir el punto exacto en el que la señal positiva deja de sostenerse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; detalles de arquitectura del checkpoint no publicados) |
| Parametros totales | no disponible (el nombre del base_model indica 27B; no se confirma en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (fine-tune completo en bf16; formato de los ficheros no especificado) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, cuyos detalles internos no se especifican en la model card. El entrenamiento fue un fine-tune completo en precisión bf16, con SFT offline, tasa de aprendizaje 1,67e-6, tamaño de lote 32 y semilla 1234, sobre 12.719 rollouts propios, de los cuales 2.815 son éxitos. No se emplearon datos de LIBERO-Plus ni LIBERO-PRO durante el entrenamiento.

La innovación experimental consiste en el uso directo de los fallos: RS más una compresión "push-down" ingenua mediante NLL negativa aplicada a los tokens de fallo, en la variante estándar de un único optimizador. Este checkpoint extiende el entrenamiento de su predecesor (yyuanuw/PEAR-LIBERO-negatives-naive-step15) hasta el paso 18, superando el límite declarado de 15 pasos, con el objetivo de dejar registrado el colapso de la entrenabilidad. Los pasos 1 a 15 corresponden al checkpoint anterior.

## Capacidades

- Ejecución de tareas robóticas en el entorno de simulación LIBERO mediante una política entrenada con SFT sobre rollouts propios.
- Soporte de razonamiento de varias vueltas dentro del bucle de episodio, al heredar el modelo base de la familia Qwen.
- Aprendizaje off-policy a partir de observaciones negativas, mediado por relación entre objetos, según el marco PEAR aplicado a LIBERO.
- Uso diagnóstico: permite inspeccionar cómo evoluciona la CE de los tokens de éxito al mantener activa la NLL negativa.
- No se han documentado capacidades de tool calling, visión, audio ni agentes genéricos en la model card de este checkpoint.

## Casos de uso

- Reproducción del colapso del entrenamiento: usar este checkpoint para replicar el aumento de la CE de tokens de éxito (5,9 en el paso 18 frente a valores previos) y ajustar el criterio de parada del método.
- Estudio comparativo entre variantes de PEAR: contrastar la variante "naive push-down" con alternativas de dos optimizadores o con regularizaciones más suaves, partiendo de los pasos 1 a 15 del checkpoint previo.
- Diagnóstico de estabilidad de optimización en robótica: analizar la relación entre el tamaño del lote (32), la tasa de aprendizaje (1,67e-6) y el punto de divergencia.
- Evaluación de políticas fuera de distribución: medir el éxito en LIBERO con la política detenida en el paso 15 frente a los pasos 16 y 18 para caracterizar el margen útil.
- Generación de datos negativos etiquetados: reutilizar los 12.719 rollouts (2.815 éxitos) como conjunto de partida para entrenar detectores de fallo o clasificadores de éxito en robótica manipulativa.
- Auditoría de integración en el ecosistema PEAR/Qwen-27B: comprobar compatibilidad de pesos en bf16 con los scripts de inferencia y evaluación de LIBERO antes de reutilizar un checkpoint sano del mismo linaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada en la model card es la entropía cruzada sobre tokens de éxito durante el entrenamiento: 5,9 en el paso 18, 11,5 en el paso 20 y aproximadamente 55 en el paso 25, cifras que ilustran el colapso y no un rendimiento de tarea. No se reportan tasas de éxito en LIBERO.

## Requisitos de hardware

- VRAM estimada en bf16: no disponible de forma explícita; con un modelo base de 27B indicado en el nombre, la inferencia en bf16 suele requerir del orden de 54 GB o más, aunque esto no se confirma en la model card.
- GPU recomendadas: no disponible. Por el tamaño indicado del base_model, familias de 80 GB como A100 o H100 serían las candidatas habituales, sin datos publicados que lo verifiquen.
- Cabida en GPU de consumo: no disponible; no se informa de variantes cuantizadas.
- Opciones de despliegue: no se indican. El pipeline declarado es "robotics", y el método de ejecución depende del harness de LIBERO del modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-naive-tail-step18 | no disponible (base 27B) | no disponible | no disponible (colapso declarado) | no disponible | público en HF |
| yyuanuw/PEAR-LIBERO-negatives-naive-step15 | no disponible (base 27B) | no disponible | no disponible | no disponible | público en HF |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | no disponible (27B indicado) | no disponible | no disponible | no disponible | público en HF |

## Limitaciones y advertencias

- No es una política utilizable más allá del paso 16, tal como advierte el autor; su función es documental.
- La CE sobre tokens de éxito explota al continuar el entrenamiento: 5,9 en el paso 18, 11,5 en el paso 20 y unos 55 en el paso 25.
- Los datos de entrenamiento son 12.719 rollouts propios, con solo 2.815 éxitos; no se usaron LIBERO-Plus ni LIBERO-PRO, lo que limita la generalización a otros entornos.
- Licencia no disponible: no puede asumirse permiso para uso comercial ni para redistribución.
- Idiomas y sesgos no documentados; al ser un checkpoint de robótica, su dominio lingüístico no está especificado.
- Riesgo de alucinación del modelo base no evaluado en este checkpoint.
- No hay benchmarks publicados que permitan comparar con otras políticas robóticas.
- Fecha de creación y última actualización idénticas (27 de diciembre de 2026) y cero descargas y cero likes en Hugging Face: es un artefacto recién publicado y sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-tail-step18
- Checkpoint previo (pasos 1-15): https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-step15
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
