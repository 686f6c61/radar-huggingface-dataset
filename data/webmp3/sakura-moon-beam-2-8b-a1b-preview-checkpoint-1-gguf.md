# webmp3/Sakura-Moon-Beam-2-8B-A1B-Preview-Checkpoint-1-GGUF

## Resumen

Sakura-Moon-Beam-2-8B-A1B-Preview-Checkpoint-1-GGUF es una cuantización comunitaria en formato GGUF del modelo Moon-Beam-2-8B-A1B-Research-Preview, desarrollado por el autor tablinum. La cuantización la firma webmp3 de forma independiente y no constituye un lanzamiento oficial del autor original. El modelo emplea la arquitectura `bailingmoe3`, una variante de mezcla de expertos (MoE), con 7.893.392.800 parámetros totales y, según la nomenclatura "A1B", aproximadamente 1.000 millones de parámetros activos por token.

El interés de esta publicación reside en que ofrece el modelo en cuatro cuantizaciones listas para usar con llama.cpp, LM Studio y Ollama, partiendo de un GGUF BF16 de 15,8 GB y reduciéndolo hasta 3,0 GB en Q2_K. Está pensado para desarrolladores que quieran ejecutar un modelo MoE de tamaño medio en hardware de consumo sin necesidad de convertir pesos ni de disponer de GPUs de datacenter.

La licencia es MIT y los idiomas declarados son inglés y chino. El repositorio ocupa 17,3 GB y acumula 2.852 descargas en el momento de la consulta. No se han publicado resultados de benchmarks ni métricas de perplejidad en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (mezcla de expertos, MoE) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | aproximadamente 1.000 millones (según nomenclatura A1B; no confirmado en la model card) |
| Longitud de contexto | no disponible (el ejemplo de `llama-server` usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `bailingmoe3`, una variante de transformer con mezcla de expertos. Los pesos se distribuyen en 7.893 millones de parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A1B sugiere unos 1.000 millones activos), lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Esta publicación concreta no entrena ningún modelo: realiza una recuantización de un GGUF BF16 existente (`Moon-Beam-2-8B-A1B-PC1-BF16.gguf`, 15,8 GB) mediante las herramientas estándar de llama.cpp. Las cuantizaciones se generaron con una importance matrix calculada con `llama-imatrix` a partir de un texto de calibración fijo de 6.144 bytes (inglés, alemán y chino, código y formatos de datos, dominio público, 11 fragmentos de 128 tokens) y aplicada con `llama-quantize --imatrix`. El autor indica que el texto de calibración es corto y que no se reclama ninguna mejora de calidad sin benchmark que la respalde. La desviación respecto al BF16 original no se midió en esta ejecución.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de propósito general heredado del modelo base de investigación.
- Ejecución local mediante llama.cpp, LM Studio y Ollama con soporte para la arquitectura `bailingmoe3`.
- Servidor compatible con la API de OpenAI a través de `llama-server` (endpoint `/v1`).
- Inferencia eficiente gracias al esquema MoE con aproximadamente 1.000 millones de parámetros activos.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantización Q4_K_M (4,8 GB) el modelo cabe en GPUs de consumo y permite iterar sobre prompts y flujos multi-turno sin coste de API.
- Despliegue de un endpoint compatible con OpenAI en una estación de trabajo: `llama-server` expone `/v1`, de modo que herramientas que ya consumen la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de código.
- Evaluación comparativa de cuantizaciones: el repositorio publica cuatro niveles (Q2_K a Q5_K_M) con hashes SHA-256, lo que facilita medir el impacto de la compresión en la calidad para un caso concreto.
- Procesamiento de texto bilingüe inglés-chino: útil para pipelines de traducción, resumen o clasificación en entornos donde no se quiere enviar datos a servicios externos.
- Integración en LM Studio u Ollama para pruebas de usabilidad por parte de equipos no técnicos, descargando un único archivo desde el catálogo.
- Entornos con memoria limitada: la variante Q2_K (3,0 GB) permite cargar el modelo en equipos con poca VRAM o incluso en CPU, a costa de una pérdida de calidad no cuantificada.
- Base para ajuste fino o experimentación sobre arquitecturas MoE: al ser un checkpoint de investigación con licencia MIT, se puede usar como punto de partida en proyectos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ningún resultado de benchmark de código, perplejidad ni puntuación de calidad, y que la desviación respecto al BF16 original no se midió. La verificación realizada se limita a comprobar que la estructura GGUF es válida y que cada archivo genera texto correctamente con llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar caché KV): Q2_K 3,0 GB; Q3_K_M 3,8 GB; Q4_K_M 4,8 GB; Q5_K_M 5,6 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado (RTX 3060, RTX 4060 Ti, RTX 4070). Para Q5_K_M se recomienda 8 GB o más. No se requiere A100 ni H100 para estos tamaños.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones publicadas; Q2_K y Q3_K_M incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio y Ollama. Se requiere una versión cuyo llama.cpp incluya soporte para la arquitectura `bailingmoe3`.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 1.000 millones de parámetros activos, se espera un throughput superior al de un modelo denso de 8B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Sakura-Moon-Beam-2-8B-A1B (esta ficha) | 7,89 B | ~1 B (MoE) | no disponible | MIT | GGUF |
| Moon-Beam-2-8B-A1B-Research-Preview (base) | 7,89 B | ~1 B (MoE) | no disponible | MIT | safetensors / GGUF BF16 |
| Modelos densos de ~8B (referencia genérica) | ~8 B | 8 B | variable | variable | safetensors / GGUF |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Es una cuantización comunitaria no oficial: el autor original del modelo no la respalda ni la ha validado.
- No se ha medido la degradación de calidad respecto al BF16 original; las cuantizaciones Q2_K y Q3_K_M pueden introducir pérdidas notables en tareas sensibles.
- El texto de calibración de la imatrix es muy corto (6.144 bytes, 11 fragmentos de 128 tokens), por lo que la matriz de importancia puede no representar bien dominios especializados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- No se documentan sesgos conocidos, pero al ser un modelo de investigación sin ficha de evaluación de sesgos, deben asumirse los habituales en modelos entrenados con datos web.
- La licencia MIT permite uso comercial, pero el autor de la cuantización no ofrece garantías y remite a la licencia y atribución de los autores originales.
- Requiere una build de llama.cpp con soporte para `bailingmoe3`; versiones antiguas fallarán al cargar el archivo.
- El soporte en LM Studio y Ollama no ha sido probado por el autor de la cuantización.
- Es un checkpoint de investigación ("Preview", "Checkpoint-1"), no una versión final estable.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/webmp3/Sakura-Moon-Beam-2-8B-A1B-Preview-Checkpoint-1-GGUF
- Modelo original: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research-Preview
- Repositorio GGUF del autor original: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Model card del commit de origen: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1/blob/4745e74e8fea6676a576e5a811b8c75b0cf76bd9/README.md
