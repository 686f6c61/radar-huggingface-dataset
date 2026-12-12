# Serafettin/Sero-Bilge-9B-Sohbet

## Resumen

Sero-Bilge-9B-Sohbet es un ajuste fino experimental del modelo base Bilge-9B desarrollado por TÜBİTAK BİLGEM, orientado a conversacion y tareas breves de texto en turco. Lo publica el usuario independiente Serafettin (Sero) y no constituye una version oficial del organismo turco. El modelo parte de una arquitectura tipo Qwen3 (segun los tags del repositorio) con 9.031.693.312 parametros totales, y se distribuye tanto en BF16 fusionado como en adaptadores LoRA y cuantizaciones GGUF.

El modelo resuelve el problema de adaptar un modelo base de lenguaje turco a dialogos multi-turno y tareas de respuesta breve, mediante dos fases de ajuste supervisado con LoRA. La relevancia es limitada: se trata de una version v0.1 marcada como experimental, sin descargas ni validacion externa, y el propio autor advierte que no debe usarse para tomar decisiones sin supervision humana, ejecutar codigo ni procesar datos con formato estricto. Tampoco dispone de modo de razonamiento separado.

La longitud de contexto no se declara de forma explicita en la informacion disponible; el ejemplo de despliegue con llama.cpp emplea 4096 tokens de contexto y el entrenamiento se realizo con una longitud maxima de 2048 tokens. La licencia es la Bilge Community 1.0, propia del proyecto base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del repo), ajuste fino con LoRA sobre Bilge-9B-base |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma oficial; ejemplo de despliegue con `-c 4096` y entrenamiento a 2048 tokens |
| Tipos de cuantizacion | BF16 (fusionado), LoRA (adaptador), GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community 1.0 (`bilge-community-1.0`) |
| Formato de pesos | safetensors (BF16 fusionado y adaptador), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 9.000 millones de parametros, derivado de BILGEM-AI/Bilge-9B-base, que los tags identifican como familia Qwen3. El ajuste se realizo con LoRA en BF16 con rango 32, alpha 64, dropout 0.05, aplicado a las proyecciones de atencion Q/K/V/O y a las capas gate/up/down del MLP. El entrenamiento se estructuro en dos fases de una epoca cada una: una primera fase de chat con 39.972 filas y 12.110.230 tokens de entrada (LR 1e-4, 1.250 pasos), y una fase de continuacion con 6.193 filas y 1.228.274 tokens (LR 5e-5, 194 pasos). Se uso batch efectivo de 2 × 16, scheduler coseno, semilla 42 y longitud maxima de 2048 tokens. La perdida se calculo unicamente sobre la respuesta del asistente y el token `<|im_end|>`.

Los datos de entrenamiento combinan los datasets serhatkagans/turkish-chat-sft-v4 y cisimcik/turkish-chat-max-25k, ademas de Wikipedia en turco. La fase de continuacion incorpora 2.000 ejemplos de repeticion, 3.704 tareas de texto y 163 ejemplos de identidad usados tres veces. No se documenta RLHF ni DPO. Una innovacion tecnica destacable es la inclusion de un parche de compatibilidad (`compat/bilge.patch`) para llama.cpp, necesario porque los GGUF fusionados requieren un runtime que reconozca el pre-tokenizador propio de Bilge; la compatibilidad con aplicaciones estandar no esta garantizada.

## Capacidades

- Generacion de texto conversacional en turco, con soporte de dialogos multi-turno mediante plantilla de chat.
- Respuesta a preguntas basadas en texto y tareas breves de resumen.
- Tareas de texto corto y comprobaciones sinteticas de formato (con rendimiento limitado, segun las propias mediciones).
- Comprension lectora y razonamiento de sentido comun en turco (evaluado con subconjuntos de XCOPA y Belebele).
- Capacidades multilingues limitadas al turco; no se declaran otros idiomas.
- No dispone de modo de razonamiento separado (sin etiquetas think).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Prototipado de asistentes conversacionales en turco: el modelo puede mantener dialogos multi-turno usando la plantilla de chat incluida en el tokenizador, adecuado para experimentos de UX antes de invertir en un modelo mayor.
- Generacion de respuestas breves para FAQs: su entrenamiento en tareas de texto corto lo hace util para respuestas concisas en turco, siempre con supervision humana en produccion.
- Resumen de textos en turco: las dos fases de ajuste incluyen tareas de resumen (3.704 ejemplos de tareas de texto), por lo que puede emplearse para condensar articulos o documentos breves.
- Investigacion academica sobre ajuste fino con LoRA: la publicacion de adaptadores separados y de las metricas por fase permite reproducir y comparar el efecto del entrenamiento en dos etapas.
- Evaluacion de modelos turcos en entornos con recursos limitados: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en hardware de consumo para pruebas de calidad.
- Base para nuevos ajustes comunitarios: al estar bajo licencia Bilge Community 1.0 y publicarse el adaptador PEFT, sirve como punto de partida para fine-tunes especificos del turco.
- Despliegue en servidores locales con llama.cpp: el repositorio incluye instrucciones y parche para compilar `llama-server`, lo que facilita entornos sin GPU de datacenter.

## Benchmarks y rendimiento

Los datos disponibles son mediciones locales del autor sobre BF16 base mas adaptador separado, no sobre los pesos fusionados ni cuantizados, y no constituyen una clasificacion oficial.

| Prueba | Base | Primer LoRA | LoRA de continuacion |
|---|---:|---:|---:|
| TurkishMMLU (subconjunto publico, 900 preguntas) | 209 | 251 | 250 |
| Comprobaciones sinteticas estrictas (500) | 3 | 100 | 105 |
| XCOPA + Belebele, subconjunto turco (240) | 37 | 193 | 193 |

Notas del autor: en TurkishMMLU los empates en el logit de la ultima opcion fueron frecuentes (608, 320 y 267 respectivamente), por lo que los resultados son solo diagnosticos; en la prueba sintetica de 500 items, la version de continuacion obtuvo 10/50 en JSON y 0/50 en calculo, con 498/500 respuestas terminadas normalmente. En 13 prompts cortos con vLLM, la aparicion de EOS dentro de 160 tokens fue de 13 con penalizacion 1.0, 4 con 1.05 y 0 con 1.1. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en GGUF Q8_0: en torno a 9-10 GB; Q5_K_M: aproximadamente 6-7 GB; Q4_K_M: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 en produccion; RTX 4090 (24 GB) para BF16 ajustado o Q8_0; RTX 3090/4080 (16-24 GB) para cuantizaciones Q5/Q8.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o Q5_K_M en tarjetas de 8 GB o mas, y en BF16 en tarjetas de 24 GB.
- Opciones de despliegue: Transformers (version 5.24.1 segun la model card), PEFT para el adaptador, llama.cpp con el parche `compat/bilge.patch` y `llama-server`, y vLLM (usado por el autor en las pruebas de EOS). No se menciona soporte de Ollama ni TGI mas alla del tag `text-generation-inference`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sero-Bilge-9B-Sohbet | 9,03 B | No disponible (ejemplo a 4096) | Bilge Community 1.0 | Hugging Face, 0 descargas | Ajuste comunitario experimental en turco |
| BILGEM-AI/Bilge-9B-base | 9 B (aproximado) | No disponible | Bilge Community 1.0 | Hugging Face | Modelo base oficial de TÜBİTAK BİLGEM; no entrenado para chat |
| Alternativas turcas de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo marcado como experimental (v0.1) por el propio autor; no es una version oficial de TÜBİTAK ni cuenta con su respaldo, validacion o afiliacion.
- No apto para tomar decisiones sin supervision humana, ejecutar codigo ni procesar datos con formato estricto, segun advierte la model card.
- Riesgo elevado de alucinacion y de incumplimiento de formatos: en la prueba sintetica estricta obtuvo 0/50 en calculo y 10/50 en JSON.
- Los resultados de benchmarks son diagnosticos y no comparables con clasificaciones oficiales; los empates en logits fueron muy frecuentes en TurkishMMLU.
- La perdida de validacion general aumento ligeramente entre fases (1,4868 a 1,4940), lo que el autor no considera prueba de olvido pero senala como caveat.
- Idioma limitado al turco; no se declaran capacidades multilingues.
- Sin modo de razonamiento separado ni soporte documentado de tool calling o agentes.
- La licencia Bilge Community 1.0 impone condiciones propias para uso comercial; debe revisarse el enlace oficial antes de cualquier despliegue productivo.
- Los GGUF requieren un runtime con soporte del pre-tokenizador de Bilge y un parche especifico de llama.cpp; la compatibilidad con aplicaciones estandar no esta garantizada.
- No se deben aplicar dos veces los adaptadores LoRA sobre los pesos fusionados.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serafettin/Sero-Bilge-9B-Sohbet
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Dataset serhatkagans/turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset cisimcik/turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset Wikipedia (turco): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TurkishMMLU: https://huggingface.co/datasets/AYueksel/TurkishMMLU
- Repositorio Cetvel: https://github.com/KUIS-AI/Cetvel
- llama.cpp: https://github.com/ggml-org/llama.cpp
