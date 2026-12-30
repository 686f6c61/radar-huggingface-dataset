# tablinum/Moon-Beam-8B-A1B-MLX-Preview

## Resumen

Moon-Beam 1 · 8B-A1B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por tablinum, con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token. Esta ficha corresponde a la build MLX mixed-bit, pensada para equipos Mac con Apple silicon, que empaqueta los expertos en 4 bits y el resto de capas en 8 bits en un único archivo de 4,92 GB. El modelo soporta una ventana de contexto de 131.072 tokens y está entrenado para responder a partir de pasajes recuperados por una biblioteca consultable.

Su rasgo diferenciador es el uso de una biblioteca externa (herramienta de recuperación gestionada por terrabeam) que el modelo consulta mediante tool calling. Según la model card, esa combinación eleva el acierto en SimpleQA de 30 a 601 respuestas correctas sobre 1.000 preguntas, y en EngramBench de 12,1 % a 86,5 %. El modelo está disponible bajo licencia MIT y en idioma inglés.

La build se distribuye en formato safetensors para la librería mlx (mlx-lm >= 0.32), con soporte de modo thinking activado por defecto y de tool calling. Existe una versión posterior, Moon-Beam 1.5 · 8B-A1B (Preview), construida sobre este mismo checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), tag de arquitectura `bailing_hybrid` |
| Parametros totales | 8B (según la model card) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | MLX mixed-bit: expertos en 4 bits, resto en 8 bits; el repo incluye tag `4-bit` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx, custom_code) |

## Arquitectura y entrenamiento

El modelo es un mixture of experts con 8B parámetros totales y cerca de 1B activos por token, con etiqueta de arquitectura `bailing_hybrid` en Hugging Face. La build MLX aplica cuantización mixta: los pesos de los expertos se almacenan en 4 bits y el resto en 8 bits, lo que reduce el peso a 4,92 GB. La fidelidad de esta build frente al modelo BF16 completo, medida como coincidencia del siguiente token, es del 96,75 % en chat, código y matemáticas y del 90,92 % en WikiText, según los datos de la model card.

El entrenamiento está orientado a responder a partir de pasajes recuperados: el modelo consulta una biblioteca externa a través de una herramienta de búsqueda y responde con la información recuperada. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni confirma el uso de RLHF o DPO. Sí documenta el comportamiento de razonamiento: el modo thinking está activado por defecto y puede desactivarse mediante argumentos de la plantilla de chat (`enable_thinking: false`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable por peticion en la plantilla de chat.
- Tool calling / function calling, en particular para consultar la biblioteca de pasajes mediante terrabeam.
- Respuesta aumentada por recuperacion: el modelo responde a partir de pasajes que le proporciona la biblioteca consultable.
- Capacidades de agentes y razonamiento de varios pasos (la model card menciona una version posterior con mejoras en "swarm" y auto-verificacion `RalphLoop`).
- Capacidades matematicas basicas; la model card incluye como ejemplo de uso la pregunta "What is 17 * 23?".
- Multilingue: no; solo ingles.

## Casos de uso

- **Asistente de preguntas factuales en local sobre Mac**: ejecutando mlx-lm junto con el proxy terrabeam, el modelo responde consultando la biblioteca de pasajes; la model card reporta 601 aciertos de 1.000 en SimpleQA con biblioteca abierta frente a 30 sin ella.
- **Busqueda y consulta de documentacion interna**: el modelo puede consultar la biblioteca de tablas propia del proyecto (EngramBench, 86,5 % con biblioteca) mediante tool calling, integrandolo como backend de una API compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- **Servidor local compatible con OpenAI**: con `mlx_lm.server` se expone un endpoint `/v1` que permite conectar aplicaciones existentes sin cambiar el cliente, ajustando el nombre de modelo a `tablinum/Moon-Beam-8B-A1B-MLX`.
- **Generacion de codigo y matematicas asistida**: la build mantiene un 96,75 % de coincidencia de siguiente token con BF16 en chat, codigo y matematicas, lo que la hace utilisable para tareas de programacion de baja latencia en portatiles Apple silicon.
- **Agentes y flujos de varios pasos**: el soporte de tool calling y el modo thinking permiten construir agentes que planifican y consultan herramientas; la version 1.5 del mismo linaje anade mejoras especificas en bucles de auto-verificacion.
- **Prototipado e investigacion con MLX**: el repo incluye tag `custom_code` y librería `mlx`, adecuado para experimentar con arquitecturas MoE y cuantizacion mixta en un solo archivo de 4,92 GB.
- **Despliegue sin conexion en portatil**: al no requerir GPU externa y caber en 4,92 GB, permite inferencia local de un modelo de 131.072 tokens de contexto en equipos Apple silicon.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 aciertos sin biblioteca / 601 con biblioteca | Respuesta a partir de pasajes recuperados |
| EngramBench (503 preguntas sobre las tablas de la biblioteca) | 12,1 % sin biblioteca / 86,5 % con biblioteca | Consulta a la biblioteca |
| AA-Omniscience (200 preguntas dificiles) | 10,5 % sin biblioteca / 28,0 % con biblioteca | Consulta a la biblioteca |
| Fidelidad frente a BF16 (chat, codigo, matematicas) | 96,75 % | Coincidencia del siguiente token, MLX mixed-bit |
| Fidelidad frente a BF16 (WikiText) | 90,92 % | Coincidencia del siguiente token, MLX mixed-bit |

Comparativa de fidelidad de builds frente a BF16 recogida en la model card: MLX 8-bit 99,20 % / 97,40 %; Q8_0 99,18 % / 97,20 %; Q6_K 98,92 % / 96,74 %; Q4_K_M 97,65 % / 92,74 %; MLX mixed-bit 96,75 % / 90,92 %. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada**: el archivo de pesos ocupa 4,92 GB; la memoria necesaria en Apple silicon es algo superior por el estado de la kv-cache con 131.072 tokens de contexto y el área de trabajo de MLX. La model card no indica un valor exacto; no disponible.
- **GPU recomendadas**: exclusivamente Apple silicon (build MLX). No está pensada para GPU NVIDIA; para esas plataformas el propio autor remite a la build GGUF.
- **Consumer GPU**: si, en equipos Mac con Apple silicon. No disponible para tarjetas RTX/GTX por esta build.
- **Opciones de despliegue**: `mlx_lm.generate` para un prompt y `mlx_lm.server` para un servidor compatible con OpenAI en `http://127.0.0.1:8000/v1`; opcionalmente terrabeam como proxy de recuperación delante del servidor (`terrabeam proxy --upstream http://127.0.0.1:8000 --format tablinum --library-tool --keep-reasoning --memory long-term`).
- **Latencia y throughput**: no disponibles; la model card no publica mediciones.
- **Ajustes obligatorios**: usar `--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`; sin ellos mlx-lm usa decodificacion greedy con riesgo de bucles de repeticion y corta a 100 tokens en `generate` o 512 en `server`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 1 8B-A1B (MLX mixed-bit) | 8B / ~1B | 131.072 tokens | MIT | MLX, safetensors; GGUF y pesos completos en repos separados |
| Moon-Beam 1.5 8B-A1B (Preview) | 8B / ~1B (hermano del mismo linaje) | no disponible | MIT (hereda) | MLX; GGUFs Lite-Beam v3 reparados |
| Moon-Beam 1 8B-A1B (pesos completos) | 8B / ~1B | 131.072 tokens | MIT | safetensors, BF16 |
| Moon-Beam 1 8B-A1B GGUF | 8B / ~1B | 131.072 tokens | MIT | GGUF (Q8_0, Q6_K, Q4_K_M, entre otros) |

No se identifican en la información disponible modelos de terceros comparables por tamaño y origen; la comparativa se limita a las distintas builds del mismo linaje.

## Limitaciones y advertencias

- **Solo ingles**: el modelo está entrenado y evaluado unicamente en ingles (`en`); no hay soporte documentado de castellano ni de otros idiomas.
- **Riesgo de alucinacion sin la biblioteca**: sin la biblioteca, el acierto en SimpleQA cae a 30/1.000, lo que evidencia una dependencia fuerte de la recuperacion para preguntas factuales.
- **Modelo base más débil sin recuperacion**: la propia model card muestra ese 30/1.000 frente a 601/1.000 con la biblioteca, así que en despliegues sin terrabeam o sin biblioteca cargada el rendimiento factual sera bajo.
- **Dependencia de la biblioteca**: la biblioteca por defecto pesa 6,6 GB y se descarga al primer arranque; Wikipedia, necesaria para la evaluacion de SimpleQA, es un paquete adicional de 33,6 GB que se excluye por defecto.
- **Configuracion de muestreo obligatoria**: con decodificacion greedy, respuestas largas pueden entrar en bucles de repeticion; debe usarse `temp 1.0`, `top-p 0.95`, `top-k 20`.
- **Limite de tokens por defecto**: `mlx_lm generate` corta a 100 tokens y `mlx_lm.server` a 512; hay que subir `--max-tokens` a 32.768 para aprovechar el modo thinking y el contexto largo.
- **Plataforma unica**: esta build requiere Apple silicon y mlx-lm >= 0.32; no es ejecutable en GPU NVIDIA o Linux.
- **Cuantizacion mixta**: la fidelidad frente a BF16 es la mas baja de las builds listadas (96,75 % / 90,92 %), inferior a Q8_0, Q6_K y Q4_K_M.
- **Preview**: el nombre del repositorio indica "Preview"; el autor recomienda la version 1.5 para mejoras en thinking, bucles de auto-verificacion y GGUFs.
- **Licencia MIT**: permite uso comercial; la principal restriccion practica es la dependencia de Apple silicon y del ecosistema MLX/terrabeam, no la licencia.
- **Datos de entrenamiento no publicados**: no hay informacion sobre composicion del dataset, numero de tokens ni metodos de alineacion, lo que limita la evaluacion de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Resultados gradados (stats): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Version posterior Moon-Beam 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Formatos disponibles de 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Biblioteca de datos: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion SimpleQA: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Instalacion de terrabeam: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
