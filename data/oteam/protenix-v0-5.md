# oteam/protenix-v0.5

## Resumen

Protenix-v0.5 es un modelo preentrenado para la predicción de estructura biomolecular a nivel de todos los átomos (all-atom), capaz de modelar proteínas, ácidos nucleicos (ARN y ADN), moléculas pequeñas y sus complejos. Se trata de la versión base v0.5 de Protenix, en concreto la variante publicada en el Hub por el equipo OFoldX bajo el identificador `oteam/protenix-v0.5`, y es una implementación no oficial del modelo Protenix descrito por ByteDance AML AI4Science Team.

El modelo combina embeddings de átomos y tokens con un tronco Pairformer con reciclado condicionado por MSA, difusión de coordenadas EDM y cabezas de distograma y confianza, reproduciendo de forma comprehensiva la arquitectura de AlphaFold3. Cuenta con aproximadamente 368 millones de parámetros y una arquitectura de 48 bloques Pairformer con 4 etapas de MSA y 10 pasadas de tronco.

Es relevante ahora porque Protenix representa uno de los intentos más completos de reproducción abierta de AlphaFold3, y esta variante v0.5 actúa como modelo base sobre el que se construyen otras variantes del ecosistema OFoldX (constraint, mini, tiny, con encoders pLM congelados, etc.), lo que facilita experimentación y despliegue en distintos regímenes de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco condicionado por MSA, difusión de coordenadas EDM y cabezas de distograma/confianza (reproducción all-atom de AlphaFold3) |
| Parametros totales | 368,17 millones (368.174.515 segun metadatos del Hub; 368.153 M en la tabla del autor) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de predicción estructural; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other |
| Tamano del repositorio | 1,5 GB |
| Bloques Pairformer | 48 |
| Etapas MSA | 4 |
| Single size | 384 |
| Pair size | 128 |
| Pasadas de tronco | 10 |
| FLOPs (forward simple) | 2,615 G |
| MACs (forward simple) | 1,304 G |

## Arquitectura y entrenamiento

Protenix-v0.5 emplea una arquitectura inspirada directamente en AlphaFold3: embeddings de átomos y tokens que alimentan un tronco Pairformer con reciclado (recycling) condicionado por alineamiento múltiple de secuencias (MSA), seguido de un módulo de difusión de coordenadas basado en EDM (Equilibrium Diffusion Model) y cabezas de predicción de distograma y de confianza. La variante base v0.5 tiene 48 bloques Pairformer, 4 etapas de MSA, tamaño de representación single de 384 y pair de 128, con 10 pasadas de tronco.

El modelo está diseñado para predecir estructuras all-atom de proteínas, ARN, ADN y moléculas pequeñas, así como complejos entre ellos. Las variantes v1.0 y Protenix-v2 añaden soporte para plantillas estructurales alineadas; la versión v0.5 aquí descrita es el modelo base sin esas extensiones. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO, ya que esa información no está incluida en la documentación proporcionada.

## Capacidades

- Predicción de estructura biomolecular all-atom de proteínas.
- Predicción de estructura de ácidos nucleicos (ARN y ADN).
- Modelado de moléculas pequeñas y ligandos.
- Predicción de complejos entre proteínas, ácidos nucleicos y moléculas pequeñas.
- Predicción de distogramas y mapas de confianza asociados a la estructura.
- Generación de coordenadas mediante difusión (EDM).
- Reciclado iterativo con condicionamiento por MSA.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento conversacional.
- No dispone de capacidades multilingües ni de visión o audio más allá de la representación estructural.

## Casos de uso

- Diseño y validación de fármacos basados en estructura: el modelo puede predecir el modo de unión de moléculas pequeñas a proteínas diana, lo que resulta útil para priorizar candidatos antes de ensayos experimentales, gracias a su capacidad de modelado all-atom de complejos proteína-ligando.
- Análisis de interacciones proteína-ácido nucleico: modelar complejos entre proteínas y ADN o ARN permite estudiar factores de transcripción y maquinaria de procesamiento de ARN sin necesidad de obtener estructuras por criomicroscopía.
- Análisis estructural de complejos multiproteicos: permite predecir la estructura de complejos heteroméricos y homoméricos, útil en biología estructural computacional y diseño de interfases.
- Análisis de mutaciones estructurales: comparando la predicción de una proteína nativa con la de su variante mutante, se puede evaluar el impacto estructural de variantes genéticas.
- Plataforma de referencia para experimentación con variantes OFoldX: este modelo base v0.5 sirve como punto de partida para comparar frente a otras variantes del ecosistema (mini, tiny, constraint, con pLM congelado) en la evaluación de precisión y eficiencia computacional.
- Integración en pipelines de biología estructural computacional: mediante la librería `ofoldx` se puede invocar el modelo programáticamente para procesar lotes de secuencias y obtener predicciones estructurales y métricas de confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta medidas de complejidad (FLOPs, MACs y número de parámetros) para el modelo base v0.5: 2,615 G de FLOPs, 1,304 G de MACs y 368,153 M de parámetros en una forward simple sobre una entrada sintética pequeña.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica de forma explícita en la documentación; el repositorio ocupa 1,5 GB en safetensors y el modelo tiene ~368 M de parámetros, por lo que el peso en precisión completa es de aproximadamente 1,5 GB, más la memoria intermedia para tronco Pairformer, MSA y etapas de difusión.
- GPU recomendadas: no disponible en la información proporcionada. Dado el tamaño del modelo y las 10 pasadas de tronco con 48 bloques Pairformer, es previsible que se beneficie de GPU con memoria amplia, aunque no hay datos concretos de recomendación.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: a través de la librería `ofoldx` (repositorio GitHub del proyecto OFoldX). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo biológico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Protenix-v0.5 (este) | 368 | no aplica | no disponible | AGPL-3.0 | Hub `oteam/protenix-v0.5` |
| Protenix-v0.5 mini | 134 | no aplica | no disponible | AGPL-3.0 | Hub `oteam/protenix-mini` |
| Protenix-v0.5 tiny | 109 | no aplica | no disponible | AGPL-3.0 | Hub `oteam/protenix-tiny` |
| Protenix-v0.5 constraint | 368 | no aplica | no disponible | AGPL-3.0 | Hub `oteam/protenix-constraint` |
| Protenix-v2 | 464 | no aplica | no disponible | propietaria | requiere obtención de pesos al titular |

Comparativa limitada a variantes del mismo ecosistema OFoldX porque la información proporcionada no incluye datos sobre modelos externos como AlphaFold3 o Chai-1.

## Limitaciones y advertencias

- Reproducción no oficial: el equipo que publicó Protenix (ByteDance) no redactó la model card; se trata de una implementación no oficial del modelo original.
- Licencia AGPL-3.0: impone obligaciones copyleft. Para uso comercial o distribución de servicios derivados, es necesario revisar detenidamente las condiciones de la AGPL-3.0.
- Sesgos conocidos: no disponibles en la documentación proporcionada.
- Riesgo de alucinación estructural: como todo modelo de predicción, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones desordenadas o complejos difíciles; se recomienda usar las cabezas de confianza como soporte para filtrar predicciones.
- No es un modelo de lenguaje: no soporta tareas de texto, tool calling ni agentes.
- No incluye soporte de plantillas estructurales (eso corresponde a variantes v1.0 y Protenix-v2).
- La variante Protenix-v2 tiene pesos propietarios y no está incluida con licencia abierta; no debe confundirse con este modelo v0.5.
- La variante v0.5 base no incluye condicionamiento por restricciones (eso es `protenix-constraint`).
- Depende de la librería `ofoldx` para su ejecución; no es un formato estándar de transformers.
- No se especifican idiomas ni capacidades lingüísticas porque no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/protenix-v0.5
- Variante por defecto v1.0: https://huggingface.co/oteam/protenix
- Variante v1.0 con fecha de corte posterior: https://huggingface.co/oteam/protenix-20250630
- Base alias: https://huggingface.co/oteam/protenix-base
- Variante con constraint conditioning: https://huggingface.co/oteam/protenix-constraint
- Variante mini: https://huggingface.co/oteam/protenix-mini
- Variante tiny: https://huggingface.co/oteam/protenix-tiny
- Variante mini con ESM2 congelado: https://huggingface.co/oteam/protenix-mini-esm
- Variante mini con ISM: https://huggingface.co/oteam/protenix-mini-ism
- Variante mini con structure conditioning: https://huggingface.co/oteam/protenix-mini-tmpl
- Código: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio original oficial: https://github.com/bytedance/Protenix
- Paper Protenix original: https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
