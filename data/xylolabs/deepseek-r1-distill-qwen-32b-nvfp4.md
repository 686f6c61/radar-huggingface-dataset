# Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una version cuantizada en formato NVFP4 del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, publicada por Xylolabs. Se trata de un checkpoint de pesos de 20,670 GB distribuidos en 5 shards, generado con ModelOpt bajo el esquema W4A16_NVFP4, que mantiene en BF16 las capas `embed_tokens`, `lm_head` y las layer norms. El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2.5 de 32B parametros.

El objetivo de esta publicacion es ofrecer una version de 4 bits (NVFP4) del destilado de razonamiento con una perdida de fidelidad medida muy baja respecto a BF16, lo que permite desplegar un modelo de razonamiento de 32B en hardware con soporte para FP4 de NVIDIA. La model card reporta divergencia KL y acuerdo top-1 frente al modelo original en tres conjuntos de evaluacion.

La relevancia actual radica en la eficiencia de despliegue: reduce el espacio de pesos a aproximadamente 20,7 GB y esta orientado a GPUs NVIDIA con aceleracion FP4 (arquitectura Blackwell, como H200 en las mediciones reportadas). La licencia es MIT y se hereda del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-32B) |
| Parametros totales | no disponible (recuento sin verificar; no inferir tamano de pesos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 con esquema W4A16 (pesos 4 bits, activaciones 16 bits); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 20,670 GB); libreria transformers |

## Arquitectura y entrenamiento

El modelo base es un destilado de DeepSeek-R1 sobre Qwen2.5-32B, es decir, un transformer decoder-only denso de la familia Qwen2, entrenado por DeepSeek mediante destilacion de las capacidades de razonamiento del modelo R1. Esta version de Xylolabs no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento con ModelOpt en el esquema W4A16_NVFP4, dejando en BF16 las capas sensibles (`embed_tokens`, `lm_head` y layer norms) para preservar la fidelidad de la salida.

La model card no detalla el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base; esa informacion debe consultarse en la model card upstream de deepseek-ai/DeepSeek-R1-Distill-Qwen-32B. La innovacion tecnica de esta publicacion es la cuantizacion NVFP4 con verificacion de precision: se reportan metricas de divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, chat y texto held-out), con un "answer check" de 17/40 frente a 19/40 en BF16 y cero regresiones.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del destilado de DeepSeek-R1 (modo de razonamiento con etiquetas think en el modelo base).
- Resolucion de problemas matematicos y tareas de codigo, segun las capacidades del modelo base.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Compatible con text-generation-inference y con endpoints compatibles.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso en entornos educativos o de analisis, aprovechando el modo de razonamiento heredado de R1.
- Generacion y revision de codigo: util en pipelines de desarrollo para explicar, completar o depurar fragmentos, con la ventaja de un checkpoint de 20,7 GB que cabe en GPUs con FP4.
- Despliegue en produccion con TGI: al ser compatible con text-generation-inference y endpoints, puede servirse como API de generacion de texto en infraestructura NVIDIA Blackwell.
- Analisis y sintesis de documentos tecnicos: conversaciones multi-turno sobre texto largo, sujeto a la ventana de contexto del modelo base (no confirmada aqui).
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de razonamiento, gracias a las metricas KL y top-1 publicadas.
- Prototipado de asistentes conversacionales: al ser un modelo denso de 32B con licencia MIT, es adecuado para experimentacion interna y despliegues comerciales sin restricciones de licencia.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion frente a BF16 medidas en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16):

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---:|---:|
| Tamano | 20,670 GB | no disponible |
| WikiText-2 KL | 0,021780 | 0 (referencia) |
| WikiText-2 top-1 | 93,84% | 100% (referencia) |
| Chat KL | 0,013920 | 0 (referencia) |
| Chat top-1 | 95,94% | 100% (referencia) |
| Held-out KL | 0,011824 | 0 (referencia) |
| Held-out top-1 | 95,79% | 100% (referencia) |
| Answer check | 17/40 | 19/40 (0 regresiones, 2 casi empates) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 20,670 GB en pesos; se requiere hardware con soporte NVFP4 (arquitectura NVIDIA Blackwell) para aprovechar el formato. La VRAM total depende del backend y del contexto, no disponible en la informacion.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones de la model card) y otras GPUs Blackwell con aceleracion FP4.
- Cabe en GPU consumer: no disponible; el formato NVFP4 requiere soporte de hardware especifico, por lo que GPUs consumer sin FP4 no son adecuadas sin conversion.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-R1-Distill-Qwen-32B-NVFP4 | no disponible (base 32B) | no disponible | NVFP4 (W4A16) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (BF16) | 32B | no disponible | BF16 | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14B | no disponible | BF16 | MIT | Hugging Face |

La comparativa se limita al modelo base y a la variante de 14B de la misma familia; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad medible: acuerdo top-1 del 93,84% en WikiText-2 y 95,79% en held-out frente a BF16.
- El "answer check" baja de 19/40 en BF16 a 17/40 en NVFP4, con 2 casi empates; conviene validar en tareas de razonamiento critico.
- Requiere hardware con soporte FP4 (NVIDIA Blackwell); no es portable a GPUs sin esa capacidad sin reconversion.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta ficha.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados y longitud de contexto no confirmados; verificar en la model card upstream.
- Licencia MIT heredada del modelo base; revisar el fichero NOTICE para atribuciones adicionales.
- El recuento de parametros figura como no verificado en los metadatos; no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision del modelo base: `711ad2ea6aa40cfca18895e8aca02ab92df1a746`
