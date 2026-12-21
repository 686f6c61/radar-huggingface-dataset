# yhavinga/gemma-4-31b-it-en-nl-grpo-lora

## Resumen

`yhavinga/gemma-4-31b-it-en-nl-grpo-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `google/gemma-4-31B-it` para la tarea de traducción inglés→neerlandés. Lo desarrolla el usuario de Hugging Face `yhavinga` y su objetivo es reducir el "translationese" (calcos sintácticos del inglés) en las traducciones al neerlandés, mejorando la naturalidad e idiomaticidad sin sacrificar la fidelidad respecto al texto original.

El adaptador se ha entrenado con aprendizaje por refuerzo online GRPO (variante Dr. GRPO, que elimina la división por desviación estándar en el cálculo de ventajas de grupo), partiendo del modelo ya ajustado a instrucciones. En cada iteración se muestrean 8 traducciones por fuente (temperatura 1,0) sobre 512 textos en inglés de entre 20 y 256 tokens, extraídos de cinco corpus de back-translation.

Es relevante ahora porque el autor lo ha marcado como **deprecado**: ha sido sustituido por `yhavinga/gemma-4-31b-translate-en-nl` (pesos completos en `bfloat16`) y su versión GGUF. Este repositorio se mantiene por reproducibilidad y para despliegues multi-LoRA que intercambian en caliente un adaptador PEFT de ~1,9 GB sobre un servidor con `google/gemma-4-31B-it` sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 31B-it) + adaptador LoRA (PEFT) |
| Parametros totales | ~31B en el modelo base; adaptador LoRA de ~1,9 GB (tamaño del repo: 1,0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al adaptador; existen versiones GGUF del adaptador fusionado (Q4_K_M, Q8_0) en repositorios hermanos |
| Idiomas soportados | Inglés (origen) y neerlandés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (adaptador); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer decoder-only de aproximadamente 31B parámetros. El entrenamiento utiliza **online GRPO** (Dr. GRPO), un método de optimización por política que calcula ventajas de grupo sin dividir por la desviación estándar. En cada iteración se generaron 8 traducciones por cada una de las 512 fuentes en inglés (temperatura 1,0), con pasajes de 20 a 256 tokens muestreados sin solapamiento entre iteraciones.

Las fuentes de entrenamiento provienen de cinco datasets de back-translation inglés→neerlandés del mismo autor: `fineweb-2-bt-en-nl-gemma4`, `handelingen-tweede-kamer-bt-en-nl-gemma4`, `openraadsinformatie-bt-en-nl-gemma4`, `rijksoverheid-websites-bt-en-nl-gemma4` y `rechtspraak-bt-en-nl-gemma4`, además del dataset `flan-nl`. El entrenamiento se realiza con el modo de razonamiento desactivado (por defecto en el modelo base) y el prompt de traducción va en un único turno de usuario.

## Capacidades

- Traducción inglés→neerlandés con énfasis en naturalidad e idiomaticidad, evitando calcos sintácticos.
- Preservación de nombres propios, números, detalles, matices, tono y formato (párrafos, saltos de línea).
- Funciona con decodificación greedy (temperatura 0) y también genera candidatos más diversos que el modelo base al muestrear (por ejemplo, temperatura 1,0 para reranking best-of-N).
- Salida directa de la traducción sin explicaciones ni comentarios, según el prompt recomendado.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- **Traducción de documentación técnica y guías para desarrolladores**: el adaptador traduce textos en inglés a neerlandés idiomático manteniendo terminología, nombres de API y bloques de formato; el prompt exige conservar detalles y estructura, lo que encaja con documentación con código y listas.
- **Localización de sitios web institucionales**: los datasets de entrenamiento incluyen webs de gobierno (`rijksoverheid-websites-bt-en-nl-gemma4`), por lo que el adaptador es adecuado para traducir contenido administrativo y legal con registro formal.
- **Traducción de actas parlamentarias y documentos públicos**: los corpus `handelingen-tweede-kamer-bt-en-nl-gemma4` y `openraadsinformatie-bt-en-nl-gemma4` cubren este dominio, lo que reduce el "translationese" en textos institucionales largos.
- **Traducción de resoluciones judiciales**: el dataset `rechtspraak-bt-en-nl-gemma4` entrena el adaptador sobre lenguaje jurídico, útil para traducir sentencias o expedientes manteniendo terminología legal.
- **Generación de candidatos para reranking**: al muestrear a temperatura 1,0 se obtienen múltiples traducciones diversas; un sistema de reranking best-of-N puede seleccionar la mejor, aprovechando el entrenamiento RL.
- **Despliegue multi-LoRA en servidor compartido**: al ser un adaptador PEFT de ~1,9 GB, puede intercambiarse en caliente sobre un único servidor con `google/gemma-4-31B-it`, útil cuando se sirven varias tareas de traducción o dominios desde la misma instancia base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo base en `bfloat16` requiere aproximadamente 62 GB de memoria de acelerador o CPU, según indica la model card.
- **GPU recomendadas**: A100 80 GB, H100 80 GB o configuraciones multi-GPU; una RTX 4090 (24 GB) no puede alojar el modelo base en `bfloat16`.
- **Consumer GPU**: no cabe en GPU de consumo en precisión completa; las versiones GGUF del adaptador fusionado (`Q4_K_M`, `Q8_0`) del repositorio hermano `yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF` permiten ejecución en `llama.cpp` y LM Studio con requisitos menores.
- **Opciones de despliegue**: `transformers` + `peft` (como en el ejemplo de la model card), GGUF con `llama.cpp` y LM Studio (usando el repositorio GGUF fusionado), y fusión del adaptador (`merge_and_unload()`) para inferencia más rápida.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-it-en-nl-grpo-lora` (este) | ~31B base + LoRA ~1,9 GB | No disponible | Sin benchmarks publicados | Apache 2.0 | Deprecado |
| `yhavinga/gemma-4-31b-translate-en-nl` | ~31B (30,7B LM) | No disponible | Sin benchmarks publicados; sucesor recomendado con 2,28B tokens de continued pretraining | No disponible en la informacion | Recomendado |
| `yhavinga/gemma-4-31b-it-en-nl-lora` | ~31B base + LoRA | No disponible | Sin benchmarks publicados; entrenado con SFT best-of-8 filtrado por juez | No disponible en la informacion | Alternativa |
| `google/gemma-4-31B-it` (base) | ~31B | No disponible | Sin benchmarks publicados en la informacion | No disponible en la informacion | Base |

## Limitaciones y advertencias

- **Deprecado**: el autor recomienda usar `yhavinga/gemma-4-31b-translate-en-nl` (pesos completos) o su versión GGUF; este repositorio solo se mantiene por reproducibilidad y para despliegues multi-LoRA.
- **Restricción de idiomas**: entrenado y pensado exclusivamente para inglés→neerlandés; no se documenta calidad en otras direcciones o pares.
- **Riesgo de alucinación**: no se documenta evaluación de fidelidad cuantitativa; el prompt exige no añadir ni omitir contenido, pero no hay métricas publicadas.
- **Contexto**: no se especifica la longitud de contexto del modelo base en la información disponible.
- **Licencia**: Apache 2.0 para el adaptador; el uso comercial debe verificar además la licencia del modelo base `google/gemma-4-31B-it`.
- **Prompt obligatorio**: el adaptador está entrenado con un prompt específico de un solo turno; desviarse de ese formato puede degradar la calidad.
- **Modo de razonamiento**: debe usarse con el modo de razonamiento desactivado (por defecto en el modelo base).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Sucesor recomendado (pesos completos): https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Sucesor GGUF: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl-GGUF
- Adaptador fusionado GGUF: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Adaptador SFT best-of-8: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- GGUF del SFT best-of-8: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Colección de traductores inglés→neerlandés: https://huggingface.co/collections/yhavinga/gemma-4-31b-englishdutch-translators-6b0953b29019075d9704f0a0
- Colección de datasets de back-translation: https://huggingface.co/collections/yhavinga/englishdutch-back-translation-datasets-gemma
