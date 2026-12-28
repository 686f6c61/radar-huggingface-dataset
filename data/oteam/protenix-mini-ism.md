# oteam/protenix-mini-ism

## Resumen

Protenix-mini-ism es una variante compacta del predictor de estructura biomolecular Protenix, desarrollada originalmente por el equipo AI4Science de ByteDance y reempaquetada para la librería OFoldX por el equipo OTeam. El modelo predice la estructura atomística completa de proteínas, ácidos nucleicos (ADN y ARN), moléculas pequeñas y sus complejos, reproduciendo el enfoque de AlphaFold3 con una arquitectura Pairformer condicionada por MSA y difusión de coordenadas EDM.

La variante "mini-ism" combina el tronco reducido de Protenix-Mini v0.5 (16 bloques Pairformer, 1 etapa de MSA, 4 pasadas de tronco) con un codificador ISM congelado, lo que eleva el total de parámetros a aproximadamente 2.968 millones, de los cuales la mayor parte corresponde al codificador congelado. Frente al modelo base v0.5 (368 millones de parámetros y 48 bloques), esta versión reduce drásticamente el coste computacional del tronco manteniendo la precisión gracias al codificador de secuencia congelado.

Es relevante ahora porque Protenix-Mini demuestra que es posible obtener predicciones de estructura de alta calidad con arquitecturas mucho más ligeras y difusión de pocos pasos, lo que facilita el despliegue en entornos con recursos limitados y abre la puerta a aplicaciones de cribado estructural a gran escala. La licencia AGPL-3.0 y el hecho de ser una implementación no oficial son factores clave a considerar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer condicionado por MSA con difusión de coordenadas EDM y cabezas de distograma y confianza |
| Parametros totales | 2.968.029.000 (2.968 M, incluye el codificador ISM congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estructural, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de biología estructural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería ofoldx) |

## Arquitectura y entrenamiento

Protenix-mini-ism emplea la arquitectura Pairformer de Protenix, que combina embeddings de átomos y tokens con un tronco Pairformer reciclado y condicionado por MSA, difusión de coordenadas EDM y cabezas de distograma y confianza. En esta variante mini, el tronco se reduce a 16 bloques Pairformer, 1 etapa de MSA, tamaño single de 384, tamaño pair de 128 y 4 pasadas de tronco, frente a los 48 bloques, 4 etapas de MSA y 10 pasadas del modelo base v0.5.

La innovación principal de la variante ISM es la incorporación de un codificador ISM congelado que aporta información de secuencia al tronco compacto, compensando la reducción de capacidad del Pairformer. El recuento de parámetros de 2.968 M incluye dicho codificador congelado; el tronco entrenable es mucho menor. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). La model card menciona que Protenix-Mini utiliza difusión de pocos pasos y un pLM conmutable, según el paper asociado.

## Capacidades

- Predicción de estructura atomística de proteínas, ADN, ARN, moléculas pequeñas y complejos multimoleculares.
- Modelado de complejos proteína-ligando y proteína-ácido nucleico.
- Condicionamiento por MSA para mejorar la precisión en regiones con homología.
- Difusión de coordenadas EDM con pocos pasos de muestreo (característica de Protenix-Mini).
- Cabezas de distograma y confianza para estimar la fiabilidad de la predicción.
- Codificador ISM congelado para incorporar información de secuencia.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Cribado virtual de fármacos: el modelo puede predecir la estructura de complejos proteína-ligando para priorizar candidatos antes de simulaciones de dinámica molecular, gracias a su capacidad de modelar moléculas pequeñas y complejos.
- Análisis de interacciones proteína-ARN/ADN: útil para estudiar complejos ribonucleoproteicos o factores de transcripción unidos a ADN, ya que soporta ácidos nucleicos de forma nativa.
- Predicción estructural en entornos con recursos limitados: la reducción del tronco (16 bloques frente a 48) permite ejecutar predicciones en GPU de gama media o consumer, facilitando su uso en laboratorios sin clústeres dedicados.
- Anotación funcional de proteínas: a partir de la estructura predicha se pueden inferir sitios activos, dominios y posibles funciones, integrando el modelo en pipelines de genómica estructural.
- Validación de modelos experimentales: comparar estructuras predichas con estructuras de crio-EM o cristalografía para detectar regiones mal resueltas o conformaciones alternativas.
- Diseño de proteínas y biomoléculas: el modelo puede servir como evaluador estructural en bucles de diseño generativo, comprobando la plausibilidad de candidatos generados.
- Docencia e investigación exploratoria: su menor coste computacional lo hace adecuado para experimentos formativos y pruebas de concepto en biología estructural computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como TM-score, lDDT, RMSD ni comparaciones cuantitativas con AlphaFold3 u otros predictores para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.968 M de parámetros en precisión completa (fp32) se requerirían aproximadamente 12 GB solo para pesos, más memoria para activaciones y el proceso de difusión. En fp16/bf16 el peso ronda los 6 GB.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría esperar buen funcionamiento en GPU con 16-24 GB (RTX 4090, A10, L4) y holgadamente en A100/H100.
- Cabe en GPU consumer: probablemente sí en GPUs con 16 GB o más en fp16, aunque no hay confirmación oficial en la información proporcionada.
- Opciones de despliegue: la librería ofoldx (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Bloques Pairformer | Contexto / MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Protenix-mini-ism (este) | 2.968 (con ISM congelado) | 16 | 1 etapa MSA | AGPL-3.0 | Hugging Face (oteam) |
| Protenix-mini | 134 | 16 | 1 etapa MSA | AGPL-3.0 | Hugging Face (oteam) |
| Protenix-mini-esm | 2.968 (con ESM2 congelado) | 16 | 1 etapa MSA | AGPL-3.0 | Hugging Face (oteam) |
| Protenix base v0.5 | 368 | 48 | 4 etapas MSA | AGPL-3.0 | Hugging Face (oteam) |
| Protenix-v2 | 464 | 48 | 4 etapas MSA | Propietaria (pesos no abiertos) | No redistribuido por OFoldX |

La diferencia clave entre mini-ism y mini-esm es el codificador congelado empleado (ISM frente a ESM2), con el mismo tamaño total. Frente al modelo base, mini-ism reduce el tronco a un tercio de bloques y una cuarta parte de etapas MSA, a cambio de incorporar el codificador congelado.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que se trata de una implementación no oficial de Protenix y que el equipo original no escribió la ficha; la reproducibilidad y el soporte pueden diferir del repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en productos propietarios requiere revisión legal cuidadosa.
- Riesgo de predicciones erróneas: como todo predictor estructural, puede producir conformaciones incorrectas en regiones flexibles, complejos grandes o secuencias sin homología suficiente en el MSA.
- Dependencia del MSA: el rendimiento puede degradarse en organismos con poca representación en bases de datos o en secuencias huérfanas.
- Codificador congelado: el ISM no se ajusta durante el entrenamiento, lo que limita la adaptación a dominios muy alejados de su distribución de entrenamiento.
- Sin datos de benchmarks públicos para esta variante concreta, por lo que no se puede garantizar su precisión frente a alternativas.
- No es un modelo de lenguaje: no debe emplearse para tareas de texto, código o diálogo.
- Los pesos de Protenix-v2 son propietarios y no se redistribuyen; no confundir esta variante con v2.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/protenix-mini-ism
- Repositorio OFoldX (código del modelo): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial de Protenix: https://github.com/bytedance/Protenix
- Paper Protenix (AlphaFold3 reproduction): https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Variante mini: https://huggingface.co/oteam/protenix-mini
- Variante mini-esm: https://huggingface.co/oteam/protenix-mini-esm
- Variante base: https://huggingface.co/oteam/protenix
- Variante tiny: https://huggingface.co/oteam/protenix-tiny
