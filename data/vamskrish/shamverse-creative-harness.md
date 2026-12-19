# vamskrish/shamverse-creative-harness

## Resumen

`vamskrish/shamverse-creative-harness` no es un modelo de lenguajes ni un checkpoint de pesos: es un paquete de investigacion complementario de la suite creativa ShamVerse, publicado por Vamshi Krishna Adam (investigador independiente). Su objetivo es medir si un harness local mantiene separadas las fases de planificacion, previsualizacion y revision humana cuando se opera con un proveedor mock de confianza. El repositorio incluye un preprint tecnico, un notebook reproducible para Colab/Jupyter, scripts de benchmark y el codigo fuente desempaquetado del runner y de las interfaces de orquestacion.

El experimento registra 127 combinaciones de caracteristicas, todas ellas con disposicion de solo revision, 496 peticiones al proveedor mock y 127 reproducciones de previsualizacion duplicadas suprimidas sin emitir una nueva peticion; ademas, retiene la verificacion en diez casos negativos. Un piloto separado con FFmpeg sobre tres videos de dominio publico de USGS evalua ShamCut y ShamClips: 6/6 renders validos llegan a revision, 0/6 renders deliberadamente defectuosos se detectan y 6/6 reenvios corregidos por el operador llegan a revision.

Es relevante ahora porque propone un metodo reproducible para auditar contratos de harness en flujos agenticos creativos antes de conectar proveedores reales, con enfasis en trazabilidad (recibos en SQLite) y en la separacion entre aprobacion y publicacion. El autor advierte explicitamente de que los resultados no son mediciones de calidad de medios, ni una certificacion de seguridad en produccion, ni evidencia de publicacion en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; harness de orquestacion agentica con runner y recibos SQLite |
| Parametros totales | No disponible (no aplica: sin pesos de inferencia) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repo contiene codigo Python, notebooks, PDF, JSON, MP4 y LaTeX (tamano del repo: 0.0 GB) |
| Pipeline | No disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

El artefacto es un harness de orquestacion, no una red neuronal. Segun la model card, el runner compartido emite recibos en SQLite y se apoya en un perfil de previsualizacion y revision creativa (`creative.py`), ademas de un puente de solo lectura con compuerta de aprobacion (`harness.py`) para el modulo de streaming audiovisual. El diseno separa explicitamente plan, preview y revision humana, y suprime reproducciones de preview duplicadas sin volver a invocar al proveedor.

No hay datos de entrenamiento, tokens procesados, dataset ni etapas de RLHF o DPO, porque no existe un modelo entrenado. La innovacion tecnica del paquete es metodologica: un benchmark reproducible (`benchmark_creative.py`) con pruebas unitarias (`test_creative_profile.py`), un mapa de fuente con script de restauracion (`restore_source.py`) y un registro exacto de resultados (`benchmarks.json`). El piloto de medios usa FFmpeg local sobre tres videos de dominio publico de USGS para ejercitar ShamCut y ShamClips, con un baseline sintetico adicional.

## Capacidades

- Evaluacion de contratos de harness: verifica que plan, preview y revision humana permanecen separados con un proveedor mock.
- Supresion de reproducciones duplicadas de preview: 127 reproducciones suprimidas sin emitir nueva peticion sobre 496 peticiones totales.
- Retencion de verificacion en casos negativos: 10 casos negativos con verificacion retenida.
- Recibos persistentes en SQLite para trazabilidad de cada solicitud y disposicion.
- Cobertura de caracteristicas: mapa de familias de caracteristicas documentadas frente a evidencia disponible (`FEATURE-COVERAGE.md`).
- Ejercicio de render de video local con FFmpeg: ShamCut (MP4 horizontal) y ShamClips (MP4 vertical con subtitulos seleccionables).
- Reproducibilidad: notebook de Colab/Jupyter sin suscripcion ni GPU, y driver de reproduccion del piloto de medios.
- No incluye: generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes multi-paso, capacidades multilingues ni modo thinking.

## Casos de uso

- Auditoria de contratos de aprobacion en flujos agenticos: el harness permite comprobar, con un proveedor mock, que ninguna accion pasa a publicacion sin revision humana, gracias a la compuerta de aprobacion de solo lectura y a los recibos en SQLite.
- Integracion continua de harnesses creativos: el benchmark (`benchmark_creative.py`) y las pruebas unitarias se pueden ejecutar en un pipeline para detectar regresiones en la separacion plan/preview/revision antes de conectar proveedores reales.
- Investigacion reproducible en agentes creativos: el preprint, el notebook de Colab/Jupyter y el mapa de fuente con script de restauracion permiten replicar el experimento sin GPU ni claves de proveedor.
- Validacion de supresion de duplicados: util para disenar sistemas que eviten reenvios costosos de preview, dado que el experimento mide 127 reproducciones suprimidas sobre 496 peticiones.
- Pruebas de deteccion de fallos en render de video: el piloto con FFmpeg sobre videos de USGS sirve como base para evaluar si un pipeline detecta renders defectuosos (en este caso, 0/6 detectados, lo que documenta una limitacion del enfoque).
- Formacion y revision de codigo de orquestacion: el codigo fuente desempaquetado (`orchestration/__init__.py`, `creative.py`, `harness.py`) sirve como referencia para implementar perfiles de revision con compuerta de aprobacion.
- Diseno de esquemas de estado y conectores: los esquemas `harness-contracts.pdf` y `harness-state.pdf` documentan interfaces de runtime y almacenamiento para equipos que construyen harnesses propios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Combinaciones de caracteristicas registradas | 127 |
| Disposicion de las 127 combinaciones | Solo revision (review-only) |
| Peticiones al proveedor mock | 496 |
| Reproducciones de preview duplicadas suprimidas | 127 (sin nueva peticion) |
| Casos negativos con verificacion retenida | 10 |
| Renders validos que llegan a revision (piloto FFmpeg, USGS) | 6/6 |
| Renders deliberadamente defectuosos detectados | 0/6 |
| Reenvios corregidos por el operador que llegan a revision | 6/6 |

No se han publicado resultados de benchmarks de modelos en la informacion disponible, porque el artefacto no es un modelo. El autor indica que estas cifras no son mediciones de calidad de medios, ni certificacion de seguridad en produccion, ni evidencia de publicacion en vivo.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos de inferencia.
- GPU recomendadas: ninguna; la model card indica que el notebook local no requiere GPU ni suscripcion.
- GPU consumer: no aplica.
- Opciones de despliegue: ejecucion local en Colab o Jupyter mediante `run-harness.ipynb`; reproduccion del piloto de medios con `run-media-pilot.py` y FFmpeg; restauracion del paquete con `restore_source.py` a partir de `source-map.json`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo ocupa 0.0 GB segun Hugging Face; el estado del runner se persiste en SQLite.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguajes ni un checkpoint, por lo que no existe una categoria de modelos comparables en parametros, contexto o rendimiento. Como referencia de categoria, se situa junto a otros paquetes de investigacion que publican harnesses, notebooks y benchmarks reproducibles en lugar de pesos.

## Limitaciones y advertencias

- No es un modelo ni un checkpoint desplegable: no contiene pesos de inferencia, claves de proveedor, audio o video de entrenamiento, publicaciones ni escrituras de planificador.
- Los resultados provienen de un proveedor mock de confianza; no validan comportamiento con proveedores reales.
- El piloto de medios no detecto ninguno de los 6 renders deliberadamente defectuosos (0/6), lo que evidencia una limitacion del enfoque de verificacion actual.
- Las 6/6 correcciones que llegan a revision fueron reenvios manuales del operador; el autor aclara que no constituye correccion autonoma.
- Los resultados no son mediciones de calidad de medios, ni certificacion de seguridad en produccion, ni evidencia de publicacion en vivo.
- Licencia no disponible: no se puede confirmar el uso comercial del codigo ni de los materiales del repositorio.
- Idiomas no disponibles en metadatos; el material esta redactado en ingles.
- Repositorio sin descargas ni likes (0/0) y creado el 2026-12-19, sin historial de mantenimiento publicado.
- El codigo fuente se distribuye desempaquetado y requiere ejecutar `restore_source.py` con todas las entradas de `source-map.json` para reconstruir las rutas del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/vamskrish/shamverse-creative-harness
- Preprint tecnico: MANUSCRIPT.pdf (en el repositorio)
- Importacion en Overleaf: OVERLEAF.zip (en el repositorio)
- Fuente LaTeX: main.tex (en el repositorio)
- Bibliografia: references.bib (en el repositorio)
- Esquema de interfaces de runtime: harness-contracts.pdf (en el repositorio)
- Esquema de almacenamiento y conectores: harness-state.pdf (en el repositorio)
- Figura de resultados experimentales: harness-evaluation.pdf (en el repositorio)
- Notebook de experimento local: run-harness.ipynb (en el repositorio)
- Registro exacto de benchmark: benchmarks.json (en el repositorio)
- Mapa de modalidades y nueve repositorios de modelos: modalities.json (en el repositorio)
- Suplemento de cobertura de caracteristicas: FEATURE-COVERAGE.md (en el repositorio)
- Observaciones detalladas del piloto: media-pilot-results.json (en el repositorio)
- Baseline sintetico: synthetic-media-pilot-results.json (en el repositorio)
- Driver de reproduccion del piloto: run-media-pilot.py (en el repositorio)
- Muestra ShamCut (MP4 horizontal): ShamVerse-video_edit-sample.mp4 (en el repositorio)
- Muestra ShamClips (MP4 vertical con subtitulos): ShamVerse-short_clips-sample.mp4 (en el repositorio)
- Runner compartido y recibos SQLite: source__shamverse_llm__proprietary__orchestration____init__.py (en el repositorio)
- Perfil de preview y revision creativa: source__shamverse_llm__proprietary__orchestration__creative.py (en el repositorio)
- Puente de solo lectura con compuerta de aprobacion: source__shamverse_llm__proprietary__streaming_av__harness.py (en el repositorio)
- Script de benchmark: source__benchmark_creative.py (en el repositorio)
- Pruebas unitarias: source__test_creative_profile.py (en el repositorio)
- Mapa de fuente: source-map.json (en el repositorio)
- Script de restauracion de rutas: restore_source.py (en el repositorio)
