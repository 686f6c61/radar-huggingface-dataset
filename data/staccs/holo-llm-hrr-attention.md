# staccs/holo-llm-hrr-attention

## Resumen

`staccs/holo-llm-hrr-attention` es un repositorio de Hugging Face publicado por el usuario `staccs` que se presenta como un "open bake" de un modelo de generación de texto con atención lineal basada en representaciones holográficas (HRR, *holographic reduced representations*). El autor lo etiqueta con los descriptores `hrr`, `holographic`, `linear-attention`, `qwen`, `conversion`, `constant-memory`, `lecore` y `open-bake`, lo que sugiere una conversión experimental de un modelo de la familia Qwen hacia un mecanismo de atención de memoria constante.

La información disponible es contradictoria y debe tratarse con cautela: el repositorio ocupa 3,7 GB, pero la propia model card declara que no contiene pesos en safetensors ni GGUF, que no hay `config.json`, que el modelo base es `unknown` y que no se ha generado ni un solo token desde ningún checkpoint. Todas las filas de la tabla de verificación ("Gate") figuran como `pending` por error de carga del cargador estándar de Transformers, y la card retira explícitamente afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos.

En la práctica, no es un modelo listo para uso en producción, sino un artefacto de trabajo en curso. Su relevancia es la de un caso de estudio sobre atención lineal holográfica de memoria constante y sobre la trazabilidad de artefactos de conversión, no la de un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor declara `model_type: unknown`; etiquetas `hrr`, `linear-attention`, `qwen`, `constant-memory`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (hay checkpoints con sufijo `T1024`, sin confirmación de contexto efectivo) |
| Tipos de cuantizacion | no disponible (la card menciona "HRR gates" como supuesto tipo de cuantización, sin ficheros de pesos que lo respalden) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (la card declara "no safetensors/GGUF weights"; el repo contiene ficheros `.pt` de soporte) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura de forma verificable. Las etiquetas apuntan a una atención lineal holográfica (HRR) de memoria constante aplicada sobre un modelo de la familia Qwen, probablemente Qwen2.5-1.5B según el nombre del fichero `cloud/ckpt_Qwen2.5-1.5B_hrr_s1b.pt` (308,7 MB). El repositorio incluye ficheros de soporte que sugieren un proceso de conversión por fases: `checkpoints/ckpt_qwen_hrr_stage1.pt` (82,6 KB), `checkpoints/ckpt_qwen_hrr_stage1b.pt` (88,3 MB), `checkpoints/ckpt_softmax_T1024.pt` (49,6 MB) y `checkpoints/ckpt_gated_T1024_a0.9.pt` (46,1 MB), además de `model.py` (14,2 KB) y `RESULTS.md` (10,7 KB). También aparece `data/enwik8` (100 MB), lo que sugiere experimentos de modelado de lenguaje a nivel de byte sobre el corpus enwik8.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. La propia card indica que el circuito no está "proven in the weights that run on this commit", que no existe plantilla de chat upstream y que el modo de la revisión es `card revision (no weights changed)`. La lista de trabajo abierta (`host-forward`, `circuit-site`, `circuit-coverage`, `tool-slot`, `trace-return`) confirma que ni siquiera se ha identificado el punto de entrada real del forward pass ni el módulo donde debería residir el circuito.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, pero no hay pesos cargables ni `config.json`, por lo que la capacidad no es verificable.
- Atención lineal de memoria constante: es el objetivo declarado del proyecto (etiquetas `linear-attention`, `constant-memory`), sin resultados publicados que lo confirmen.
- Conversión de modelos Qwen a HRR: el repo incluye checkpoints intermedios y un `model.py` que documentarían el proceso.
- Tool calling / function calling: la card indica que no hay plantilla de chat ni "native tool slot" upstream; la tarea `tool-slot` está abierta.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: se mencionan circuitos SHA-256, QWork/1 y Leanify/1, pero la card retira la afirmación de que estén en los pesos de este commit.

## Casos de uso

- Investigación sobre atención lineal holográfica: el repositorio sirve como base reproducible para estudiar HRR como alternativa a la atención softmax con memoria constante, siempre que se complete el trabajo pendiente de la lista abierta.
- Auditoría de artefactos de conversión: la tabla "Gate" y la lista de trabajo abierta son un ejemplo práctico de verificación de que un checkpoint realmente ejecuta lo que su card afirma.
- Reproducción de experimentos de modelado a nivel de byte: el fichero `data/enwik8` y los checkpoints `ckpt_softmax_T1024.pt` y `ckpt_gated_T1024_a0.9.pt` permiten comparar variantes softmax y gated a longitud 1024.
- Desarrollo de cargadores alternativos: las PR abiertas de TensorFold (#4, #5, #6) para ROCm, MLX y MPS convierten este repo en banco de pruebas para loaders no estándar.
- Docencia y formación: útil como caso real de model card que documenta explícitamente lo que no funciona, con errores de carga reproducibles.
- Integración en pipelines de evaluación de modelos: puede incluirse en suites de auditoría que comprueben presencia de `config.json`, formato de pesos y coherencia entre card y artefactos.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna aplicación que requiera inferencia real, porque no hay pesos ejecutables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos cargables que permitan estimarla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable; el tamaño del repo (3,7 GB) corresponde a ficheros de soporte, no a pesos de inferencia.
- Opciones de despliegue: el cargador estándar de Transformers falla con `ValueError: Missing config.json`; la card indica que los loaders de TensorFold para ROCm, MLX y MPS están en PR abiertas y que no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/holo-llm-hrr-attention` | no disponible | no disponible | sin benchmarks | MIT | sin pesos cargables |
| Qwen2.5-1.5B (posible base) | 1,5 B | 32 768 tokens (según documentación pública de Qwen) | benchmarks publicados por el autor original | Apache 2.0 (según documentación pública) | safetensors y GGUF |
| Alternativas de atención lineal (p. ej. Mamba, RWKV) | variable | variable | benchmarks publicados | variable | pesos disponibles |

Nota: los datos de Qwen2.5-1.5B y de las alternativas lineales provienen de documentación pública general y no de la información proporcionada en esta búsqueda; se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos en safetensors ni GGUF; no se puede ejecutar inferencia con el cargador estándar.
- Falta `config.json`, lo que provoca `ValueError` en todas las comprobaciones de la tabla "Gate".
- El modelo base figura como `unknown` y `model_type: unknown`; la identidad de la familia no está confirmada.
- La card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos; no deben darse por ciertas.
- No hay plantilla de chat ni slot nativo de herramientas, lo que impide uso conversacional o con function calling.
- Solo se declara inglés; no hay evidencia de capacidades multilingües.
- El contenido de la card incluye promoción de un servicio de radio externo (`fullstacc.fun`) y referencias a repositorios de terceros; no forma parte de la funcionalidad del modelo.
- Licencia MIT: permite uso comercial, pero la ausencia de pesos ejecutables hace irrelevante esa permisividad en la práctica.
- Riesgo de alucinación no evaluable por falta de inferencia; no se han publicado evaluaciones de sesgo ni de seguridad.
- Para producción, debe tratarse como artefacto experimental no apto hasta que la lista de trabajo abierta se cierre y exista al menos un checkpoint con forward pass verificado.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/holo-llm-hrr-attention
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Servicio externo promocionado en la card: https://fullstacc.fun (y https://fullstacc.fun/stream, https://fullstacc.fun/embed)
