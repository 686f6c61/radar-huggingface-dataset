# RockTheBoat/DataDecide-300M-OPRD-D55-C-50

## Resumen
DataDecide-300M-OPRD-D55-C-50 es un checkpoint experimental de destilación de conocimiento sobre el modelo allenai/DataDecide-dolma1_7-300M, publicado por el usuario RockTheBoat. Se trata de una variante del proyecto DataDecide de AI2, centrada en estudiar cómo distintas recetas de datos afectan al entrenamiento de modelos de lenguaje de escala reducida. En concreto, este checkpoint corresponde a un run de destilación OPRD (con pesos convertidos a la arquitectura Llama) que parte del paso 42500 de un modelo base y utiliza como profesor el paso 45787.

El modelo no introduce arquitectura nueva: mantiene la base transformer tipo Llama del DataDecide 300M original, con aproximadamente 371 millones de parámetros totales. El objetivo es generar un punto de control de referencia para experimentos de destilación y análisis de curvas de entrenamiento, más que un modelo listo para producción.

Su relevancia es metodológica: el autor reporta una mejora discreta pero medible en la pérdida de validación (NLL 2.3548755 frente a 2.3606719 del modelo de partida), lo que lo convierte en un ejemplo útil para validar pipelines de destilación y reproducir experimentos de investigación sobre la influencia de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos desde DataDecide 300M) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; habitualmente compatible con conversiones a GGUF mediante herramientas estándar, no documentado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es la de un transformer decoder-only tipo Llama, heredada del modelo allenai/DataDecide-dolma1_7-300M, sobre el que se aplicó destilación de conocimiento. El proceso experimental se identifica como "link06_d55-c", iniciado desde el checkpoint step42500-seed-default y teniendo como profesor el step45787-seed-default del mismo linaje de modelos DataDecide 300M.

El entrenamiento se realizó con tamaño de batch 64 y una tasa de aprendizaje máxima (peak LR) de 2e-05. Este checkpoint corresponde al paso 50 del run de destilación. El autor no detalla en la model card el dataset de entrenamiento, la composición de datos ni si se aplicaron técnicas de alineación tipo RLHF o DPO; sí se proporciona el enlace al código de entrenamiento del proyecto OPRD-Link. No se documentan innovaciones de decodificación ni mecanismos de atención alternativos en la información disponible.

## Capacidades
- Generación de texto autoregresiva en castellano y otros idiomas (el autor no detalla idiomas concretos).
- Modelo base entrenado sobre el corpus Dolma, orientado a experimentos de investigación en datos de entrenamiento.
- Destilación de conocimiento (etiqueta "knowledge-distillation" y "oprd").
- Razonamiento y tareas de lenguaje generales: no hay documentación específica de capacidades por tarea.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas por el autor.
- No se documentan capacidades de visión, audio ni modo de pensamiento.

## Casos de uso
- Investigación sobre recetas de destilación: el checkpoint permite reproducir el experimento "link06_d55-c" y comparar la curva de NLL de validación frente a otros pasos y variantes del proyecto DataDecide.
- Análisis de eficiencia de datos en modelos pequeños: útil para estudiar cómo distintos conjuntos de datos (Dolma y variantes) afectan a la pérdida de entrenamiento con 371M de parámetros.
- Punto de partida para fine-tuning experimental: el checkpoint puede servir como inicialización para experimentos adicionales de destilación o ajuste fino supervisado en laboratorios con pocos recursos.
- Generación de texto y completado básico en contextos de prototipado académico, dado su tamaño reducido y su formato safetensors estándar.
- Benchmarking de metodologías OPRD frente a entrenamiento directo: la métrica de NLL final (2.3548755 vs. 2.3606719) permite cuantificar mejoras de una receta de destilación.
- Docencia sobre entrenamiento de LLMs: su tamaño de 300M parámetros lo hace adecuado para demostraciones de pipelines completos de entrenamiento, conversión de arquitectura y evaluación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de entropía negativa (NLL) sobre el conjunto de validación Dolma: 2.3548755 para este checkpoint frente a 2.3606719 para el modelo de partida.

## Requisitos de hardware
- Inferencia en FP16: el modelo tiene 371 millones de parámetros, lo que supone aproximadamente 0,75 GB de pesos más activaciones y overhead (estimación típica de 1,5-2 GB de VRAM en total).
- Cuantización a 8 bits o 4 bits: cabría en GPUs de consumo con 4-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060), usando formatos GGUF convertidos con llama.cpp.
- GPU recomendadas para uso general: cualquier GPU con 8 GB o más (RTX 3060/3070/4060, T4, L4); también es viable en CPU para inferencia puntual.
- Despliegue: el formato safetensors es compatible con vLLM, TGI y Transformers; llama.cpp y Ollama requerirían conversión previa a GGUF (no documentada en la model card).
- Latencia y throughput: no disponibles; por el tamaño, se espera un throughput alto en GPU y bajo en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D55-C-50 (este) | 371.491.840 | no disponible | NLL 2.3548755 (validación Dolma) | no disponible | Hugging Face |
| allenai/DataDecide-dolma1_7-300M | 300M (aprox.) | no disponible | NLL 2.3606719 (validación Dolma, punto de partida) | no disponible | Hugging Face |
| Otros checkpoints DataDecide 300M | 300M (aprox.) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al linaje DataDecide porque el autor no proporciona datos de modelos externos; no se dispone de información de referencia para modelos de otra familia con los que comparar métricas.

## Limitaciones y advertencias
- Modelo experimental: etiquetado como "experimental" por el autor; no se ha validado para uso en producción.
- Licencia no disponible: no se especifica la licencia del checkpoint, por lo que el uso comercial no está autorizado de forma explícita y requiere consulta previa.
- Idiomas no documentados: no se declara qué idiomas cubre ni la calidad de su generación en castellano.
- Riesgo de alucinación: al ser un modelo base de 300M sin alineación documentada, la probabilidad de generar contenido incorrecto o incoherente es alta.
- Contexto no disponible: se desconoce la longitud máxima de secuencia soportada, lo que limita su uso en tareas de contexto largo.
- Capacidades no documentadas: no hay información sobre tool calling, agentes ni modo think, por lo que no debe asumirse su funcionamiento en esos escenarios.
- Diferencia de rendimiento limitada: la mejora en NLL respecto al modelo de partida es de aproximadamente 0,0058, lo que es pequeño y debe interpretarse con cautela.
- Nulas métricas de adopción: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D55-C-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
