# SZLHOLDINGS/WILLAY-estate-sft-v1

## Resumen

WILLAY-estate-sft-v1 es un adaptador LoRA publicado por SZLHOLDINGS sobre un modelo base identificado en el repositorio como "SZLHOLDINGS/WILLAY", aunque la propia model card marca ese campo como UNKNOWN. El adaptador está entrenado con 200 pasos sobre un volumen de entrenamiento interno ("estate training volume harvest", oleada w33, reanudación con rango r16) y se distribuye con licencia Apache 2.0. El repositorio tiene 25 descargas y ningún "like", lo que indica un artefacto de investigación interna más que un modelo de producción.

El dato más relevante para cualquier evaluador es el registro de entrenamiento incluido en `model_receipt.json`: la pérdida pasó de 13,69 en el primer paso a 13,03 en el último, con un mínimo de 12,95. Es decir, la pérdida apenas se movió durante el entrenamiento (ratio loss_last/loss_first de 0,95), lo que sugiere un ajuste muy débil o un problema de configuración (learning rate, datos o rango del adaptador). La model card no hace ninguna afirmación de calidad y remite explícitamente a los recibos de entrenamiento.

El adaptador pesa 494.032.768 parámetros según los safetensors del repositorio, un tamaño considerable para un LoRA que probablemente refleja el rango y las capas objetivo, no el tamaño del modelo base. No se especifica arquitectura, contexto ni idiomas más allá del inglés. Es, en la práctica, un artefacto experimental de la familia "Willay · línea D" de SZLHOLDINGS, útil para auditar su pipeline de entrenamiento más que para desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base no especificado (marcado como UNKNOWN en la model card; el campo base_model apunta a SZLHOLDINGS/WILLAY) |
| Parametros totales | 494.032.768 (según safetensors del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (r16, según la descripción "w33 wave, r16 resume") entrenado con la librería PEFT. La model card no identifica la arquitectura del modelo base: el campo `base_model` aparece como UNKNOWN y la procedencia remite a una ruta local del volumen de entrenamiento ("local estate copy, not an HF id"), no a un identificador de Hugging Face. Por tanto, no se puede confirmar si el base es un transformer denso, un MoE o un modelo híbrido, ni su número de parámetros o ventana de contexto.

El entrenamiento consistió en 200 pasos ejecutados en una sola GPU (gpu=1) con un tiempo de ejecución de 113,9 segundos. La pérdida registrada en `model_receipt.json` es de 13,6896 en el primer paso, 12,9502 en el mínimo y 13,0339 en el último, con un ratio final/inicial de 0,95. No se documentan datos de entrenamiento (número de tokens, composición del dataset), ni fases de RLHF, DPO o SFT adicionales, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card declara explícitamente que no se hacen afirmaciones de calidad.

## Capacidades

- Generación de texto en inglés, heredada del modelo base (no verificable por falta de identificación del base).
- Ajuste fino con LoRA sobre un dominio no especificado; la model card no describe la tarea objetivo más allá de "estate training volume harvest".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés declarado en los tags.
- No se documenta modo thinking, visión, audio ni ninguna capacidad especial.
- No se documentan capacidades de código o matemáticas.

## Casos de uso

- Auditoría de pipelines de entrenamiento: el repositorio incluye recibos verificables (`model_receipt.json` con pérdidas, pasos y tiempo de ejecución) que permiten reconstruir exactamente cómo se entrenó el adaptador; útil para equipos que quieran replicar o depurar su proceso de SFT con PEFT.
- Investigación sobre ajuste fino con LoRA de rango 16: sirve como ejemplo reproducible de un entrenamiento corto (200 pasos, 113,9 segundos en una GPU) para estudiar curvas de pérdida y estabilidad en adaptadores de bajo rango.
- Pruebas de carga de adaptadores PEFT: al ser un adaptador safetensors estándar, puede cargarse con `PeftModel.from_pretrained` para validar flujos de integración en pipelines propios, siempre que se disponga del modelo base correcto.
- Estudio de procedencia y trazabilidad de modelos: el formato de recibos con sha256 y campos medidos es un caso práctico para diseñar sistemas de auditoría de artefactos en el Hub.
- Docencia sobre limitaciones del ajuste fino: la pérdida que apenas se mueve (13,69 a 13,03) es un ejemplo real de un entrenamiento que probablemente no convergió, útil para enseñar a interpretar curvas de pérdida.
- No se recomienda su uso en atención al cliente, generación de código en producción ni ninguna tarea de usuario final, dado que no hay evaluación de calidad ni identificación del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de evaluación; solo el registro de pérdida de entrenamiento (loss_first=13,6896, loss_min=12,9502, loss_last=13,0339).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al depender del modelo base no identificado. El adaptador en sí ocupa aproximadamente 0,99 GB en precisión fp32 (494 M de parámetros × 4 bytes) o unos 0,5 GB en fp16.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó en una sola GPU (gpu=1) sin especificar modelo.
- ¿Cabe en GPU de consumo? El adaptador sí; el modelo base es desconocido, por lo que no se puede confirmar.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), y potencialmente vLLM o TGI si el base lo soporta, aunque no hay documentación al respecto.
- Latencia y throughput estimados: no disponible. El único dato temporal es el tiempo de entrenamiento (113,9 s para 200 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WILLAY-estate-sft-v1 | 494 M (adaptador) | no disponible | apache-2.0 | Hugging Face (25 descargas) | Base no identificado; pérdida apenas converge |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se conocen adaptadores comparables de la misma familia con datos publicados |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA de dominio específico) con la que establecer una comparación rigurosa.

## Limitaciones y advertencias

- El modelo base no está identificado: el campo `base_model` es UNKNOWN y la procedencia apunta a una ruta local interna, lo que impide reproducir el entorno de entrenamiento y evaluar el modelo completo.
- La pérdida de entrenamiento apenas se movió (13,69 a 13,03, ratio 0,95), lo que sugiere que el ajuste no convergió o que la configuración (learning rate, datos, rango) no fue efectiva.
- No hay ninguna evaluación de calidad, benchmark ni prueba de capacidades documentada; la model card declara explícitamente que no se hacen afirmaciones de calidad.
- Riesgo de alucinación: no evaluado, pero al ser un adaptador sin validación sobre el base, el riesgo es indeterminado.
- Sesgos conocidos: no documentados; el único idioma declarado es el inglés, sin información sobre cobertura o sesgos lingüísticos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al desconocerse el modelo base no se puede garantizar que la licencia del base sea compatible con uso comercial.
- Caveat para producción: el tamaño del adaptador (494 M de parámetros) y la falta de identificación del base hacen inviable un despliegue responsable sin trabajo adicional de verificación.
- El repositorio tiene 25 descargas y 0 "likes", lo que refleja una adopción mínima y ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/WILLAY-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/WILLAY-estate-sft-v1/blob/1ea23512669e77e40008c7d2f7e6bb421055d193/model_receipt.json
- Modelo base referenciado: https://huggingface.co/SZLHOLDINGS/WILLAY (no verificado; la model card lo marca como UNKNOWN)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
