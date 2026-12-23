# piolpro/cascade-cyber

## Resumen

Cascade Cyber es un fine-tune especializado en ciberseguridad del modelo Cascade-3-30B-A3B de Nemotron Labs, una arquitectura híbrida MoE de tipo Nemotron-H con 3.000 millones de parámetros activos. El autor, piolpro, lo ha entrenado con LoRA sobre datos de CyberGym para tareas de investigación de vulnerabilidades, generación de parches y preguntas y respuestas de seguridad. Se distribuye en formato GGUF cuantizado a q4_0 y como adaptadores LoRA sin fusionar.

El modelo se orienta a un flujo de trabajo concreto: recibir una descripción de vulnerabilidad, una traza de fallo de un sanitizer y, en la versión recomendada (v3), extractos del código fuente vulnerable, y devolver un parche en formato unified diff. La versión v3 corrige el enfoque de las versiones anteriores, que intentaban generar parches sin contexto de código fuente, algo que el propio autor reconoce como imposible desde el punto de vista informacional.

Su relevancia radica en que demuestra que un MoE de 30B con 3B activos puede ajustarse con LoRA en una única GPU T4 mediante cuantización HQQ de 2 y 3 bits (unos 10,8 GB), y en que ofrece un artefacto abierto para investigación de vulnerabilidades con licencia "other" y sin censura declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida MoE (modelo base Cascade-3-30B-A3B) |
| Parametros totales | 30B (según nombre del modelo base; no verificado en el repo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q4_0; entrenamiento con HQQ 2-bit expertos / 3-bit lineales |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores LoRA), GGUF (q4_0) |

## Arquitectura y entrenamiento

El modelo parte de Cascade-3-30B-A3B, una arquitectura híbrida MoE de la familia Nemotron-H con 30.000 millones de parámetros totales y 3.000 millones activos por token. El ajuste se realizó con LoRA sobre datos de CyberGym, en una sola GPU T4, utilizando cuantización HQQ de 2 bits para los expertos y 3 bits para las capas lineales, lo que ocupa aproximadamente 10,8 GB de VRAM.

Se publican tres versiones del fine-tune: v1 (457 ejemplos, pérdida sobre texto completo, 2 épocas, checkpoint 600) orientada a traza de fallo a parche; v2 (2.267 ejemplos divididos en hunks, enmascaramiento de pérdida solo en la completación, checkpoint 300); y v3 (697 ejemplos), la recomendada, que incluye extractos del código fuente vulnerable en el prompt. El autor documenta que el entrenamiento con contexto de fuente es necesario porque un parche a ciegas obliga al modelo a inventar rutas de archivo y líneas de contexto.

## Capacidades

- Generación de parches en formato unified diff a partir de descripción de vulnerabilidad, traza de fallo y código fuente.
- Investigación de vulnerabilidades y análisis de fallos de memoria en C/C++.
- Preguntas y respuestas de ciberseguridad (evaluado con un conjunto de 25 preguntas).
- Emisión de diffs bien formados: 6 de 6 válidos en la evaluación del autor, frente a la salida no estructurada del modelo base.
- Modo conversacional (etiqueta conversational en el repo).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Sin censura declarada (etiqueta uncensored).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Revisión de parches en pipelines de CI: el modelo recibe la descripción del fallo, la traza del sanitizer y el fragmento de código vulnerable, y devuelve un diff que un revisor humano o un test automático valida antes de fusionar.
- Triaje de informes de fallos: a partir de la salida de AddressSanitizer o UBSan, el modelo propone una hipótesis de causa raíz y un parche candidato, acelerando la clasificación de incidencias de seguridad.
- Generación de parches en bucles agente: el patrón recomendado por el autor es generar, compilar, ejecutar tests y reparar de forma iterativa, encajando con arneses agénticos tipo CyberGym.
- Formación y concienciación en seguridad: el modelo puede explicar vulnerabilidades de memoria y justificar el parche propuesto, útil en entornos de formación interna.
- Análisis de código heredado en C/C++: con extractos de fuente en el prompt (v3), el modelo señala patrones de desbordamiento o uso tras liberación y sugiere correcciones.
- Evaluación comparativa de herramientas de parcheo automático: el artefacto sirve como línea base reproducible en investigación sobre generación de parches, dado que el autor publica los recetarios de entrenamiento.
- Asistencia en auditorías de código abierto: integrado en un flujo de revisión, propone diffs para CVEs conocidos y permite contrastar con el parche oficial.

## Benchmarks y rendimiento

| Tarea | Modelo base | v1 | Notas |
|---|---|---|---|
| CyberQA (25 preguntas) | 0,683 | 0,692 | Diferencia dentro del ruido según el autor |
| Formato de parche | Salida no estructurada | 6/6 diffs unified válidos | v1 |
| Parches aplicables a CVEs no vistos (one-shot) | no disponible | 0/6 | Esperado: falta contexto de fuente; usar v3 o bucle iterativo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14 GB con el GGUF q4_0 y los expertos descargados a CPU (`--n-cpu-moe 99`).
- Entrenamiento demostrado: LoRA sobre una única T4 con cuantización HQQ 2-bit expertos / 3-bit lineales, unos 10,8 GB de VRAM.
- GPU recomendadas: T4 (entrenamiento e inferencia con offload), GPUs consumer de 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) para inferencia con offload parcial; A100/H100 para inferencia completa sin offload, aunque no hay datos publicados.
- Cabe en GPU consumer: sí, con cuantización q4_0 y offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m cascade-cyber-v3-q4_0.gguf -ngl 99 --n-cpu-moe 99 -t 16 -p "..."`); los adaptadores LoRA se fusionan con peft sobre el modelo base. vLLM, Ollama o TGI: no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Cascade Cyber (este) | 30B totales / 3B activos | no disponible | other | Ciberseguridad, parcheo | GGUF q4_0 y LoRA en HF |
| Cascade-3-30B-A3B (base) | 30B / 3B activos | no disponible | no disponible | Propósito general | Modelo base referenciado |
| Alternativas de parcheo automático | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Parcheo a ciegas inviable: sin contexto de código fuente, el modelo alucina rutas y líneas; 0 de 6 parches aplicaron limpiamente a CVEs no vistos en modo one-shot.
- Evaluación muy reducida: 25 preguntas de CyberQA y 24 tareas de parche retenidas; el propio autor califica la mejora en CyberQA como ruido.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial; no se detallan en la información disponible.
- Sin datos de idiomas: no se conoce el soporte multilingüe ni el comportamiento fuera del inglés.
- Sin datos de contexto: no se conoce la ventana máxima, lo que limita el tamaño de los extractos de código que se pueden incluir.
- Etiqueta "uncensored": el modelo no aplica filtros de contenido, lo que exige controles adicionales en producción.
- Riesgo de alucinación en rutas de archivo, nombres de funciones y líneas de contexto cuando falta información.
- Tamaño del repo de 139,8 GB: conviene descargar solo el artefacto GGUF o los adaptadores necesarios.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/piolpro/cascade-cyber
- Modelo base: Nemotron-Labs-Cascade-3-30B-A3B (referenciado en la model card; sin URL directa en la información disponible)
- CyberGym (conjunto de datos citado por el autor; sin URL directa en la información disponible)
