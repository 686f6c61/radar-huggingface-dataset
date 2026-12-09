# sahenjp/Sav-0.8B-v2

## Resumen

Sav-0.8B-v2 es un modelo de decisión ligero y calibrado, desarrollado por el usuario sahenjp, obtenido mediante fine-tuning de Qwen/Qwen3.5-0.8B. Su propósito no es la generación libre de texto, sino responder de forma estructurada preguntas de tipo sí/no (denominadas "Noul" en la model card), de elección múltiple ("Choice") y numéricas ("Score") en un único paso forward, devolviendo probabilidades calibradas. Está pensado para ejecutarse de forma autónoma en CPU o GPU pequeña, o como primera etapa rápida dentro de una cascada 0.8B -> 4B junto a su modelo hermano Sav-4B.

El modelo cuenta con 752.393.024 parámetros reales (según los pesos safetensors) y se distribuye principalmente en formato GGUF cuantizado (Q8_0 por defecto y Q4_K_M como alternativa de menor huella). Su tamaño reducido y su latencia baja (P50 de 77,8 ms en GPU local según la model card) lo orientan a tareas de clasificación y enrutamiento de decisiones donde importa más la consistencia probabilística que la generación de texto largo.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos: un clasificador calibrado de un solo paso que puede integrarse como componente de decisión en pipelines de agentes, sistemas de enrutamiento o filtros previos, con requisitos de hardware mínimos (2 GB de VRAM o CPU con 1 GB de RAM según el autor). La licencia Apache-2.0 y el modelo base también Apache-2.0 facilitan su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (fine-tuning de Qwen/Qwen3.5-0.8B); no se detalla variante específica |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (774 MiB) y Q4_K_M (510 MiB) en GGUF |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (principal); carpeta `merged/` con tokenizer, plantilla de chat y parámetros de calibración (~12 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder de aproximadamente 0,8 mil millones de parámetros, y se somete a un fine-tuning orientado a decisión estructurada. La model card describe el resultado como un "single-forward decision model": en lugar de generar texto libre, produce directamente respuestas estructuradas Yes/No, de elección múltiple y numéricas, con probabilidades calibradas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es el enfoque de calibración: la carpeta `merged/` incluye parámetros de calibración junto al tokenizer y la plantilla de chat, lo que sugiere un post-procesado de las probabilidades del modelo para hacerlas más fiables en tareas de decisión. El autor lo plantea además como primera etapa de una cascada 0.8B -> 4B, donde el modelo pequeño resuelve los casos fáciles y deriva los difíciles al modelo mayor Sav-4B. No se detallan innovaciones de atención, decodificación especulativa ni arquitecturas híbridas en la información proporcionada.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de sí/no, de elección múltiple y numéricas en un único paso forward.
- Probabilidades calibradas: devuelve confianza calibrada, útil para umbrales y enrutamiento.
- Ejecución en CPU y GPU pequeña: diseñado para funcionar de forma autónoma con requisitos mínimos.
- Integración en cascada: actúa como primera etapa rápida del sistema Sav 0.8B -> 4B.
- Soporte de servidor compatible con API: la model card menciona `endpoints_compatible` y un servidor de API en el repositorio de GitHub.
- Multilingüe limitado: inglés y japonés.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas en pipelines de agentes: el modelo evalúa en un solo paso si una petición cumple una condición (por ejemplo, "¿requiere escalado a un humano?") y devuelve una probabilidad calibrada que el orquestador usa como umbral.
- Filtrado previo en cascadas de modelos: como primera etapa del sistema 0.8B -> 4B, resuelve las decisiones fáciles con 77,8 ms de latencia P50 y deriva al modelo mayor solo los casos de baja confianza.
- Clasificación de contenido en producción: etiquetado binario o multiclase de textos (spam, toxicidad, intención) con un modelo de menos de 1 GB en Q4_K_M que cabe en CPU.
- Validación de respuestas en sistemas RAG: comprobar con una pregunta sí/no si una respuesta generada está respaldada por el contexto recuperado, usando la probabilidad calibrada para decidir si se acepta.
- Puntuación numérica de relevancia: asignar una puntuación a pares consulta-documento para reordenar resultados de búsqueda, aprovechando la salida numérica "Score".
- Decisión en dispositivos con recursos limitados: despliegue en entornos de borde o portátiles sin GPU gracias a los requisitos de 1 GB de RAM en CPU indicados por el autor.
- Control de calidad en pipelines de datos: clasificación automática de registros (válido/no válido, categoría) a bajo coste computacional en lotes grandes.

## Benchmarks y rendimiento

| Métrica | Sav-0.8B (Q8_0) |
|---|---|
| JevBench-231 (suite de 231 decisiones estructuradas) | 69,3% |
| Latencia P50 en GPU local | 77,8 ms |
| Hardware mínimo | 2 GB VRAM o CPU (1 GB RAM) |

No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada: 2 GB de VRAM como mínimo según el autor; el archivo Q8_0 ocupa 774 MiB y el Q4_K_M 510 MiB, por lo que la VRAM real necesaria para los pesos es inferior a 1 GB, con margen para el contexto y el runtime.
- CPU: ejecutable en CPU con 1 GB de RAM según la model card, lo que permite despliegue en portátiles y servidores sin GPU.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, gamas de entrada actuales) debería ser suficiente dado el tamaño del modelo.
- Cabe en GPU consumer: sí, con amplio margen, al tratarse de un modelo de menos de 1 GB cuantizado.
- Opciones de despliegue: llama.cpp y su servidor (`llama-server`) mediante los scripts del repositorio (`serve_gguf.sh`); la model card menciona compatibilidad con endpoints. No se confirman vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: latencia P50 de 77,8 ms en GPU local según el autor; no se publica throughput (tokens/s o peticiones/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sav-0.8B-v2 | 752 M | no disponible | Decisión estructurada calibrada (sí/no, elección, score) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | LLM generativo generalista | Apache-2.0 | Hugging Face |
| sahenjp/Sav-4B | no disponible | no disponible | Decisión estructurada, etapa mayor de la cascada | no disponible | Hugging Face |

La comparación con clasificadores tipo BERT o DeBERTa no está disponible en la información proporcionada; el modelo base Qwen3.5-0.8B y el compañero Sav-4B son las referencias directas documentadas por el autor.

## Limitaciones y advertencias

- Modelo especializado en decisión: no está diseñado para generación de texto libre, diálogo abierto ni tareas creativas; su uso fuera del formato de preguntas estructuradas puede dar resultados pobres.
- Idiomas limitados: solo inglés y japonés según la model card; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que dificulta planificar entradas largas.
- Riesgo de calibración dependiente del dominio: las probabilidades calibradas pueden degradarse fuera de la distribución de entrenamiento; conviene validar los umbrales con datos propios.
- Riesgo de alucinación en la salida estructurada: al ser un modelo pequeño, puede producir respuestas inconsistentes en preguntas ambiguas o mal formuladas.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y tenerse en cuenta la licencia del modelo base (también Apache-2.0).
- Madurez: el repositorio tiene 762 descargas y 0 likes, y fue creado en diciembre de 2026; la documentación y el ecosistema son reducidos, por lo que conviene evaluar su estabilidad antes de usarlo en producción.
- Dependencia de herramientas del autor: el flujo de despliegue recomendado pasa por los scripts de github.com/sahenjp/sav, lo que añade una dependencia externa al proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/Sav-0.8B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo compañero Sav-4B: https://huggingface.co/sahenjp/Sav-4B
- Código y servidor de API: https://github.com/sahenjp/sav
