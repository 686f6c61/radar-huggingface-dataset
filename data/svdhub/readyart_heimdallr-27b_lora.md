# svdhub/ReadyArt_Heimdallr-27B_LoRA

## Resumen

ReadyArt_Heimdallr-27B_LoRA es un adaptador LoRA extraído mediante descomposición en valores singulares (SVD) del modelo ReadyArt/Heimdallr-27B, que a su vez es un fine-tune de Qwen/Qwen3.8-27B. Lo publica el usuario svdhub en Hugging Face bajo licencia Apache 2.0. El adaptador se ha extraído a rango 128 y está pensado para reproducir el comportamiento del modelo completo sin necesidad de cargar los pesos íntegros del fine-tune original.

El modelo está orientado a roleplay conversacional, narrativa de fantasía oscura y contenido para adultos (las etiquetas incluyen nsfw, adult-content, explicit, erp y unaligned). No es un modelo de propósito general: su uso previsto es la generación creativa de diálogo y ficción interactiva, no tareas de razonamiento técnico, código o agentes.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de extracción de LoRA por SVD, una técnica que permite destilar un fine-tune completo en un adaptador de bajo rango y reducido tamaño (1,3 GB en el repositorio). Por otro, advierte de que el modelo base declarado, Qwen/Qwen3.8-27B, no es verificable como modelo público de Qwen, por lo que las especificaciones de arquitectura y contexto no pueden confirmarse a partir de la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer denso; arquitectura del modelo base no verificable |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base se anuncia como 27B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base fusionado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, rango 128) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de rango 128 obtenido por SVD a partir del fine-tune ReadyArt/Heimdallr-27B. La extracción por SVD aproxima las matrices de actualización del fine-tune completo con dos matrices de bajo rango, de modo que el adaptador puede aplicarse sobre los pesos del modelo base Qwen/Qwen3.8-27B. El repositorio ocupa 1,3 GB, coherente con un adaptador de rango relativamente alto sobre un modelo de 27B.

No se dispone de información sobre el dataset de entrenamiento del fine-tune original, el número de tokens utilizados, la composición de los datos ni si se aplicaron etapas de RLHF o DPO. La model card del adaptador es mínima y se limita a indicar la procedencia y el método de extracción. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal u otras) más allá del propio procedimiento de extracción por SVD.

## Capacidades

- Generación de texto conversacional multi-turno orientada a roleplay.
- Narrativa de ficción, en particular fantasía oscura y escenarios maduros.
- Diálogo de personaje con mantenimiento de persona y tono, segun el uso previsto del fine-tune.
- Generación de contenido explícito para adultos (etiquetas nsfw, adult-content, explicit, erp).
- Comportamiento "unaligned" declarado por el autor, es decir, sin los filtros de alineamiento habituales del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Roleplay conversacional de larga duración: el adaptador reproduce el estilo del fine-tune Heimdallr sobre el modelo base, adecuado para sesiones de interpretación de personaje con continuidad narrativa.
- Escritura asistida de ficción: generación de escenas y diálogos en géneros de fantasía oscura, aprovechando el ajuste específico del fine-tune frente al modelo base sin adaptar.
- Motores de novela visual o videojuego narrativo: integración del adaptador en un pipeline que cargue Qwen/Qwen3.8-27B y aplique el LoRA para generar respuestas de personajes no jugadores.
- Investigación sobre extracción de LoRA por SVD: el adaptador sirve como caso de estudio para medir la fidelidad de la aproximación a rango 128 frente al fine-tune completo.
- Experimentación con modelos "unaligned": útil para estudiar el comportamiento de modelos sin alineamiento en entornos controlados de investigación.
- Despliegue con requisitos de almacenamiento reducidos: al ser un adaptador de 1,3 GB, permite distribuir el ajuste de comportamiento sin redistribuir los pesos completos del fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 1,3 GB en disco, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.8-27B completo.
- VRAM estimada para el modelo base en precisión completa (BF16): aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 27-30 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 14-18 GB, lo que podría permitir su ejecución en GPUs de consumo con 24 GB (RTX 3090, RTX 4090) si el modelo base es compatible con la ruta de cuantización elegida.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con transformers + PEFT; la fusión previa del adaptador permite usar vLLM o TGI. La ruta llama.cpp/Ollama exigiría convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ReadyArt_Heimdallr-27B_LoRA (este) | Adaptador sobre base 27B | No disponible | Apache 2.0 | safetensors (LoRA r128) | Extraido por SVD; orientado a roleplay y contenido adulto |
| ReadyArt/Heimdallr-27B | 27B (declarado) | No disponible | No disponible | No disponible | Fine-tune completo del que se extrae el adaptador |
| Qwen/Qwen3.8-27B | 27B (declarado) | No disponible | No disponible | No disponible | Modelo base declarado; no verificable como publicacion oficial de Qwen |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría (modelos de roleplay de 27B). Los datos de parámetros y contexto del modelo base figuran como no disponibles porque la referencia Qwen/Qwen3.8-27B no puede confirmarse en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado como nsfw, explicit y adult-content; no es apto para menores ni para entornos sin control de acceso.
- Modelo "unaligned": el autor declara ausencia de alineamiento, por lo que puede producir contenido ofensivo, sesgado o inapropiado sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; en tareas de razonamiento o datos verificables su fiabilidad es desconocida.
- Modelo base no verificado: Qwen/Qwen3.8-27B no aparece como publicación oficial conocida de Qwen, por lo que arquitectura, contexto e idiomas no pueden confirmarse.
- Idiomas no documentados: no hay garantía de calidad fuera del idioma o idiomas usados en el fine-tune.
- Licencia Apache 2.0 declarada, pero la procedencia y los términos del fine-tune original (ReadyArt/Heimdallr-27B) no están documentados en la información disponible; conviene verificar antes de un uso comercial.
- Sin benchmarks ni evaluaciones publicadas: no hay métricas objetivas de calidad, seguridad o rendimiento.
- Repositorio sin descargas ni interacciones: no existe validación comunitaria del artefacto.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/svdhub/ReadyArt_Heimdallr-27B_LoRA
- Modelo del que se extrae: https://hf.co/ReadyArt/Heimdallr-27B
- Modelo base declarado: https://hf.co/Qwen/Qwen3.8-27B
