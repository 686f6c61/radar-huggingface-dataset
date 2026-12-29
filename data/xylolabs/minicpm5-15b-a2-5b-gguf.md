# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB dentro de la serie MiniCPM5, pensado para agentes que se ejecutan en dispositivo (moviles y PC). El modelo tiene 15.002.556.640 parametros totales segun los metadatos del Hub y activa aproximadamente 2,5 B por token, lo que le permite mantener una huella de inferencia reducida pese al tamano total.

El repositorio analizado, Xylolabs/MiniCPM5-15B-A2.5B-GGUF, es una conversion a formato GGUF de los pesos instruction-tuned del modelo base openbmb/MiniCPM5-15B-A2.5B, orientada a llama.cpp y calibrada con una matriz de importancia (`imatrix.gguf`). Publica una familia amplia de cuantizaciones, desde Q8_0 (15,972 GB) hasta IQ1_S (3,181 GB), con metricas de divergencia KL frente al GGUF BF16, lo que facilita elegir el compromiso entre memoria y fidelidad.

Su relevancia actual radica en que cubre el nicho de agentes locales con tool calling y razonamiento: el autor declara compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y afirma capacidades de razonamiento de nivel medalla de oro en olimpiadas de matematicas (datos del autor, no verificados de forma independiente en la informacion disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, serie MiniCPM5 |
| Parametros totales | 15.002.556.640 (15 B) |
| Parametros activos | 2,5 B (indicado en el nombre del modelo) |
| Longitud de contexto | Hasta 128K segun la tabla de hardware del autor (64K con 16 GB, 32K con 8-12 GB) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-IQ4_NL, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-Q3_K_L, MIX-IQ3_M, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, Q2_K, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M, IQ1_S |
| Idiomas soportados | no disponible (la model card enlaza README en ingles y chino, sin listado formal de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); calibracion `imatrix.gguf`; repo total de 170,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts dispersa: 15 B de parametros totales con 2,5 B activos por token. El repositorio de Xylolabs no incluye pesos en safetensors ni informacion sobre la composicion exacta del entrenamiento; se trata de una cuantizacion post-entrenamiento de `openbmb/MiniCPM5-15B-A2.5B`, con pesos instruction-tuned. La precision de referencia para las metricas de fidelidad es un GGUF en BF16.

La innovacion tecnica destacable del repositorio es la tecnica de cuantizacion: calibracion con matriz de importancia (`imatrix.gguf`) y variantes "MIX" que aplican tipos de cuantizacion distintos segun la capa, optimizando el error medio ponderado entre WikiText-2, datos de chat y un conjunto held-out. El autor reporta divergencia KL frente al BF16; por ejemplo, Q8_0 obtiene 0,007007/0,006021/0,007679 (WikiText-2/chat/held-out) y MIX-IQ2_M (5,58 GB) obtiene 0,216634/0,138380/0,224433, frente a 0,540004/0,443150/0,665363 de Q2_K con un tamano similar. La model card no detalla datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con pesos instruction-tuned, segun la etiqueta `conversational` y la libreria GGUF.
- Razonamiento matematico de nivel olimpico: el autor declara una puntuacion oficial de 123 sobre 126 en la final del CMO 2026 (medalla de oro) y 32 en una auto-evaluacion del IMO 2026, por encima del corte de medalla de oro de 29.
- Capacidades de agente de trabajo general y de agente de programacion, segun la model card del modelo base.
- Compatibilidad con arneses de agente: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Ejecucion local en dispositivos (moviles y PC) con llama.cpp b12847 o posterior.
- Soporte de contexto largo configurable: 32K, 64K o 128K segun la cuantizacion y la memoria disponible.
- Tool calling y funcionamiento multi-paso: no se detalla de forma explicita en la informacion proporcionada; la model card menciona compatibilidad con arneses de agente, pero no documenta el protocolo de herramientas.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion local: el modelo se integra en arneses tipo Claude Code o Codex y ejecuta tareas de edicion y generacion de codigo sin salir del equipo, gracias a su tamano activo de 2,5 B y a la compatibilidad declarada con esos agentes.
- Agente de escritorio en PCs con 12-16 GB de memoria: con MIX-Q4_K_M (9,6 GB) o MIX-Q6_K (12,7 GB) se ejecuta con llama.cpp y contextos de 32K o 64K, suficiente para sesiones de trabajo con documentos largos.
- Inferencia en moviles o portatiles con 8 GB: la variante MIX-IQ2_M ocupa 5,6 GB y permite contexto de 32K segun la tabla de hardware del autor, habilitando asistentes privados donde los datos no salen del dispositivo.
- Razonamiento matematico asistido: el autor presenta resultados de nivel medalla de oro en olimpiadas, lo que resulta adecuado para tutoria o resolucion de problemas competitivos en entornos sin acceso a la nube.
- Despliegue con contexto de 128K en GPUs de 24 GB o mas: con Q8_0 (16,0 GB) el modelo puede procesar documentos extensos, analisis de repositorios o historiales de conversacion largos sin perder fidelidad respecto al BF16 (KL 0,007).
- Procesamiento por lotes autoalojado: el formato GGUF con llama.cpp y la disponibilidad de cuantizaciones desde 3,2 GB (IQ1_S) hasta 16 GB permiten ajustar el coste de memoria por instancia segun el presupuesto y la tolerancia al error de cuantizacion.
- Prototipado de agentes con datos sensibles: al mantenerse local y bajo licencia Apache 2.0, es util para validar flujos de agente en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del modelo base cita dos indicadores declarados por el autor: AA-Index de 11 (primer puesto entre modelos de menos de 20 B, segun el autor) y resultados en CMO 2026 e IMO 2026. No se incluyen comparativas detalladas frente a otros modelos en la informacion proporcionada.

Metricas de fidelidad de cuantizacion frente al GGUF BF16 (divergencia KL):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 15,972 GB | 0,007007 | 0,006021 | 0,007679 |
| MIX-Q6_K | 12,680 GB | 0,008048 | 0,006247 | 0,008928 |
| MIX-Q5_K_M | 11,344 GB | 0,010731 | 0,007603 | 0,011200 |
| MIX-IQ4_NL | 9,617 GB | 0,023991 | 0,015185 | 0,023468 |
| MIX-Q4_K_M | 9,617 GB | 0,021845 | 0,013910 | 0,021136 |
| MIX-IQ2_M | 5,579 GB | 0,216634 | 0,138380 | 0,224433 |
| Q2_K | 5,584 GB | 0,540004 | 0,443150 | 0,665363 |
| IQ1_S | 3,181 GB | 4,951485 | 4,853632 | 5,314718 |

## Requisitos de hardware

- VRAM estimada segun la tabla del autor: 8 GB con MIX-IQ2_M (5,6 GB, contexto 32K); 12 GB con MIX-Q4_K_M (9,6 GB, contexto 32K); 16 GB con MIX-Q6_K (12,7 GB, contexto 64K); 24 GB o mas con Q8_0 (16,0 GB, contexto 128K). El propio autor indica que cada archivo elegido es el de menor KL medio que cabe junto a su cache KV y 1 GB de buffers.
- GPUs de alta gama: A100 u H100 no aparecen en la model card, pero Q8_0 con 16 GB de pesos y contexto de 128K encaja en GPUs de 24 GB o superiores.
- GPUs de consumo: cabe en tarjetas de 8-16 GB con las cuantizaciones intermedias; en RTX 4090 (24 GB) seria posible Q8_0 con contexto largo, segun los requisitos estimados del autor.
- Despliegue: llama.cpp b12847 o posterior (comando de ejemplo: `llama-cli -hf Xylolabs/MiniCPM5-15B-A2.5B-GGUF:Q4_K_M -c 32768 -ngl 99 --min-p 0`); el repo incluye la etiqueta `endpoints_compatible`. No se menciona soporte de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (GGUF Xylolabs) | 15 B | 2,5 B | Hasta 128K | Apache 2.0 | GGUF en Hugging Face | AA-Index 11, primer puesto bajo 20 B segun el autor |
| Qwen3.6-35B-A3B | 35 B | 3 B | no disponible | no disponible en la informacion | no disponible | Superado por MiniCPM5 en capacidad global segun el autor |
| Alternativas GGUF de menos de 20 B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las afirmaciones de rendimiento (AA-Index, CMO 2026, IMO 2026) proceden de la model card del autor y no se acompañan de datos reproducibles en el repositorio consultado.
- Las cuantizaciones agresivas degradan la fidelidad de forma notable: IQ1_S presenta KL de 4,95 en WikiText-2, y Q2_K es peor que MIX-IQ2_M con tamano casi identico; el propio autor recomienda evitar Q2_K.
- No hay informacion sobre sesgos, datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de contenido.
- Riesgo de alucinacion: no hay documentacion especifica; el autor menciona el uso de `--min-p 0` como ajuste de muestreo recomendado.
- El soporte de idiomas no esta documentado; la model card del base enlaza versiones en ingles y chino, sin listado formal, por lo que no hay garantia para castellano.
- El soporte de tool calling, agentes multi-paso y protocolo de herramientas no esta detallado en la informacion disponible; la compatibilidad con arneses de agente es una afirmacion del autor.
- Requisitos de despliegue: llama.cpp b12847 o posterior; otras herramientas (vLLM, TGI, Ollama) no estan documentadas.
- Licencia Apache 2.0: permite uso comercial con cumplimiento de las obligaciones de la licencia y del archivo NOTICE incluido en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- README en chino del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
- Paper referenciado en las etiquetas del repositorio (sin enlace en la model card): arxiv:2602.09003
