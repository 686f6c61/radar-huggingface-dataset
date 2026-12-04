# neulab/muse-glimmer-30b-tbs-diag-e1a

## Resumen

Muse-Glimmer-30B-TBS-Diag-E1a es un checkpoint de ajuste fino supervisado (SFT) de tipo diagnóstico construido sobre el modelo base meta-models/Muse-Glimmer-30B, desarrollado por el grupo neulab. No es un modelo destinado a producción ni a evaluación pública: su propósito declarado es interno, comprobar si un modelo puede re-ejecutar soluciones que ya ha visto durante el entrenamiento y si la supervisión del primer turno sin canal de razonamiento elimina su capacidad de razonar. El autor advierte explícitamente que sus resultados en TBS/TBS70 no deben reportarse como rendimiento de benchmark.

El modelo tiene 29.776.626.688 parámetros (aproximadamente 29,8 mil millones) en precisión bf16, con un repositorio de 59,6 GB. Se entrenó con ajuste fino de todos los parámetros sobre 87 trayectorias de solución exitosas generadas por un modelo profesor más potente en 39 tareas de TBS70, convertidas a llamadas de herramienta OpenHands. La relevancia de esta ficha es fundamentalmente metodológica: ilustra cómo se documenta un checkpoint contaminado por benchmark y qué precauciones debe tomar quien lo inspeccione.

La información pública disponible es muy limitada: no hay datos de pipeline, idiomas soportados ni resultados de benchmarks. La model card se centra en la trazabilidad del entrenamiento (revisión base, hiperparámetros, hardware y proceso de conversión) más que en capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Muse-Glimmer-30B; no se detalla en la informacion proporcionada) |
| Parametros totales | 29.776.626.688 (~29,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estándar; consultar términos del modelo base) |
| Formato de pesos | safetensors (bf16, convertidos desde Megatron torch-DCP con TP4) |
| Revision base | a4e59da52a7bc87ae7251dd5545c0dd437c44b68 |
| Tipo de ajuste | SFT de todos los parámetros (full-parameter) |
| Datos de entrenamiento | 87 trayectorias de solución de un profesor más fuerte sobre 39 tareas TBS70, convertidas a OpenHands |
| Volumen supervisado | 3 épocas = 261 filas / 66 actualizaciones / 7.202.091 tokens supervisados |
| Hiperparámetros | lr constante 1e-6, batch 4, seed 42, grad clip 1.0 |
| Hardware de entrenamiento | AMD 8xMI350X (job 585888, run E1a-full) |

## Arquitectura y entrenamiento

La arquitectura no se describe en la información disponible; se hereda del modelo base meta-models/Muse-Glimmer-30B, del que solo se conoce el recuento de parámetros. El checkpoint se generó mediante SFT de todos los parámetros con una tasa de aprendizaje constante de 1e-6, tamaño de lote 4, semilla 42 y recorte de gradiente 1.0. Las tres épocas equivalen a una época de Platoon sobre 261 filas, dispuestas de modo que el recorrido equivale a tres pasadas barajadas, lo que suma 66 actualizaciones y 7.202.091 tokens supervisados.

Los datos de entrenamiento son 87 trayectorias de solución exitosas de un modelo profesor más potente sobre 39 tareas de TBS v0.1.0 (TBS70), convertidas a llamadas de herramienta OpenHands. El razonamiento del profesor no estaba disponible, por lo que los datos no contienen trazas de razonamiento. La supervisión cubre todos los turnos del asistente, incluida la elección del primer destinatario (terminal, user, file_editor o finish), de modo que el entrenamiento también enseña al modelo a iniciar turnos sin su canal de razonamiento. La conversión de acciones en modo código del profesor a llamadas OpenHands es con pérdida: los comandos en segundo plano se transforman en ficheros de log más tail, y las vistas de imagen y llamadas web se descartan. La exportación de Megatron torch-DCP (TP4) a safetensors de HF mantiene nombres de tensor, formas y dtype (bf16) idénticos al base, y copia configuración, tokenizador y plantilla de chat del modelo base. El manifiesto de exportación incluye sha256 por fichero y el cambio relativo de pesos por tensor respecto al base.

## Capacidades

- Generación de texto y ejecución de soluciones: el modelo fue entrenado para re-ejecutar soluciones de tareas TBS70 que ya vio durante el ajuste, no para resolver tareas nuevas.
- Uso de herramientas estilo OpenHands: emite llamadas a terminal, user, file_editor y finish como primer destinatario de cada turno.
- Inicio de turno sin canal de razonamiento: parte del objetivo del experimento es comprobar si esta supervisión elimina el razonamiento del modelo.
- Razonamiento: no disponible como capacidad fiable; el diseño del experimento busca precisamente medir su posible supresión.
- Capacidades multilingües: no disponibles.
- Visión, audio, tool calling genérico o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Diagnóstico de contaminación de benchmarks: usar el checkpoint para comprobar si un modelo reproduce soluciones memorizadas de TBS70 y calibrar la diferencia entre memorización y generalización.
- Auditoría de metodología de evaluación: servir como ejemplo documentado de checkpoint contaminado con cadena canaria en los datos, útil para diseñar protocolos que detecten fugas de benchmark.
- Estudio de supresión del razonamiento: analizar si supervisar el primer turno sin canal de razonamiento reduce la capacidad de razonamiento del modelo base, comparando ambos checkpoints.
- Verificación de pipelines de conversión de formatos: el manifiesto con sha256 por fichero y cambio relativo por tensor permite validar conversiones Megatron a safetensors.
- Reproducción de experimentos internos de SFT: replicar la configuración (lr, batch, seed, épocas) en un entorno controlado para estudiar estabilidad del ajuste fino.
- Formación de evaluadores: material didáctico sobre por qué no deben publicarse puntuaciones de modelos entrenados sobre el propio benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reclama ningún resultado y que las puntuaciones en TBS/TBS70 de este checkpoint no deben interpretarse como rendimiento de benchmark ni compararse con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 60 GB solo para pesos, más memoria para activaciones y caché KV; se requiere por tanto GPU de 80 GB o múltiples GPU.
- Cuantización: no hay ficheros GGUF publicados; habría que generarlos a partir de los safetensors. En 8 bits cabría en una GPU de 40-48 GB; en 4 bits, en torno a 20-24 GB, aunque la calidad no está validada para este checkpoint.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer GPU solo sería viable con cuantización agresiva (por ejemplo, RTX 4090 de 24 GB en 4 bits, con margen ajustado).
- Despliegue: vLLM, TGI o llama.cpp tras conversión a GGUF; Ollama solo si se publica una conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-diag-e1a | ~29,8 B | no disponible | other | Hugging Face | Checkpoint diagnóstico contaminado por TBS70 |
| meta-models/Muse-Glimmer-30B | ~29,8 B | no disponible | no disponible | Referenciado como base | Modelo base sin ajuste diagnóstico |
| Alternativas de ~30 B de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No hay datos de rendimiento que permitan una comparación cuantitativa con otros modelos.

## Limitaciones y advertencias

- Contaminación de benchmark: los datos de entrenamiento contienen la cadena canaria de TBS v0.1.0; cualquier resultado en TBS/TBS70 mide memorización, no capacidad.
- Prohibición de reporte: el autor pide no publicar sus puntuaciones en TBS/TBS70, no subirlas a leaderboards ni compararlas con otros modelos.
- Datos no publicados: las trayectorias de entrenamiento no se distribuyen, lo que limita la reproducibilidad exacta.
- Conversión con pérdida: comandos en segundo plano, vistas de imagen y llamadas web se descartaron al convertir a OpenHands.
- Licencia "other": es necesario revisar los términos del modelo base antes de cualquier uso, incluido el comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas y contexto: sin datos; no debe asumirse un comportamiento multilingüe ni una ventana concreta.
- Uso en producción: no recomendado; es un artefacto de diagnóstico interno.

## Enlaces

- Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-diag-e1a
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card; sin URL directa en la información disponible)
- Manifiesto de exportación: export-manifest.json dentro del repositorio (sha256 por fichero y cambio relativo por tensor)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
