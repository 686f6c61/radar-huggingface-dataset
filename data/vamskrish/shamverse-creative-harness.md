# vamskrish/shamverse-creative-harness

## Resumen

`vamskrish/shamverse-creative-harness` no es un modelo de lenguaje ni un checkpoint de pesos: es una publicacion de investigacion complementaria a la suite creativa ShamVerse, firmada por Vamshi Krishna Adam como investigador independiente. Su proposito es medir si un harness local mantiene separadas las fases de planificacion, previsualizacion y revision humana cuando se utiliza un proveedor simulado de confianza (mock provider).

El repositorio incluye un preprint tecnico, figuras de contratos de runtime y almacenamiento, un notebook reproducible para Colab/Jupyter, registros de benchmark en JSON y el codigo fuente desempaquetado del runner y de los perfiles de orquestacion creativa. El tamano del repositorio es de 0,0 GB, coherente con la ausencia de pesos, audio, video de entrenamiento o claves de proveedor.

Es relevante para desarrolladores de agentes porque plantea un protocolo de evaluacion de flujos con aprobacion humana y evidencia verificable (recibos SQLite, analisis de duplicados, casos negativos), aunque sus propios autores advierten explicitamente de que los resultados no constituyen una certificacion de seguridad de produccion ni mediciones de calidad de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; es un harness de orquestacion de agentes con perfiles de verificacion y worker FFmpeg) |
| Parametros totales | No disponible (no aplica: no hay pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (la documentacion esta en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no hay checkpoint; el repo contiene LaTeX, PDF, notebooks, JSON, Python y MP4 de ejemplo) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de piezas de ingenieria alrededor de un flujo agente: un runner compartido con recibos SQLite, un perfil de previsualizacion y revision creativa, y un puente de solo lectura condicionado por aprobacion. El experimento principal ejecuta 127 combinaciones de caracteristicas registradas contra 496 peticiones a un proveedor simulado, suprime 127 reproducciones duplicadas de previsualizacion sin emitir una nueva peticion y retiene la verificacion en diez casos negativos.

Se documentan ademas dos experimentos separados. Uno con FFmpeg local sobre tres videos de dominio publico de USGS (ShamCut y ShamClips): 6/6 renders validos llegaron a revision, 0/6 renders deliberadamente defectuosos se expusieron y 6/6 reenvios corregidos por operador llegaron a revision. El otro es un benchmark de fallos de runtime hibrido con 22 casos autorizados: 7 borradores limpios alcanzaron revision, ningun artefacto defectuoso se expuso en la frontera de revision/recuperacion de primera etapa en 15 casos de fallo y recuperacion, y 3 reparaciones de codigo pasaron pruebas locales reales al segundo intento. No hay entrenamiento ni RLHF/DPO: no existe modelo que entrenar.

## Capacidades

- Orquestacion de flujos agente con separacion estricta entre plan, preview y revision humana.
- Registro de recibos en SQLite y comprobacion de duplicados de previsualizacion.
- Perfiles de verificacion para codigo y para contenido creativo.
- Integracion con un worker FFmpeg privado para renderizado de video y clips.
- Puente de solo lectura condicionado por aprobacion (approval-gated).
- Comprobaciones de aislamiento de propietario y de reinicio del estado.
- Ejecucion de pruebas Git y locales reales en CPU para reparaciones de codigo.
- No incluye generacion de texto, vision, audio, tool calling de modelos ni capacidades linguisticas: no es un modelo.

## Casos de uso

- Evaluacion de protocolos de aprobacion humana en pipelines de agentes: sirve para verificar que ningun artefacto defectuoso llega a publicacion antes de la revision, replicando los 15 casos de fallo y recuperacion documentados.
- Diseno de capas de previsualizacion con deduplicacion: el mecanismo que suprime 127 reproducciones duplicadas sin nuevas peticiones es aplicable a sistemas de generacion de medios bajo demanda.
- Integracion de verificadores de codigo en flujos de agente: los 3 casos de reparacion que pasan pruebas locales al segundo intento ejemplifican un patron de reintento acotado con evidencia de test.
- Auditoria reproducible de harnesses: el notebook de Colab/Jupyter y los JSON de resultados permiten reconstruir el experimento sin GPU ni suscripcion.
- Formacion interna sobre ingenieria de harness: el preprint, las figuras de contratos de runtime y el mapa de fuente sirven como material de estudio para equipos que construyen suites creativas con agentes.
- Referencia para diseno de recibos y estado persistente: el uso de SQLite con comprobaciones de reinicio y de aislamiento por propietario es trasladable a sistemas con aprobaciones largas.
- Documentacion de limitaciones conocidas: el caso de estado de aprobacion obsoleto (tras manipulacion posterior a la verificacion) es util como ejemplo de por que la aprobacion no equivale a integridad actual.

## Benchmarks y rendimiento

| Experimento | Resultado documentado |
|---|---|
| Combinaciones de caracteristicas | 127/127 con disposicion solo de revision |
| Peticiones al proveedor simulado | 496 comprobadas |
| Reproducciones de previsualizacion suprimidas | 127 sin nueva peticion |
| Casos negativos | 10 con verificacion retenida |
| Piloto FFmpeg USGS (ShamCut/ShamClips) | 6/6 renders validos a revision; 0/6 defectuosos expuestos; 6/6 reenvios corregidos a revision |
| Benchmark de fallos de runtime hibrido | 22/22 resultados esperados; 7 borradores limpios; 15 casos de fallo/recuperacion; 3 reparaciones de codigo aprobadas al segundo intento |

El autor indica explicitamente que estos datos no son mediciones de calidad de medios, ni certificacion de seguridad en produccion, ni evidencia de publicacion en vivo, ni benchmarks de modelos en GPU.

## Requisitos de hardware

- No requiere GPU: los experimentos se ejecutan en CPU local; el notebook esta pensado para Colab/Jupyter sin suscripcion ni GPU.
- VRAM estimada: no aplica (no hay pesos ni inferencia de red neuronal).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: ejecucion local del notebook, FFmpeg local y el runner de Python; no es desplegable como modelo.
- Latencia y throughput: no disponibles; no se publican tiempos de ejecucion.
- El benchmark de runtime hibrido requiere el codigo fuente exacto y autorizado de la aplicacion, no incluido en el repositorio.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se identifican en la informacion proporcionada alternativas comparables de harnesses o benchmarks de agentes con resultados publicados.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, claves de proveedor, audio ni video de entrenamiento, ni datos de usuario.
- Los resultados provienen de un proveedor simulado; no acreditan comportamiento con un proveedor real ni calidad de contenido generado.
- No constituyen certificacion de seguridad en produccion ni evidencia de publicacion real.
- Limitacion observada en el benchmark hibrido: tras manipulacion posterior a la verificacion, el registro acepto el identificador de artefacto previo coincidente, aunque el lector ligado a digest siguio denegando los bytes mutados; el estado de aprobacion no demuestra integridad actual ni permiso de liberacion.
- Las reparaciones de codigo probadas (3/22 casos) no equivalen a calidad autonoma de agente.
- Corregir manualmente los renders defectuosos fue una accion del operador, no una correccion autonoma del sistema.
- No se especifica licencia, por lo que el uso comercial debe tratarse como no aclarado hasta consultar al autor.
- La documentacion y los artefactos estan en ingles; no se declaran idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-creative-harness
- Preprint tecnico (MANUSCRIPT.pdf) y fuentes LaTeX (main.tex, references.bib, OVERLEAF.zip) en el repositorio
- Figuras: harness-contracts.pdf, harness-state.pdf, harness-evaluation.pdf
- Notebook reproducible: run-harness.ipynb
- Registros: benchmarks.json, modalities.json, source-map.json
- Cobertura de caracteristicas: FEATURE-COVERAGE.md
- Piloto de medios: media-pilot-results.json, synthetic-media-pilot-results.json, run-media-pilot.py
- Muestras: ShamVerse-video_edit-sample.mp4, ShamVerse-short_clips-sample.mp4
- Codigo: source__shamverse_llm__proprietary__orchestration____init__.py, source__shamverse_llm__proprietary__orchestration__creative.py, source__shamverse_llm__proprietary__streaming_av__harness.py, source__benchmark_creative.py, source__test_creative_profile.py, restore_source.py
- Benchmark de fallos hibrido: HARNESS-HYBRID-RUNTIME-FAULT-BENCH.md, hybrid-experiment-results.json, run_hybrid_experiment.py
