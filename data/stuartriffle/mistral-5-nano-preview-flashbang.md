# StuartRiffle/Mistral-5-Nano-Preview-Flashbang

## Resumen

Mistral-5-Nano-Preview-Flashbang es un paquete de pesos cuantizados del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, empaquetado por StuartRiffle para el motor de inferencia Flashbang, un servidor local compatible con la API de OpenAI orientado a GPU NVIDIA y a cargas de trabajo con muchos agentes concurrentes. No es un GGUF ni un formato estándar de llama.cpp: cada paquete es un ZIP sin comprimir que contiene los bytes de tensor del GGUF tal cual, la capa MTP (no ejecutada todavía), el codificador de visión, el tokenizador y la plantilla de chat.

El modelo base es un Mixture-of-Experts de 95B parámetros totales con 7B activos (A7B), lo que permite ejecutar un modelo de gran capacidad con un coste computacional por token propio de un modelo de 7B. El paquete se ofrece en tres cuantizaciones (Q2, Q3 y Q4) y, además, incorpora una abliteración comunitaria (OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored) aplicada como ediciones de pocos MB sobre los pesos originales, activable mediante el ajuste `abliterated` de Flashbang, desactivado por defecto.

Su relevancia radica en dos aspectos: por un lado, permite ejecutar en local un MoE de 95B en GPU de consumo mediante cuantización agresiva; por otro, el paquete incluye una vía de desbloqueo de rechazos que conviene conocer antes de desplegarlo en producción. El repositorio ocupa 89,7 GB y la licencia es `mistral-5-ecosystem-open-weight`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con expertos enrutados, experto compartido, capa MTP y codificador de visión; transformador con matrices FP8 |
| Parametros totales | 95B (según el nombre del modelo base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (Q2_K), Q3 (Q3_K), Q4 (MXFP4 para expertos enrutados; matrices FP8 redondeadas a E4M3 y almacenadas como Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight` (licencia del modelo base, © 2026 Mistral) |
| Formato de pesos | Paquete Flashbang (ZIP sin comprimir con bytes de tensor GGUF, capa MTP, codificador de visión, tokenizador y plantilla de chat); no es GGUF cargable por llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parámetros totales con 7B activos, con expertos enrutados y un experto compartido, y dispone de una capa MTP (multi-token prediction) que el paquete incluye pero que Flashbang no ejecuta todavía. El checkpoint original de Mistral contiene matrices en FP8; el empaquetado redondea esas matrices a E4M3, igual que hace el serving de Mistral, y las almacena como Q8_0. Los expertos enrutados se mantienen en MXFP4 en la variante Q4 y se recuantizan a Q3_K y Q2_K en las otras dos. El resto de tensores se conserva tal cual.

La conversión la realiza la herramienta `tool/m5n_pack.py` de Flashbang a partir de la revisión `9cd610c3` del checkpoint de Mistral. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El paquete incorpora además una abliteración comunitaria de OpenUncensored: una base de rechazo de rango 2 por bloque, proyectada fuera de la salida del mixer y del FFN (proyección up del experto compartido y de los expertos enrutados) en los bloques 8 a 35, dejando los expertos intactos. Flashbang aplica estas ediciones en tiempo de ejecución cuando el ajuste `abliterated` está activado.

## Capacidades

- Generación de texto y razonamiento con un MoE de 95B parámetros totales y 7B activos.
- Capacidades multimodales: el paquete incluye el codificador de visión del modelo base.
- Predicción multi-token (capa MTP presente en el paquete, aunque Flashbang no la ejecuta todavía).
- Soporte de agentes y concurrencia: Flashbang está diseñado para throughput con muchos agentes concurrentes y expone una API compatible con OpenAI.
- Plantilla de chat y tokenizador incluidos en el paquete.
- Modo abliterado opcional que elimina los rechazos integrados del modelo (activado manualmente en Flashbang).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servidor local de agentes concurrentes: Flashbang está construido para throughput con muchos agentes simultáneos y expone una API compatible con OpenAI, por lo que este paquete encaja en despliegues donde varios agentes comparten una misma GPU NVIDIA.
- Automatización de flujos de trabajo con herramientas propias: al ser compatible con la API de OpenAI, se puede integrar en pipelines existentes que esperan ese contrato sin reescribir el cliente.
- Procesamiento multimodal en local: el codificador de visión incluido permite tareas de comprensión de imagen sin depender de servicios externos.
- Evaluación de cuantizaciones en hardware de consumo: las variantes Q2, Q3 y Q4 permiten comparar el compromiso entre calidad y memoria en una misma máquina antes de fijar una configuración de producción.
- Investigación sobre alineación y rechazos: la abliteración incluida permite estudiar el comportamiento del modelo con y sin guardrails activando o desactivando el ajuste `abliterated`.
- Prototipado de asistentes de código y razonamiento: un MoE de 95B con 7B activos ofrece capacidad de modelo grande con coste por token de modelo pequeño, adecuado para prototipos que luego se escalan.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse en local sobre GPU NVIDIA, los datos no salen de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria: Flashbang es un servidor local para GPU NVIDIA; no hay soporte documentado para CPU ni para otras marcas.
- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 89,7 GB y contiene las tres cuantizaciones; cada paquete individual pesa menos, pero no se indica el tamaño por variante.
- La variante Q4 mantiene los expertos enrutados en MXFP4 y las matrices FP8 como Q8_0, por lo que es la de mayor huella; Q3 y Q2 reducen los expertos a Q3_K y Q2_K respectivamente.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; debe verificarse el peso de cada paquete frente a la VRAM de la GPU objetivo.
- Motores de despliegue: exclusivamente Flashbang (instalador en Windows disponible en su página de releases; la aplicación descarga el paquete desde su página de modelo). llama.cpp y otros motores no pueden cargar estos paquetes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Preview-Flashbang (este) | 95B totales / 7B activos | no disponible | `mistral-5-ecosystem-open-weight` | Paquete Flashbang (ZIP), solo motor Flashbang |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | `mistral-5-ecosystem-open-weight` | Checkpoint original de Mistral |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | licencia del modelo base | Abliteración comunitaria (ediciones de pocos MB) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los paquetes no son GGUF: llama.cpp, Ollama, vLLM y otros motores no pueden cargarlos; solo funcionan con Flashbang.
- La capa MTP está incluida pero no se ejecuta todavía en Flashbang.
- La abliteración elimina los guardrails integrados: según su autor, con el ajuste activado el modelo responde a la mayoría de peticiones que el modelo original rechaza (3 rechazos de 100 peticiones dañinas frente a 98). Solo debe usarse con moderación propia.
- El ajuste `abliterated` está desactivado por defecto; conviene verificar su estado antes de desplegar.
- Las cuantizaciones Q2 y Q3 recuantizan los expertos enrutados desde MXFP4, lo que puede degradar la calidad respecto a Q4; no hay evaluaciones publicadas que cuantifiquen esa pérdida.
- No hay información sobre sesgos, riesgo de alucinación, longitud de contexto efectiva ni idiomas soportados.
- La licencia `mistral-5-ecosystem-open-weight` es una licencia "other" con términos propios; deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StuartRiffle/Mistral-5-Nano-Preview-Flashbang
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Abliteración comunitaria: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Flashbang (repositorio): https://github.com/StuartRiffle/Flashbang
- Instaladores de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
