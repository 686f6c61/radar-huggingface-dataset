# vishwanathtanmai/nova-titan-1.5b

## Resumen

`nova titan 1.5b` es un modelo de lenguaje causal de 1,54 mil millones de parámetros desarrollado por Malladi Vishwanath Tanmai bajo la marca NOVA AI, entrenado con el SDK propio `nova-llm` v0.7.2 (`ECALCausalTrainer` + `ECALController`). Se presenta como un checkpoint autónomo compatible con `transformers`, sin dependencias de adaptadores externos, orientado a generación de código en 15 lenguajes de programación y HDL, además de conocimiento STEM, sistemas e IA/ML repartido en 31 campos declarados.

La arquitectura sigue el esquema de un transformer causal con normalización y atención agrupada (GQA: 12 cabezas de consulta y 2 de clave-valor), 28 capas, dimensión oculta de 1536 y ventana de contexto de 32.768 tokens con `rope_theta` de 1.000.000. El vocabulario es de 151.936 tokens con embeddings atados. Los pesos se publican en `safetensors` en precisión `float32`, lo que explica un tamaño de repositorio de 6,2 GB para un modelo de 1,54B de parámetros.

Su relevancia práctica es limitada pero concreta: es un modelo pequeño, de licencia Apache 2.0, con etiqueta `qwen2` en el Hub y compatible con endpoints y text-generation-inference, lo que permite desplegarlo en hardware modesto. No obstante, las métricas publicadas son de evaluación interna sobre un conjunto estratificado propio y no benchmarks estándar de la comunidad, por lo que deben interpretarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal compatible con `transformers` (etiqueta Hub: `qwen2`), GQA, activación SiLU |
| Parámetros totales | 1.543.714.304 (1,54B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (`rope_theta = 1000000.0`) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos originales en `float32`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, `float32`) |

Otros parámetros de arquitectura declarados: dimensión oculta 1536, tamaño intermedio FFN 8960, 28 capas de atención completa, 12 cabezas de consulta y 2 cabezas clave-valor, vocabulario de 151.936 tokens con embeddings atados.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 28 capas con atención completa y atención agrupada por consultas (GQA), con 12 cabezas de consulta y 2 de clave-valor, dimensión oculta de 1536 y capa feed-forward de 8960 con activación SiLU. La ventana de contexto llega a 32.768 tokens mediante RoPE con `rope_theta` de 1.000.000, un valor alto que favorece la extrapolación de contexto largo. Los embeddings de entrada y salida están atados, con un vocabulario de 151.936 tokens.

El entrenamiento se realizó con el SDK propietario `nova-llm` v0.7.2, concretamente con los componentes `ECALCausalTrainer` y `ECALController`, y el autor menciona una evaluación multi-campo con balanceo de clases. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni detalles sobre el proceso de alineación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card indica que el artefacto se carga como checkpoint estándar de `transformers` sin adaptadores externos.

## Capacidades

- Generación de texto causal en inglés con ventana de contexto de 32.768 tokens.
- Generación de código en 15 lenguajes y HDL declarados: Python, JavaScript, TypeScript, C, C++, Java, Go, Rust, Kotlin, PHP, Ruby, Swift, SQL, Bash y Verilog.
- Conocimiento declarado en matemáticas, física, química y biología.
- Conocimiento declarado en IA, machine learning, deep learning, ciberseguridad, cloud, redes, sistemas operativos, bases de datos, diseño de sistemas y hardware.
- Conocimiento del propio SDK `nova-llm` y de NOVA-TE4 (campo "NOVA").
- Soporte de conversación multi-turno según la etiqueta `conversational` del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Asistente de código en local para desarrolladores individuales: con 1,54B de parámetros y pesos en `float32` (aproximadamente 6,2 GB), el modelo cabe en una GPU de consumo de 8-12 GB y permite autocompletado y generación de funciones en Python, C, Java o Rust sin depender de servicios en la nube.
- Generación de HDL para flujos de diseño digital: el modelo declara cobertura de Verilog y obtuvo 100 % de precisión en la evaluación interna de ese campo, lo que lo hace utilizable como borrador de módulos sencillos (por ejemplo, biestables o máquinas de estados) antes de revisión humana.
- Apoyo a scripts de administración y DevOps: la cobertura de Bash y SQL permite generar scripts con prácticas defensivas (`set -euo pipefail`) y consultas analíticas, siempre con validación posterior.
- Tutor o asistente de estudio en STEM: para preguntas de matemáticas, física, química y biología de nivel introductorio, el modelo puede servir como primer borrador de explicación en un entorno educativo controlado.
- Prototipado de pipelines de IA/ML: al declarar conocimiento de ML, DL y XGBoost, puede generar esqueletos de código de entrenamiento y evaluación, útiles como punto de partida en cuadernos de experimentación.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales internos, con la salvedad de que el rendimiento real debe validarse contra benchmarks propios.
- Chat conversacional ligero en inglés: la etiqueta `conversational` y la ventana de 32.768 tokens permiten mantener conversaciones con historial largo en aplicaciones de bajo tráfico.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones internas del autor sobre el checkpoint recargado, con 62 filas estratificadas en 31 campos. No son benchmarks estándar de la comunidad.

| Métrica | Valor |
|---|---|
| Precisión global de tokens (62 filas, 31 campos) | 97,80 % |
| Pérdida de evaluación | 0,1488 |
| Perplejidad de evaluación | 1,16 |
| Casos de generación en vivo y conocimiento | 16/20 (80,00 %) |

Resultados por campo (selección de los extremos):

| Campo | Precisión | Pérdida |
|---|---:|---:|
| AI, Chemistry, Cloud, Cybersecurity, DL, Databases, Hardware, ML, Networks, Operating Systems, Physics, SQL, System Design, Verilog | 100,00 % | entre 0,0077 y 0,0276 |
| C++ | 98,67 % | 0,0672 |
| C | 98,63 % | 0,0706 |
| Rust | 98,44 % | 0,0401 |
| Python | 98,31 % | 0,0376 |
| Mathematics | 97,83 % | 0,1136 |
| Java | 97,26 % | 0,3243 |
| Bash | 97,14 % | 0,1996 |
| Swift | 96,55 % | 0,4389 |
| Ruby | 95,92 % | 0,0828 |
| Go | 95,59 % | 0,4024 |
| PHP | 93,75 % | 0,4638 |
| JavaScript | 91,07 % | 0,6362 |
| TypeScript | 86,36 % | 0,6565 |

Pruebas en vivo (20 tareas, 16 superadas): fallaron TypeScript (búsqueda binaria), Go (subarray máximo de Kadane), SQL (top 3 salarios con `DENSE_RANK`) y Chemistry (cálculo de masa molar). Las latencias registradas oscilan entre 3,81 s y 21,58 s por caso, en el entorno de evaluación del autor.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `float32`: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 1,6-2 GB de pesos; en 4 bits: alrededor de 0,8-1 GB. No se documentan cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para `float32` (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090); A100 o H100 para servir varias instancias o contextos muy largos.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en `float32`, y en GPUs de 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: en la evaluación del autor, las generaciones en vivo tardaron entre 3,81 s y 21,58 s por caso con `max_new_tokens=96`; no se especifica hardware ni throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nova titan 1.5b | 1,54B | 32.768 | Apache 2.0 | Hugging Face, 33 descargas | Evaluación interna propia; sin benchmarks estándar |
| Qwen2-1.5B | 1,54B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Arquitectura Qwen2; benchmarks públicos extensos |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face | Requiere aceptar licencia; benchmarks públicos |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Hugging Face | Enfoque en eficiencia; benchmarks públicos |

La comparativa con Qwen2-1.5B es la más directa por tamaño, contexto y licencia, y porque el propio Hub etiqueta este modelo como `qwen2`. Los datos de rendimiento de los modelos alternativos no se incluyen en la información proporcionada; para una comparación cuantitativa habría que consultar sus respectivas model cards.

## Limitaciones y advertencias

- Las métricas publicadas (97,80 % de precisión y perplejidad 1,16) proceden de una evaluación interna sobre 62 filas estratificadas del propio autor; no equivalen a benchmarks estándar y no deben usarse como garantía de rendimiento general.
- La prueba en vivo solo supera 16 de 20 tareas (80 %), con fallos en TypeScript, Go, SQL y química; el modelo comete errores en tareas de programación y cálculo incluso de dificultad baja.
- Modelo de 1,54B de parámetros: capacidad de razonamiento limitada en comparación con modelos de mayor tamaño; riesgo de alucinación en conocimiento factual y en APIs poco comunes.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades en producción.
- Los pesos se publican en `float32`, lo que duplica el espacio frente a `bfloat16` o `float16`; conviene convertir a `bfloat16` para servir en producción.
- El repositorio tiene 33 descargas y 0 likes, con creación y actualización en diciembre de 2026; es un artefacto reciente y con poca validación externa.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la validación de calidad y la responsabilidad sobre las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-titan-1.5b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
