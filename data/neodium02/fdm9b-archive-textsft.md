# neodium02/fdm9b-archive-textsft

## Resumen

`neodium02/fdm9b-archive-textsft` es un checkpoint publicado en Hugging Face por el usuario `neodium02`, distribuido en formato safetensors y con un tamaño de repositorio de 35,8 GB. Por el nombre del identificador se deduce que se trata de un modelo de la familia FDM de 9 mil millones de parámetros (sufijo `9b`) orientado a texto y ajustado mediante supervisión fina (sufijo `textsft`), aunque esta interpretación es una inferencia a partir de la nomenclatura y no está confirmada en la información disponible.

La ficha pública no incluye model card descriptiva: no se especifican arquitectura, longitud de contexto, datos de entrenamiento ni idiomas soportados. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, y la licencia figura como `other`, sin detalle de los términos. En el momento de la consulta el repositorio registra 0 descargas y 0 likes, lo que indica una publicación reciente y sin tracción comunitaria.

Su relevancia es limitada para evaluación técnica: al carecer de documentación y de resultados publicados, no es posible validar su rendimiento ni su idoneidad para producción sin inspeccionar directamente los archivos de pesos y la configuración del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el sufijo `9b` del identificador sugiere ~9 mil millones, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos no especificados) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la documentación disponible. El identificador sugiere un ajuste supervisado sobre datos de texto (`textsft`), pero no se detallan el dataset, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO.

Tampoco consta información sobre innovaciones técnicas (decodificación especulativa, atención lineal, arquitecturas híbridas o mezcla de expertos). El tamaño del repositorio (35,8 GB) es compatible con pesos en precisión de 16 bits para un modelo de ~9B de parámetros, pero no permite confirmar la arquitectura ni el número exacto de parámetros.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje ajustado con SFT, aunque no documentada.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.

## Casos de uso

- Evaluación interna de checkpoints experimentales: el modelo puede descargarse tras aceptar las condiciones de acceso y compararse con la línea base de la que deriva, siempre que se disponga de la configuración y el tokenizador incluidos en el repositorio.
- Generación de texto en entornos de investigación: uso en experimentos controlados de ajuste fino o evaluación de degradación tras SFT, sin exposición a usuarios finales.
- Reproducción de experimentos de la comunidad: útil para quienes sigan la serie de modelos FDM y quieran inspeccionar el efecto del ajuste `textsft` sobre el checkpoint base.
- Análisis de artefactos de entrenamiento: el repositorio safetensors permite estudiar distribuciones de pesos y detectar posibles problemas de convergencia en el ajuste.
- Pruebas de infraestructura de despliegue: carga en vLLM o llama.cpp (previa conversión) para validar pipelines de servicio con un modelo de ~9B.
- Base para ajustes posteriores: punto de partida para experimentos de alineación adicional en investigación, sujeto a los términos de la licencia `other`.
- No se recomienda su uso en aplicaciones de cara al público: la ausencia de documentación sobre sesgos, idiomas y rendimiento impide garantizar calidad y seguridad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repositorio (35,8 GB en safetensors) y el sufijo `9b`, cabría esperar del orden de 18-20 GB en FP16/BF16 y 6-10 GB en cuantizaciones de 4-8 bits, estimación no confirmada.
- GPU recomendadas: no disponible. Para un modelo de ~9B en FP16 serían necesarias GPU con al menos 24 GB de VRAM (por ejemplo, A10G, L4 de 24 GB, RTX 3090/4090); para cuantización de 4 bits podría caber en GPU consumer de 8-12 GB, sin datos verificados.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 con cuantización, no confirmado.
- Opciones de despliegue: no disponibles oficialmente; al estar en safetensors sería necesario convertirlo a GGUF para llama.cpp/Ollama, o cargarlo directamente en vLLM/TGI si la arquitectura es compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma serie ni alternativas de ~9B con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la ausencia de model card impide evaluar sesgos de género, raza, idioma o dominio.
- Riesgo de alucinación: no evaluado; sin benchmarks ni ejemplos no puede estimarse su fiabilidad factual.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto y los idiomas cubiertos por el ajuste SFT.
- Restricciones de licencia: la licencia es `other` y el acceso está restringido (gated); es imprescindible revisar los términos antes de cualquier uso comercial o redistribución.
- Caveat para producción: la falta de documentación, benchmarks y tracción comunitaria (0 descargas, 0 likes) desaconseja su uso en entornos productivos sin una evaluación exhaustiva previa.
- Fecha de creación del repositorio: 2026-12-15, según los metadatos de Hugging Face.
- Posible ambigüedad del identificador: la interpretación de `9b` y `textsft` es una inferencia, no un dato confirmado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neodium02/fdm9b-archive-textsft
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
