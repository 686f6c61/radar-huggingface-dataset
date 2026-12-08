# Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-7B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicada por Outlier-Ai para su ejecucion local en Apple Silicon. El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2 de 7.615.616.512 parametros, entrenado para generar cadenas de razonamiento (chain-of-thought) antes de responder. Esta conversion no altera los pesos originales: solo cambia el formato en disco a safetensors MLX 4-bit con group size 64 y cuantizacion simetrica, e incluye config.json, tokenizer y chat_template.jinja.

El interes practico de esta ficha es que permite ejecutar un modelo de razonamiento de 7B en un Mac con memoria unificada, sin GPU dedicada ni conexion a la nube. El repositorio ocupa 4.3 GB, por lo que cabe en equipos con 8-16 GB de RAM unificada. La licencia es MIT, heredada del modelo base, lo que facilita el uso comercial. La libreria de referencia es mlx-lm 0.31.x.

La relevancia actual radica en la combinacion de tres factores: un modelo de razonamiento con soporte declarado de function calling y modo thinking, una cuantizacion 4-bit que reduce el peso a menos de la mitad respecto a los pesos en bf16, y un ecosistema (MLX + app Outlier) orientado a inferencia privada y offline en macOS arm64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con destilacion de razonamiento de DeepSeek-R1 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit, group size 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX 4-bit), shards multiples; incluye config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros. DeepSeek-R1-Distill-Qwen-7B se obtiene destilando el comportamiento de razonamiento de DeepSeek-R1 sobre esta arquitectura: el modelo aprende a emitir cadenas de pensamiento antes de la respuesta final, siguiendo el estilo de las etiquetas think que emplea la familia R1. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de las etapas de RLHF o DPO aplicadas al destilado.

La conversion de Outlier-Ai no modifica la arquitectura ni el entrenamiento: unicamente repaqueta los pesos en safetensors MLX 4-bit con group size 64 y cuantizacion simetrica, y anade el chat template y el tokenizer necesarios para mlx-lm. El resultado es compatible con mlx-lm 0.31.x y se carga directamente con `mlx_lm.load`. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en esta conversion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (chat_template.jinja incluido).
- Razonamiento explicito en modo thinking: el modelo produce cadenas de pensamiento antes de la respuesta final, siguiendo el estilo de las etiquetas think de la familia R1.
- Razonamiento matematico y resolucion de problemas verbales y de logica (los ejemplos de la model card incluyen problemas de ratios, cuadriculas logicas y problemas de encuentro de trenes).
- Generacion de codigo, heredada del modelo base destilado de Qwen2.
- Soporte declarado de function calling / tool calling (tag `function-calling`).
- Capacidades multilingues en diez idiomas: ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe.
- Ejecucion local y offline en Apple Silicon (tags `no-cloud`, `offline`, `on-device`, `private`).
- Integracion con la app Outlier para macOS arm64 mediante selector de modelos MLX compatibles.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo resuelve problemas verbales paso a paso mostrando la cadena de pensamiento, util para herramientas de estudio o validacion de calculos sin enviar datos a la nube.
- Asistente de codigo en el portatil: al ejecutarse en un MacBook con MLX, permite autocompletar y explicar fragmentos de codigo en entornos sin conexion o con requisitos de privacidad estrictos.
- Automatizacion de agentes con function calling: el soporte declarado de tool calling permite integrarlo en flujos multi-paso que consultan APIs locales o ejecutan acciones, siempre que se valide el formato de llamada generado.
- Procesamiento de documentos confidenciales: al ser inferencia on-device con licencia MIT, encaja en flujos donde el texto no puede salir del equipo (legal, salud, auditoria interna).
- Prototipado rapido de aplicaciones de razonamiento: con `mlx-lm` y unas pocas lineas de Python se puede montar un endpoint local para probar prompts de chain-of-thought antes de invertir en infraestructura GPU.
- Educacion y divulgacion: el modo thinking hace visible el razonamiento intermedio, lo que resulta didactico para explicar como razonan los modelos destilados de R1.
- Uso multilingue ligero: cubre diez idiomas, adecuado para tareas de traduccion o atencion al cliente en espanol, frances, portugues, aleman, etc., con la cautela de validar la calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a outlier.host/benchmarks para cifras de MMLU, HumanEval y tokens por segundo en Macs de la serie M, pero esos datos no se incluyen en el repositorio ni en la informacion proporcionada, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 4.3 GB en 4-bit; en la practica se recomienda reservar al menos 6-8 GB de memoria unificada para pesos, KV cache y overhead de mlx-lm.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Apple Silicon (M1, M2, M3, M4) con Metal.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; con 16 GB se dispone de margen para contextos largos.
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI `python -m mlx_lm.generate` o API Python `mlx_lm.load`), y la app Outlier para macOS arm64 (instalable via `brew install --cask outlier-host/tap/outlier`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del chip M-series concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (este) | 7.615.616.512 | no disponible | MLX 4-bit safetensors | MIT | Hugging Face, app Outlier |
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit (Outlier-Ai) | no disponible en la informacion | no disponible | MLX 4-bit safetensors | MIT (heredada) | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B-MLX-4bit (Outlier-Ai) | no disponible en la informacion | no disponible | MLX 4-bit safetensors | MIT (heredada) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-32B-MLX-4bit (Outlier-Ai) | no disponible en la informacion | no disponible | MLX 4-bit safetensors | MIT (heredada) | Hugging Face |

Los tres modelos de la comparativa son conversiones del mismo autor sobre otros destilados de R1; la informacion proporcionada no incluye sus especificaciones detalladas ni resultados de benchmarks, por lo que la comparacion se limita a la disponibilidad y al formato.

## Limitaciones y advertencias

- La model card indica que las cifras de rendimiento citadas provienen de experimentos internos y no de las pruebas de release del autor; no deben tratarse como validacion oficial.
- El modelo base es un destilado: puede heredar sesgos del dataset de destilacion y del modelo R1 original, no documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas de razonamiento largo donde una cadena de pensamiento puede contener pasos plausibles pero incorrectos.
- La longitud de contexto no esta declarada en la informacion proporcionada; conviene verificarla en el config.json antes de disenar flujos con documentos largos.
- La calidad multilingue puede variar por idioma; el modelo esta optimizado principalmente para ingles y chino.
- Licencia MIT heredada del modelo base; aunque permite uso comercial, se recomienda revisar la model card upstream para restricciones adicionales no reflejadas en el YAML.
- Esta conversion no se distribuye dentro de la app Outlier: es una publicacion independiente del equipo, lo que implica que el soporte y las pruebas de integracion con la app pueden ser limitados.
- La cuantizacion 4-bit introduce perdida de precision respecto a los pesos originales; para tareas sensibles conviene comparar contra el modelo base en bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- App Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/benchmarks
- Conversion hermana 14B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Conversion hermana Llama-8B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Conversion hermana 32B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- Outlier-Core-27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
