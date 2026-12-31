# zenlm/zen5-mini-gguf

## Resumen
Zen 5 Mini GGUF es un repositorio publicado por zenlm (Hanzo AI, Inc.) etiquetado como variante en formato GGUF de la familia Zen 5. Según su propia model card, se trata de un "shell" de documentación de 0 GB: no contiene ficheros de pesos GGUF ni resultados de evaluación, y la certificación de formato emparejado figura como no verificada (0/12 gates). La especificación original cita MiniMax-M2.5 como referencia upstream. El repositorio fue creado an original specification names MiniMax-M2.5 as upstream reference.

Por tanto, no es un modelo desplegable: es un contenedor documental que referencia el modelo Zen 5 (9B) en formato MLX 4-bit alojado en otro repositorio del mismo autor. Su relevancia actual es informativa para investigadores que quieran rastrear la nomenclatura de la familia Zen 5, pero no para inferencia ni para benchmarking.

La licencia declarada es Apache-2.0 y el tamaño del repositorio es de 138,3 GB, lo que indica que puede albergar artefactos asociados aunque la model card afirme que no hay pesos GGUF. Ante esta discrepancia, cualquier uso en producción debe considerarse inviable hasta que el autor publique pesos reales y recibos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (shell de documentacion; se cita MiniMax-M2.5 como referencia upstream) |
| Parametros totales | no disponible (el modelo Zen 5 denso asociado tiene 9B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF declarado en el nombre del repo, pero sin ficheros de pesos; el Zen 5 (9B) asociado usa MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (declarado; 0 GB publicados) |

## Arquitectura y entrenamiento
La model card no describe arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO. Únicamente indica que el repositorio es un "pending specification shell" de 0 GB, sin pesos ni recibos de evaluación, y que el modelo de referencia asociado, Zen 5 (9B), es denso y se distribuye en MLX 4-bit con recibos nativos. La certificación de formato emparejado está marcada como no verificada (0/12 gates), lo que implica que ni siquiera la correspondencia entre formatos (por ejemplo GGUF frente a MLX) ha sido validada por el autor.

No hay innovaciones técnicas documentadas (decodificación especulativa, atención lineal, híbridos SSM, etc.). Toda afirmación sobre entrenamiento o arquitectura más allá de lo anterior sería especulativa y no está respaldada por la información disponible.

## Capacidades
- Generación de texto: no verificable, al no haber pesos publicados en este repositorio.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo think, visión, audio): no disponible.

## Casos de uso
- Catalogación de modelos: usar el repositorio como referencia documental para rastrear la nomenclatura de la familia Zen 5 y su relación con MiniMax-M2.5.
- Auditoría de licencias: consultar la licencia Apache-2.0 y el fichero NOTICE para tareas de cumplimiento antes de adoptar otros repositorios de la misma familia.
- Evaluación de cadena de suministro: comprobar los digests SHA256SUMS y los ficheros de atribución para verificar la integridad de artefactos asociados.
- Investigación sobre certificación de formatos: analizar el esquema de "paired-format certification" (0/12 gates) como caso de estudio de control de calidad en publicaciones de modelos.
- Punto de entrada a Zen 5 (9B) MLX 4-bit: redirigir a desarrolladores al repo activo cuando necesiten un modelo denso de 9B en Apple Silicon.
- Seguimiento de versiones: monitorizar actualizaciones del repo (última actualización 2026-12-30) para detectar la eventual publicación de pesos GGUF reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La propia model card declara que no hay recibos de evaluación.

## Requisitos de hardware
- VRAM estimada: no aplica; no hay pesos GGUF publicados en este repositorio.
- GPU recomendadas: no disponible para este repositorio; el Zen 5 (9B) MLX 4-bit asociado está orientado a Apple Silicon.
- Ejecución en GPU de consumo: no verificable para este repo; un modelo denso de 9B en 4 bits requiere del orden de 6-8 GB de memoria, pero no hay confirmación de pesos.
- Opciones de despliegue: no disponible para este repo (no hay ficheros GGUF que cargar en llama.cpp, Ollama o vLLM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| zenlm/zen5-mini-gguf | no disponible | no disponible | GGUF (declarado, 0 GB) | Apache-2.0 | No (shell de documentacion) |
| zenlm/zen5 (9B) | 9B denso | no disponible | MLX 4-bit | Apache-2.0 | Si, segun la model card |
| MiniMax-M2.5 (referencia upstream) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene pesos GGUF: no puede usarse para inferencia.
- La certificación de formato emparejado está sin verificar (0/12 gates).
- No hay recibos de evaluación ni benchmarks, por lo que no se puede acreditar ninguna capacidad.
- El tamaño del repo (138,3 GB) contradice la afirmación de "0 GB"; conviene auditar su contenido antes de descargarlo.
- No se declaran idiomas soportados; no asumir multilingüismo.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de pesos y de documentación técnica impide su adopción en producción.
- Riesgo de confusión de nombres: "Zen 5" coincide con la denominación comercial de procesadores AMD; verificar siempre el identificador del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen5-mini-gguf
- Modelo Zen 5 (9B) MLX 4-bit: https://huggingface.co/zenlm/zen5
- NOTICE: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
