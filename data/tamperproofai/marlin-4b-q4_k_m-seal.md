# tamperproofai/Marlin-4B-Q4_K_M-seal

## Resumen

Marlin-4B-Q4_K_M-seal es un paquete cifrado en formato `SEALPKG1` del modelo SimeronAI/Marlin-4B, un LLM de 4B parámetros con bucle de razonamiento silencioso ("silent-reasoning looped") construido sobre Qwen3.5-4B. Lo publica el usuario tamperproofai y está orientado a inferencia local con pesos protegidos contra manipulación.

El repositorio no contiene los pesos en claro, sino un contenedor `SEALPKG1` compilado a partir del archivo GGUF cuantizado `Marlin-4B-Q4_K_M.gguf` (2526,11 MiB, SHA-256 `a37aa1341dc95dd15a4bea62afe6049dd21baf03f2409dcff9d456f69af6daa2`), que se sirve mediante la herramienta `seal` con un endpoint compatible con la API de Ollama en el puerto 11434.

Su relevancia radica en la combinación de una arquitectura de razonamiento en bucle de 4B parámetros con un mecanismo de empaquetado cifrado y verificación de integridad, pensado para despliegues locales donde interesa distribuir el modelo sin exponer los pesos sin procesar. El repositorio ocupa 2,6 GB y la licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 4B con bucle de razonamiento silencioso (silent-reasoning looped), basada en Qwen3.5-4B |
| Parámetros totales | 4B (según nombre y descripción del modelo base) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF de origen, 2526,11 MiB); empaquetado cifrado SEALPKG1 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SEALPKG1 (contenedor cifrado); GGUF Q4_K_M en origen; librería declarada: MLX |

## Arquitectura y entrenamiento

La model card describe el modelo base SimeronAI/Marlin-4B como un LLM de 4B parámetros con "silent-reasoning looped", construido sobre Qwen3.5-4B y alojado en `github.com/simeronAI/marlin`. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

El artefacto distribuido en este repositorio no es el modelo en sí, sino un paquete cifrado `SEALPKG1` generado a partir del GGUF Q4_K_M del modelo base. El empaquetado incluye un hash SHA-256 verificable del archivo GGUF de origen (2526,11 MiB), lo que permite comprobar la integridad del contenido antes de servirlo. La librería declarada en los metadatos es MLX, aunque el formato subyacente es GGUF y el comando de arranque de la model card (`seal serve --seal-file hf://tamperproofai/Marlin-4B-Q4_K_M-seal --port 11434`) expone un servidor compatible con Ollama en el puerto 11434.

## Capacidades

- Generación de texto en modelos de 4B parámetros con cuantización Q4_K_M.
- Razonamiento en bucle silencioso: el modelo base está diseñado para iterar internamente sin exponer el razonamiento intermedio (la model card no detalla la implementación ni si usa etiquetas think).
- Inferencia local con pesos cifrados y verificación de integridad mediante SHA-256.
- Servidor compatible con la API de Ollama a través de la herramienta `seal`, lo que facilita la integración con clientes existentes.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (el bucle de razonamiento sugiere iteración interna, pero no se documenta soporte de agentes).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue local con protección de pesos: en entornos donde el modelo se distribuye a terceros (equipos, clientes o dispositivos) y se quiere evitar la extracción de los pesos sin procesar, el paquete SEALPKG1 permite servir el modelo con `seal serve` sin exponer el GGUF en claro, verificando además la integridad con el hash SHA-256 incluido.
- Integración con herramientas compatibles con Ollama: el comando de arranque expone un endpoint en el puerto 11434 con la API de Ollama, por lo que clientes, SDK y orquestadores que ya hablan con Ollama pueden apuntar a este servidor sin cambios de código.
- Asistentes de razonamiento en local para estaciones de trabajo: un modelo de 4B en Q4_K_M (2,5 GB) cabe en GPUs de consumo y en Apple Silicon, y el bucle de razonamiento silencioso permite obtener respuestas razonadas sin mostrar cadenas de pensamiento largas al usuario final.
- Prototipado de pipelines de generación de texto en CI: al servirse como API HTTP local con formato Ollama, se puede levantar en un runner y usarlo para pruebas de integración o generación de artefactos de texto en pipelines automatizados, con la ventaja de que el paquete es autocontenido.
- Distribución de modelos en entornos con requisitos de cadena de custodia: el hash SHA-256 del GGUF de origen y el contenedor cifrado permiten auditar qué pesos exactos se están sirviendo, útil en entornos regulados o de auditoría interna.
- Evaluación de técnicas de empaquetado cifrado de modelos: el repositorio sirve como ejemplo reproducible de cómo compilar un GGUF en SEALPKG1 y servirlo con `seal`, útil para investigadores que quieran estudiar el impacto del cifrado en el flujo de despliegue (la información disponible no detalla el rendimiento).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de origen es un GGUF Q4_K_M de 2526,11 MiB (unos 2,5 GiB), por lo que se necesita del orden de 3 a 4 GiB de memoria (VRAM o memoria unificada) para cargar los pesos, más el espacio de la ventana de contexto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon con memoria unificada suficiente (la librería declarada es MLX).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, dado el tamaño de 2,5 GiB del GGUF Q4_K_M.
- Opciones de despliegue: `seal serve` con soporte de la API de Ollama (puerto 11434); el GGUF subyacente es compatible con el ecosistema GGUF (llama.cpp, Ollama), aunque la información proporcionada no detalla opciones de despliegue para el formato cifrado fuera de `seal`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Marlin-4B-Q4_K_M-seal (tamperproofai) | 4B | No disponible | Apache 2.0 | SEALPKG1 (cifrado) desde GGUF Q4_K_M | Hugging Face, requiere `seal` |
| SimeronAI/Marlin-4B | 4B | No disponible | No disponible | GGUF (Q4_K_M disponible) | Hugging Face |
| Qwen3.5-4B (base de Marlin) | 4B | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente al modelo base (SimeronAI/Marlin-4B) es el empaquetado cifrado SEALPKG1 y el servidor `seal` compatible con Ollama; el modelo base se publica como GGUF abierto. El tamaño de parámetros es equivalente (4B) y la cuantización Q4_K_M es la misma.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.5-4B y de un fine-tune específico, los sesgos del modelo base pueden persistir, aunque no se documentan.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados para este paquete ni para su base según la información disponible.
- Limitaciones de contexto e idioma: longitud de contexto no disponible; idiomas soportados no disponibles.
- Licencia: Apache 2.0 declarada, lo que permite uso comercial; no obstante, el modelo base (SimeronAI/Marlin-4B) no tiene licencia documentada en esta ficha, por lo que conviene verificar la de la fuente original.
- Dependencia de herramienta externa: los pesos están en SEALPKG1 cifrado y no son legibles por llama.cpp u Ollama directamente; el despliegue exige la herramienta `seal` y su comando `seal serve`, con la limitación de ecosistema que ello implica.
- Repositorio recién creado: 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria ni comparativas independientes de calidad.
- Integridad: el hash SHA-256 del GGUF de origen está documentado; conviene comprobarlo tras la descarga antes de servir el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tamperproofai/Marlin-4B-Q4_K_M-seal
- Modelo base: https://huggingface.co/SimeronAI/Marlin-4B
- Repositorio del modelo base: https://github.com/simeronAI/marlin
