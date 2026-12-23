# netprojects/Qwen4-35B-A3B-pi-adapted-GGUF

## Resumen

Qwen4-35B-A3B-pi-adapted-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) con el adaptador "pi" de Harness Hub fusionado en los pesos, distribuida por NetProjects para su uso con llama.cpp y aplicaciones basadas en el. El adaptador ajusta el modelo para funcionar como cerebro del agente de programacion pi en todos los niveles de esfuerzo de razonamiento (low, high y xhigh), sin necesidad de cargar un adaptador por separado.

El modelo esta pensado para desarrolladores que quieren ejecutar un agente de codigo local sobre hardware de consumo o estaciones de trabajo con Apple Silicon. Segun el autor del adaptador, el modelo fusionado mantiene la precision del modelo base dentro del margen de ruido en cada nivel de esfuerzo, con entre un 9 y un 11 % menos de tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % menos en SWE-bench Pro, ademas de menos llamadas a herramientas por intento resuelto.

La relevancia actual radica en la combinacion de un MoE de gran tamano con cuantizaciones agresivas (desde Q2_K de 25,2 GB hasta Q8_0 de 60 GB) y soporte multimodal mediante un proyector de vision separado, lo que permite desplegar un agente de codigo con entrada de imagen en equipos de 24 a 64 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, con capas de atencion y capa MTP; el adaptador entrena 40 proyecciones de atencion |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | A3B (aproximadamente 3B activos, segun la nomenclatura del modelo) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion del autor (16K usados en las mediciones de memoria); no se especifica el maximo nativo |
| Tipos de cuantizacion | Q2_K, Q2_K_XL, Q3_K_M, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos de Qwen con capa MTP (multi-token prediction) y soporte de entrada de imagen y texto. Sobre los pesos BF16 del modelo base (revision e45bb952, con los pesos MTP actualizados) se fusiono el adaptador pi de Harness Hub (revision a611deb0) mediante la formula W + (alpha/r)·B·A en float32, aplicada a las 40 proyecciones de atencion que entrena el adaptador. El adaptador no modifica la parte de vision.

La conversion a GGUF se realizo con el conversor de llama.cpp, incluyendo la capa MTP y la tabla de n-gramas. La cuantizacion emplea una matriz de importancia propia de NetProjects para Qwen4, calibrada con texto general (300 x 512 tokens). Las variantes _XL siguen el diseno por tensor de Unsloth para Qwen4 aplicado con llama.cpp estandar; el resto son tipos estandar de llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla Jinja (`--jinja`).
- Razonamiento con niveles de esfuerzo configurables por peticion mediante `chat_template_kwargs` con `reasoning_effort` en `low`, `high` o `xhigh`.
- Llamada a herramientas (tool calling), verificado por el autor con pruebas de llamada y devolucion de resultado.
- Comportamiento de agente de programacion multi-paso, optimizado para el agente pi con menos llamadas a herramientas por intento resuelto.
- Entrada de imagen y texto mediante el archivo `mmproj-Qwen4-35B-A3B-BF16.gguf` y la opcion `--mmproj` de llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Agente de programacion local con pi: el modelo esta ajustado especificamente para actuar como backend del agente pi en los tres niveles de esfuerzo, reduciendo tokens de salida y llamadas a herramientas en tareas de SWE-bench Pro y Terminal-Bench 2.1.
- Asistente de codigo en estacion de trabajo Apple Silicon: con Q4_K_XL (38,8 GB, 25 GB de memoria en prueba con 16K de contexto) cabe en un Mac de 48 GB, permitiendo un agente de codigo completo sin GPU dedicada.
- Revision de capturas y diagramas tecnicos: gracias al proyector de vision, se pueden pasar imagenes junto a preguntas de texto para analizar interfaces, errores en pantalla o diagramas de arquitectura en un flujo de depuracion.
- Automatizacion de tareas de terminal: el ajuste sobre Terminal-Bench 2.1 y la reduccion de llamadas a herramientas lo hacen adecuado para agentes que ejecutan comandos y verifican resultados de forma iterativa.
- Despliegue en portatiles de 24 GB: la variante Q2_K (25,2 GB en disco, 15 GB de memoria en prueba) permite ejecutar el modelo con `--lazy-mode on`, manteniendo la tabla de n-gramas en SSD.
- Servidor local compatible con API de chat: llama-server expone un endpoint compatible con clientes de chat, util para integrar el agente en pipelines internos sin depender de servicios en la nube.
- Prototipado de agentes con presupuesto de computo limitado: los niveles low, high y xhigh permiten ajustar el coste de razonamiento por peticion sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de los archivos cuantizados en la informacion disponible. El autor del adaptador reporta, medidos sobre el modelo sin cuantizar bajo pi:

| Benchmark | Resultado reportado |
|---|---|
| Terminal-Bench 2.1 | Misma precision que el modelo base dentro del margen de ruido; 9-11 % menos tokens de salida |
| SWE-bench Pro | Misma precision que el modelo base dentro del margen de ruido; 19-33 % menos tokens de salida |
| Llamadas a herramientas | Menos llamadas por intento resuelto |

Estos datos son del autor del adaptador y no han sido verificados por NetProjects sobre los archivos GGUF.

## Requisitos de hardware

- VRAM o memoria unificada estimada (mediciones del autor con 16K de contexto y `--lazy-mode on`): Q2_K 15 GB; Q2_K_XL 17 GB; Q3_K_M 18 GB; Q3_K_XL 20 GB; Q4_K_M 23 GB; Q4_K_XL 25 GB; Q5_K_M 26 GB; Q6_K 30 GB; Q8_0 38 GB.
- Encaje por equipo segun el autor: Q2_K en Mac de 24 GB; Q2_K_XL, Q3_K_M y Q3_K_XL en Mac de 32 GB; Q4_K_M, Q4_K_XL, Q5_K_M y Q6_K en Mac de 48 GB (Q4_K_XL recomendado); Q8_0 en Mac de 64 GB.
- El proyector de vision anade aproximadamente 1 GB adicional de memoria.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada; el ejemplo de ejecucion usa `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (build con soporte de Qwen4, el autor uso b12974), llama-server y aplicaciones construidas sobre llama.cpp. Existen builds MLX del mismo modelo fusionado para Apple Silicon en 2,5, 3, 4, 5, 6 y 8 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-GGUF | 56,4B totales (35B A3B) | 32K en el ejemplo de ejecucion | Sin benchmarks propios de los GGUF; el adaptador reporta menos tokens de salida en Terminal-Bench 2.1 y SWE-bench Pro | Apache 2.0 | GGUF en Hugging Face; builds MLX |
| Qwen/Qwen4-35B-A3B | 35B A3B | No disponible | Modelo base de referencia | Apache 2.0 | Pesos originales en Hugging Face |
| netprojects/Qwen4-35B-A3B-GGUF | 35B A3B | No disponible | Cuantizaciones GGUF sin adaptador de agente | Apache 2.0 | GGUF en Hugging Face |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B A3B | No disponible | Variante adaptada para el agente Hermes | Apache 2.0 | GGUF en Hugging Face |
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 35B A3B | No disponible | Variante adaptada para el agente OpenCode | Apache 2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Los benchmarks del adaptador fueron medidos por Harness Hub sobre el modelo sin cuantizar; no hay verificacion publicada del impacto de las cuantizaciones Q2 a Q8 en la precision del agente.
- Las cuantizaciones Q2 y Q3 implican perdida de calidad esperable; el autor no publica evaluaciones comparativas entre niveles.
- El modelo esta ajustado especificamente para el agente pi; su comportamiento con otros agentes o harnesses no esta documentado.
- Riesgo de alucinacion: no se proporcionan tasas de alucinacion ni evaluaciones de seguridad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- La longitud de contexto maxima nativa no se especifica; el ejemplo usa 32K y las mediciones de memoria 16K.
- Requiere un build de llama.cpp con soporte de Qwen4 (el autor uso b12974); versiones anteriores pueden no cargar la capa MTP ni la tabla de n-gramas.
- El uso de `--lazy-mode on` mantiene la tabla de n-gramas en SSD, lo que reduce la memoria pero puede afectar a la latencia.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y los archivos LICENSE del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Modelo base con adaptador fusionado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Cuantizaciones GGUF sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Variante para Hermes: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Variante para OpenCode: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Builds MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Builds MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Builds MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Builds MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Builds MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Builds MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Layout de cuantizacion de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sitio del autor: https://netprojects.com
