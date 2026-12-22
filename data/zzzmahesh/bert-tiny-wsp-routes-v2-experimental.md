# zzzmahesh/BERT-Tiny-WSP-Routes-v2-experimental

## Resumen

BERT-Tiny-WSP-Routes-v2-experimental es un checkpoint de investigación derivado de google/bert_uncased_L-2_H-128_A-2, un encoder BERT diminuto de 2 capas y dimensión oculta 128 (4.416.698 parámetros totales). Lo publica el usuario zzzmahesh y aplica weight-space programming (edición directa de pesos) para modificar una única matriz feed-forward interna con el objetivo de enrutar consultas de intención del dataset Banking77 hacia ocho clases mediante fill-mask.

El modelo no es un clasificador entrenado de forma convencional: se parte de un BERT-Tiny congelado y se edita un peso para desplazar las puntuaciones del token [MASK] hacia ocho palabras verbalizadoras (apple, cancel, pin, country, phone, close, identity, visa) que se mapean a índices de etiqueta concretos de Banking77. Según la model card, el modelo sin editar acierta 87/320 y el editado 239/320 en elección forzada entre esas ocho opciones, con una KL media de 0,04098 nats frente al original.

Su relevancia es metodológica: sirve como ejemplo reproducible de edición de modelos y como caso de estudio de los límites del weight-space programming. El propio autor advierte de que el checkpoint excedió el límite de deriva del control y no superó la puerta del estudio, por lo que debe tratarse como artefacto experimental y no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, uncased), 2 capas, hidden size 128 |
| Parametros totales | 4.416.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (arquitectura BERT-Tiny, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision original) |
| Idiomas soportados | no disponible (modelo base uncased en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de google/bert_uncased_L-2_H-128_A-2: un transformer encoder de 2 capas con 128 dimensiones ocultas y 2 cabezas de atención, con cabecera de masked language modeling. No hay entrenamiento adicional completo; en su lugar se aplica weight-space programming: se modifica un único peso feed-forward interno usando ejemplos etiquetados de soporte y una respuesta de puntuación medida. Los cambios y checksums de tensores están documentados en wsp.json dentro del repositorio.

El procedimiento de uso es específico: se añade la plantilla " The topic is [MASK]." a la pregunta y se comparan únicamente las puntuaciones del token [MASK] para las ocho palabras verbalizadoras en orden fijo, cuyos índices de etiqueta en Banking77 son [2, 8, 21, 24, 42, 55, 69, 73]. El modelo guardado reproduce las 320 predicciones fijas registradas tras recargar. No requiere hooks de inferencia ni código remoto, y debe cargarse en la precisión original y en modo evaluación.

## Capacidades

- Masked language modeling (fill-mask) con BERT-Tiny en inglés.
- Enrutamiento de intención restringido a ocho clases de Banking77 mediante elección forzada entre ocho verbalizadores.
- Reproducción determinista de las 320 predicciones fijas registradas en el estudio.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (modelo base uncased en inglés).
- No dispone de modo thinking, visión ni audio.
- No es un clasificador general: la salida útil solo existe bajo la plantilla y el conjunto de ocho palabras definidos por el autor.

## Casos de uso

- Investigación en edición de modelos: usar el checkpoint como caso reproducible de weight-space programming para comparar la edición de un peso feed-forward frente a fine-tuning completo en un encoder diminuto de 4,4 M de parámetros.
- Estudio de deriva y estabilidad: evaluar cómo cambia la distribución de salida (KL media de 0,04098 nats) y el ganador sobre vocabulario completo (15/96 prompts cambiados) al editar un único peso, útil para diseñar controles de drift en pipelines de model editing.
- Docencia y divulgación: demostrar con un modelo de 4,4 M de parámetros cómo funciona el fill-mask y cómo un verbalizador mapea tokens a etiquetas de un dataset de intenciones.
- Pruebas de sensibilidad a plantillas: medir cómo el cambio de redacción del prompt puede revertir la ganancia del enrutamiento, como escenario de validación de robustez de prompts en clasificación por verbalizadores.
- Baseline para clasificadores de intención en Banking77: comparar el enfoque de edición de pesos (239/320) frente a un clasificador de n-gramas de caracteres (301/320) y frente al modelo sin editar (87/320) en experimentos internos de selección de método.
- Validación de infraestructura de despliegue: probar cargas con transformers y AutoModelForMaskedLM, verificación de checksums en wsp.json y estrategias de rollback al checkpoint original en entornos de investigación.

## Benchmarks y rendimiento

Resultados locales publicados en la model card (conjunto de 320 ejemplos de Banking77, elección forzada entre ocho verbalizadores):

| Metrica | Valor |
|---|---|
| Modelo sin editar (aciertos) | 87/320 |
| Modelo editado (aciertos) | 239/320 |
| Ganador sobre vocabulario completo cambiado | 15/96 prompts |
| KL media frente al original | 0,04098 nats |
| Verbalizador correcto sin restriccion | 0/320 |
| Clasificador de n-gramas de caracteres (referencia) | 301/320 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. El autor indica que estas mediciones son locales y no establecen habilidad general de codigo, fiabilidad financiera ni preservacion en otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (4,4 M de parámetros, unos 17,7 MB de pesos) más el overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM; funciona igual en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en Raspberry Pi.
- Opciones de despliegue: transformers (AutoModelForMaskedLM, como indica la model card); exportación a ONNX o TorchScript posible; llama.cpp, vLLM, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamaño, la inferencia es de milisegundos en CPU y sub-milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERT-Tiny-WSP-Routes-v2-experimental | 4,4 M | no disponible | 239/320 (eleccion forzada, 8 clases) | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-2_H-128_A-2 (base sin editar) | 4,4 M | no disponible | 87/320 en el mismo protocolo | Apache 2.0 | Hugging Face |
| Clasificador de n-gramas de caracteres (referencia del autor) | no disponible | no aplica | 301/320 | no disponible | no disponible |

No se dispone de comparativas con otros modelos de enrutamiento de intenciones en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint excedió el límite de deriva del control y no superó la puerta del estudio según el autor; es un artefacto experimental, no un modelo validado.
- La ganancia es frágil: cambiar la redacción del prompt puede revertirla.
- El verbalizador sin restricción acierta 0/320, por lo que el modelo solo es útil bajo la plantilla y el conjunto exacto de ocho palabras.
- El ganador sobre vocabulario completo cambió en 15/96 prompts, lo que indica inestabilidad fuera del protocolo de elección forzada.
- No establece habilidad general de razonamiento, código ni fiabilidad financiera; los resultados son mediciones locales de un estudio concreto.
- Riesgo de alucinación y sesgos del modelo base BERT-Tiny en inglés no evaluados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda conservar el checkpoint original para rollback y probar con datos propios antes de desplegar.
- La modificación es independiente y no implica aval de los autores originales de BERT.
- Los ejemplos de Banking77 provienen de PolyAI Banking77 (Casanueva et al., 2020) bajo CC BY 4.0, con filtrado de clases, eliminación de duplicados y etiquetas cortas; no se automatizan decisiones sobre clientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/BERT-Tiny-WSP-Routes-v2-experimental
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/tree/30b0a37ccaaa32f332884b96992754e246e48c5f
- Documentación de cambios y checksums: wsp.json (en el repositorio del modelo)
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
