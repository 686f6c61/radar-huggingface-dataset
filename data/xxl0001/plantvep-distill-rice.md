# xxl0001/PlantVEP-Distill-Rice

## Resumen

PlantVEP-Distill-Rice es un modelo de lenguaje de ADN especializado en el genoma de referencia del arroz (Oryza sativa, IRGSP-1.0), desarrollado por el usuario xxl0001. Se trata de un backbone PlantCaduceus-l28 inicializado a partir de PlantVEP-Distill-Ath y destilado sobre el genoma de referencia del arroz mediante el framework PlantVEP-Distill, a partir de un ensamblaje de modelos fundacionales de genómica vegetal.

El modelo no es un LLM de texto: es un modelo de lenguaje genómico con pipeline `fill-mask` que puntúa ventanas de referencia de 512 pb sin enmascarar en una sola pasada. Su salida clave es el log-likelihood ratio por posición, LLR = logP(alt) - logP(ref), que actúa como puntuación de efecto de variante (a menor valor, mayor efecto disruptivo). Resulta relevante para la predicción de efectos de variantes en genómica vegetal aplicada al cultivo del arroz, sin necesidad de ejecutar múltiples inferencias por variante.

Cuenta con 112.107.264 parámetros en FP32, arquitectura Caduceus con compartición de parámetros entre hebra directa y reverso-complementaria, licencia Apache 2.0 y un tamaño de repositorio de 0,4 GB. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus (PlantCaduceus-l28) con comparticion de parametros reverse-complement (RCPS) |
| Parametros totales | 112.107.264 (FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pb (ventanas de referencia sin enmascarar) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No aplica (secuencias de ADN, vocabulario de bases a/c/g/t) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, FP32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Caduceus, un transformer con compartición de parámetros entre la hebra directa y su reverso-complementario (RCPS, reverse-complement parameter sharing), implementada en `modeling_caduceus.py` y `modeling_rcps.py`. El backbone es PlantCaduceus-l28, con tokenizador de vocabulario de base única (a/c/g/t) y tokens especiales.

El entrenamiento sigue un esquema de destilación: se parte de PlantVEP-Distill-Ath (modelo base declarado en los metadatos) y se destila sobre el genoma de referencia del arroz a partir de un ensamblaje (ensemble) de modelos fundacionales de genómica vegetal, usando el framework PlantVEP-Distill. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la puntuación de efectos de variante en una sola pasada forward mediante LLR por posición, aprovechando la compartición RCPS para coherencia entre hebras.

## Capacidades

- Puntuación de ventanas de ADN de 512 pb sin enmascarar en una sola pasada forward.
- Cálculo de log-likelihood ratio por posición (LLR = logP(alt) - logP(ref)) como puntuación de efecto de variante.
- Modelado de lenguaje genómico enmascarado (pipeline `fill-mask`) sobre vocabulario de bases a/c/g/t.
- Compartición de parámetros reverse-complement para consistencia entre hebra directa y reverso-complementaria.
- Especialización en el genoma de referencia del arroz (Oryza sativa, IRGSP-1.0).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo de texto.

## Casos de uso

- Priorización de variantes en genómica del arroz: dado un conjunto de variantes (SNV), el modelo puntúa cada ventana de 512 pb y produce el LLR por posición para ordenar variantes por potencial efecto disruptivo, lo que permite filtrar candidatos antes de validación experimental.
- Análisis de regiones codificantes y no codificantes: al puntuar ventanas de referencia sin enmascarar, se pueden comparar puntuaciones entre regiones para detectar zonas con mayor sensibilidad a mutaciones.
- Integración en pipelines de mejora vegetal asistida por genómica: el LLR sirve como característica adicional en modelos de predicción de fenotipos o de impacto agronómico de variantes.
- Evaluación de variantes en estudios de asociación (GWAS): el modelo aporta una puntuación funcional in silico que complementa la significación estadística de los SNPs identificados.
- Filtrado previo en experimentos de edición génica: antes de diseñar ediciones CRISPR, el LLR permite estimar qué posiciones son más sensibles y priorizar objetivos.
- Investigación en modelos fundacionales de genómica vegetal: el modelo sirve como base para fine-tuning en tareas específicas del arroz (clasificación de elementos reguladores, predicción de splicing, etc.) gracias a la licencia Apache 2.0 y a los scripts de arquitectura incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (112,1 M de parámetros × 4 bytes), más memoria de activaciones y contexto; el repositorio ocupa 0,4 GB.
- GPU recomendadas: el autor indica que el modelo se ha probado en una NVIDIA RTX 4090; por tamaño, cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado con Python 3.8, PyTorch 2.2.x, Transformers 4.38.x y Mamba-SSM 1.2.x). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantVEP-Distill-Rice | 112,1 M | 512 pb | Variant effect / fill-mask en arroz | Apache 2.0 | Hugging Face (0 descargas) |
| PlantVEP-Distill-Ath | No disponible | No disponible | Variant effect en Arabidopsis (modelo base) | No disponible | Hugging Face (referenciado como base) |
| PlantCaduceus-l28 | No disponible | No disponible | Modelo fundacional de ADN vegetal (backbone) | No disponible | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización exclusiva en el genoma de referencia del arroz (IRGSP-1.0); su uso fuera de Oryza sativa no está validado.
- El contexto está limitado a ventanas de 512 pb, lo que impide modelar dependencias de largo alcance.
- No se han publicado benchmarks ni métricas de validación, por lo que el rendimiento real en tareas de predicción de efectos de variante no está cuantificado.
- Riesgo de alucinación no aplica en el sentido de texto, pero las puntuaciones LLR son estimaciones probabilísticas y no sustituyen validación experimental.
- El modelo requiere `trust_remote_code=True` y código personalizado (`configuration_caduceus.py`, `modeling_caduceus.py`, `modeling_rcps.py`), lo que implica revisar el código antes de ejecutarlo en producción.
- Dependencia de Mamba-SSM 1.2.x y versiones concretas de PyTorch/Transformers; puede requerir ajustes en entornos más recientes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo tiene 0 descargas y 0 likes, sin evidencia de uso en producción.
- No se documentan sesgos conocidos ni limitaciones idiomáticas (no aplica a texto).

## Enlaces

- Hugging Face: https://huggingface.co/xxl0001/PlantVEP-Distill-Rice
- Modelo base: https://huggingface.co/xxl0001/PlantVEP-Distill-Ath
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
