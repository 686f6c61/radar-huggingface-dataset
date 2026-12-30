# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF es la cuantizacion Q4_K_M en formato GGUF del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, publicada por Xylolabs para su ejecucion con llama.cpp. El modelo base lo desarrolla NVIDIA y esta disenado como un modelo de texto de proposito general con arquitectura hibrida Mamba-2, MoE y atencion, con 30.000 millones de parametros totales y solo 3.000 millones activos por token. Su licencia OpenMDW 1.1 permite uso comercial y redistribucion bajo sus terminos.

La relevancia de esta variante GGUF radica en que permite desplegar un modelo de 30B con 3B activos en hardware de consumo o semiprofesional: la build Q4_K_M de 25,27 GB cabe en una GPU de 32 GB manteniendo una ventana de contexto de hasta 256K tokens. Las metricas de fidelidad frente al GGUF en BF16 muestran una divergencia KL de 0,0068 en WikiText-2 y una concordancia top-1 del 96,6 %, lo que la convierte en una opcion viable para inferencia local y prototipado sin sacrificar excesivamente la calidad del modelo completo.

El modelo base soporta un maximo declarado de 1M tokens de contexto en configuraciones de un solo H100 o GB200, modo de razonamiento configurable mediante plantilla de chat y decodificacion especulativa DSpark en escenarios de baja concurrencia. Esta ficha documenta tanto el modelo base como la cuantizacion de Xylolabs, porque la model card de la cuantizacion incluye la informacion tecnica del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + MoE + atencion |
| Parametros totales | 30B (32.913.266.240 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens en el modelo base (256K en despliegue de una sola H100); la cuantizacion Q4_K_M soporta 256K en GPU de 32 GB |
| Tipos de cuantizacion | GGUF Q4_K_M (build de 25,27 GB); generacion mediante imatrix |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano y japones segun la model card del modelo base; los metadatos del Hub de la cuantizacion listan ingles y coreano, con discrepancia respecto a la model card |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (safetensors en BF16 para el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados), capas de mezcla de expertos (MoE) y capas de atencion. Con 30B parametros totales y 3B activos por token, el coste computacional por paso de inferencia se aproxima al de un modelo denso de 3B, mientras que la capacidad representacional se acerca a la de un modelo de 30B. La integracion de Mamba-2 permite manejar ventanas de contexto muy largas (hasta 1M tokens en configuraciones de hardware adecuadas) con un coste subcuadratico en la parte recurrente.

NVIDIA documenta que el entrenamiento previo tiene fecha de corte en septiembre de 2025 y el postentrenamiento en mayo de 2026, con un intervalo de desarrollo entre diciembre de 2025 y mayo de 2026. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso especifico de RLHF o DPO. El modelo soporta modo de razonamiento activable o desactivable via plantilla de chat (`enable_thinking=True/False`) y decodificacion especulativa DSpark para despliegues de baja concurrencia. La cuantizacion de Xylolabs se genero con imatrix y se valido frente al GGUF en BF16 midiendo divergencia KL y concordancia top-1 en WikiText-2 y texto reservado.

## Capacidades

- Generacion de texto conversacional y de proposito general en seis idiomas declarados por el modelo base: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento configurable: modo de pensamiento activable o desactivable mediante la plantilla de chat, util para alternar entre respuestas rapidas y razonamiento extendido.
- Generacion de codigo y lenguajes de programacion, segun la model card del modelo base.
- Contexto largo de hasta 1M tokens en el modelo base (256K en un solo H100 y en la cuantizacion Q4_K_M sobre GPU de 32 GB).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los metadatos del Hub).
- Decodificacion especulativa DSpark en el modelo base para reducir latencia en despliegues de baja concurrencia.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision o audio en la informacion disponible.

## Casos de uso

- Procesamiento de documentos extensos en local: con 256K tokens de contexto en una GPU de 32 GB y pesos Q4_K_M de 25,27 GB, el modelo puede analizar contratos, informes o bases de codigo completas en una sola pasada sin fragmentar el contexto.
- Asistentes de codigo en estacion de trabajo: la combinacion de 3B parametros activos y cuantizacion Q4_K_M reduce los requisitos de VRAM a 25,27 GB, permitiendo generar y revisar codigo en una RTX 5090 o GPU profesional de 32 GB con llama.cpp.
- Prototipado de aplicaciones multilingues: el modelo base declara soporte para ingles, espanol, frances, aleman, italiano y japones, lo que permite construir demos de traduccion, resumen o atencion al cliente en esos idiomas sin depender de servicios en la nube.
- Evaluacion academica y benchmarking de cuantizaciones: la build Q4_K_M incluye metricas de divergencia KL (0,0068 en WikiText-2) y concordancia top-1 (96,6 %), lo que la hace adecuada como referencia reproducible para estudiar el impacto de la cuantizacion.
- Despliegue en entornos con restricciones de red o privacidad: al ejecutarse con llama.cpp de forma completamente local, el modelo es apto para entornos sanitarios, legales o industriales donde no se permite enviar datos a APIs externas.
- Fine-tuning y adaptacion de dominio del modelo base: NVIDIA indica que el BF16 esta pensado para postentrenamiento (SFT, RL, destilacion) y adaptacion de dominio, por lo que esta cuantizacion sirve para inferir el resultado de esas adaptaciones o como base de comparacion.
- Inferencia de baja concurrencia con decodificacion especulativa: en despliegues de un solo usuario o pocos usuarios, DSpark del modelo base reduce la latencia por token, util para asistentes interactivos.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al GGUF en BF16, no benchmarks de tareas estandar como MMLU o HumanEval:

| GGUF | Tamano | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 25,27 GB | 0,0068 | 96,6 % | 0,0116 | 95,6 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card enlaza un archivo BENCHMARKS.md en el repositorio, cuyo contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: la build Q4_K_M ocupa 25,27 GB de pesos, por lo que necesita al menos 26-28 GB de VRAM para cargarse completamente en GPU sin offload.
- GPU recomendadas: segun la model card, una GPU de 32 GB aloja el modelo con 256K de contexto; a 32K de contexto, las GPU de 24 GB necesitan offload a CPU y las de 32 GB lo alojan completo.
- GPU de consumo: cabe en GPU de 32 GB como la RTX 5090; en GPU de 24 GB (RTX 4090) requiere offload parcial a CPU para contextos de 32K o superiores.
- Modelo base en BF16: NVIDIA recomienda 1x H100 80 GB o 1x A100 80 GB para despliegue en una sola GPU con 256K de contexto; con 8x H100 (TP8 + EP) se alcanza 1M de contexto; GB200 y B200 soportan BF16 con 1M de contexto.
- Opciones de despliegue: llama.cpp (version cd959ba o posterior, segun la model card), con el comando `llama-cli -hf Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`. Para el modelo base en BF16 se documentan vLLM (con DSpark en GB200) y SGLang (B200 y H100). Para despliegues optimizados, NVIDIA remite a la variante NVFP4.
- Latencia y throughput: no se han publicado cifras concretas de latencia o tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo que permitan compararlo en rendimiento con alternativas. La comparacion se limita a caracteristicas tecnicas declaradas:

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (BF16) | 30B totales, 3B activos | Hasta 1M (256K en 1x H100) | OpenMDW-1.1 | Safetensors BF16 |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B NVFP4 | 30B totales, 3B activos | Segun variante NVFP4 | OpenMDW-1.1 | NVFP4 |
| Xylolabs Nemotron 3.5 Lightning 30B-A3B GGUF Q4_K_M | 30B totales, 3B activos | 256K en GPU de 32 GB | OpenMDW-1.1 | GGUF Q4_K_M |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de otros fabricantes con la misma arquitectura hibrida Mamba-2 + MoE + atencion y 30B/3B activos.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan tasas de alucinacion; al ser un modelo de generacion de texto de proposito general, debe validarse la salida en aplicaciones criticas.
- Discrepancia de idiomas: la model card del modelo base declara seis idiomas (ingles, espanol, frances, aleman, italiano y japones), mientras que los metadatos del Hub de la cuantizacion listan ingles y coreano. Conviene verificar el comportamiento real en los idiomas de interes antes de desplegar.
- Contexto efectivo: aunque el modelo base declara hasta 1M tokens, en la cuantizacion Q4_K_M sobre una GPU de 32 GB el contexto practico es de 256K; con 24 GB y 32K de contexto ya se requiere offload a CPU.
- Perdida por cuantizacion: la fidelidad medida frente al BF16 es alta pero no perfecta (KL de 0,0068 y 95,6-96,6 % de concordancia top-1), lo que puede afectar a tareas sensibles a la precision.
- Licencia: OpenMDW-1.1 permite uso comercial y redistribucion, pero exige cumplir la atribucion indicada en el archivo NOTICE del repositorio; deben revisarse los terminos completos antes de integrarlo en productos.
- Entrenamiento y sesgos: no se documenta la composicion del dataset de entrenamiento ni analisis de sesgos, por lo que no puede descartarse sesgo heredado de los datos de preentrenamiento (corte en septiembre de 2025) y postentrenamiento (corte en mayo de 2026).
- Soporte de herramientas y agentes: no se documenta soporte explicito de tool calling ni razonamiento multi-paso con agentes; no debe asumirse sin validacion previa.
- Modo de razonamiento: el comportamiento cambia segun `enable_thinking=True/False` en la plantilla de chat; las pruebas deben cubrir ambos modos.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Guia de ejecucion en Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Version de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Page de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Chat en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF/blob/main/BENCHMARKS.md
