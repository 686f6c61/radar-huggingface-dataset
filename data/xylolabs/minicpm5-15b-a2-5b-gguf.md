# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la distribucion en formato GGUF del modelo MiniCPM5-15B-A2.5B, un transformer disperso de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB y cuantizado por Xylolabs para su uso con llama.cpp. El modelo cuenta con 15.002.556.640 parametros totales y, segun la model card, aproximadamente 2.5B parametros activos por token, lo que lo situa en la categoria de modelos eficientes para despliegue en dispositivo (telefonos, PCs y estaciones de trabajo sin GPU de datacenter).

El objetivo declarado es servir como base para agentes on-device: soporta arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y ofrece capacidades de agente general y de programacion manteniendo los datos privados en local. La model card lo posiciona como el mejor LLM por debajo de 20B en el indice AA-Index (puntuacion 11) y reporta un rendimiento de nivel medalla de oro en competiciones de matematicas (CMO 2026 oficial con 123/126 y autoevaluacion IMO 2026 con 32 puntos).

Esta publicacion concreta es una cuantizacion GGUF con tecnicas mixtas (MIX-Q*, MIX-IQ*) e imatrix, con 22.468 descargas y un repositorio de 170,2 GB que agrupa multiples niveles de cuantizacion desde Q8_0 (15,97 GB) hasta IQ1_S (3,18 GB), acompanados de tablas de divergencia KL frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B (segun denominacion del modelo) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de llama-cli de la model card) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-IQ4_NL, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-Q3_K_L, MIX-IQ3_M, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, Q2_K, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M, IQ1_S |
| Idiomas soportados | no disponible (la model card incluye documentacion en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer de tipo Mixture-of-Experts disperso de la serie MiniCPM5 de OpenBMB, disenado explicitamente para agentes on-device. La nomenclatura "15B-A2.5B" indica 15B parametros totales con aproximadamente 2.5B activos por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad de representacion de un modelo de mayor tamano. La model card referencia el MiniCPM Tech Report (arXiv:2506.07900) y un segundo articulo (arXiv:2602.09003) como documentacion tecnica.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card describe los pesos como "instruction-tuned" procedentes de openbmb/MiniCPM5-15B-A2.5B, sin especificar el pipeline de ajuste.

La innovacion principal de esta publicacion concreta es la cuantizacion: Xylolabs emplea cuantizacion mixta (MIX) con matrices de importancia (imatrix) para preservar la calidad en niveles bajos de bits. La tabla de precision reporta divergencia KL frente al GGUF BF16 para WikiText-2, chat y un conjunto held-out, junto con una comprobacion de respuestas (Answer check) sobre 6 preguntas. Destaca que MIX-Q4_K_M (9,617 GB) obtiene KL de 0,0218 en WikiText-2 y 6/6 en la comprobacion, mientras que MIX-Q4_K_S baja a 4/6 y MIX-IQ4_XS a 5/6, lo que sugiere que la eleccion del esquema de cuantizacion importa mas que el tamano bruto en el rango 4 bits.

## Capacidades

- Generacion de texto conversacional en ingles y chino (documentacion disponible en ambos idiomas).
- Razonamiento matematico de alto nivel: la model card reporta medalla de oro en CMO 2026 (123/126) y 32 puntos en autoevaluacion IMO 2026, por encima del corte de medalla de oro (29).
- Capacidades de agente general y de programacion (coding agent), con compatibilidad declarada con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling: implicito en la compatibilidad con arneses de agente, aunque la model card no detalla el esquema exacto.
- Razonamiento multi-paso y ejecucion de tareas de agente en local.
- Capacidad de inferencia en dispositivo (telefonos y PCs) gracias a la arquitectura MoE dispersa.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Agente de programacion local: el modelo puede integrarse en arneses tipo Claude Code o Codex para asistir en tareas de edicion de codigo, ejecucion de comandos y refactorizacion, manteniendo el codigo fuente en la maquina del usuario sin enviar datos a la nube. Su ventana de 32.768 tokens permite manejar archivos y contexto de repositorio de tamano medio.
- Asistente de matematicas y razonamiento simbolico: dado su rendimiento reportado en CMO e IMO, es adecuado para resolver problemas de competicion, verificar demostraciones o asistir en tareas de analisis matematico en entornos educativos o de investigacion.
- Agente personal on-device en PC o movil: con cuantizaciones de 4-5 GB (MIX-Q4_K_M, MIX-IQ4_NL) el modelo cabe en memoria de un telefono de gama alta o un portatil sin GPU dedicada, permitiendo asistentes privados que procesan correo, notas y documentos localmente.
- Automatizacion de tareas de oficina con tool calling: el modelo puede orquestar llamadas a APIs locales (calendario, ficheros, shell) en flujos multi-paso, gracias a su entrenamiento orientado a agentes y a la compatibilidad con arneses estandar.
- Servicio de chat multilingue en ingles y chino: para productos dirigidos a mercados angloparlantes y sinofonos, el modelo ofrece conversacion multi-turno con 32K de contexto y licencia Apache 2.0 que permite uso comercial sin restricciones.
- Despliegue en entornos con restricciones de privacidad: sectores como sanidad, legal o administracion publica donde no se permite enviar datos a APIs externas pueden ejecutar el modelo en infraestructura propia con llama.cpp o vLLM, usando cuantizaciones Q5/Q6 para preservar calidad.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye tablas de KL y ficheros CSV de precision por tamano, lo que lo convierte en una referencia practica para estudiar el compromiso entre tamano, latencia y fidelidad en modelos MoE.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son:

- AA-Index: 11 puntos, primer puesto entre modelos de menos de 20B (segun la model card).
- CMO 2026: 123/126, medalla de oro oficial.
- IMO 2026 (autoevaluacion): 32 puntos, por encima del corte de medalla de oro (29).
- Comparacion declarada: supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales.

Tabla de precision de cuantizacion (divergencia KL frente a BF16 GGUF):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15,972 GB | 0,007007 | 0,006021 | 0,007679 | 6/6 |
| MIX-Q6_K | 12,680 GB | 0,008048 | 0,006247 | 0,008928 | 6/6 |
| MIX-Q5_K_M | 11,344 GB | 0,010731 | 0,007603 | 0,011200 | 6/6 |
| MIX-Q4_K_M | 9,617 GB | 0,021845 | 0,013910 | 0,021136 | 6/6 |
| MIX-IQ4_NL | 9,617 GB | 0,023991 | 0,015185 | 0,023468 | 6/6 |
| MIX-Q3_K_L | 7,500 GB | 0,072477 | 0,044586 | 0,069455 | 6/6 |
| MIX-Q3_K_M | 7,322 GB | 0,078045 | 0,047920 | 0,076417 | 5/6 |
| MIX-IQ2_M | 5,579 GB | 0,216634 | 0,138380 | 0,224433 | 5/6 |
| MIX-IQ1_M | 3,941 GB | 0,805248 | 0,667559 | 0,873925 | 3/6 |
| IQ1_S | 3,181 GB | 4,951485 | 4,853632 | 5,314718 | - |

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q8_0 requiere ~16 GB; MIX-Q6_K ~12,7 GB; MIX-Q5_K_M ~11,3 GB; MIX-Q4_K_M ~9,6 GB; MIX-Q3_K_L ~7,5 GB; MIX-IQ2_M ~5,6 GB; MIX-IQ1_M ~3,9 GB. A estos valores hay que anadir el espacio para la cache KV segun la longitud de contexto (32.768 tokens en el ejemplo de la model card).
- GPU recomendadas: para Q8_0 o Q6_K, GPU con 16-24 GB (RTX 4090, RTX 3090, A5000). Para Q4_K_M, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080). Para Q3 o inferiores, GPU de 8-10 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Cabe en consumer GPU: si, en el rango Q3-Q5 en tarjetas de 8-16 GB; en Q4_K_M cabe en una RTX 4070 o superior.
- Opciones de despliegue: llama.cpp (requiere build b12847 o superior segun la model card), Ollama (a partir de GGUF), vLLM (soporte GGUF experimental), TGI (soporte GGUF limitado). El comando de ejemplo es `llama-cli -m MiniCPM5-15B-A2.5B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este) | 15B | ~2.5B | 32.768 tokens | Apache 2.0 | Hugging Face (GGUF y pesos base) | Primer on-device con nivel IMO oro segun model card |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Hugging Face | Referencia declarada en la model card; el MiniCPM lo supera en capacidad global con menos de la mitad de parametros |
| Qwen3.5-35B (mencionado en la model card) | 35B | no disponible | no disponible | no disponible | Hugging Face | Aparece en la leyenda del radar de capacidades, sin datos detallados en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado principalmente en ingles y chino, es previsible un sesgo cultural hacia esos idiomas.
- Riesgo de alucinacion: no se reportan tasas de alucinacion. Como todo LLM de 15B, el riesgo existe y debe mitigarse con verificacion externa, especialmente en tareas de agente con efectos secundarios (ejecucion de comandos, escritura de ficheros).
- Limitaciones de contexto o idioma: la ventana de 32.768 tokens es inferior a la de modelos frontier (128K-1M); el soporte multilingue no esta detallado y la documentacion solo cubre ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el fichero NOTICE del repositorio puede anadir obligaciones adicionales que deben revisarse antes de produccion.
- Caveats para produccion: las cuantizaciones por debajo de Q4 pierden calidad de forma notable (MIX-Q3_K_M ya baja a 5/6 en answer check; IQ2 e IQ1 muestran divergencias KL muy altas, con IQ1_S en 4,95 en WikiText-2, practicamente inutilizable). Para produccion se recomienda Q4_K_M o superior. La cuantizacion MIX-Q4_K_S obtiene 4/6 en answer check pese a su tamano similar a Q4_K_M, por lo que la eleccion del esquema concreto importa.
- Dependencia de version: requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente los tensores MIX.
- El modelo esta disenado para agentes on-device; su rendimiento en tareas de razonamiento de largo alcance o contextos muy extensos no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Segundo articulo referenciado: https://arxiv.org/abs/2602.09003
- Repositorio GitHub OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Guia de ejecucion Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
