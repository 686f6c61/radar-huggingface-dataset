# StarNetLaboratory/MOSAIC-SkyPatch100-v4

## Resumen

MOSAIC-SkyPatch100-v4 es un modelo fundacional multimodal para astrofísica de galaxias desarrollado por StarNetLaboratory. A diferencia de los modelos de lenguaje, no genera texto: aprende relaciones entre observables heterogéneos de galaxias (fotometría multibanda, corrimiento al rojo, historias de formación estelar, distribuciones espectrales de energía) y propiedades físicas, permitiendo reconstrucción condicional a partir de entradas multimodales parcialmente observadas. El modelo proporciona una interfaz numérica compartida para rellenar bandas fotométricas ausentes y predecir propiedades derivadas.

Arquitectónicamente es un FoundationBert numérico personalizado con un codificador ModernBERT de 18 capas, dimensión oculta 768, 12 cabezas de atención y anchura feed-forward de 3.072, entrenado desde cero. Cuenta con 184.924.914 parámetros almacenados en FP32 (incluyendo parámetros congelados) y procesa 26 modalidades organizadas en 712 posiciones fijas, con parches SED de 100 muestras.

Es relevante como research preview: se entrenó íntegramente sobre simulaciones (SkyPatch100 SuperMock, HACC LastJourney acoplado a UniverseMachine SMDPL) y su transferencia a observaciones reales permanece sin resolver. Se distribuye bajo licencia Apache 2.0 con una API Python independiente y un servidor MCP local en CPU, orientado a exploración metodológica más que a estimación cuantitativa calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FoundationBert numérico personalizado; codificador ModernBERT + proyecciones de modalidad + cabezas de reconstrucción numérica; entrenado desde cero |
| Parametros totales | 184.924.914 (FP32, incluye parámetros congelados almacenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (representación numérica fija de 712 posiciones; no es contexto textual) |
| Tipos de cuantizacion | No disponible (inferencia en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo numérico, sin procesamiento de lenguaje natural) |
| Licencia | Apache 2.0 (software y pesos flagship; avisos de terceros originales conservados) |
| Formato de pesos | safetensors |
| Capas transformer | 18 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 |
| Anchura feed-forward | 3.072 |
| Modalidades | 26 (4 historias, 9 vectores fotométricos/magnitud absoluta, 1 SED, 12 escalares) |
| Representacion numerica | 712 posiciones fijas; parches SED de 100 muestras; 11.149 bins SED (51 de padding excluidos) |
| Identificador interno | skypatch100-v4-seed42-c2-50 |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

Cada valor numérico observado se representa mediante una proyección específica de su modalidad; los valores enmascarados se anulan antes de la proyección. Las muestras SED se agrupan en parches de 100 bins. El codificador procesa conjuntamente la representación multimodal ordenada y las cabezas numéricas reconstruyen los objetivos solicitados. No es un `AutoModel` de texto genérico ni un pipeline de generación de lenguaje, y el paquete independiente no requiere `trust_remote_code`.

El entrenamiento emplea regresión SmoothL1 elemento a elemento sobre elementos físicos válidos normalizados, incluyendo valores visibles y enmascarados. Las contribuciones vectoriales se reducen por media y el grupo escalar empaquetado se pondera por sus doce cantidades; se excluyen elementos de historia inválidos y el padding SED. La estrategia de enmascaramiento C2-50 combina un 50 % de rama estructurada informada por física (combinaciones registradas de observación/objetivo) y un 50 % de rama aleatoria (máscaras de modalidad completa o spans con presupuesto nominal `ceil(0.2 * width)`, con probabilidad 0,5 para escalares). La inferencia no muestrea máscaras.

Los datos de entrenamiento proceden de SkyPatch100 SuperMock, HACC LastJourney core lightcone acoplado a historias UniverseMachine SMDPL, y SEDs sintéticas con fotometría multisurvey. El prefijo de entrenamiento seleccionado contiene 32.918.400 filas (de un pool de 32.919.441 filas y 32.907.519 identidades `core_tag` distintas), con 65.836.800 presentaciones acumuladas en dos pasadas y 20.574 actualizaciones a tamaño de lote global 3.200. Los splits de validación y test contienen 100.000 y 200.000 identidades únicas, disjuntas entre sí y respecto a entrenamiento.

## Capacidades

- Reconstrucción condicional de observables: rellena bandas fotométricas ausentes (2MASS, COSMOS, F784, LEGACYSURVEY, LSST, SPHEREx, WISE) a partir de las disponibles.
- Predicción de propiedades físicas derivadas: corrimiento al rojo, historias de formación estelar (`sfh[117]`), historias de ensamblaje de halos (`mah[101]`, `mah_host[101]`) y estados de núcleo (`core_state_history[101]`).
- Modelado de distribuciones espectrales de energía (SED) mediante parches de 100 muestras sobre 11.149 bins.
- Procesamiento multimodal conjunto de 26 modalidades numéricas con esquema y ordenamiento fijos.
- Regresión continua en cabezas relacionadas con estados físicos.
- Interfaz Python independiente (`mosaic_inference`) para uso directo en flujos científicos.
- Servidor MCP local en CPU con cinco herramientas y tres skills científicas para integración en flujos de trabajo asistidos.
- No soporta generación de texto, tool calling conversacional, agentes de razonamiento ni capacidades multilingües en sentido lingüístico.

## Casos de uso

- Relleno de bandas fotométricas faltantes en catálogos simulados: dado un conjunto de magnitudes observadas en varias surveys, el modelo reconstruye las bandas ausentes respetando las convenciones nativas de filtros, coordenadas y unidades, útil para armonizar catálogos heterogéneos en estudios de simulación.
- Estimación exploratoria de corrimiento al rojo: a partir de fotometría multibanda y SED parcial, el modelo produce una predicción de redshift para poblaciones sintéticas, adecuada como metodología de comparación frente a estimadores foto-z clásicos.
- Reconstrucción de historias de formación estelar: partiendo de observables fotométricos y SED, el modelo predice `sfh[117]` para explorar la conexión entre observables y historias de formación estelar en galaxias simuladas.
- Estudio de ensamblaje de halos: uso de `mah[101]` y `mah_host[101]` para inferir historias de masa de halo a partir de propiedades observables, apoyando análisis de conexión galaxia-halo en entornos simulados.
- Integración en flujos científicos vía MCP: el servidor local con cinco herramientas permite que asistentes y pipelines invoquen reconstrucciones MOSAIC dentro de entornos de análisis reproducibles en CPU.
- Validación metodológica de pipelines de inferencia científica: el modelo sirve como banco de pruebas para evaluar estrategias de enmascaramiento, normalización y regresión multimodal antes de aplicarlas a datos reales.
- Prototipado de interfaces numéricas compartidas: investigadores que necesiten un esquema unificado para 26 modalidades pueden reutilizar la representación de 712 posiciones como referencia de interoperabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (error de reconstrucción, R², precisión de redshift ni comparaciones numéricas) más allá de la evidencia de verificación de la pila de inferencia en CPU sobre NERSC (AMD EPYC) y PACE Phoenix (Intel Xeon Gold 6226).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,74 GB en FP32 para los 184,9 millones de parámetros, más overhead de activaciones y del runtime de PyTorch; el repo ocupa 0,7 GB.
- Inferencia cualificada en CPU: Linux x86_64, CPython 3.11, PyTorch 2.6.0+cpu, Transformers 4.57.1, NumPy 2.2.3, safetensors 0.5.3, en FP32.
- GPU: no se documentan requisitos ni GPU recomendadas (A100, H100, RTX 4090); el stack cualificado es exclusivamente CPU.
- Cabe en cualquier GPU consumer con suficiente memoria para el runtime de PyTorch, aunque no se certifica soporte GPU.
- Opciones de despliegue: API Python `mosaic_inference` y servidor MCP local en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta arquitectura numérica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables de la misma categoría (modelos fundacionales multimodales para astrofísica de galaxias) ni ofrece métricas que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente sobre simulaciones: la transferencia de sintético a observacional permanece sin resolver y las salidas no son estimaciones cuantitativas calibradas para galaxias observadas.
- Las salidas no constituyen muestras posteriores ni distribuciones de incertidumbre.
- El esquema y ordenamiento de modalidades son fijos: deben respetarse nombres nativos de filtros, coordenadas, unidades, normalización y transformaciones.
- El recuento de identidades es un proxy de `core_tag` de simulación, no un recuento de galaxias observadas; las 65.836.800 presentaciones incluyen exposiciones repetidas.
- La selección del dataset y las suposiciones del simulador limitan la generalización.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling conversacional ni razonamiento multi-paso en sentido lingüístico.
- No se documentan sesgos específicos más allá de los derivados de los simuladores y de la selección de datos.
- Riesgo de alucinación en sentido estricto no aplicable, pero sí riesgo de extrapolación no validada fuera del dominio simulado.
- Licencia Apache 2.0 permite uso comercial del software y pesos MOSAIC, con obligación de conservar los avisos de terceros originales.
- Es un research preview: no debe usarse en producción científica sin validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/StarNetLaboratory/MOSAIC-SkyPatch100-v4
- Software público: https://github.com/StarNetLaboratory/mosaic-server
- Release del software: https://github.com/StarNetLaboratory/mosaic-server/releases/tag/research-preview-v0.1.0.dev3
- Instalación en CPU: https://github.com/StarNetLaboratory/mosaic-server/blob/088a670b7d0a7f3392658295142cebea384fb8f3/installation/README.md
- Integración HEP-KE: https://github.com/HEP-KE/hep-servers/pull/1
