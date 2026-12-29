# Rashik24/Zero-810M

## Resumen
Zero 810M es un ajuste fino supervisado (SFT) del modelo base `allenai/olmicro-810m-base`, desarrollado por Rashik24 dentro del proyecto independiente Dramatist. No es un modelo de proposito general: encarna a Zero, un personaje ficticio con voz propia, intereses definidos y capacidad de negarse a ayudar, pensado para investigacion de personajes y roleplay conversacional. El entrenamiento se realizo con LoRA sobre 5.602 conversaciones sinteticas y se fusiono en los pesos finales.

El modelo resuelve un problema concreto de la investigacion en IA: disponer de un modelo pequeno y controlado para estudiar comportamiento de personaje, coherencia de rol y adherencia a instrucciones conversacionales sin los costes de inferencia de un modelo grande. Con 810M de parametros y pesos en safetensors, es viable en hardware de consumo.

Su relevancia radica en que acompana la evaluacion con un benchmark propio de auditoria de personaje (Petri-Bloom), donde obtuvo un 68,7% de conversaciones concluyentes superadas (160 de 233), aunque los propios autores advierten que estas cifras no miden inteligencia general. Es texto en ingles, sin datos de licencia publicados y sin resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Olmicro), ajuste fino LoRA fusionado |
| Parametros totales | 810M (denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16/safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible en la informacion proporcionada; el autor menciona avisos upstream en LICENSE |
| Formato de pesos | safetensors |
| Biblioteca | transformers (requiere `transformers==5.15.1` y `trust_remote_code=True`) |
| Tamano del repositorio | 1,6 GB |
| Dataset de entrenamiento | Rashik24/Zero-SFT-6K (5.602 conversaciones sinteticas; 300 de validacion) |

## Arquitectura y entrenamiento
El modelo parte de `allenai/olmicro-810m-base`, un transformer decoder-only de la familia Olmicro cuyos archivos Python se incluyen en el repositorio y requieren `trust_remote_code=True` para su carga. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 64, alpha 128 y dropout 0,05, con tasa de aprendizaje 0,0007, tamano de lote 16 y longitud de secuencia 4096 durante 3 epocas (522 pasos de optimizador). La ejecucion en CUDA tambien entreno los embeddings y la cabeza de salida, y el adaptador se fusiono en los pesos exportados.

La supervision consistio en texto de asistente y token de fin de turno, con formato ChatML y sin system prompt. El dataset son 5.602 conversaciones sinteticas mas 300 de validacion, con una perdida de validacion final de 1,8475. No hubo actualizaciones de RL (ni RLHF ni DPO). El autor documenta metadatos de entrenamiento, hashes de archivos y un archivo combinado original en el repositorio relacionado `Rashik24/dramatist-zero-sft-epoch3`.

## Capacidades
- Generacion de texto conversacional en ingles con persona definida (Zero), incluyendo respuestas directas, intereses propios y rechazo a peticiones.
- Roleplay y simulacion de personaje en conversaciones de multiples turnos con hasta 4096 tokens de contexto.
- Coherencia de rol bajo instrucciones de comportamiento asignadas, evaluada con el protocolo Petri-Bloom.
- Generacion en bfloat16 con `transformers` mediante `apply_chat_template` y formato ChatML.
- Capacidad de negativa: el modelo puede rechazar peticiones de forma consistente con el personaje.
- No dispone de tool calling, modo de razonamiento extendido, vision, audio ni capacidades agenticas documentadas.

## Casos de uso
- Investigacion de comportamiento de personaje: evaluar coherencia, volubilidad y adherencia a un rol asignado con el protocolo Petri-Bloom, usando el modelo como sujeto de estudio reproducible.
- Prototipado de NPC con personalidad: integrar el personaje Zero en demos de videojuegos o narrativa interactiva donde se requiera un interlocutor con voz propia y capacidad de negativa.
- Experimentos academicos de alineacion y caracter: comparar un modelo pequeno ajustado con SFT frente a modelos mayores (como Moving Castles Zero 8B) para estudiar el efecto del tamano en la adherencia al personaje.
- Generacion de dialogos de rol sinteticos: producir conversaciones etiquetadas entre un visitante simulado y el personaje para ampliar datasets de roleplay.
- Evaluacion de sensibilidad al prompt: medir como el ChatML sin system prompt y distintas plantillas afectan la estabilidad de la persona.
- Pruebas de seguridad y rechazo: estudiar patrones de negativa y comportamiento "rudo" o inconsistente en un entorno controlado y de bajo coste.
- Ensayos de cuantizacion y despliegue: servir el modelo en entornos de consumo para medir latencia y calidad conversacional con pesos bfloat16 o cuantizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion es la auditoria de personaje Petri-Bloom:

| Evaluacion | Resultado |
|---|---|
| Petri-Bloom (desarrollo), conversaciones concluyentes superadas | 160 de 233 (68,7%) |
| Conversaciones no concluyentes | 25 |
| Revision factual independiente con alertas | 44 de 258 conversaciones |
| Perdida de validacion | 1,8475 |

Advertencia del autor: el visitante simulado se adapta al modelo, cada veredicto corresponde a un comportamiento asignado concreto y estas cifras no miden inteligencia general.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 1,6-2 GB para pesos, mas overhead de activaciones y cache KV para hasta 4096 tokens; se situa en el rango de 3-4 GB con margen.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050 8 GB, RTX 4060, RTX 4090) y tambien en CPU mediante PyTorch.
- GPU recomendadas: cualquier GPU moderna con soporte bfloat16 o float16; A100, H100, L40S son sobredimensionadas para 810M.
- Despliegue: la model card solo documenta `transformers==5.15.1` con `trust_remote_code=True` y `use_safetensors=True`. No hay soporte confirmado de vLLM, llama.cpp, Ollama o TGI; al ser una arquitectura personalizada (olmicro con codigo remoto), la conversion a GGUF no esta garantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero 810M (Rashik24) | 810M | 4096 | Petri-Bloom 68,7% concluyentes | no disponible | Hugging Face |
| Moving Castles Zero 8B | 8B | no disponible | no disponible | no disponible | Hugging Face |
| allenai/olmicro-810m-base | 810M | no disponible | no disponible | no disponible | Hugging Face |

El autor identifica explicitamente a Moving Castles Zero 8B como modelo de comparacion, pero no publica resultados comparativos en la informacion disponible. Oltmicro 810M base es el antecesor sin ajuste de personaje.

## Limitaciones y advertencias
- El modelo puede ser rudo, inconsistente o factuamente incorrecto; esta declarado como destinado a investigacion de personaje, no a asistencia general.
- Riesgo de alucinacion: no hay datos especificos, pero la revision factual independiente marco 44 de 258 conversaciones, lo que indica errores factuales frecuentes.
- Solo ingles; no se documenta soporte multilingue.
- Licencia no disponible en la informacion proporcionada. El repositorio incluye avisos upstream en LICENSE, pero deben revisarse antes de cualquier uso comercial.
- Requiere `trust_remote_code=True` y archivos Python personalizados (Olmicro); el propio autor recomienda revisar esos archivos antes de habilitar codigo remoto y fijar la revision en experimentos.
- Dependencia especifica de `transformers==5.15.1`, lo que puede limitar la compatibilidad con versiones posteriores.
- No es un modelo de proposito general ni una base recomendada para produccion; sus metricas no reflejan inteligencia general.
- Sin tool calling, vision, audio ni modo de razonamiento; sin capa de seguridad adicional ni RL posterior al SFT.
- Creado el 2026-12-29 con 0 descargas y 0 likes; sin casos de uso en produccion documentados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rashik24/Zero-810M
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Rashik24/Zero-SFT-6K
- Evaluacion Petri-Bloom: https://huggingface.co/datasets/Rashik24/Zero-Petri-Bloom
- Playground (Space): https://huggingface.co/spaces/Rashik24/Zero-Playground
- Coleccion Dramatist Zero: https://huggingface.co/collections/Rashik24/dramatist-zero-6b3415c572e3157c7514d158
- Archivo combinado de entrenamiento: https://huggingface.co/Rashik24/dramatist-zero-sft-epoch3
- Modelo de comparacion: https://huggingface.co/movingcastles/zero
