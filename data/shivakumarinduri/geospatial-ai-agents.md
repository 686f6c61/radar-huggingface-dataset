# shivakumarinduri/geospatial-ai-agents

## Resumen

`shivakumarinduri/geospatial-ai-agents` (nombre interno `opensource_agents`) no es un modelo de pesos, sino un conjunto de paquetes de agentes geoespaciales de código abierto y ejecución local. Lo publica el usuario `shivakumarinduri` en Hugging Face, junto con un repositorio GitHub (`Shivakumarinduri19/skiageospatial_agents`), y orquesta herramientas de SIG sobre modelos ya existentes ejecutados con Ollama, concretamente `qwen3:4b` y `qwen3.5:4b`.

El proyecto resuelve el problema de encadenar análisis geoespaciales reales —MCDA multicriterio, geoprocesamiento vectorial, índices espectrales con Google Earth Engine, SAR Sentinel-1, datos PostGIS y enrutado OSM/OSRM— dentro de bucles de razonamiento multiagente (planificación, ejecución, verificación visual con ThinkGeo, informe). Se integra en QGIS 3.44 y 4.0 mediante plugin, expone un servidor MCP para Claude y un coordinador con Google ADK de siete subagentes y flujos LangGraph.

Es relevante ahora porque demuestra un patrón de "agente local first" para dominios técnicos: el modelo generativo es un LLM pequeño de 4 mil millones de parámetros ejecutado en local, mientras que la precisión la aportan herramientas deterministas (PostGIS, OSM, GEE). El repositorio de Hugging Face declarado ocupa 0.0 GB, es decir, no contiene pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el publicador no es un modelo, es un bundle de agentes y plugins que invoca LLMs vía Ollama |
| Parametros totales | No disponible (no contiene pesos; los LLM referenciados son `qwen3:4b` y `qwen3.5:4b`, 4B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (depende del LLM subyacente) |
| Tipos de cuantizacion | No disponible (depende de las etiquetas de Ollama para `qwen3:4b` y `qwen3.5:4b`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: el repo contiene bundles ZIP (`02_spatial_decision_intelligence.zip` a `07_autonomous_and_adk_agents.zip`), plugin QGIS `geospatial_ai_agent.zip` y `mcp_server.py`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento propio documentado. El sistema es una capa de orquestación multiagente sobre un LLM local servido por Ollama. La model card describe seis bundles: inteligencia de decisión MCDA en cinco dominios (`facility_siting`, `flood_priority`, `urban_growth_targeting`, `agri_drought`, `forest_fire_risk`) con salidas `dominant_driver`, `decision_confidence` y `executive_reasoning`; geoprocesamiento vectorial (`buffer`, `clip`, `intersection`, `union`, `difference`, `dissolve`) más enrutado OSM/OSRM; observación de la Tierra con GEE (NDVI, LULC, nueve índices espectrales, SAR Sentinel-1, SRTM/CHIRPS/ERA5, AlphaEarth y Open Buildings 2.5D); un núcleo multiagente (`GeoAgent`, agentes Planning/Critic/Report y `api_server.py`); puente QGIS y servidor MCP para Claude; y un bucle autónomo Plan→Execute→Verify con coordinador Google ADK de siete subagentes, flujo LangGraph, puente OpenEarth/ThinkGeo, agente PostGIS y herramientas Nominatim/Overpass/Open-Meteo.

La innovación técnica no está en el modelo base, sino en el patrón de verificación: el bucle autónomo incluye una fase de verificación visual con ThinkGeo Visual Reasoning antes de devolver resultados, y la ejecución se delega en APIs deterministas (GEE, OSRM, PostGIS) en lugar de en generación libre del LLM. La configuración se gestiona por `.env` con `OLLAMA_HOST`, `POSTGIS_URL` y `GEE_PROJECT_ID`, y la autenticación de Earth Engine mediante `ee authenticate`.

## Capacidades

- Inteligencia de decisión geoespacial multicriterio (MCDA) en cinco dominios: localización de instalaciones, priorización de inundaciones, crecimiento urbano, sequía agrícola y riesgo de incendio forestal.
- Geoprocesamiento vectorial: buffer, clip, intersección, unión, diferencia y dissolve.
- Enrutado sobre red viaria con datos OSM y motor OSRM.
- Teledetección y observación de la Tierra vía Google Earth Engine: NDVI, clasificación de usos del suelo (LULC), nueve índices espectrales, SAR Sentinel-1 y series climáticas/terreno (SRTM, CHIRPS, ERA5).
- Consultas a PostGIS como fuente de datos espaciales estructurada.
- Geocodificación y consultas de puntos de interés con Nominatim y Overpass; datos meteorológicos con Open-Meteo.
- Orquestación multiagente con agentes de planificación, crítica e informe, y bucle autónomo Plan→Execute→Verify con verificación visual ThinkGeo.
- Integración con Google ADK (coordinador de siete subagentes) y flujos LangGraph.
- Servidor MCP para Claude y plugin nativo de QGIS (3.44 y 4.0) con carga automática de capas GeoJSON/GeoTIFF y estilizado.
- Uso de una capa poligonal activa en QGIS como área de interés (AOI) para recortar los análisis.
- Capacidad multilingüe: no documentada.

## Casos de uso

- Priorización de intervenciones por inundación: el bundle de decisión MCDA `flood_priority` combina capas de GEE y datos PostGIS y devuelve `dominant_driver` y `decision_confidence`, lo que permite a un organismo municipal ordenar actuaciones con trazabilidad del factor dominante.
- Localización de instalaciones críticas (`facility_siting`): el agente evalúa varias capas (población, red viaria OSRM, cobertura) y genera un informe ejecutivo con la justificación de la ubicación elegida.
- Seguimiento agrícola de sequía: consultas automatizadas a CHIRPS y ERA5 para calcular índices y emitir alertas por parcela, reutilizando el AOI de una capa vectorial cargada en QGIS.
- Evaluación de riesgo de incendio forestal: combinación de índices espectrales, LULC y variables climáticas con salida priorizada y verificable.
- Edición asistida en QGIS: el plugin permite escribir solicitudes en lenguaje natural ("Flood priority of Hyderabad") y deja las capas resultantes estilizadas en el proyecto, útil para analistas que no programan.
- Automatización de geoprocesos en lote: las operaciones de buffer, clip, intersección y dissolve expuestas por `api_server.py` se pueden llamar desde scripts o trabajos CI/CD para preparar capas de entrada.
- Análisis de cambio con SAR: Sentinel-1 vía GEE para detección de cambios en superficies, con el agente de informe sintetizando hallazgos.
- Extracción de información geográfica de direcciones o lugares: Nominatim y Overpass permiten convertir consultas textuales en geometrías y POI que alimentan los análisis posteriores.
- Integración en asistentes de desarrollo: el servidor MCP expone las herramientas geoespaciales a Claude, de modo que un analista puede lanzar análisis desde un cliente compatible con MCP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El bundle no incluye pesos; los requisitos de VRAM dependen del LLM elegido en Ollama. Para `qwen3:4b` en cuantización de 4 bits se mueve en el entorno de 3 a 4 GB de VRAM, aunque la model card no aporta mediciones específicas.
- GPU recomendadas: no disponible en la información proporcionada. Con un modelo de 4B cuantizado es viable en GPU de consumo (por ejemplo, una RTX 3060 de 12 GB o superiores), pero es una inferencia basada en el tamaño del modelo, no un dato publicado.
- Capa de orquestación (Python, QGIS, PostGIS, cliente de GEE): CPU y RAM convencionales; requiere un servidor PostgreSQL/PostGIS accesible según `POSTGIS_URL`.
- Opciones de despliegue documentadas: Ollama como servidor de inferencia (`ollama pull qwen3:4b` y `ollama pull qwen3.5:4b`), `agent/api_server.py` como API local en `http://127.0.0.1:8765`, Streamlit como panel web en el puerto 8501, plugin ZIP en QGIS y `mcp_server.py` como servidor MCP. No se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles. La model card no reporta cifras.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelo base | Licencia | Integración | Disponibilidad |
|---|---|---|---|---|---|
| `shivakumarinduri/geospatial-ai-agents` | Bundle de agentes geoespaciales | qwen3:4b / qwen3.5:4b vía Ollama | Apache 2.0 | QGIS, MCP, Google ADK, LangGraph, PostGIS, GEE | Repo HF sin pesos + repo GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada proyectos equivalentes con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo: no hay pesos, arquitectura ni benchmarks. Quien busque un modelo de lenguaje geoespacial entrenado debe mirar a otra parte.
- El estado de popularidad en Hugging Face es mínimo (0 descargas, 1 like en el momento de generar la ficha), lo que aconseja evaluar la madurez del código antes de usarlo en producción.
- El repositorio de Hugging Face ocupa 0.0 GB; los paquetes reales están en el repositorio GitHub, por lo que la reproducibilidad depende de ese repo.
- El sistema depende de servicios externos con cuota o autenticación: Google Earth Engine (`GEE_PROJECT_ID`), PostGIS local, OSRM, Nominatim, Overpass y Open-Meteo. Fallos o límites de esas API se propagan a la fiabilidad de los análisis.
- Las credenciales (`.env` y JSON de cuenta de servicio) deben gestionarse fuera del repositorio; la propia model card advierte de no publicarlas.
- Riesgo de alucinación: los resultados cuantitativos de un agente basado en un LLM de 4B deben verificarse contra las cifras de las fuentes deterministas; la fase de verificación visual ThinkGeo mitiga, pero no elimina, este riesgo.
- Idiomas y sesgos: no documentados en la información disponible. No hay evaluación de sesgo ni de cobertura geográfica fuera de los conjuntos usados por GEE, OSM o Nominatim, que tienen cobertura desigual por región.
- Licencia Apache 2.0 en el bundle, pero el uso comercial está sujeto además a los términos de los servicios externos invocados (Google Earth Engine, OSM, OSRM, Open-Meteo), no cubiertos por esa licencia.
- La ejecución local con un LLM de 4B implica menor calidad de razonamiento complejo que modelos de mayor tamaño; el diseño lo compensa delegando en herramientas, pero las fases de planificación y crítica siguen dependiendo del LLM.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/shivakumarinduri/geospatial-ai-agents)
- [Repositorio GitHub: skiageospatial_agents](https://github.com/Shivakumarinduri19/skiageospatial_agents)
- Vídeo demo de 30 segundos: `assets/GeoAI_LinkedIn_30s.mp4` dentro del repositorio GitHub
- Ollama (servidor de inferencia requerido): https://ollama.com
- Google Earth Engine (autenticación con `ee authenticate`): https://earthengine.google.com
