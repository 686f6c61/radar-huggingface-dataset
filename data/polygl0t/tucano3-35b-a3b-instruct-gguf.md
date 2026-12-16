# Polygl0t/Tucano3-35B-A3B-Instruct-GGUF

## Resumen

Tucano3-35B-A3B-Instruct-GGUF es la conversion a formato GGUF del modelo instructivo Tucano3-35B-A3B-Instruct, desarrollado por Polygl0t (Universidad de Bonn). Se trata de un transformer decoder-only hibrido con mezcla de expertos (MoE), disenado con enfoque principal en portugues y con soporte secundario de ingles y codigo. El modelo parte de Tucano3-35B-A3B-Base y se afina mediante SFT sobre aproximadamente 3,8 millones de conversaciones, seguido de optimizacion de preferencias con APO sobre unas 340.000 parejas.

La relevancia de este lanzamiento radica en que ofrece pesos cuantizados en tres formatos (BF16, Q8_0 y Q4_K_M) para su uso directo con llama.cpp, lo que permite ejecutar un modelo de 33.854.190.208 parametros totales con solo unos 2,65B activos por token gracias al enrutamiento top-8 sobre 256 expertos por capa. Ademas, incorpora un tokenizador optimizado para portugues, una ventana de contexto de 131.072 tokens y una arquitectura hibrida que combina atencion completa en 10 capas con atencion lineal en las 30 restantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido con mezcla de expertos (Qwen3_5MoeForCausalLM) |
| Parametros totales | 33.854.190.208 |
| Parametros activos | ~2,65B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 40 capas con hidden size de 2.048. La atencion combina atencion completa en 10 capas (una de cada cuatro) con atencion lineal en las otras 30, usando 16 cabezas de consulta y 2 cabezas KV con GQA y dimension de cabeza de 256. El componente MoE cuenta con 256 expertos enrutados por capa, enrutamiento top-8 por token, tamano de experto de 512 y un experto compartido adicional de 512. El vocabulario es de 51.440 tokens con el tokenizador Tucano, disenado especificamente para portugues, y embeddings de entrada y salida no atados. El contexto de 131.072 tokens se logra mediante escalado lineal de RoPE con factor 8, rope_theta de 10.000.000 y factor rotatorio parcial de 0,25.

El entrenamiento parte de Tucano3-35B-A3B-Base y aplica SFT sobre aproximadamente 3,8 millones de conversaciones (dataset Polygl0t/gigaverbo-v3-sft), seguido de optimizacion de preferencias con APO sobre unas 340.000 parejas (dataset Polygl0t/gigaverbo-v3-preferences). No es un modelo de razonamiento y no emite trazas de pensamiento. El autor publica registros de entrenamiento por paso en el repositorio original.

## Capacidades

- Generacion de texto en portugues e ingles con enfasis en calidad en portugues.
- Seguimiento de instrucciones y uso conversacional con plantilla ChatML.
- Generacion de codigo como idioma secundario.
- Ventana de contexto extendida de 131.072 tokens para conversaciones y documentos largos.
- Tokenizacion eficiente para portugues gracias al tokenizador Tucano.
- No dispone de modo de razonamiento ni emite etiquetas think.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente en portugues: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens, adecuado para historiales largos de cliente y consultas recurrentes.
- Asistentes conversacionales en portugues: su ajuste con SFT y APO sobre preferencias lo orienta a respuestas de asistente alineadas con instrucciones en portugues.
- Procesamiento de documentos largos en portugues: la ventana de 131.072 tokens permite resumir o extraer informacion de contratos, informes o articulos extensos sin truncar.
- Generacion asistida de codigo: aunque el foco es portugues, el modelo incluye codigo entre sus idiomas y puede emplearse para completar o explicar fragmentos en entornos de desarrollo.
- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_M (20,60 GB) y Q8_0 (36,04 GB) permiten ejecutar el modelo en estaciones de trabajo y servidores sin GPU de gran memoria.
- Traduccion y adaptacion portugues-ingles: el soporte bilingue permite tareas de traduccion y reformulacion entre ambos idiomas.
- Prototipado de aplicaciones de chat: la plantilla ChatML y la compatibilidad con llama.cpp facilitan integrar el modelo en aplicaciones conversacionales.

## Benchmarks y rendimiento

El autor compara el checkpoint BF16 original con 7 modelos abiertos de otros laboratorios (con razonamiento desactivado) en nueve benchmarks de portugues bajo la misma configuracion de evaluacion. Los resultados detallados de la tabla no estan completos en la informacion disponible; solo se indica que las puntuaciones estan en porcentaje y que el promedio es la media simple de los nueve benchmarks. Los archivos GGUF de este repositorio no fueron reevaluados por separado.

| Benchmark | Tucano3-35B-A3B-Instruct (BF16) | Otros modelos |
|---|---|---|
| Resultados detallados | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 20,60 GB en disco; Q8_0 ocupa 36,04 GB; BF16 ocupa 67,76 GB. La VRAM necesaria depende del contexto y del backend, pero se aproxima al tamano del archivo mas el overhead de contexto KV.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: Q4_K_M (20,60 GB) es viable en GPUs de consumo con 24 GB o mas; Q8_0 y BF16 requieren GPUs de mayor memoria.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF; el modelo base BF16 esta pensado para Transformers y vLLM, y existe una version FP8 para vLLM en GPUs con soporte nativo de FP8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados en la informacion proporcionada. El autor menciona la comparacion con 7 modelos abiertos de otros laboratorios en nueve benchmarks de portugues, pero no se incluyen los nombres ni las cifras en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tucano3-35B-A3B-Instruct-GGUF | 33,85B totales / ~2,65B activos | 131.072 | Apache 2.0 | GGUF en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo sin modo de razonamiento: no genera trazas de pensamiento y puede rendir peor en tareas que requieran razonamiento explicito multi-paso.
- El enfoque principal es portugues; el rendimiento en otros idiomas distintos del portugues e ingles no esta documentado.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se documentan mecanismos especificos de mitigacion.
- Los archivos GGUF no fueron reevaluados por separado; las puntuaciones publicadas corresponden al checkpoint BF16 original.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia.
- El repositorio tiene un tamano de 124,4 GB por incluir tres cuantizaciones; conviene descargar solo el archivo necesario.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct-GGUF
- Modelo base BF16: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct
- Version FP8: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct-FP8
- Modelo base preentrenado: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base
- Logs de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper (arXiv): https://arxiv.org/abs/2603.03543
