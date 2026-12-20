# OSMIA/OSM-IA-mistral-7b-uncensored-mlx-4Bit

## Resumen

OSM-IA-mistral-7b-uncensored-mlx-4Bit es una conversion al formato MLX (4 bits) del modelo luvGPT/mistral-7b-uncensored, un fine-tuning de Mistral 7B orientado a generar contenido sin las restricciones de seguridad habituales. El repositorio pertenece al usuario OSMIA y se presenta explicitamente como un re-upload del trabajo original de NotAnotherUsername2, que a su vez convirtio el modelo base a MLX usando mlx-lm 0.22.1.

La relevancia de esta ficha es acotada: se trata de una cuantizacion de 4 bits pensada para ejecucion local en hardware Apple Silicon mediante el framework MLX, no de un modelo nuevo. La model card no documenta datos de entrenamiento, benchmarks ni detalles del proceso de fine-tuning, por lo que la evaluacion tecnica queda limitada a la informacion estructural disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral 7B) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 4,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Mistral, segun los tags del repositorio. La model card no describe la arquitectura interna, el numero de capas, dimensiones ni el esquema de atencion. Tampoco se documenta el proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset (el unico dataset referenciado es "open-source-texts", sin detalles), ni sobre si se aplicaron tecnicas de RLHF, DPO o similar.

El unico dato tecnico verificable es el pipeline de conversion: el modelo luvGPT/mistral-7b-uncensored fue convertido a MLX por NotAnotherUsername2 con mlx-lm 0.22.1 y cuantizado a 4 bits. No se detalla el metodo de cuantizacion (por ejemplo, group size o esquema de precision por capa).

## Capacidades

- Generacion de texto conversacional en ingles.
- Fine-tuning orientado a eliminar filtros de contenido ("uncensored"), con la etiqueta nsfw y la marca not-for-all-audiences.
- No hay informacion sobre soporte de tool calling, function calling ni agentes.
- No hay informacion sobre modo de razonamiento, etiquetas think, vision o audio.
- Capacidad multilingue limitada al ingles segun el campo language.

## Casos de uso

- Generacion de texto local en Apple Silicon: el formato MLX y la cuantizacion de 4 bits permiten ejecutar el modelo en Macs con memoria unificada, usando mlx-lm como libreria de inferencia.
- Experimentacion con modelos sin filtros de contenido: util para investigacion sobre comportamiento de modelos fine-tuneados para reducir rechazos, siempre dentro de los limites legales y eticos del usuario.
- Prototipado de asistentes conversacionales en ingles: el modelo puede servir como base para pruebas de generacion de dialogo multirrol en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: al ser una conversion 4-bit de un modelo conocido, permite medir la degradacion de calidad frente al modelo original en tareas de generacion de texto.
- Generacion creativa sin restricciones: escritura de ficcion o contenido narrativo donde el usuario quiere evitar los filtros habituales de los modelos alineados.
- Docencia y analisis de riesgos: estudio de como los fine-tunings "uncensored" afectan a la seguridad y a la calidad de las respuestas en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamano del repo es de 4,1 GB, lo que da una referencia aproximada del peso en disco de la cuantizacion 4-bit, pero no se confirma el consumo en memoria en inferencia.
- GPU recomendadas: no disponible. El formato MLX esta disenado para Apple Silicon (chips M1, M2, M3 y superiores con memoria unificada).
- Compatibilidad con GPU consumer: no disponible para GPU NVIDIA o AMD; el uso previsto es en Mac con Apple Silicon.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OSM-IA-mistral-7b-uncensored-mlx-4Bit | no disponible | no disponible | MLX 4-bit | apache-2.0 | Re-upload de una conversion MLX |
| luvGPT/mistral-7b-uncensored | no disponible | no disponible | safetensors (original) | no disponible | Modelo base del que deriva |
| NotAnotherUsername2/mistral-7b-uncensored-mlx-4Bit | no disponible | no disponible | MLX 4-bit | no disponible | Conversion original |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- Modelo marcado como uncensored y nsfw: puede generar contenido sensible, ofensivo o inapropiado; no es apto para audiencias generales (not-for-all-audiences).
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la fiabilidad factual.
- Solo ingles: no se garantiza calidad en otros idiomas.
- Licencia apache-2.0 declarada, pero el modelo base y la conversion original no detallan sus terminos; conviene verificar la cadena de licencias antes de uso comercial.
- Sin documentacion de entrenamiento ni de cuantizacion: la calidad de la version 4-bit frente al original no esta medida.
- Repositorio con muy poca traccion (69 descargas, 0 likes) y sin mantenimiento documentado; no se recomienda como dependencia de produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-mistral-7b-uncensored-mlx-4Bit
- Conversion original: https://huggingface.co/NotAnotherUsername2/mistral-7b-uncensored-mlx-4Bit
- Modelo base: https://huggingface.co/luvGPT/mistral-7b-uncensored
- Discord del autor: https://discord.gg/hKrYsatX9X
