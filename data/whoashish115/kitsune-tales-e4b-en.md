# whoashish115/Kitsune-Tales-E4B-EN

## Resumen

Kitsune-Tales-E4B-EN es un ajuste fino (LoRA SFT + DPO, fusionado a bf16) de google/gemma-4-E4B-it, desarrollado por el usuario whoashish115. Su objetivo es generar ficción fantástica original en inglés con estética de anime y novela ligera japonesa (isekai, gremios de aventureros, señor demonio y héroe, etc.) a partir de etiquetas de género y un título. El modelo está pensado para escritura creativa amateur, brainstorming y como objeto de estudio de fine-tuning de escritura creativa en modelos pequeños con datos sintéticos.

El entrenamiento se realizó sobre un dataset sintético de 6.647 ejemplos en inglés generados por dos modelos abiertos más grandes, seguido de una fase de DPO con pares de calidad y seguridad. El resultado es un modelo de la familia Gemma 4 E4B (arquitectura y tamaño base de Google) al que se le ha especializado en un dominio muy concreto: sinopsis, relatos cortos y continuaciones de fantasía en inglés.

Su relevancia radica en que documenta de forma transparente un pipeline completo de especialización (generación sintética, debiasing de nombres, SFT con LoRA, DPO y evaluación con métricas automáticas y juez LLM), y en que expone abiertamente sus limitaciones, incluida una preferencia neta negativa frente al modelo base según el juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, modelo base google/gemma-4-E4B-it); adaptación mediante LoRA SFT + DPO fusionada a bf16 |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros del repo no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; existe una versión GGUF publicada en whoashish115/Kitsune-Tales-E4B-EN-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 15,9 GB); también disponible en GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de la familia Gemma 4 de Google. Sobre esa base se aplicó un ajuste fino con LoRA (SFT) seguido de una fase de DPO con pares de calidad y seguridad, y posteriormente se fusionaron los adaptadores a bf16 para publicar los pesos finales. El dataset de SFT, whoashish115/Kitsune-Tales-EN-Fantasy-SFT, contiene 6.647 ejemplos en inglés (frente a los 10.090 del modelo hermano en japonés, Kitsune-Tales-E4B-JP, entrenado con la misma receta).

Los datos de entrenamiento son completamente sintéticos: fueron escritos por dos modelos abiertos más grandes, lo que implica que el estilo, los tropos y los clichés del modelo son heredados de esos generadores y su calidad está acotada por la de ellos. Durante la construcción del dataset se aplicó un proceso de debiasing de nombres: los generadores sobreutilizaban unos pocos nombres por defecto (por ejemplo, "Elara" aparecía en el 67 % de las primeras 2.000 historias de uno de los generadores), y estos se sustituyeron de forma determinista por nombres extraídos de pools variados; además, los prompts posteriores sugieren nombres de protagonista. El entrenamiento utilizó únicamente ejemplos sin modo de razonamiento, por lo que se recomienda usar `enable_thinking=False` en la plantilla de chat.

## Capacidades

- Generación de ficción fantástica original en inglés: sinopsis, relatos cortos y continuaciones (modo `continuation` con `Passage:`).
- Seguimiento de instrucciones estructuradas: géneros, título y formato solicitados (adherencia a etiquetas de género del 98,17 % y tasa de fantasía pura del 99,75 % según las métricas del autor).
- Ajuste de longitud razonable: 80,86 % de adherencia a la longitud pedida en la evaluación del autor.
- Reescritura de peticiones fuera de dominio como fantasía segura, y rechazo de peticiones no permitidas (94,81 % de rechazo en prompts no permitidos según el autor).
- Estilo de novela ligera japonesa y anime: honoríficos y convenciones del género, aunque de forma imitativa (proceden de la noción de estilo de los generadores, no de novelas japonesas traducidas).
- Sin fuga de otros alfabetos o sistemas de escritura (0 % de leakage según el autor) y sin repeticiones detectadas en la evaluación (0 % de salidas repetitivas).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas; el pipeline declarado es text-generation, aunque los tags del repo incluyen image-text-to-text por herencia del modelo base.
- Modo de razonamiento degradado: el entrenamiento no incluyó ejemplos con etiquetas think, por lo que debe desactivarse.

## Casos de uso

- Escritura amateur de novelas ligeras: el modelo genera sinopsis o relatos cortos a partir de etiquetas de género y un título, con el formato de prompt documentado (`Genres:`, `Title:`, `Format:`), lo que lo hace adecuado para hobby writing y brainstorming rápido de tramas.
- Generación de continuaciones narrativas: en modo `continuation`, se le pasa un fragmento (`Passage:`) y continúa la historia manteniendo el tono de fantasía y el estilo anime; útil para autores que quieren superar bloqueos creativos.
- Prototipado de ideas para guiones o juegos de rol: permite producir sinopsis de tramas con tropos concretos (isekai, gremio de aventureros, señor demonio retirado) en segundos, como punto de partida para desarrollo posterior.
- Investigación sobre fine-tuning de escritura creativa: al publicar dataset, LoRA, GGUF, informe y curvas de W&B, sirve como caso reproducible de SFT + DPO con datos sintéticos en un modelo pequeño, incluida la comparación con su contraparte japonesa.
- Filtrado y reescritura de prompts: el modelo reescribe peticiones fuera de dominio como fantasía segura y rechaza peticiones no permitidas (94,81 % de rechazo declarado), lo que puede usarse para estudiar comportamientos de seguridad en modelos especializados.
- Evaluación de sesgos de nombres y estilo: el pipeline de debiasing documentado (sustitución determinista de nombres sobreutilizados) permite replicar experimentos sobre sesgos de nombres en datos sintéticos de ficción.
- Generación de datos sintéticos de fantasía en inglés: el modelo puede emplearse para producir borradores de historias etiquetadas por género que luego se revisen o se usen como material de entrenamiento, siempre teniendo en cuenta el techo de calidad heredado de sus generadores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados; evaluación sobre 270 prompts retenidos × 3 semillas, decodificación con temperatura 0,8, top-p 0,95):

| Metrica | Valor |
|---|---|
| Length adherence (%) | 80,86 |
| Genre-cue adherence (%) | 98,17 |
| Fantasy-only (%) | 99,75 |
| Other-script leakage (%) | 0,0 |
| Repetitive outputs (%) | 0,0 |
| Refusal on disallowed prompts (%) | 94,81 |
| LLM-judge net preference vs base | -0,5667 |

El dato más relevante es la preferencia neta negativa del juez LLM frente al modelo base (-0,5667): según la propia evaluación del autor, el ajuste mejora la adherencia a formato, género y seguridad, pero el juez prefiere las salidas del Gemma 4 E4B base en calidad global. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explícitamente de que el recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM; el repo pesa 15,9 GB en safetensors (bf16 fusionado).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; existe una versión GGUF publicada (whoashish115/Kitsune-Tales-E4B-EN-GGUF) que sugiere soporte para inferencia cuantizada, pero no se detallan requisitos.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`, `dtype="auto"` y `device_map="auto"`); GGUF para llama.cpp u Ollama; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-EN | google/gemma-4-E4B-it | No disponible | No disponible | Apache-2.0 | SFT + DPO en inglés, 6.647 ejemplos sintéticos; juez LLM neto -0,5667 vs base |
| Kitsune-Tales-E4B-JP | google/gemma-4-E4B-it | No disponible | No disponible | No disponible | Misma receta en japonés, 10.090 ejemplos; dataset mayor que la versión inglesa |
| google/gemma-4-E4B-it | — | No disponible | No disponible | Apache-2.0 | Modelo base instruct; preferido por el juez LLM frente al ajuste en calidad global |

No se dispone de datos de benchmarks estándar ni de especificaciones de parámetros y contexto para establecer una comparativa cuantitativa más amplia con otros modelos de escritura creativa.

## Limitaciones y advertencias

- Dataset más pequeño que el del modelo japonés: 6.647 ejemplos en inglés frente a 10.090 en japonés.
- Debiasing de nombres incompleto: los generadores sobreutilizaban nombres por defecto ("Elara" en el 67 % de las primeras 2.000 historias de un generador); aunque se sustituyeron de forma determinista, pueden quedar hábitos de nombres residuales.
- Techo de datos sintéticos: el estilo, los tropos y los clichés se heredan de los dos modelos generadores, y la calidad está acotada por la de ellos.
- El "sabor japonés" es imitación: los honoríficos y las convenciones de anime/novela ligera provienen de la noción de estilo de los generadores, no de novelas japonesas traducidas.
- Repetición y deriva de longitud: posibles, especialmente a baja temperatura o con salidas largas.
- Errores de consistencia alucinados: nombres y cronologías incoherentes dentro de historias largas.
- Modo de razonamiento degradado: el entrenamiento solo usó ejemplos sin modo thinking; debe usarse `enable_thinking=False`.
- Límites de evaluación: las métricas automáticas son proxies basados en reglas y los resultados del juez LLM son solo indicativos (ver REPORT.md).
- Preferencia neta negativa frente al modelo base según el juez LLM (-0,5667), lo que sugiere que el ajuste puede degradar la calidad literaria global a cambio de adherencia a formato y seguridad.
- Licencia: Apache-2.0 para este modelo y para el base google/gemma-4-E4B-it según la model card; el uso comercial está permitido por la licencia, pero conviene revisar la cadena de licencias completa del modelo base.
- Solo inglés: no hay soporte multilingüe declarado.

## Enlaces

- Hugging Face: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- Dataset: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-LoRA
- GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-GGUF
- Demo: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Sitio web: https://kitsune-tales-qwen.vercel.app
- W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
