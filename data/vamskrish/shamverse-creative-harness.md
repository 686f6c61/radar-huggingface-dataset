# vamskrish/shamverse-creative-harness

## Resumen

`vamskrish/shamverse-creative-harness` es un artefacto de investigación publicado en Hugging Face por Vamshi Krishna Adam (investigador independiente) el 19 de diciembre de 2026. No es un modelo de lenguaje ni un checkpoint de pesos: es un paquete de código, datos de benchmark y documentación técnica asociado a las suites creativas ShamVerse, orientado a evaluar la separación entre plan, previsualización y revisión humana en flujos de agentes.

El repositorio documenta un experimento con un proveedor simulado (*mock provider*) sobre 127 combinaciones de funcionalidades registradas, 496 peticiones al proveedor y 127 replicas de previsualización suprimidas. Incluye además un piloto con FFmpeg sobre tres vídeos de dominio público de USGS (6/6 renders válidos en revisión, 0/6 renders defectuosos expuestos) y un benchmark de fallos de runtime híbrido con 22 casos autorados.

Su relevancia actual es metodológica: aporta contratos de previsualización, recibos SQLite, aislamiento por propietario y comprobaciones de reinicio para evaluar harness de agentes sin depender de pesos, GPU ni claves de proveedor. No contiene capacidades de generación de texto, visión ni audio; cualquier uso como "modelo" sería una lectura incorrecta del artefacto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; artefacto de harness y benchmark en Python con SQLite y FFmpeg) |
| Parametros totales | no disponible (sin pesos de inferencia; el repositorio ocupa 0,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código fuente, JSON de resultados, PDF, LaTeX y vídeos MP4 de muestra; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto no describe un transformer, MoE ni SSM. La componente técnica es un harness de orquestación con un runner compartido, recibos en SQLite, un perfil de previsualización y revisión creativa (`creative.py`) y un puente de solo lectura condicionado a aprobación (`harness.py`). El benchmark principal (`source__benchmark_creative.py`) ejecuta el perfil creativo contra un proveedor simulado y comprueba que las salidas quedan en disposición de solo revisión, que las réplicas idénticas de previsualización se suprimen sin emitir nuevas peticiones y que los casos negativos no obtienen verificación.

No hubo entrenamiento ni ajuste fino. El benchmark híbrido del 24 de diciembre de 2026 ejecuta una máquina de estados de la aplicación fijada por versión, perfiles de verificador de código y de creatividad, y un worker privado de FFmpeg sobre CPU local: 22 casos autorados, 7 borradores limpios en revisión, 15 casos de fallo y recuperación sin artefactos defectuosos expuestos en la primera frontera de revisión y 3 reparaciones de código que pasan pruebas locales reales en el segundo intento. Se documenta una limitación concreta: tras manipulación posterior a la verificación, el libro de aprobaciones aceptó el ID de artefacto previo coincidente, mientras que el lector ligado a digest siguió denegando bytes mutados.

## Capacidades

- Evaluación de contratos de previsualización: verifica que una propuesta no se publica antes de la revisión humana.
- Supresión de réplicas: 127 repeticiones de previsualización descartadas sin nueva petición al proveedor.
- Registro de recibos en SQLite y comprobaciones de aislamiento por propietario y de reinicio en los 22 casos híbridos.
- Verificación de código con ejecución real de Git y pruebas locales (3 reparaciones correctas en segundo intento).
- Procesamiento de vídeo local con FFmpeg: renders horizontales (ShamCut) y verticales con subtítulos seleccionables (ShamClips).
- Casos negativos: 10 casos en los que se retiene la verificación y 6 renders deliberadamente defectuosos sin exponer.
- No dispone de generación de texto, razonamiento, matemáticas, visión, tool calling de modelo, ni capacidades multilingües: el proveedor usado es simulado.

## Casos de uso

- Auditoría de harness de agentes: ejecutar `run-harness.ipynb` en Colab o Jupyter para reproducir los 127 casos de disposición en revisión y comprobar que no se emiten publicaciones.
- Diseño de flujos con aprobación humana: reutilizar los contratos de previsualización y el puente de solo lectura condicionado a aprobación como referencia para implementar pasos de confirmación en pipelines propios.
- Evaluación de robustez ante fallos: reutilizar el benchmark híbrido (22 casos) para medir si un sistema expone artefactos defectuosos en la primera frontera de revisión y si recupera tras reinicio.
- Verificación de integridad de artefactos: adoptar el patrón de lector ligado a digest para detectar manipulación posterior a la aprobación, dado el caso documentado de aprobación obsoleta.
- Pruebas de reparación de código asistida: usar los 3 casos de reparación con pruebas locales reales como plantilla para validar bucles de corrección en segundo intento antes de integrarlos en CI.
- Piloto de edición de vídeo local sin GPU: reproducir el experimento con FFmpeg sobre vídeos de dominio público de USGS para validar renderizado, subtítulos y marcas de revisión en CPU.
- Estudio metodológico de separación plan/preview/review: citar el preprint y las cifras agregadas en trabajos sobre seguridad operativa de agentes creativos.

## Benchmarks y rendimiento

Los datos publicados son de comportamiento del harness, no de calidad de modelo. Se presentan tal cual, sin comparativa con modelos de lenguaje.

| Prueba | Resultado |
|---|---|
| Combinaciones de funcionalidades registradas | 127/127 con disposición de solo revisión |
| Peticiones al proveedor simulado | 496 comprobadas |
| Réplicas de previsualización suprimidas | 127 sin nueva petición |
| Casos negativos con verificación retenida | 10 |
| Piloto FFmpeg con USGS (renders válidos) | 6/6 en revisión |
| Piloto FFmpeg (renders defectuosos) | 0/6 expuestos |
| Reenvíos corregidos por operador | 6/6 en revisión |
| Benchmark híbrido: casos autorados | 22/22 con resultado esperado |
| Borradores limpios en revisión | 7 |
| Casos de fallo y recuperación sin artefactos expuestos | 15 |
| Reparaciones de código con pruebas locales | 3 en segundo intento |
| Aislamiento de propietario y reinicio | Superado en todos los casos |

El autor advierte explícitamente de que estos resultados no son mediciones de calidad multimedia, ni certificación de seguridad en producción, ni evidencia de publicación en vivo, ni benchmarks de GPU, entrenamiento o calidad autónoma de agentes.

## Requisitos de hardware

- GPU: no se requiere ninguna; el notebook local no necesita GPU ni suscripción.
- VRAM estimada: no aplica (no hay pesos de inferencia).
- Ejecución en CPU: el benchmark híbrido corre en CPU local con Git, pruebas y FFmpeg.
- Almacenamiento: el repositorio ocupa 0,0 GB; los vídeos de muestra MP4 y los PDF añaden pocos megabytes.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. La reproducción se hace ejecutando `run-harness.ipynb` o descargando las entradas de `source-map.json`, colocándolas junto a `restore_source.py` y ejecutando el benchmark desde el directorio restaurado. `run_hybrid_experiment.py` exige el código fuente exacto y autorizado de la aplicación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No procede comparar con modelos de lenguaje: el artefacto no contiene pesos ni inferencia. Como referencia de categoría, se compara con otros formatos de publicación en Hugging Face.

| Artefacto | Tipo | Contenido | Licencia | Uso comercial |
|---|---|---|---|---|
| vamskrish/shamverse-creative-harness | Benchmark y harness de investigación | Código Python, JSON de resultados, preprint, muestras MP4 | no disponible | no disponible (el autor lo etiqueta como research) |
| Checkpoint de modelo abierto (p. ej. familia Llama o similar) | Pesos de inferencia | Safetensors/GGUF, model card con benchmarks | variable | variable |
| Repositorio de harness de agentes (p. ej. frameworks de orquestación) | Librería de software | Código de orquestación y pruebas | variable | variable |

La comparación con modelos concretos queda como no disponible, porque no existe información sobre parámetros, contexto ni rendimiento de este artefacto en esa dimensión.

## Limitaciones y advertencias

- No es un modelo: no hay checkpoint, pesos ni pipeline de inferencia; no puede generar texto, imagen, audio ni vídeo.
- Los resultados usan un proveedor simulado y casos autorados por el propio autor, sin evaluación independiente.
- El preprint está en alphaXiv y no ha pasado revisión por pares (fecha: 26 de diciembre de 2026).
- Limitación de integridad documentada: el libro de aprobaciones puede aceptar el ID de un artefacto previo tras manipulación posterior a la verificación; el lector ligado a digest sí deniega bytes mutados. El estado de aprobación no prueba integridad actual ni permiso de publicación.
- No se han publicado mediciones de calidad multimedia, seguridad de producción, autonomía de agentes, latencia ni throughput.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin marco explícito.
- El experimento híbrido requiere código fuente privado autorizado; sin él, solo son reproducibles el notebook simulado y el piloto FFmpeg.
- El paquete de referencia no incluye claves de proveedor, audio o vídeo de entrenamiento, pesos de inferencia, publicaciones ni escrituras de planificador.
- Sesgos conocidos y comportamiento multilingüe: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-creative-harness
- Preprint técnico en alphaXiv: https://www.alphaxiv.org/abs/2612.preview-first-harness-runtime-faults
- Documentos citados en la model card (rutas relativas al repositorio): `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `main.tex`, `references.bib`, `harness-contracts.pdf`, `harness-state.pdf`, `harness-evaluation.pdf`, `run-harness.ipynb`, `benchmarks.json`, `modalities.json`, `FEATURE-COVERAGE.md`, `media-pilot-results.json`, `synthetic-media-pilot-results.json`, `run-media-pilot.py`, `ShamVerse-video_edit-sample.mp4`, `ShamVerse-short_clips-sample.mp4`, `HARNESS-HYBRID-RUNTIME-FAULT-BENCH.md`, `hybrid-experiment-results.json`, `run_hybrid_experiment.py`, `source-map.json`, `restore_source.py`
- Código fuente incluido en el repositorio: `source__shamverse_llm__proprietary__orchestration____init__.py`, `source__shamverse_llm__proprietary__orchestration__creative.py`, `source__shamverse_llm__proprietary__streaming_av__harness.py`, `source__benchmark_creative.py`, `source__test_creative_profile.py`
