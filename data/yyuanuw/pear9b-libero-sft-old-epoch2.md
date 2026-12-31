# yyuanuw/PEAR9B-LIBERO-SFT-old-epoch2

## Resumen

PEAR9B-LIBERO-SFT-old-epoch2 es un checkpoint de investigación publicado en Hugging Face por el usuario `yyuanuw`. Se trata de un modelo de 9.409.813.744 parámetros (unos 9,4 mil millones) exportado en formato `safetensors`, etiquetado con la arquitectura `qwen3_5` en los metadatos del Hub. Según la model card, corresponde a la ejecución `small9b/s9old_sft`, en la época número 2, y ha sido entrenado como política PEAR LIBERO mediante funciones de pérdida de predicción de observaciones y *rejection sampling*.

El modelo está orientado a tareas de manipulación robótica en el entorno de simulación LIBERO, no a generación de texto general. La model card indica explícitamente que debe evaluarse con el arnés de PEAR (harness) a bajo esfuerzo de razonamiento sobre los conjuntos LIBERO-Plus y LIBERO-PRO (con la variante `ext3500_p3k`). Solo se publican los pesos, sin estado del optimizador.

Su relevancia ahora es limitada: es un checkpoint de investigación intermedio, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin pipeline asignado. Se debe tratar como material reproducible para experimentos de robótica con PEAR, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag de metadatos del Hub); política PEAR LIBERO |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Los metadatos del Hub la asocian al tag `qwen3_5`, lo que sugiere una base de tipo transformer con la convención de nomenclatura de Qwen. La denominación "PEAR9B-LIBERO" indica que se usa como política de decisión dentro del marco PEAR para los entornos de referencia LIBERO (LIBERO-Plus y LIBERO-PRO).

El entrenamiento se realizó en la ejecución `small9b/s9old_sft`, época 2, según la model card. Se aplicaron funciones de pérdida de predicción de observaciones y *rejection sampling*. La documentación no aporta el número de tokens, la composición del conjunto de datos, la existencia de RLHF o DPO, ni innovaciones técnicas adicionales más allá de las mencionadas. El tamaño del repositorio es de 18,8 GB, consistente con los ~9,4 mil millones de parámetros en precisión alta (alrededor de 2 bytes por parámetro sin cuantización adicional).

## Capacidades

- Política de manipulación robótica para entornos LIBERO, evaluable mediante el arnés de PEAR.
- Predicción de observaciones como señal auxiliar de entrenamiento (*observation-prediction losses*).
- *Rejection sampling* aplicado durante el ajuste supervisado (SFT).
- Razonamiento de bajo esfuerzo durante la evaluación según las instrucciones de la model card.
- Soporte de tool calling, function calling o modo agente: no disponible en la información.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Reproducción de experimentos PEAR: cargar los pesos en el arnés de PEAR para evaluar la política sobre LIBERO-Plus y LIBERO-PRO (`ext3500_p3k`), comparando con otros checkpoints de la misma ejecución.
- Investigación sobre ajuste supervisado con *rejection sampling*: usar el checkpoint como línea base para medir el efecto de las funciones de pérdida de predicción de observaciones.
- Validación de pipelines de robótica simulada: integrar el modelo como política de decisión en tareas de manipulación de LIBERO para pruebas de regresión de código del arnés.
- Estudio de esfuerzo de razonamiento: comparar el comportamiento con razonamiento bajo frente a otros checkpoints intermedios de la misma serie `small9b`.
- Análisis de checkpoints intermedios: al ser la época 2 de un entrenamiento, sirve para estudiar dinámicas de convergencia antes del checkpoint final.
- Conexión de la arquitectura `qwen3_5` a infraestructura de texto: los 9,4 mil millones de pesos en `safetensors` permiten cargar el modelo con librerías estándar de Hugging Face para inspección de capas y pesos, aunque no hay documentación sobre tareas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (9,4 mil millones de parámetros, 18,8 GB en safetensors) cabría esperar aproximadamente 18-19 GB en fp16, pero esto es una estimación derivada del tamaño del repositorio, no un dato declarado por el autor.
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card solo menciona el arnés de PEAR.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El contexto identificativo (LIBERO, PEAR) no incluye referencias a alternativas con specs declaradas, por lo que la comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PEAR9B-LIBERO-SFT-old-epoch2 | 9.409.813.744 | no disponible | no disponible | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigación sin documentación de licencia: no se autoriza explícitamente el uso comercial; conviene tratar la licencia como desconocida hasta aclararla con el autor.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación por terceros.
- La model card precisa que la evaluación se haga con el arnés de PEAR a bajo esfuerzo de razonamiento; evaluarlo en otras condiciones puede no ser representativo.
- No hay datos sobre sesgos, idiomas, longitud de contexto ni tasas de alucinación.
- Al ser la época 2 de un `small9b`, es un checkpoint intermedio y probablemente no sea la versión óptima de la ejecución.
- No se publica estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- La asociación con el tag `qwen3_5` viene de metadatos del Hub y no se explica en la model card; la arquitectura concreta queda sin confirmar.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-SFT-old-epoch2
- Arnés de evaluación PEAR (referenciado en la model card): no disponible
- Conjuntos LIBERO-Plus y LIBERO-PRO (referenciados en la model card): no disponible
- Paper original de PEAR: no disponible
