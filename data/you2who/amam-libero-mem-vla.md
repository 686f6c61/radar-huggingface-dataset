# you2who/AMAM-libero-mem-vla

## Resumen

AMAM-libero-mem-vla es un modelo de visión-lenguaje-acción (VLA) desarrollado por el equipo AMAM (repositorio `utomm/AgentMem-Action-Model`) para control robótico en entornos de manipulación. Se trata de un export de inferencia del checkpoint congelado `hold_v1_step50070`, derivado de componentes OpenPI y PaliGemma, y entrenado específicamente sobre el benchmark LIBERO con memoria de contexto. El modelo resuelve la tarea de mapear observaciones visuales y consignas en lenguaje natural a secuencias de acciones motoras de bajo nivel, un problema central en robótica de manipulación generalista.

Con aproximadamente 3.350 millones de parámetros en formato safetensors (6,7 GB de repositorio), el modelo se distribuye junto con su tokenizer, configuración y metadatos de normalización de benchmark. Es relevante porque forma parte de una familia de artefactos (VLM, VLA y anotaciones) publicados de forma abierta bajo licencia CC BY 4.0 para las contribuciones propias, lo que facilita la reproducibilidad de experimentos en robótica con modelos fundacionales.

No se dispone de información pública sobre la longitud de contexto, los idiomas soportados ni los resultados de benchmarks en la información proporcionada; la model card solo indica el uso previsto y las condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivado de OpenPI / PaliGemma (vision-lenguaje-accion) |
| Parametros totales | 3.353.433.872 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 (contribuciones AMAM); componentes upstream conservan sus licencias, incluidas las de Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la estela de los VLA construidos sobre un backbone vision-lenguaje: componentes de OpenPI y PaliGemma procesan la observación visual y la instrucción en lenguaje natural, y una cabeza de acción genera comandos motores. El checkpoint exportado corresponde a la versión congelada `hold_v1_step50070`, pensada exclusivamente para inferencia (no es un checkpoint de optimizador ni reanudable). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; solo se indica que el entrenamiento está orientado al benchmark LIBERO y que las transformaciones de observación y acción son específicas de ese benchmark.

Una innovación destacable es el componente de memoria ("mem") integrado en la familia AMAM, que según el nombre del artefacto permite al agente retener contexto a lo largo de episodios de manipulación. No se especifican en la información disponible detalles sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control robótico de manipulación en entornos tipo LIBERO.
- Procesamiento de memoria de contexto para tareas de múltiples pasos (según el nombre del artefacto y la familia AMAM).
- Integración con el ecosistema OpenPI/PaliGemma para pipelines de inferencia.
- No hay información sobre tool calling, function calling, capacidades multilingües, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación reproducible en LIBERO: el modelo se distribuye con metadatos de normalización de benchmark, lo que permite reproducir experimentos de manipulación con las transformaciones exactas del autor.
- Investigación en VLA con memoria: sirve como punto de partida para estudiar cómo la memoria de contexto afecta al éxito en tareas de manipulación de varios pasos.
- Benchmarking de agentes robóticos: al ser un export de inferencia congelado, permite comparar de forma controlada frente a otros VLA sobre el mismo protocolo de ejecución.
- Prototipado de políticas de manipulación: se puede desplegar en simuladores compatibles con OpenPI para generar trayectorias de acción sin reentrenar.
- Reproducción de resultados del paper: el checkpoint `hold_v1_step50070` permite verificar los números publicados en el artículo asociado.
- Base para fine-tuning posterior: aunque el export es de inferencia, los pesos pueden servir como inicialización para experimentos propios (respetando las licencias upstream).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,7 GB solo para pesos, más overhead de activaciones y del backbone visual; se recomienda al menos 16 GB de VRAM para margen operativo.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para investigación y prototipado.
- Cabe en GPU de consumo con 24 GB (RTX 3090/4090) en precisión completa; en GPUs de 12-16 GB requeriría cuantización, de la que no se dispone información.
- Opciones de despliegue: no se especifican en la model card; el ecosistema OpenPI es el entorno natural de ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AMAM-libero-mem-vla | 3,35 B | no disponible | CC BY 4.0 (contribuciones) | Hugging Face |
| OpenPI / Pi0 (referencia) | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Otros VLA para LIBERO | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado y normalizado específicamente para LIBERO; las transformaciones de observación y acción no son intercambiables con otros benchmarks.
- Es un export de inferencia congelado: no sirve para reanudar entrenamiento ni como checkpoint de optimizador.
- La licencia CC BY 4.0 cubre solo las contribuciones de AMAM; los componentes upstream (OpenPI, PaliGemma, Gemma) mantienen sus propias licencias y términos, que deben conservarse y respetarse.
- No hay información sobre sesgos, riesgo de alucinación en instrucciones o limitaciones idiomáticas.
- El uso en producción robótica real requiere validación adicional; el modelo está orientado a evaluación en benchmark.
- Riesgo de fallo en entornos fuera de la distribución de entrenamiento (simulador LIBERO).

## Enlaces

- Hugging Face: https://huggingface.co/you2who/AMAM-libero-mem-vla
- Código: https://github.com/utomm/AgentMem-Action-Model
- Proyecto: https://agent-mem-action-model.github.io/
- Paper: https://arxiv.org/abs/2609.11308
- VLM relacionado: https://huggingface.co/you2who/AMAM-libero-mem-vlm
- Anotaciones: https://huggingface.co/datasets/you2who/AMAM-libero-mem-annotations
