# oteam/oinvfold-rna

## Resumen

OInvFold RNA (oteam/oinvfold-rna) es un modelo de "inverse folding" de polímeros especializado en el diseño de secuencias de ARN a partir de coordenadas tridimensionales fijas. Forma parte de la familia OInvFold, desarrollada por el equipo Valhalla y publicada por OTeam, que incluye variantes para proteínas, ADN, ARN y ligandos. El modelo resuelve el problema inverso al plegamiento: dado un esqueleto estructural, predice la identidad de los residuos que lo componen. Es relevante para el diseño computacional de moléculas de ARN con aplicaciones en terapias, sensores y nanomateriales.

Técnicamente es un modelo de grafos geométricos con paso de mensajes, de tan solo 8,39 millones de parámetros (8.374 M según la model card para la variante de polímero), con tamaño oculto de 128, 12 bloques de encoder, 4 cabezas de atención y 32 átomos virtuales. La decodificación de secuencia es autorregresiva condicionada por geometría. Se distribuye como pesos safetensors dentro de la librería `ofoldx` y bajo licencia AGPL-3.0.

El modelo se describe en el artículo "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304) de Odin Zhang et al. Su reducido tamaño lo hace extremadamente ligero en cómputo, aunque su dominio de aplicación es muy específico: el diseño de secuencias de ácidos nucleicos, no la generación de texto ni tareas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de grafos geométricos con paso de mensajes (geometric graph model); decodificación autorregresiva condicionada por geometría |
| Parametros totales | 8.390.209 (8,39 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre grafos moleculares) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamaño oculto | 128 |
| Bloques de encoder | 12 |
| Cabezas de atención | 4 |
| Átomos virtuales | 32 |
| Clases de salida liberadas | 25 (variante polímero) |
| Librería | ofoldx |

## Arquitectura y entrenamiento

OInvFold emplea un modelo de grafos geométricos con paso de mensajes sobre las coordenadas atómicas de la estructura de entrada. Para polímeros (proteínas, ADN y ARN) utiliza decodificación autorregresiva de secuencia condicionada por la geometría, mientras que para ligandos realiza predicción paralela de tipos de átomo. La variante de polímero comparte la misma configuración: tamaño oculto de 128, 12 bloques de encoder, 4 cabezas de atención y 32 átomos virtuales, con 8,374 M de parámetros y 25 clases de salida.

El entrenamiento se describe de forma agregada en el artículo ODesign, que menciona estructuras experimentales del PDB y estructuras predichas usadas para el marco ODesign. La model card indica explícitamente que el artículo no especifica por separado los conjuntos de datos empleados para entrenar OInvFold, ni reporta un calendario de entrenamiento independiente para este modelo. No se detalla si hubo RLHF, DPO u otras fases de ajuste. La decodificación admite modo greedy y modo beam (por ejemplo, `num_beams=4`), devolviendo candidatos con sus log-probabilidades totales y medias.

## Capacidades

- Diseño de secuencias de ARN (inverse folding) a partir de coordenadas tridimensionales fijas del esqueleto.
- Decodificación autorregresiva condicionada por geometría, con soporte de búsqueda greedy y beam search.
- Generación de múltiples candidatos de secuencia con puntuaciones de log-probabilidad para su ranking.
- Integración en la familia OInvFold junto a variantes de proteína, ADN y ligando bajo la misma librería `ofoldx`.
- Lectura de estructuras en formato mmCIF mediante `ofoldx.io.read_structure`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo biológico especializado, no un modelo de lenguaje.

## Casos de uso

- Diseño de ARN terapéutico: dado el esqueleto tridimensional de un ARN diana, el modelo propone secuencias compatibles con esa geometría, útil para diseñar aptámeros o ARN de interferencia con estructura controlada.
- Ingeniería de ribozimas y ARN catalítico: partiendo de una estructura catalítica conocida, se generan secuencias candidatas que preservan el plegamiento y pueden evaluarse experimentalmente.
- Diseño de sensores de ARN (aptámeros y riboswitches): el modelo permite explorar el espacio de secuencias compatibles con un bolsillo de unión estructuralmente definido.
- Nanotecnología de ARN: diseño de motivos estructurales repetidos y andamios de ARN para ensamblajes moleculares, aprovechando la decodificación por beam para obtener varias soluciones rankeadas.
- Rediseño de secuencias conservando estructura: sustitución de secuencias en estructuras de ARN experimentales del PDB para estudios de estabilidad o evasión inmunitaria.
- Flujos de diseño generativo combinados: integración en pipelines junto a modelos de predicción de estructura (tipo AlphaFold) para ciclos de diseño-predicción-validación, dado el reducido coste computacional del modelo (8,39 M de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y la información proporcionada no incluyen métricas cuantitativas (por ejemplo, tasa de recuperación de secuencia, perplexidad o comparaciones con otros métodos de inverse folding de ARN).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,39 M de parámetros, los pesos en fp32 ocupan aproximadamente 33 MB, por lo que cualquier GPU con más de 1 GB de VRAM es suficiente.
- GPU recomendadas: no requiere GPU de datacenter; funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) sin problemas.
- Cabe holgadamente en GPU consumer: sí, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: la librería oficial `ofoldx` (pip install ofoldx); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un coste computacional muy reducido, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oinvfold-rna (este modelo) | 8,39 M | Inverse folding de ARN | No aplica (grafos) | AGPL-3.0 | Hugging Face, librería ofoldx |
| oinvfold-protein | 8,374 M | Inverse folding de proteínas | No aplica (grafos) | AGPL-3.0 | Hugging Face, librería ofoldx |
| oinvfold-dna | No disponible | Inverse folding de ADN | No aplica (grafos) | AGPL-3.0 | Hugging Face, librería ofoldx |
| oinvfold-ligand | 6,429 M | Asignación de elementos de ligandos | No aplica (grafos) | AGPL-3.0 | Hugging Face, librería ofoldx |

No se dispone en la información proporcionada de comparaciones con otros métodos externos de inverse folding de ARN (por ejemplo, herramientas especializadas de diseño de ácidos nucleicos); por tanto, la comparativa se limita a las variantes de la propia familia OInvFold.

## Limitaciones y advertencias

- Modelo altamente especializado: solo diseña secuencias de ARN a partir de coordenadas; no realiza generación de texto, razonamiento ni tareas generales.
- La model card no detalla los datos de entrenamiento específicos de OInvFold ni su calendario de entrenamiento, lo que dificulta evaluar coberturas y sesgos del conjunto de datos.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas es desconocido.
- Riesgo de alucinación estructural: las secuencias generadas son propuestas computacionales que requieren validación experimental (predicción de estructura y ensayos de laboratorio).
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial o la integración en servicios en red puede requerir la liberación del código derivado. Revisar los términos antes de producción.
- Dependencia de la librería `ofoldx` y del ecosistema OFoldX; la interoperabilidad con otras herramientas no está documentada.
- El modelo está pensado para investigación en biología computacional; no debe usarse como sustituto de validación experimental en aplicaciones clínicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/oinvfold-rna
- Variante proteína: https://huggingface.co/oteam/oinvfold-protein
- Variante ADN: https://huggingface.co/oteam/oinvfold-dna
- Variante ligando: https://huggingface.co/oteam/oinvfold-ligand
- Artículo (arXiv): https://arxiv.org/abs/2510.22304
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/oinvfold
- Repositorio original ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Librería ofoldx: https://ofoldx.valtech.ai/
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias y contacto: https://github.com/OTeam-AI4S/OFoldX/issues
