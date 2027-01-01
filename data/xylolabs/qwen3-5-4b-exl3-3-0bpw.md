# Xylolabs/Qwen3.5-4B-EXL3-3.0bpw

## Resumen
Xylolabs/Qwen3.5-4B-EXL3-3.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) de 3,0 bits por peso del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs. El checkpoint conserva la plantilla de chat original del modelo base y esta pensado para servir modelos de generacion de texto y conversacion con un consumo de VRAM reducido respecto al modelo en BF16.

La relevancia de este repositorio reside en que comprime un modelo de 4B nominales a un unico archivo de 3,567 GB, lo que permite cargarlo en GPUs de consumo con margen para cabeceras de atencion y cache KV. Incluye metricas de degradacion numericas frente al BF16 (divergencia KL y acuerdo top-1) medidas con ExLlamaV3 1.7.5 sobre NVIDIA H200, lo que permite evaluar el coste de la cuantizacion antes de desplegar.

No es un modelo entrenado sino una compilacion de pesos cuantizados: no se han publicado datos sobre arquitectura interna, tokens de entrenamiento ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; cuantizacion EXL3) |
| Parametros totales | 1.783.589.888 (metadatos del Hub; denominacion comercial 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 3,0 bits por peso (cuantizacion 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con exllamav3) |

## Arquitectura y entrenamiento
El repo distribuye pesos cuantizados en EXL3 (ExLlamaV3) del modelo Qwen/Qwen3.5-4B (commit `851bf6e806`). Segun los metadatos del Hub, los parametros de pesos completos ascienden a 1.783.589.888 y el tamano del repositorio es de 3,6 GB, correspondiente a un archivo `model.safetensors` de 3,567421 GB. La cuantizacion es de 3,0 bits por peso, etiquetada como 3-bit.

No se han publicado datos sobre el entrenamiento del modelo base en la informacion proporcionada (tokens, composicion del dataset, RLHF/DPO). La model card reporta unicamente la validacion de la cuantizacion: ExLlamaV3 1.7.5 ejecutado sobre NVIDIA H200 con 80 ventanas de WikiText-2, 40 conversaciones y 40 ventanas held-out, comparando contra BF16 con divergencia KL y acuerdo top-1. Se conserva la plantilla de chat original.

## Capacidades
- Generacion de texto y conversacion (pipeline `text-generation`, etiquetas `conversational` y `text-generation`).
- Uso con plantilla de chat original del modelo base.
- Inferencia con la libreria exllamav3 (EXL3).
- Capacidades de razonamiento, codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no indicados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Despliegue local en GPU de consumo: cargar el checkpoint en TabbyAPI con ExLlamaV3 permite servir un modelo conversacional de ~4B en aproximadamente 3,6 GB de pesos, dejando espacio de VRAM para cache KV y overhead de atencion.
- Asistente conversacional en estacion de trabajo: mediante la plantilla de chat original, integrable en herramientas tipo TabbyAPI para generar respuestas en un flujo de chat multturno (longitud de contexto no confirmada).
- Evaluacion de la perdida por cuantizacion: las metricas KL (WikiText-2, chat y held-out) publicadas permiten decidir si 3,0 bpw es aceptable frente al BF16 para un caso de uso concreto antes de invertir en despliegue.
- Prototipado rapido de aplicaciones de generacion de texto: el repo de 3,6 GB reduce tiempos de descarga y almacenamiento frente al modelo base en BF16.
- Bases para fine-tuning o servidores internos: al ser Apache-2.0, puede desplegarse sin restricciones de uso comercial documentadas en esta model card.
- Benchmark comparativo interno: usar la tabla de KL y acuerdo top-1 (Mean KL 0,1038; top-1 85,27%) como referencia para comparar cuantizaciones alternativas del mismo modelo.

## Benchmarks y rendimiento

| Metrica (ExLlamaV3 1.7.5, NVIDIA H200, frente a BF16) | Valor |
|---|---:|
| Tamano del archivo | 3,567421 GB |
| WikiText-2 KL (80 ventanas) | 0,076097360 |
| Chat KL (40 ventanas) | 0,150074488 |
| Held-out KL (40 ventanas) | 0,085226665 |
| Mean KL | 0,103799504 |
| Mean top-1 agreement | 85,27 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden unicamente la fidelidad de la cuantizacion frente al BF16.

## Requisitos de hardware
- VRAM estimada para pesos: ~3,6 GB (archivo `model.safetensors` de 3,567 GB); hay que sumar cache KV y overhead de ejecucion.
- GPU probada en la evaluacion de cuantizacion: NVIDIA H200.
- GPU recomendadas para produccion: cualquier GPU con al menos ~5-6 GB libres es suficiente en teoria para los pesos; la model card no publica requisitos oficiales.
- Compatibilidad con GPU de consumo: si, el tamano de pesos (3,6 GB) permite encajar en GPUs de consumo con 8-12 GB o mas, sujeto al overhead de la libreria y a la longitud de contexto.
- Opciones de despliegue: tabbyAPI (exllamav3), segun la model card. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-EXL3-3.0bpw | 1.783.589.888 | EXL3, 3,0 bpw | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en esta ficha | BF16 | no disponible | no disponible en esta ficha | Hugging Face |
| Otros formatos cuantizados de Qwen3.5-4B (GGUF, AWQ, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada otros modelos comparables con metricas publicadas para establecer una comparativa de rendimiento.

## Limitaciones y advertencias
- La cuantizacion introduce perdida: Mean KL de 0,1038 y acuerdo top-1 del 85,27% frente a BF16, con el peor caso en el conjunto de chat (Chat KL 0,1501). El Quality puede degradarse en tareas sensibles a precision.
- Compatibilidad restringida: solo declarada para exllamav3 / TabbyAPI. No se confirma soporte en otros motores.
- Idiomas, contexto, arquitectura y capacidades (razonamiento, codigo, tool calling) no estan especificados en el repo; no deben asumirse.
- Riesgo de alucinacion: el repo no publica evaluaciones de alucinacion ni de seguridad; debe validarse antes de uso en produccion.
- Sesgos: no disponibles.
- Estado temprano: 0 descargas y 0 likes en el momento de la consulta, creado el 2027-01-01; el repo no ha sido validado por la comunidad.
- Licencia Apache-2.0: sin restricciones comerciales documentadas; revisar LICENSE y NOTICE del repo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- TabbyAPI (repositorio): https://github.com/theroyallab/tabbyAPI
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md
- CSV de precision (referenciado en la model card): accuracy-by-size.csv
- Repositorio de assets Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
