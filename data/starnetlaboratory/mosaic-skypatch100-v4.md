# StarNetLaboratory/MOSAIC-SkyPatch100-v4

## Resumen

MOSAIC — SkyPatch100 v4 es un modelo fundacional multimodal de investigación desarrollado por StarNetLaboratory para astrofísica de galaxias. Aprende las relaciones entre observables heterogéneos (fotometría en múltiples filtros, corrimiento al rojo, historias de formación estelar, distribuciones de energía espectral y propiedades de halo) y permite la reconstrucción condicional de propiedades físicas a partir de entradas parcialmente observadas.

Se trata de un modelo numérico personalizado con backbone ModernBERT (18 capas, dimensión oculta 768, 12 cabezas de atención, anchura feed-forward 3.072) y 184.924.914 parámetros almacenados en FP32. Procesa 26 modalidades distintas con una representación numérica fija de 712 posiciones y parches SED de 100 muestras. Se distribuye con licencia Apache 2.0 y una pila de inferencia cualificada en CPU (Linux x86_64, PyTorch 2.6.0+cpu, Transformers 4.57.1).

Es relevante porque ofrece una interfaz numérica compartida para datos galácticos heterogéneos, con API Python independiente y servidor MCP local con nueve herramientas y cuatro habilidades científicas. No obstante, es una vista previa de investigación entrenada íntegramente con simulaciones: la transferencia de sintético a observacional sigue sin resolverse y las salidas no son estimaciones cuantitativas calibradas para galaxias observadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FoundationBert numérico personalizado con encoder ModernBERT, proyecciones por modalidad y cabezas de reconstrucción numérica; entrenado desde cero |
| Parametros totales | 184.924.914 (FP32, incluye parámetros congelados almacenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (representación numérica fija de 712 posiciones; parches SED de 100 muestras) |
| Tipos de cuantizacion | No disponible (inferencia en FP32) |
| Idiomas soportados | No disponible (modelo numérico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura numérica personalizada: cada valor observado se representa mediante una proyección específica de su modalidad, y los valores enmascarados se ponen a cero antes de la proyección. Las muestras SED se agrupan en parches de 100 bins. El encoder ModernBERT (18 capas, 768 de dimensión oculta, 12 cabezas de atención, 3.072 de anchura feed-forward) procesa conjuntamente la representación multimodal ordenada, y cabezas numéricas reconstruyen los objetivos solicitados. No es un `AutoModel` genérico de texto ni un pipeline de generación de lenguaje, y no requiere `trust_remote_code`.

El entrenamiento usa regresión SmoothL1 elemento a elemento sobre elementos físicos válidos normalizados (visibles y enmascarados). Las contribuciones vectoriales se reducen por media y el grupo escalar empaquetado se pondera por sus doce cantidades. Se excluyen elementos de historia inválidos y el relleno SED. La rama estructurada usa combinaciones registradas de observación/objetivo; la rama aleatoria usa máscaras de modalidad completa o tramos para vectores y probabilidad 0,5 para escalares, con un presupuesto nominal de tramo de `ceil(0.2 * width)`. Los datos provienen de SkyPatch100 SuperMock, HACC LastJourney core lightcone emparejado con historias UniverseMachine SMDPL, SED sintéticas y fotometría multisurvey. El prefijo de entrenamiento seleccionado tiene 32.918.400 ejemplos y se realizaron dos pasadas (65.836.800 presentaciones) con 20.574 actualizaciones a batch global de 3.200. Las particiones de validación y test contienen 100.000 y 200.000 identidades `core_tag` únicas, disjuntas entre sí y del entrenamiento.

## Capacidades

- Reconstrucción condicional de propiedades físicas de galaxias a partir de entradas multimodales parcialmente observadas.
- Manejo de 26 modalidades: cuatro campos de historia (`sfh[117]`, `mah[101]`, `mah_host[101]`, `core_state_history[101]`), nueve vectores fotométricos/magnitudes absolutas y una SED.
- Fotometría aparente nativa en múltiples filtros: 2MASS[3], COSMOS[31], F784[2], LEGACYSURVEY[8], LSST[6], SPHEREx[102], WISE[7].
- Reconstrucción de fotometría faltante en bandas no observadas.
- Regresión continua en cabezas relacionadas con estados.
- API Python independiente (`mosaic_inference`).
- Servidor MCP local en CPU con nueve herramientas y cuatro habilidades científicas para flujos de trabajo científicos.
- Inferencia determinista (no muestrea máscaras en inferencia).
- No dispone de generación de texto, razonamiento lingüístico, visión, audio ni capacidades multilingües.

## Casos de uso

- Reconstrucción de fotometría faltante en catálogos sintéticos: dado un conjunto de bandas observadas, el modelo predice las bandas ausentes (por ejemplo, LSST a partir de COSMOS y WISE) gracias a su interfaz numérica de 712 posiciones y proyecciones por modalidad.
- Exploración de poblaciones galácticas simuladas: permite caracterizar relaciones entre historias de formación estelar (`sfh[117]`), historias de acreción de halo (`mah[101]`) y observables fotométricos en conjuntos SuperMock, útil para metodología científica.
- Integración en flujos de trabajo científicos vía MCP: el servidor local con nueve herramientas y cuatro habilidades permite a agentes y pipelines automatizados consultar el modelo en CPU sin GPU.
- Validación de pipelines de simulación: investigadores pueden comparar reconstrucciones del modelo frente a propiedades nativas conocidas de las simulaciones HACC/UniverseMachine para detectar sesgos en sus propios datos sintéticos.
- Prototipado de metodología de inferencia de corrimiento al rojo y SED: sirve como banco de pruebas para diseñar estrategias de enmascarado estructurado (rama C2-50 con 50% de máscara informada por física) antes de aplicar métodos a datos reales.
- Docencia e investigación reproducible: la pila cualificada en CPU (NERSC AMD EPYC, PACE Phoenix Intel Xeon Gold 6226) permite ejecutar el modelo en entornos académicos sin aceleradores, con pesos Apache 2.0 y verificación pública de la interfaz integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 184.924.914 parámetros en FP32 los pesos ocupan aproximadamente 0,74 GB (el tamaño del repositorio es 0,7 GB), por lo que la inferencia cabe holgadamente en memoria de sistema.
- GPU recomendadas: no se especifican; la pila cualificada es exclusivamente CPU (PyTorch 2.6.0+cpu).
- Cabe en consumer GPU: sí, por tamaño de pesos, aunque no está cualificado para GPU en la información disponible.
- Opciones de despliegue: API Python independiente `mosaic_inference`, servidor MCP local en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Evidencia de ejecución en CPU: NERSC AMD EPYC y PACE Phoenix Intel Xeon Gold 6226.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos fundacionales multimodales para astrofísica de galaxias).

## Limitaciones y advertencias

- Es una vista previa de investigación entrenada solo con simulaciones; la transferencia de sintético a observacional sigue sin resolverse.
- Las salidas no son estimaciones cuantitativas calibradas para galaxias observadas, ni muestras posteriores, ni distribuciones de incertidumbre.
- El esquema y el orden de las modalidades son fijos: deben respetarse los nombres nativos de filtro, coordenadas, unidades, normalización y transformaciones.
- La selección del conjunto de datos y las suposiciones del simulador limitan la generalización.
- El recuento de 65.836.800 presentaciones corresponde a exposiciones repetidas, no a galaxias adicionales; una identidad es un proxy de `core_tag` de simulación, no un recuento de galaxias observadas.
- El número exacto de identidades únicas del prefijo de entrenamiento no está certificado por separado y no debe equipararse al recuento de filas.
- La máscara aleatoria de la rama de entrenamiento no es Bernoulli independiente por bin vectorial; usa tramos con presupuesto `ceil(0.2 * width)` y posible solapamiento.
- Licencia Apache 2.0 para el software y los pesos específicos de MOSAIC, con avisos de terceros originales retenidos; conviene revisar dichos avisos antes de uso comercial.
- No es un modelo de lenguaje: no debe esperarse generación de texto ni capacidades conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/StarNetLaboratory/MOSAIC-SkyPatch100-v4
- Software público: https://github.com/StarNetLaboratory/mosaic-server
- Release de software: https://github.com/StarNetLaboratory/mosaic-server/releases/tag/research-preview-v0.2.0.dev1
- Instalación en CPU: https://github.com/StarNetLaboratory/mosaic-server/blob/088a670b7d0a7f3392658295142cebea384fb8f3/installation/README.md
- Pull request de integración HEP-KE: https://github.com/HEP-KE/hep-servers/pull/1
