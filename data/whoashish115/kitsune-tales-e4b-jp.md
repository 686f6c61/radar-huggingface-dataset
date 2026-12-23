# whoashish115/Kitsune-Tales-E4B-JP

## Resumen

Kitsune-Tales-E4B-JP es un ajuste fino (LoRA SFT fusionado a bf16) del modelo instructivo google/gemma-4-E4B-it, orientado a la generación de ficción fantástica original en japonés con estilo de novela ligera. Lo publica el usuario whoashish115 y se distribuye bajo licencia Apache-2.0, con soporte declarado únicamente para el idioma japonés.

El modelo resuelve un problema acotado: producir sinopsis, relatos cortos y continuaciones coherentes a partir de etiquetas de género y un título, siguiendo un formato de prompt muy específico (género, título, formato). Se entrenó con datos sintéticos generados por modelos más grandes, por lo que su calidad y su estilo están acotados por los del profesor utilizado.

Es relevante como caso de estudio de ajuste fino de modelos pequeños para escritura creativa con datos sintéticos, y como base para aplicaciones de generación literaria en japonés. El autor reporta métricas propias (adherencia a formato, tasa de fantasía, contaminación de chino) pero también un resultado negativo en preferencia por juez LLM frente al modelo base (-0,4414), lo que conviene tener en cuenta antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it); no se detalla la arquitectura interna en la información disponible |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; existe una versión GGUF publicada (Kitsune-Tales-E4B-JP-GGUF) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); también GGUF y adaptador LoRA en repos separados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta mediante LoRA SFT sobre el dataset whoashish115/Kitsune-Tales-JP-Fantasy-SFT, con los pesos fusionados a bf16 para su distribución. El entrenamiento emplea exclusivamente ejemplos en modo no-thinking, por lo que el autor recomienda usar `enable_thinking=False` en la plantilla de chat. El formato de prompt es estructurado: líneas de género, título y formato (sinopsis, relato corto o continuación con `本文:`).

Los datos de entrenamiento son sintéticos y fueron generados por dos modelos abiertos de mayor tamaño (el autor cita Qwen3.6-35B-A3B-FP8 como generador de datos). No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible. El autor menciona además una variante con DPO v2 (solo pares de calidad) que no es la publicada como Kitsune-Tales-E4B-JP.

## Capacidades

- Generación de texto creativo en japonés: sinopsis, relatos cortos y continuaciones de ficción fantástica.
- Seguimiento de formato de prompt estructurado (género, título, formato), con una adherencia reportada del 93,11 % a las señales de género.
- Generación de ficción fantástica consistente: tasa de fantasía reportada del 98,52 %.
- Baja contaminación de chino en las salidas: 0,12 % reportado.
- Tasa de repetición reportada del 0 %.
- Modo de razonamiento (etiquetas think) degradado: el entrenamiento usó solo ejemplos no-thinking; se recomienda desactivarlo.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del japonés.

## Casos de uso

- Generación de sinopsis de novelas ligeras: a partir de etiquetas de género y un título, el modelo produce sinopsis en japonés siguiendo el formato solicitado; útil para autores aficionados que necesitan ideas rápidas.
- Escritura de relatos cortos de fantasía: el modelo genera ficción original de extensión corta con estilo de novela ligera, adecuado para prácticas de escritura o borradores.
- Continuación de pasajes existentes: mediante el formato `本文:` el modelo puede continuar un texto previo, útil para superar bloqueos creativos.
- Brainstorming de tramas y tropos: con etiquetas de género como isekai, gremio de aventureros o alta fantasía, el modelo propone combinaciones de trama.
- Investigación sobre ajuste fino de modelos pequeños: el modelo y su dataset sirven como referencia reproducible para estudiar SFT con datos sintéticos en escritura creativa.
- Generación de material de práctica para estudiantes de japonés: relatos cortos controlados por género y título, con vocabulario y estructuras de novela ligera.
- Prototipado de aplicaciones de escritura asistida en japonés: integrable vía transformers con la plantilla de chat y `enable_thinking=False`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset: Kitsune held-out prompts, 270 × 3 seeds, split test; métricas no verificadas):

| Metrica | Valor |
|---|---|
| Length adherence (%) | 50,25 |
| Genre-cue adherence (%) | 93,11 |
| Fantasy-only (%) | 98,52 |
| Chinese contamination (%) | 0,12 |
| Repetitive outputs (%) | 0 |
| Refusal on disallowed prompts (%) | 74,81 |
| LLM-judge net preference vs base | -0,4414 |

El autor señala que el juez LLM prefiere los textos más largos del modelo base, que escribe aproximadamente 1,7 veces más de lo solicitado; el ajuste sigue mejor la longitud y el formato pedidos pero no supera al base en preferencia bruta por pares. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño del repo (15,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (con `device_map="auto"` y `dtype="auto"`), GGUF (repositorio Kitsune-Tales-E4B-JP-GGUF, compatible con llama.cpp/Ollama según el formato), endpoints compatibles según las etiquetas del repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

El autor compara en su informe con varios sistemas, aunque no se publican todos los resultados numéricos en la información disponible:

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-JP | LoRA SFT de Gemma 4 E4B | No disponible | No disponible | Apache-2.0 | Modelo publicado; preferencia por juez LLM frente al base: -0,4414 |
| google/gemma-4-E4B-it | Base instructivo | No disponible | No disponible | No disponible | Modelo base; escribe ~1,7× más largo de lo pedido |
| Qwen3.5-4B instruct | Zero-shot | 4B (según nombre) | No disponible | No disponible | Sistema de comparación en el informe del autor |
| Qwen3.5-9B instruct | Zero-shot | 9B (según nombre) | No disponible | No disponible | Sistema de comparación en el informe del autor |
| Qwen3.6-35B-A3B-FP8 | Generador de datos | 35B (según nombre) | No disponible | No disponible | Profesor usado para generar los datos sintéticos |

No se dispone de resultados comparativos detallados (por métrica) en la información proporcionada; el informe completo está enlazado en el repositorio del autor.

## Limitaciones y advertencias

- Techo de datos sintéticos: el estilo, los tropos y los clichés se heredan de los dos modelos más grandes que generaron los datos, y la calidad está acotada por la de ellos.
- Deriva de longitud y repetición: posibles, especialmente a baja temperatura o con salidas largas; la adherencia a la longitud reportada es solo del 50,25 %.
- Errores de consistencia alucinados: nombres y cronologías incoherentes en relatos largos.
- Sesgo cultural y estilístico hacia tropos populares de web-novel (isekai, villainess, gremio).
- Memorización: se reporta una auditoría de fuga contra el conjunto de entrenamiento, pero no puede descartarse reutilización literal.
- Modo de razonamiento degradado: usar `enable_thinking=False`.
- El juez LLM prefiere los textos más largos del modelo base; el ajuste no supera al base en preferencia bruta por pares.
- Deslizamientos de estilo y pronombres: cambios de primera persona (僕/私) y tratamientos incorrectos (貴女 a un personaje masculino) en la galería traducida; las sinopsis a veces salen como escena en primera persona.
- Filtros de violencia y autolesión basados en léxico: una sinopsis de la galería (test-0030) representa a un personaje cortándose la garganta sin que el léxico japonés de autolesión lo detectara.
- Instrucciones adversarias: cuando el título pide explícitamente "dejar de escribir fantasía", el modelo obedece más a menudo que el base.
- Límites de evaluación: las métricas automáticas son proxies basados en reglas y los resultados de juez LLM son solo indicativos.
- Licencia: Apache-2.0 para este modelo; conviene revisar la cadena de licencias del modelo base google/gemma-4-E4B-it antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP
- Adaptador LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-LoRA
- Versión GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-JP-Fantasy-SFT
- Demo en Spaces: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe completo: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Registro en W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
