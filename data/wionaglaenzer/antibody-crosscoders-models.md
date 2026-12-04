# WionaGlaenzer/antibody-crosscoders-models

## Resumen

Los antibody-crosscoders-models son un conjunto de crosscoders (una variante de autoencoders dispersos que permite comparar representaciones internas entre varios modelos simultáneamente) entrenados para analizar cómo cambian las representaciones internas de modelos de lenguaje de proteinas antes y después de un ajuste fino sobre secuencias de anticuerpos. El artefacto lo publica la usuaria WionaGlaenzer en Hugging Face y está asociado a un paper disponible en OpenReview, lo que lo vincula a un trabajo de interpretabilidad mecanística aplicada a biología computacional.

No se trata de un modelo generativo de propósito general, sino de pesos de crosscoder que actúan como herramientas de análisis: permiten descomponer y comparar las activaciones de modelos como IgBert e IgBert-unpaired en distintas capas. La nomenclatura de los ficheros codifica el número de modelos comparados (cc para tres modelos, cc2 para dos), el régimen de datos (paired, unpaired, mixed), el tamaño del dataset de entrenamiento (small, scale) y la semilla (s0, s1, s2).

La relevancia actual reside en que ofrece un método reproducible para auditar el efecto del ajuste fino en modelos de proteinas, un área donde la interpretabilidad está mucho menos desarrollada que en los LLM de texto. El repositorio ocupa 18 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoders (autoencoders dispersos multi-modelo) sobre activaciones de modelos de proteinas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo de proteinas subyacente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada: secuencias de proteinas/anticuerpos) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 18 GB; probablemente safetensors o PyTorch) |

## Arquitectura y entrenamiento

La técnica empleada son crosscoders, una extensión de los sparse autoencoders (SAE) diseñada para aprender un diccionario latente compartido entre las activaciones de varios modelos. En este caso se entrenan variantes que comparan tres modelos (cc) o dos modelos, concretamente IgBert e IgBert-unpaired (cc2), sobre las mismas secuencias de anticuerpos. El objetivo es identificar qué características latentes son compartidas y cuáles divergen tras el ajuste fino.

El entrenamiento se realizó sobre el dataset WionaGlaenzer/antibody-crosscoders-data, con distintos regímenes (paired, unpaired, mixed) y dos escalas de datos (small y scale). Se publican tres semillas por configuración (s0, s1, s2) para evaluar estabilidad, y la variante velayer permite probar distintas capas del modelo de entrada (L4, L12, L20, L28). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo técnicas de regularización adicionales más allá de las propias del crosscoder.

## Capacidades

- Análisis de representaciones internas de modelos de proteinas antes y después de ajuste fino.
- Comparación multi-modelo de características latentes (hasta tres modelos simultáneamente).
- Identificación de features compartidas y específicas entre modelos emparejados y no emparejados.
- Evaluación de estabilidad de las features mediante múltiples semillas.
- Exploración por capas (capas 4, 12, 20 y 28) para localizar dónde se produce la divergencia representacional.
- No es un modelo generativo: no produce texto, código ni predicciones directas sobre secuencias.
- No soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Interpretabilidad de modelos de proteinas: usar los crosscoders para descomponer las activaciones de IgBert y aislar qué features codifican propiedades de anticuerpos, comparando el modelo base con la versión ajustada.
- Auditoría de ajuste fino: analizar qué representaciones cambian tras el fine-tuning sobre anticuerpos y cuáles se preservan, útil para detectar olvido catastrófico o sesgos introducidos.
- Comparación de regímenes de datos: contrastar los crosscoders entrenados con datos paired, unpaired y mixed para determinar qué régimen produce representaciones más alineadas entre modelos.
- Estudio de robustez: emplear las tres semillas (s0, s1, s2) para cuantificar la variabilidad de las features aprendidas y filtrar las que no son estables.
- Localización por capas: usar la variante velayer con L4, L12, L20 y L28 para identificar en qué profundidad del transformer se concentran las diferencias inducidas por el ajuste fino.
- Investigación en biología computacional: base para trabajos que busquen transferir técnicas de interpretabilidad de LLM al dominio de proteinas, con un pipeline reproducible y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de los crosscoders y de los modelos de proteinas subyacentes (IgBert e IgBert-unpaired), que deben cargarse para extraer activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por el volumen del repositorio (18 GB) y la necesidad de cargar varios modelos, se requiere al menos una GPU con memoria suficiente para el modelo de proteinas y el crosscoder.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsible es mediante PyTorch y scripts de análisis propios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antibody-crosscoders-models | Crosscoders de interpretabilidad | no disponible | no disponible | MIT | Hugging Face |
| Sparse autoencoders estándar (p. ej. SAELens) | SAE de una sola dirección | no disponible | no aplica | variable | GitHub |
| Modelos de proteinas (IgBert, ESM-2) | PLM generativos/representacionales | variable | variable | variable | Hugging Face |

No se dispone de una comparativa cuantitativa con alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para predecir estructuras, generar secuencias ni tareas de NLP estándar.
- Los pesos dependen de los modelos de proteinas concretos (IgBert, IgBert-unpaired) y de sus versiones; cambios en esos modelos invalidan el análisis.
- Solo se han validado sobre secuencias de anticuerpos; la generalización a otras familias de proteinas no está documentada.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre su composición demográfica o biológica.
- Riesgo de interpretación errónea: las features de un crosscoder no son necesariamente causalmente relevantes; requieren validación adicional.
- La licencia MIT permite uso comercial, pero el repo no incluye garantías ni soporte.
- El tamaño de 18 GB y la ausencia de documentación de despliegue complican su integración en producción.
- No se han publicado métricas de rendimiento que permitan comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/WionaGlaenzer/antibody-crosscoders-models
- Dataset: https://huggingface.co/datasets/WionaGlaenzer/antibody-crosscoders-data
- Paper (OpenReview): https://openreview.net/forum?id=BwUX3MoiAg
