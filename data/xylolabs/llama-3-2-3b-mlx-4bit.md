# Xylolabs/Llama-3.2-3B-MLX-4bit

## Resumen

Llama-3.2-3B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo base meta-llama/Llama-3.2-3B, publicada por Xylolabs con el objetivo de ejecutar el modelo en Apple Silicon de forma local. El repositorio pesa 1.9 GB y se distribuye con la libreria mlx-lm, lo que permite una puesta en marcha en una sola linea de comandos.

La cuantizacion combina precisiones mixtas (4, 6 y 8 bits) con cuantizacion affine de grupo 64 y normas, escalas y sesgos en BF16, y se acompana de una variante de 8 bits del mismo autor. Segun la model card, la variante de 4 bits ocupa 1.85 GB y mantiene una divergencia KL media de 0.03593 y un 90.18% de acuerdo top-1 frente a la referencia BF16 en WikiText-2.

Su relevancia actual radica en que ofrece una alternativa ligera para inferencia local en Mac con memoria unificada desde 16 GB, manteniendo una ventana de contexto de 32K tokens y la licencia original Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, modelo base meta-llama/Llama-3.2-3B), cuantizado en MLX |
| Parametros totales | 3B en el modelo base; el recuento de parametros del modelo cuantizado no esta verificado |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit con precisiones mixtas 4/6/8-bit, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.2) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es una conversion directa de los pesos de meta-llama/Llama-3.2-3B (revision 13afe512) a MLX y su posterior cuantizacion. La arquitectura subyacente es el transformer decoder-only estandar de la familia Llama 3.2, con 3B parametros y ventana de contexto de 32K tokens. No se informe en la informacion disponible de un reentrenamiento: se trata exclusivamente de una cuantizacion post-entrenamiento.

La innovacion tecnica destacable es el esquema de cuantizacion OBS (Optimization-Based Quantization) con precisiones mixtas a 4, 6 y 8 bits en grupos de 64, manteniendo normas, escalas y sesgos en BF16. La model card reporta los siguientes datos de fidelidad frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS | 1.85 GB | 0.03593 | 90.18% | 0.03663 | 88.92% |
| MLX 8-bit | 3.41 GB | 0.00103 | 97.68% | 0.00109 | 97.64% |

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 32K tokens.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Llama 3.2.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente de escritorio local en macOS: el modelo se ejecuta integramente en Apple Silicon con mlx-lm y un repositorio de 1.9 GB, adecuado para asistentes de texto privados sin salida a red.
- Generacion de texto y resumenes en documentos de hasta 32K tokens: la ventana de contexto permite procesar articulos, informes o contratos largos en una sola pasada dentro de equipos con 16 GB de memoria unificada.
- Prototipado rapido de aplicaciones de texto en portatiles Mac: la instalacion en dos comandos (pip install mlx-lm y mlx_lm.generate) facilita experimentation sin infraestructura GPU.
- Clasificacion y etiquetado de texto en lotes: la inferencia local en Mac permite procesar corpus pequenos y medianos sin coste de API.
- Chatbot interno para equipos pequenos: el modelo cabe en MacBook Air o Mac mini con 16 GB, lo que permite desplegar un asistente conversacional en una maquina de escritorio.
- Generacion asistida de codigo en entornos de desarrollo sin conexion: el modelo puede usarse para autocompletar o documentar codigo en un IDE local, siempre que la licencia se aplique correctamente.
- Evaluacion y comparacion de tecnicas de cuantizacion: el repositorio incluye datos KL y top-1 frente a BF16, util para investigadores que estudian el impacto de la cuantizacion en modelos de 3B.
- Base para ajuste fino ligero en Mac: al estar en formato MLX, puede integrarse en flujos de experimentacion con mlx-lm en Apple Silicon.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) sino metricas de fidelidad frente al modelo BF16:

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 1.85 GB | 3.41 GB |
| WikiText-2 KL | 0.03593 | 0.00103 |
| WikiText-2 top-1 | 90.18% | 97.68% |
| Held-out KL | 0.03663 | 0.00109 |
| Held-out top-1 | 88.92% | 97.64% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 16 GB en MacBook Air o Mac mini; 24 GB en MacBook Pro o Mac mini; 36 GB en MacBook Pro; 48 GB en MacBook Pro o Mac mini; 64 GB en MacBook Pro o Mac Studio; 128 GB en Mac Studio; 256 GB en Mac Studio Ultra.
- GPU recomendadas: Apple Silicon en todas las configuraciones indicadas en la model card; no se reporta soporte para GPU NVIDIA o AMD.
- Compatible con GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (libreria oficial del repositorio), ejecucion via python y CLI mlx_lm.generate.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---:|---:|---|---|---:|
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3B (base) | 32K | MLX 4-bit | Llama 3.2 Community | 1.85 GB |
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3B (base) | 32K | MLX 8-bit | Llama 3.2 Community | 3.41 GB |
| meta-llama/Llama-3.2-3B | 3B | 32K | safetensors BF16 | Llama 3.2 Community | No disponible |

No se dispone de datos de comparacion con otros modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo base Llama 3.2 de 3B presenta una tasa de alucinacion notable en tareas de conocimiento; la cuantizacion a 4 bits reduce el acuerdo top-1 al 90.18% en WikiText-2, lo que puede degradar tareas sensibles.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base.
- Limitaciones de contexto e idioma: la ventana de 32K es la del modelo base; no se especifican idiomas soportados y el entrenamiento de Llama 3.2 esta sesgado hacia ingles.
- Restricciones de licencia: la Llama 3.2 Community License incluye su Aceptacion de Uso (USE_POLICY.md) y condiciones para uso comercial; deben revisarse antes de despliegues en produccion.
- Compatibilidad: el formato MLX solo es util en Apple Silicon; no es portable a llama.cpp, vLLM u otros motores.
- Caveat de cuantizacion: la variante 4-bit pierde aproximadamente 10 puntos porcentuales de top-1 frente a BF16, lo que puede ser aceptable para generacion general pero no para tareas de razonamiento o codigo precision.
- Estado del repositorio: el recuento de parametros no esta verificado y el modelo tiene un uso muy bajo (338 descargas, 0 likes), sin validacion externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Referencia BENCHMARKS.md en el repositorio del modelo
- Referencia de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
