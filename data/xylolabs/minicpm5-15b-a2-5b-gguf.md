# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-15B-A2.5B de OpenBMB, preparada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa, con 15.002.556.640 parametros totales y 2.5B activos por token, disenado especificamente para agentes que se ejecutan en dispositivo (telefonos, PCs) manteniendo los datos privados en local.

El modelo base, MiniCPM5-15B-A2.5B, se posiciona como el LLM de mejor rendimiento por debajo de 20B parametros segun el benchmark AA-Index (puntuacion 11), superando a Qwen3.6-35B-A3B con menos de la mitad de parametros totales. Destaca especialmente en razonamiento matematico: obtuvo medalla de oro oficial en las finales del CMO 2026 (123/126) y una puntuacion de 32 en autoevaluacion del IMO 2026, por encima del corte de oro de 29.

Esta version GGUF es relevante porque ofrece 22 niveles de cuantizacion (desde Q8_0 de 15.972 GB hasta IQ1_S de 3.181 GB) con metricas de divergencia KL frente al BF16 original, permitiendo desplegar el modelo en hardware de consumo con degradacion controlada. La cuantizacion emplea imatrix como sidecar de calibracion y requiere llama.cpp b12847 o superior. El repositorio acumula 26.220 descargas y tiene licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.5B |
| Longitud de contexto | no disponible (el ejemplo de llama-cli usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-IQ4_NL, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-Q3_K_L, MIX-IQ3_M, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, Q2_K, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts dispersa con 15B parametros totales y 2.5B activos por token, optimizada para inferencia eficiente en dispositivo. Esta diseno permite que la huella de computo por token sea la de un modelo de ~2.5B mientras que la capacidad representacional corresponde a un modelo de 15B, lo que explica su rendimiento frente a modelos densos de mayor tamano.

Los pesos de partida son los de openbmb/MiniCPM5-15B-A2.5B en BF16 (instruction-tuned). Sobre ellos se ha aplicado cuantizacion con tecnicas que combinan esquemas K-quants e I-quants ("MIX"), calibradas con el fichero `imatrix.gguf`. No se dispone en la informacion facilitada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el repo).
- Razonamiento matematico de alto nivel: medalla de oro oficial en CMO 2026 (123/126) y 32 puntos en autoevaluacion IMO 2026 (corte de oro: 29).
- Capacidades de agente de codigo y agente general, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Ejecucion local en dispositivo con privacidad de datos garantizada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: la model card base muestra version en ingles y chino; el listado de idiomas soportados no esta disponible.
- Thinking mode, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local: integracion con arneses tipo Claude Code o Codex para tareas de programacion asistida sin enviar codigo propietario a servicios en la nube; la ventana de 32.768 tokens empleada en el quickstart permite manejar repositorios de tamano medio.
- Asistente de razonamiento matematico en PC: resolucion de problemas de olimpiada con calidad de medalla de oro (CMO 2026), utilizable como tutor o verificador de demostraciones en entornos educativos.
- Agentes de escritorio en Windows/Linux: uso de la version Q4_K_M (9.617 GB) con llama.cpp en equipos con 12-16 GB de RAM o VRAM para flujos de automatizacion multi-paso.
- Procesamiento de datos privados en movil: despliegue con cuantizaciones IQ3_M o IQ2_M (5,58-7,37 GB) para tareas de clasificacion, resumen y respuesta a preguntas sin salida de datos del dispositivo.
- Generacion de texto conversacional en servicios embebidos: uso del cuantizado Q8_0 (15.972 GB, KL 0.007 en WikiText-2) cuando se requiere maxima fidelidad al modelo BF16 en servidores con VRAM suficiente.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye accuracy-by-size.csv y BENCHMARKS.md, utiles como referencia para calibrar degradaciones en pipelines propios de cuantizacion.
- Automatizacion de CI/CD con llama.cpp: el ejemplo oficial `llama-cli -hf Xylolabs/MiniCPM5-15B-A2.5B-GGUF:Q4_K_M -c 32768 -ngl 99 --min-p 0` permite lanzar inferencia reproducible sobre Ubuntu/Linux con una sola instruccion.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente al GGUF BF16 y una comprobacion de respuesta (answer check) sobre 6 casos:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15.972 | 0.007007 | 0.006021 | 0.007679 | 6/6 |
| MIX-Q6_K | 12.680 | 0.008048 | 0.006247 | 0.008928 | 6/6 |
| MIX-Q5_K_M | 11.344 | 0.010731 | 0.007603 | 0.011200 | 6/6 |
| MIX-Q5_K_S | 10.876 | 0.011675 | 0.008740 | 0.013217 | 6/6 |
| MIX-IQ4_NL | 9.617 | 0.023991 | 0.015185 | 0.023468 | 6/6 |
| MIX-Q4_K_M | 9.617 | 0.021845 | 0.013910 | 0.021136 | 6/6 |
| MIX-Q4_K_S | 9.177 | 0.026359 | 0.018090 | 0.028794 | 4/6 |
| MIX-IQ4_XS | 8.752 | 0.029879 | 0.020034 | 0.032484 | 5/6 |
| MIX-Q3_K_L | 7.500 | 0.072477 | 0.044586 | 0.069455 | 6/6 |
| MIX-IQ3_M | 7.365 | 0.077626 | 0.047075 | 0.074621 | 6/6 |
| MIX-Q3_K_M | 7.322 | 0.078045 | 0.047920 | 0.076417 | 5/6 |
| MIX-Q3_K_S | 7.163 | 0.086076 | 0.053972 | 0.092903 | 6/6 |
| MIX-IQ3_S | 7.032 | 0.087396 | 0.058277 | 0.102415 | 5/6 |
| MIX-IQ3_XS | 6.560 | 0.121831 | 0.070293 | 0.117128 | 4/6 |
| MIX-IQ3_XXS | 6.395 | 0.121970 | 0.083038 | 0.141276 | 4/6 |
| Q2_K | 5.584 | 0.540004 | 0.443150 | 0.665363 | - |
| MIX-IQ2_M | 5.579 | 0.216634 | 0.138380 | 0.224433 | 5/6 |
| MIX-IQ2_S | 5.045 | 0.310208 | 0.225442 | 0.361931 | 4/6 |
| MIX-IQ2_XS | 4.843 | 0.360971 | 0.256605 | 0.409043 | 4/6 |
| MIX-IQ2_XXS | 4.444 | 0.470729 | 0.338806 | 0.514767 | 4/6 |
| MIX-IQ1_M | 3.941 | 0.805248 | 0.667559 | 0.873925 | 3/6 |
| IQ1_S | 3.181 | 4.951485 | 4.853632 | 5.314718 | - |

El autor recomienda MIX-IQ2_M (5,579 GB) sobre Q2_K (5,584 GB) por tener tamano similar y mucha menor divergencia KL.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: desde ~3.2 GB en IQ1_S hasta ~16 GB en Q8_0; las opciones recomendadas para consumo son MIX-Q4_K_M (9.617 GB) y MIX-IQ4_NL (9.617 GB).
- GPUs recomendadas: no hay datos especificos en la informacion; por tamano, GPUs con 12-16 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB) son adecuadas para cuantizaciones Q4; 24 GB (RTX 4090, RTX 3090) o superiores permiten Q8_0.
- Cabe en GPU consumer con cuantizaciones IQ4, Q4 y Q3 (menos de 14 GB).
- Despliegue: llama.cpp (b12847 o superior), llama-cpp-python, Ollama o servidores compatibles con GGUF; el repositorio indica endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion facilitada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15.0B | 2.5B | no disponible | AA-Index 11; CMO 2026 oro (123/126); IMO 2026 32 (corte oro 29) | Apache 2.0 |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | Superado por MiniCPM5-15B-A2.5B en capacidad global segun la model card base | no disponible |
| Alternativas de 15B o agentes on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han facilitado datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: IQ1_S tiene KL de 4,95 en WikiText-2 y answer check no evaluado, claramente inviable para uso en produccion.
- MIX-Q4_K_S y MIX-IQ4_XS obtienen 4/6 y 5/6 en answer check pese a su bajo KL; conviene verificar tareas concretas antes de seleccionar una cuantizacion.
- Q2_K muestra KL de 0,54 (muy superior a IQ2_M con tamano similar); el autor lo desaconseja explicitamente.
- Riesgo de alucinacion: no hay datos especificos en la informacion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card base solo documenta versiones en ingles y chino.
- Requiere llama.cpp b12847 o superior; versiones antiguas pueden no cargar correctamente estos GGUF MIX.
- El ejemplo de quickstart omite `--min-p` con valor 0; verbatim de la card: `--min-p 0`. Verificar compatibilidad de parametros en la version de llama.cpp usada.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse LICENSE y NOTICE del repositorio.
- El modelo tiene capacidades de agente orientadas a on-device; en despliegues en servidor conviene evaluar si el rendimiento frente a modelos densos mayores sigue siendo competitivo para la carga concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003 (referenciado en tags): no disponible como enlace directo en la informacion
- Wiki MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repo GitHub MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Online Demo: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF/blob/main/accuracy-by-size.csv
