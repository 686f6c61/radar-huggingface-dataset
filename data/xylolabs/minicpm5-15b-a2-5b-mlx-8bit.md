# Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB dentro de la familia MiniCPM5, disenado especificamente para agentes que se ejecutan en dispositivo (on-device). Con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, el modelo busca ofrecer capacidades de nivel frontier en un presupuesto computacional reducido, de modo que pueda ejecutarse localmente en telefonos y ordenadores personales sin depender de la nube.

La ficha que nos ocupa, Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit, es una cuantizacion de 8 bits del modelo base de OpenBMB, empaquetada en formato MLX para su uso con la libreria MLX-VLM en hardware Apple Silicon. El repositorio incluye pesos en safetensors cuantizados, con un tamano de 15,48 GB, y una tabla de precision que compara la divergencia KL y la coincidencia top-1 frente a los pesos BF16 nativos, mostrando una degradacion muy contenida (KL en WikiText-2 de 0,0077 y coincidencia top-1 del 95,9%).

El modelo resulta relevante por su densidad de capacidad: segun la model card del autor original, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y alcanza un nivel de razonamiento matematico de medalla de oro en competiciones como CMO 2026 e IMO 2026. Esta version MLX 8-bit esta pensada para desarrolladores que quieran desplegar el modelo en Macs con memoria unificada de 36 GB o superior, manteniendo una ventana de contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (familia MiniCPM5) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B (A2.5B) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base ofrece BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de Mezcla de Expertos (MoE) dispersa, en la que solo una fraccion de los parametros totales (alrededor de 2.500 millones) se activa por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representacion cercana a la de modelos densos mucho mayores. La model card menciona que el modelo se construye sobre "LES 1.0" e introduce un entrenamiento nativo de prefetch-routing, una innovacion orientada a mejorar la precision de la prediccion de expertos y facilitar el prefetch de expertos en inferencia en dispositivo, con una mejora media de aproximadamente el 11% en la precision de prediccion.

El modelo base es instruction-tuned y esta disenado para su uso con agentes. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, aunque enlaza al informe tecnico de MiniCPM (arXiv:2506.07900) y a UltraData como fuente de datos. Tampoco se especifica si se aplicaron tecnicas de RLHF o DPO. La version MLX 8-bit de Xylolabs no modifica la arquitectura: es una cuantizacion post-entrenamiento de los pesos BF16 originales, validada mediante metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (y potencialmente otros idiomas, no confirmados).
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion de 32 en IMO 2026 (superando el corte de oro de 29).
- Capacidades de agente de codigo y de trabajo general: compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso y uso de herramientas (tool calling / function calling) orientado a tareas de agente.
- Ejecucion local en dispositivo con inferencia eficiente: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con ~3 GB de memoria.
- Capacidades multimodales: el repositorio indica que los pesos estan pensados para MLX-VLM, lo que sugiere soporte de vision, aunque la model card no detalla las capacidades visuales concretas.
- Modo de razonamiento extendido (thinking mode): no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de programacion directamente en el portatil del desarrollador, manteniendo el codigo y los datos privados en el dispositivo y aprovechando su ventana de 32K.
- Asistente personal en Mac: con la cuantizacion MLX 8-bit (15,48 GB) puede ejecutarse en un Mac Studio con 36 GB de memoria unificada, ofreciendo un asistente conversacional local sin costes de API ni envio de datos a terceros.
- Razonamiento matematico y tutorizacion: su rendimiento de nivel olimpico (CMO/IMO) lo hace adecuado para resolver problemas matematicos complejos, explicar demostraciones paso a paso o generar material educativo verificado.
- Automatizacion de tareas de agente multi-paso: gracias a su soporte de tool calling y razonamiento multi-paso, puede orquestar flujos que consulten APIs, editen ficheros o ejecuten comandos en un entorno controlado.
- Procesamiento de documentos con contexto largo: la ventana de 32K permite resumir, extraer informacion y responder preguntas sobre documentos extensos, contratos o informes tecnicos en local.
- Prototipado e investigacion en hardware Apple: investigadores pueden experimentar con un MoE de 15B en MLX sin necesidad de GPUs dedicadas, comparando la precision de la cuantizacion 8-bit frente a BF16 con las metricas KL y top-1 incluidas.
- Despliegue en dispositivos moviles: con ~3 GB de memoria y 30 tokens/s en iPhone, es viable para asistentes embebidos en aplicaciones moviles que requieran privacidad y baja latencia.

## Benchmarks y rendimiento

La model card de Xylolabs proporciona metricas de fidelidad de cuantizacion (no de capacidad del modelo) frente a los pesos BF16 nativos:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (Xylolabs) | 15,480 GB | 0,007730 | 95,882% | 0,005690 | 96,679% | 0,008377 | 95,196% | 6/6 |
| MLX BF16 (openbmb, baseline) | 30,007 GB | 0,000000 | 100,000% | 0,000000 | 100,000% | 0,000000 | 100,000% | 6/6 |
| MLX 8-bit (anionex) | 15,998 GB | 0,007414 | 96,157% | 0,005394 | 96,716% | 0,007754 | 95,551% | 6/6 |

La model card del modelo base menciona, sin cifras detalladas, que supera a Qwen3.6-35B-A3B en capacidad global y que obtiene una puntuacion de 11 en AA-Index, liderando entre modelos de menos de 20B. No se han publicado resultados numericos completos de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,48 GB para los pesos en 8-bit, mas overhead de contexto y activaciones; la model card recomienda 36 GB de memoria unificada como minimo.
- Hardware Apple Silicon recomendado: Mac Studio M5 Max (32 o 40 nucleos de GPU) con 36, 48 o 64 GB; Mac Studio M5 Ultra con 96, 128, 256 o 512 GB.
- Dispositivos moviles: iPhone 18 Pro Max con ~3 GB de memoria para inferencia con prefetch de expertos (30 tokens/s).
- Cabe en GPU consumer: no aplica directamente, ya que el formato es MLX (Apple Silicon); para GPUs NVIDIA habria que usar otras cuantizaciones del modelo base (no incluidas en este repo).
- Opciones de despliegue: MLX-VLM (build especifico de Neywa-Labs requerido para soporte de MiniCPM5 MoE), instalable via `pip install "git+https://github.com/Neywa-Labs/mlx-vlm.git@7150870c0ebfd8e3b07f8bb41d0c7f939998b4f6"`.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con ~3 GB de memoria. No se proporcionan cifras para Mac Studio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B MLX 8-bit (Xylolabs) | 15B | ~2.5B | 32K | Apache 2.0 | Hugging Face (MLX) |
| MiniCPM5-15B-A2.5B (openbmb, BF16) | 15B | ~2.5B | 32K | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | no disponible | no disponible |

Segun la model card del modelo base, MiniCPM5-15B-A2.5B supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales y lidera el ranking AA-Index entre modelos de menos de 20B con una puntuacion de 11. No se dispone de datos de benchmarks detallados para una comparacion mas precisa.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una degradacion medible frente a BF16: coincidencia top-1 de ~95-97% y divergencia KL no nula, lo que puede afectar a tareas sensibles a la precision.
- La model card no especifica los idiomas soportados; el uso en castellano no esta confirmado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de agente que requieran verificacion factual.
- El modelo esta disenado para agentes en dispositivo; su uso en produccion con cargas concurrentes o contextos muy largos puede verse limitado por la memoria disponible.
- Requiere un build especifico de MLX-VLM (fork de Neywa-Labs) para funcionar; no es compatible con instalaciones estandar de MLX-VLM sin ese parche.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio para obligaciones de atribucion.
- No se han publicado resultados completos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que dificulta una evaluacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face (cuantizacion MLX 8-bit): https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card upstream (commit fijado): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6/README.md
- Informe tecnico MiniCPM (arXiv:2506.07900): https://arxiv.org/pdf/2506.07900
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub de OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Build de MLX-VLM requerido (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
