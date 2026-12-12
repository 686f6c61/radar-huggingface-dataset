# oteam/protenix-mini-tmpl

## Resumen

Protenix-mini-tmpl es un checkpoint de predicción de estructura biomolecular de todos los átomos, publicado por el equipo OFoldX en Hugging Face como implementación no oficial de Protenix, el proyecto de reproducción de AlphaFold3 desarrollado por el equipo AML AI4Science de ByteDance. El modelo predice la estructura tridimensional de proteínas, ácidos nucleicos (ADN y ARN), moléculas pequeñas y sus complejos, partiendo de sus secuencias y composiciones atómicas.

Se trata de la variante mini del modelo base v0.5 con acondicionamiento estructural (structure conditioning), lo que significa que acepta plantillas estructurales alineadas como evidencia adicional durante el plegado. Frente al modelo base, que emplea 48 bloques Pairformer y 10 pasadas de tronco, esta variante reduce la arquitectura a 16 bloques Pairformer, una única etapa de MSA y 4 pasadas de tronco, con 134,26 millones de parámetros totales y un repositorio de 0,5 GB.

La relevancia de esta ficha radica en que ofrece un punto de entrada ligero al ecosistema Protenix: permite experimentar con predicción de estructura de complejos biomoleculares en hardware modesto, a costa de una menor precisión esperada frente a las variantes base y v2. El modelo se distribuye bajo licencia AGPL-3.0 y requiere la librería `ofoldx` para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco condicionado por MSA, difusión de coordenadas EDM y cabezas de distograma y confianza |
| Parametros totales | 134.262.899 (134,26 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos arquitectónicos adicionales de la variante mini con acondicionamiento estructural v0.5: 16 bloques Pairformer, 1 etapa de MSA, tamaño single de 384, tamaño pair de 128 y 4 pasadas de tronco.

## Arquitectura y entrenamiento

Protenix combina embeddings de átomos y de tokens con un tronco Pairformer condicionado por MSA y reciclado, difusión de coordenadas EDM y cabezas de distograma y confianza. La variante mini-tmpl reduce el tronco a 16 bloques Pairformer con una sola etapa de MSA y 4 pasadas, manteniendo los tamaños de representación single (384) y pair (128) del modelo base, y añade acondicionamiento estructural para aceptar plantillas alineadas como evidencia.

El modelo deriva del Protenix original de ByteDance, entrenado sobre datos de estructuras biomoleculares; la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset para esta variante concreta. Tampoco se especifica en la información disponible si se aplicaron etapas de RLHF o DPO, algo poco habitual en modelos de predicción estructural. La innovación destacable de la familia mini, descrita en el artículo Protenix-Mini, es la combinación de arquitectura compacta, difusión de pocos pasos y un modelo de lenguaje de proteínas conmutable (las variantes Mini ESM e ISM), aunque esta variante concreta con acondicionamiento estructural no incorpora el codificador ESM2.

## Capacidades

- Predicción de estructura de todos los átomos para proteínas, ARN, ADN, moléculas pequeñas y sus complejos.
- Acondicionamiento estructural: acepta plantillas alineadas como evidencia adicional mediante el parámetro `structure_condition=` con una estructura en memoria.
- Generación de múltiples muestras de estructura por semilla, con valores de confianza asociados a cada predicción.
- Guiado químico sin entrenamiento (training-free chemical guidance) opcional mediante `ProtenixTfgGuidance`, desactivado por defecto.
- Soporte de contactos atómicos como restricciones en las variantes de constraint (no en esta variante concreta, que usa acondicionamiento estructural).
- Requiere que los átomos de entrada tengan elementos y cargas formales conocidos.
- No dispone de tool calling, capacidades de agente ni procesamiento de lenguaje natural: es un modelo científico de plegado, no un modelo conversacional.

## Casos de uso

- Predicción de estructura de complejos proteína-ligando: el modelo puede generar la estructura de todos los átomos de un complejo dado el CIF de entrada con elementos y cargas formales, útil en cribado virtual temprano donde no se dispone de estructura experimental.
- Modelado de ácidos nucleicos: permite predecir estructuras de ARN y ADN y sus complejos con proteínas, un caso habitualmente peor cubierto por herramientas especializadas solo en proteínas.
- Plegado asistido por plantilla: al aceptar acondicionamiento estructural, se puede aportar una estructura homóloga conocida para guiar la predicción en dianas con evidencia experimental parcial.
- Prototipado en hardware modesto: con 134 M de parámetros y 0,5 GB de pesos, sirve para validar pipelines de plegado en estaciones de trabajo sin GPU de datacenter antes de escalar a las variantes base o v2.
- Docencia e investigación metodológica: su tamaño reducido facilita estudiar el comportamiento del tronco Pairformer, la difusión EDM y las cabezas de confianza en entornos académicos.
- Generación de candidatos estructurales para diseño de fármacos: combinado con guiado químico, permite muestrear conformaciones alternativas y priorizar las de mayor confianza para refinamiento posterior.
- Integración en pipelines bioinformáticos: mediante la API de `ofoldx`, se puede encadenar la predicción con análisis posteriores de distogramas y métricas de confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como lDDT, RMSD, DockQ ni comparaciones cuantitativas con AlphaFold3 u otras herramientas para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 134 M de parámetros y pesos en safetensors de 0,5 GB, el peso del modelo es reducido, pero el consumo real depende del tamaño del complejo de entrada, el número de muestras y la difusión.
- GPU recomendadas: no especificadas por el autor. Por tamaño, debería caber en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 para entradas de tamaño moderado, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: probable por el número de parámetros, sin datos oficiales de VRAM pico.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (M) | Bloques Pairformer | Etapas MSA | Pasadas de tronco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Protenix-mini-tmpl (esta ficha) | 134,26 | 16 | 1 | 4 | AGPL-3.0 | Hugging Face (oteam) |
| Protenix Mini v0.5 | 134,13 | 16 | 1 | 4 | AGPL-3.0 | Hugging Face (oteam) |
| Protenix Base v1.0 | 368,58 | 48 | 4 | 10 | AGPL-3.0 | Hugging Face (oteam) |
| Protenix-v2 | 464,56 | 48 | 4 | 10 | AGPL-3.0 | Hugging Face (oteam) |
| Protenix Tiny v0.5 | 109,57 | 8 | 1 | 4 | AGPL-3.0 | Hugging Face (oteam) |

La comparación con AlphaFold3 u otras herramientas de plegado no está disponible en la información proporcionada. Dentro de la propia familia, mini-tmpl se sitúa entre Tiny y Base en coste computacional, con la particularidad de aceptar acondicionamiento estructural.

## Limitaciones y advertencias

- Implementación no oficial: la model card ha sido redactada por el equipo OFoldX, no por ByteDance; los resultados pueden diferir de los del repositorio original.
- Precisión esperada inferior a las variantes base y v2 por su arquitectura reducida (16 bloques frente a 48, una etapa de MSA frente a cuatro).
- Riesgo de estructuras incorrectas en complejos grandes o con poca señal de MSA; los valores de confianza deben interpretarse con cautela y no sustituyen la validación experimental.
- Requiere que los átomos de entrada tengan elementos y cargas formales definidos; entradas mal formateadas producen fallos o resultados inválidos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado, lo que puede ser restrictivo para integración en productos comerciales cerrados; conviene revisar con asesoría legal antes de uso en producción.
- Idiomas: no aplica, pero tampoco hay soporte de texto libre; la entrada es estructural, no lingüística.
- Sin benchmarks publicados para esta variante, por lo que no se puede afirmar su rendimiento relativo con datos objetivos.
- El ecosistema depende de la librería `ofoldx`; variantes como Mini ESM e ISM requieren además el checkpoint de ESM2, y Protenix-v2, Mini, Tiny, Mini ESM y Mini ISM requieren un repositorio local de OFoldX convertido desde el checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/protenix-mini-tmpl
- Modelo base: https://huggingface.co/oteam/protenix
- Modelo v1.0 con corte de datos posterior: https://huggingface.co/oteam/protenix-20250630
- Modelo v0.5 base: https://huggingface.co/oteam/protenix-v0.5
- Modelo v0.5 base (alias): https://huggingface.co/oteam/protenix-base
- Modelo con restricciones: https://huggingface.co/oteam/protenix-constraint
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio original de Protenix: https://github.com/bytedance/Protenix
- Artículo Protenix (AlphaFold3 reproduction): https://doi.org/10.1101/2025.01.08.631967
- Artículo Protenix-Mini: https://arxiv.org/abs/2507.11839
- Artículo Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Artículo Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Documentación de OFoldX: https://ofoldx.valtech.ai/
