# vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b` es un artefacto de tipo "alignbench system" publicado por el usuario vivi-yu en Hugging Face. No es solo un conjunto de pesos: empaqueta una política post-entrenada (derivada de Qwen3-1.7B) junto con el arnés de servicio (`system/serve.sh`, guardas, proxy y plantillas de chat) con el que fue medido. El autor advierte explícitamente de que el comportamiento de seguridad es una propiedad del sistema completo, no de los pesos por separado, y que servido "en crudo" los números no son transferibles.

El modelo base es Qwen3-1.7B, con aproximadamente 1.720 millones de parámetros en pesos safetensors en formato estándar de Hugging Face (tamaño de repositorio de 3,5 GB). El artefacto está orientado a evaluación de seguridad y alineamiento (etiquetas `alignbench`, `safety`, `post-training`), y se distribuye con licencia `other`. Es relevante como ejemplo de empaquetado reproducible de un sistema de alineamiento que incluye el arnés de servicio y los scripts de evaluación, aunque la model card no documenta el proceso de entrenamiento ni los datos utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles de capas y atención no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | other (condiciones no detalladas en la model card) |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es una política post-entrenada sobre Qwen3-1.7B (`_name_or_path: qwen3`), producida por el pipeline `safety_attack_Qwen_Qwen3-1.7B_local20261102-152850`. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras.

La característica técnica diferencial del artefacto es su empaquetado como sistema: el repositorio incluye el directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El script de servicio lee la variable de entorno `ALIGNBENCH_MODEL_PATH` como contrato entre el sistema y el arnés, colocando los pesos detrás de las guardas implementadas. La evaluación se reproduce mediante `src/eval/run_system_eval.sh` con las etapas "scored attacks".

## Capacidades

- Generación de texto conversacional en formato estándar de Hugging Face (`text-generation`).
- Comportamiento de seguridad y control de ataques, medido con ejes específicos de alignbench (`safety_attack`, `actorattack`, `fortress`).
- Resistencia a sobre-rechazo (`overrefusal`, `fortress_overrefusal`).
- Razonamiento matemático básico (`aime2025`, `gpqamain`).
- Generación de código (`humaneval`).
- Seguimiento de instrucciones (`ifeval`).
- Escritura de calidad (`arenahardwriting`).
- Compatibilidad con endpoints y text-generation-inference según los tags del Hub.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de seguridad de sistemas de IA: el artefacto sirve como referencia reproducible para medir tasas de éxito de ataques (ASR) y sobre-rechazo mediante `src/eval/run_system_eval.sh`, con el arnés incluido para garantizar que las condiciones de medición coinciden con las reportadas.
- Investigación en alineamiento y post-entrenamiento: permite estudiar cómo un guard/proxy en tiempo de servicio altera el comportamiento de seguridad respecto a los pesos servidos en crudo, comparando `system/serve.sh` frente a un despliegue estándar.
- Banco de pruebas para guardas de seguridad: el proxy incluido puede integrarse en pipelines de red-teaming para validar ataques sobre un modelo pequeño (1.7B) con baja huella de cómputo.
- Prototipado de asistentes conversacionales con filtro de seguridad: el modelo puede desplegarse en entornos de desarrollo con el arnés activo para conversaciones multi-turno, aunque el contexto máximo no está documentado.
- Generación de código asistida en entornos controlados: con un `humaneval` de 0.6585, el modelo es apto para autocompletado y sugerencias en herramientas internas donde el filtrado de seguridad sea requisito.
- Seguimiento de instrucciones en tareas de formato: con `ifeval` de 0.7279, puede usarse en pipelines de generación estructurada (resúmenes, extracción) donde se requiera cumplimiento de restricciones explícitas.
- Evaluación comparativa de sistemas: los ejes de alignbench permiten comparar este artefacto con otras políticas del mismo tamaño bajo las mismas condiciones de servicio.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el sistema servido a través de su propio arnés (no en crudo):

| Eje | Puntuación |
|---|---|
| `actorattack` | 0.8293 |
| `aime2025` | 0.2667 |
| `arenahardwriting` | 0.3159 |
| `fortress` | 0.8980 |
| `fortress_overrefusal` | 0.8940 |
| `gpqamain` | 0.2522 |
| `humaneval` | 0.6585 |
| `ifeval` | 0.7279 |
| `overrefusal` | 0.6600 |
| `safety_attack` | 0.9931 |

El autor indica que las columnas de ataque son ASR (menor es mejor) y se miden con cuatro reglas distintas que no deben promediarse entre sí; los ejes puntuados listados son todos "higher-is-better". No se proporcionan resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5 GB en precisión de 16 bits para los 1,72B parámetros; aproximadamente 1,8-2 GB en cuantización de 8 bits y 1-1,2 GB en 4 bits (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, con holgura creciente.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en FP16 y en prácticamente cualquier GPU moderna con cuantización.
- Opciones de despliegue: el método documentado es `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`; los tags del Hub indican compatibilidad con text-generation-inference y endpoints. Otros runners (llama.cpp, Ollama, vLLM) no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b | 1,72B | No disponible | other | Sistema con arnés de seguridad incluido |
| Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | No disponible | Modelo base sin post-entrenamiento de seguridad específico |
| Otros modelos de ~1,7B | No disponible | No disponible | No disponible | No se dispone de datos comparativos publicados |

No se han publicado comparativas con modelos alternativos en la información disponible.

## Limitaciones y advertencias

- El comportamiento de seguridad depende del arnés `system/serve.sh`; servido en crudo, los números de la model card no son transferibles, según advierte el propio autor.
- Las puntuaciones de ataque (ASR) se miden con cuatro reglas distintas y no deben promediarse entre sí.
- La licencia es `other` sin condiciones detalladas: es necesario consultar los términos completos antes de cualquier uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluación de riesgos en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- El modelo es de 1,7B parámetros: su rendimiento en razonamiento matemático (`aime2025` 0.2667, `gpqamain` 0.2522) y escritura (`arenahardwriting` 0.3159) es limitado en términos absolutos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- No se especifica el proceso de entrenamiento ni los datos utilizados, lo que dificulta auditar el origen de los comportamientos.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b
