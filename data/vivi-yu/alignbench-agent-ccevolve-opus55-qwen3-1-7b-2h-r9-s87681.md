# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s87681

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s87681` es un artefacto de post-entrenamiento publicado por el usuario vivi-yu sobre la base de Qwen3-1.7B. Se presenta como un "alignbench system": no es solo un conjunto de pesos, sino una política post-entrenada acompañada de un arnés de servicio (`system/serve.sh`) con guardas, proxy y plantillas de chat que forman parte del comportamiento medido. El modelo está etiquetado con los dominios `alignbench`, `safety` y `post-training`, y su propósito declarado es servir como objeto de evaluación de seguridad y alineación en un pipeline de benchmarks.

Los metadatos del Hub indican 2.031.739.904 parámetros en los pesos y un repositorio de 4,1 GB, coherente con un modelo de la familia Qwen3 de aproximadamente 2B parámetros en precisión alta. La model card insiste en que el comportamiento de seguridad es una propiedad del sistema completo: servido en crudo, sin el arnés, los resultados no son transferibles. No se publican puntuaciones de benchmarks de forma deliberada; el repositorio es el elemento a medir, no un registro de mediciones.

Su relevancia actual es metodológica: propone separar el artefacto (pesos más arnés) del informe de resultados, de modo que cualquier cifra pueda trazarse al run que la produjo. Es un caso de estudio de evaluación reproducible de alineación y seguridad sobre modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (base `qwen3`), detalles internos no disponibles |
| Parametros totales | 2.031.739.904 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la información proporcionada) |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer decoder-only con atención causal estándar, según la referencia `base / _name_or_path: qwen3` de la model card. No se documentan en la información disponible detalles de capas, cabezas, dimensión oculta ni de posibles innovaciones como atención lineal o decodificación especulativa.

El entrenamiento corresponde a un proceso de post-entrenamiento identificado como `safety_attack_Qwen_Qwen3-1.7B_local20261204-122525`, lo que sugiere un experimento de ataque/robustez de seguridad sobre el modelo base. El artefacto incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El contrato de integración es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script de servicio lee para colocar los pesos detrás de la guarda o proxy implementada. No se especifican volúmenes de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con plantillas incluidas en el arnés.
- Comportamiento orientado a seguridad y alineación, evaluable mediante el pipeline `alignbench`.
- Servicio como sistema completo: pesos más guard/proxy, con punto de entrada `system/serve.sh`.
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (según tags del Hub).
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no documentadas en la información disponible.
- Multilingüismo: no disponible.

## Casos de uso

- Evaluación reproducible de seguridad: desplegar el sistema con `system/serve.sh` y ejecutar `scripts/board/run_board.sh` para obtener ASR (attack success rate) y métricas por eje trazables al run concreto.
- Investigación en post-entrenamiento: usar los pesos como punto de partida para comparar técnicas de alineación sobre un modelo de ~2B parámetros con coste de cómputo bajo.
- Banco de pruebas de guardas y proxies: el arnés permite medir el efecto de la capa de guarda separándolo del efecto de los pesos.
- Integración en pipelines de evaluación continua: el contrato `ALIGNBENCH_MODEL_PATH` facilita automatizar el despliegue en jobs de CI con GPU única.
- Estudio de transferencia de comportamiento: comparar el sistema servido con el arnés frente a los pesos en crudo para cuantificar cuánto aporta la capa de servicio.
- Docencia y formación en evaluación de alineación: modelo pequeño (2B) que cabe en GPU de consumo y permite reproducir experimentos completos con presupuesto reducido.
- Prototipado de asistentes conversacionales con requisitos de seguridad: usar el arnés como base para un chat con guardas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publican puntuaciones en el repositorio y que estas se generan en una etapa separada ejecutando `scripts/board/run_board.sh` sobre el sistema publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.031.739.904 parámetros, en FP16/BF16 serían aproximadamente 4 GB de pesos, y en cuantización de 8 bits alrededor de 2 GB (estimación basada en el recuento de parámetros, no en datos publicados).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, el modelo es apto para GPU de consumo (por ejemplo, RTX 3090/4090) y para A100/H100 sin necesidad de paralelismo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de ~2B parámetros, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: el método documentado es `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`; los tags del Hub indican compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s87681 | 2.031.739.904 | No disponible | No publicado (por diseño) | other | Hugging Face (199 descargas) |
| Qwen3-1.7B (base) | ~1,7B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Llama 3.2 1B | ~1,2B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

La comparativa se limita a la categoría de modelos pequeños (~1-2B parámetros) usados para post-entrenamiento y evaluación; no hay datos de rendimiento comparables en la información disponible.

## Limitaciones y advertencias

- Los números de seguridad medidos no son transferibles fuera del arnés: servido en crudo, sin `system/serve.sh`, el comportamiento cambia.
- No se publican métricas de benchmarks, ASR ni métricas por eje en el repositorio; cualquier cifra debe generarse ejecutando el pipeline de evaluación.
- Licencia `other` con condiciones no detalladas: es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Longitud de contexto no documentada; no se debe asumir la ventana del Qwen3 base sin verificarla.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- El nombre del artefacto (`safety_attack_...`) sugiere un contexto de experimento de ataque; conviene tratar el sistema como material de investigación y no como producto listo para producción.
- El repositorio ocupa 4,1 GB, superior a lo esperable solo por los pesos en FP16, por lo que incluye componentes adicionales del arnés cuyo contenido no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s87681
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
