# nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-GGUF es la distribucion cuantizada en formato GGUF del modelo MiniCPM5-15B-A2.5B-Unbound, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) creado por nokeep labs a partir de los pesos BF16 verificados de su version sin cuantizar. El modelo parte de la base openbmb/MiniCPM5-15B-A2.5B y aplica un post-entrenamiento orientado a eliminar capas de rechazo (uncensored), manteniendo al mismo tiempo las capacidades de razonamiento, codigo y uso de herramientas del modelo original.

Con 15.002.556.640 parametros totales y una arquitectura MoE que activa aproximadamente 2.500 millones de parametros por token, el modelo combina la calidad de un modelo de 15B con la velocidad de inferencia de uno de 2.5B activos. Su relevancia practica reside en que estas cuantizaciones con calibracion imatrix permiten ejecutar el modelo completo en GPUs de consumo (12-16 GB de VRAM o Apple Silicon unificado) con un rendimiento de 181 tokens por segundo en CUDA.

El repositorio publica cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0), todos con SHA-256 verificado, y aplica un parche explicito al token bos (tokenizer.ggml.add_bos_token = false) para evitar el bug de doble BOS en plantillas de chat de MiniCPM5. La fecha indicada en los metadatos del Hub es el 5 de diciembre de 2026, con ultima actualizacion el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), MiniCPM5MoEForCausalLM |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.5B (A2.5B) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de llama-server; soporte evaluado de 32K y 64K en Needle-in-a-Haystack |
| Tipos de cuantizacion | Q4_K_M (9.12 GB), Q5_K_M (10.68 GB), Q6_K (12.34 GB) con imatrix GPU, y Q8_0 (15.97 GB); existe version BF16 de 30.0 GB en el repositorio hermano |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (exportado directamente desde pesos BF16) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts basado en la implementacion MiniCPM5MoEForCausalLM, con un repositorio hermano de LoRA que menciona atencion completa y un MoE de 160 expertos en capas; los detalles completos de capas, dimensiones y distribucion de expertos no estan disponibles en la informacion proporcionada. La cuantizacion GGUF se realiza a partir de los pesos BF16 de la version Unbound mediante calibracion CUDA con llama-imatrix, lo que busca preservar la calidad por encima de cuantizaciones sin calibracion. El modelo cuenta con soporte de modo razonamiento controlable via plantillas de chat (chat_template_kwargs con enable_thinking) y una salida de razonamiento que el autor describe como alineada contra estancamientos y divagaciones.

Respecto al entrenamiento, el modelo original Unbound parte de openbmb/MiniCPM5-15B-A2.5B y aplica fases de post-entrenamiento orientadas a eliminar la capa de seguridad; el repositorio hermano de LoRA menciona adaptadores de las etapas 3-4 (3.18 GB), aunque no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de RLHF o DPO en la informacion disponible. La documentacion del autor afirma que el modelo mejora el rendimiento del modelo original en 6 de 7 benchmarks de capacidades emparejados.

## Capacidades

- Generacion de texto conversacional en modo directo, con razonamiento opcional activable o desactivable mediante plantilla.
- Razonamiento de multiples pasos (thinking mode), con etiquetas think cuyos traces estan alineados para evitar bucles.
- Codigo ejecutable: 97.0% de pass@1 en HumanEval Python sobre 164 problemas.
- Matematicas: 96.0% (thinking on) y 95.5% (thinking off) en GSM8K, con 0% de truncamientos por limite de longitud.
- Razonamiento cientifico: 70.2% en GPQA Diamond (n=198) y 81.0% en MMLU-Pro (n=200).
- Tool calling y function calling: 92.0% en BFCL-100 con thinking on (simple 96%, multiple 88%), sin errores de marcado.
- Contexto largo: 100% en Needle-in-a-Haystack a 32K y 64K.
- Escritura creativa con EQ-Bench (mencionado como caso de uso del modo thinking).
- Roleplay multi-turno en modo thinking off.
- Capacidades multilingues: no disponibles como dato declarado, aunque la practica habitual del modelo base no se especifica.
- Caracteristica especial: alineacion sin rechazo (uncensored/unbound), sin capa de seguridad.

## Casos de uso

- Servidor local de chat y asistente personal en GPU de consumo: con un unico archivo Q4_K_M de 9.12 GB se puede ejecutar llama-server con -ngl 99 en una GPU de 12-16 GB de VRAM o en un Mac con memoria unificada, proporcionando un asistente usable a 181 tokens por segundo en CUDA.
- Generacion de codigo offline: un modelo de 15B que activa 2.5B y anota 97% pass@1 en HumanEval es adecuado para autocompletado y generacion de funciones en entornos sin salida a internet, usando temperature 0.0 para salida determinista.
- Agentes y automatizacion con tool calling: su 92% en BFCL-100 permite construir pipelines de agentes que invoquen APIs o funciones, con el modo thinking off para llamadas rapidas de baja latencia y on para planificaciones complejas.
- Procesamiento de documentos largos: el 100% en Needle-in-a-Haystack a 32K/64K lo habilita para resumen y extraccion sobre contratos, informes o expedientes de decenas de miles de tokens en local.
- Investigaacion y red-teaming de seguridad en IA: al ser una version sin capa de rechazo bajo Apache-2.0, sirve para estudiar comportamientos, evaluar riesgos de jailbreak o comparar respuestas frente al modelo original.
- Escritura creativa y roleplay conversacional: la documentacion recomienda thinking off con temperature 0.75 y top_p 0.90 para conversacion multi-turno, escenario en el que el modelo ha sido ajustado.
- Clasificacion y extraccion en lotes sobre on-premise: combinando la velocidad de 2.5B activos y la calidad de un 15B en cuantizacion Q6_K (12.34 GB), puede procesar volumenes altos de textos sin enviar datos a servicios externos.
- Desarrollo de asistentes de proposito especifico sin moderacion previa: tras anadir la capa de moderacion propia del despliegue, el modelo puede atender dominios como soporte tecnico o redaccion tecnica sin rechazar instrucciones que el modelo original filtraria.

## Benchmarks y rendimiento

El autor publica comparativas del modelo Unbound frente al modelo original openbmb/MiniCPM5-15B-A2.5B. No hay datos disponibles sobre el rendimiento especifico de cada cuantizacion GGUF frente a los pesos BF16.

| Benchmark | Stock openbmb/MiniCPM5 | MiniCPM5-15B-A2.5B-Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198, code-marked) | 62.1% (123/198) | 70.2% (139/198) | +8.1 |
| MMLU-Pro (n=200) | 77.5% | 81.0% | +3.5 |
| HumanEval Python (n=164, unit tests) | 93.9% | 97.0% (159/164 pass@1) | +3.1 |
| GSM8K (thinking on / off, n=200) | 95.0% / - | 96.0% / 95.5% | +1.0 |
| BFCL-100 tool calling (thinking on) | - | 92.0% (simple 96%, multiple 88%, 0 errores de marcado) | - |
| BFCL-100 tool calling (thinking off) | - | 63.0% (según extracto disponible) | - |
| Needle-in-a-Haystack 32K / 64K | - | 100% / 100% | - |

Rendimiento de inferencia reportado: 181 tokens por segundo en CUDA con Q4_K_M, 263 tokens por segundo en H100 y 199 tokens por segundo en PRO 6000 con la version BF16 en vLLM/SGLang. Tambien se reporta un 1.98% de bucles en el conjunto completo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M aproximadamente 9.5-10.5 GB con overhead de contexto; Q5_K_M aproximadamente 11-12 GB; Q6_K aproximadamente 13-14 GB; Q8_0 aproximadamente 16-17 GB.
- GPUs recomendadas: RTX 4090 (24 GB) para cualquier cuantizacion con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q5_K_M o Q6_K con contexto moderado; RTX 4060 Ti 16 GB para Q4_K_M o Q5_K_M; Apple Silicon con 32 GB de memoria unificada para Q8_0.
- Cabida en GPU de consumo: si, el Q4_K_M (9.12 GB) cabe en tarjetas de 12 GB y en Mac con 16 GB unificados; es el archivo recomendado por el autor como uso diario.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio y Ollama; para la version BF16 se recomiendan vLLM, SGLang o Transformers, con rendimiento de 263 tok/s en H100 y 199 tok/s en PRO 6000.
- Latencia y throughput estimados: 181 tokens por segundo con Q4_K_M en CUDA; el ejemplo, llama-server con -c 32768 y --jinja, funciona como destino de API compatible con OpenAI.
- Otros ajustes: es necesario mantener repeat-penalty por debajo o igual a 1.05, ya que la supresion de bucles esta integrada en los pesos; el archivo BOS esta parcheado para evitar conflictos en la plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dato de rendimiento clave | Licencia | Formato/Disponibilidad |
|---|---|---|---:|---|---|
| MiniCPM5-15B-A2.5B-Unbound-GGUF (este repo) | 15B totales, ~2.5B activos | 32K configurado, 64K evaluado | 97.0% HumanEval, 81.0% MMLU-Pro, 92.0% BFCL-100 | Apache-2.0 | GGUF, 4 cuantizaciones |
| openbmb/MiniCPM5-15B-A2.5B (modelo original) | 15B totales, ~2.5B activos | No disponible | 93.9% HumanEval, 77.5% MMLU-Pro, 62.1% GPQA | No disponible en la informacion | No disponible en la informacion |
| nokeepai/MiniCPM5-15B-A2.5B-Unbound (BF16) | 15B totales, ~2.5B activos | No disponible | Igual base Unbound, pero en BF16 | Apache-2.0 | Safetensors/BF16, 30.0 GB |
| nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA | Adaptadores (3.18 GB) | No disponible | No disponible | No disponible en la informacion | Safetensors, LoRA sobre atencion completa y MoE de 160 expertos |

No se dispone en la informacion proporcionada de comparativas con otros modelos de 15B/MoE de terceros distintos de la familia MiniCPM5 y del propio autor.

## Limitaciones y advertencias

- Modelo sin capa de seguridad: el aviso del autor indica que sigue instrucciones daninas que el modelo original rechaza; no debe desplegarse sin una capa de moderacion propia.
- Riesgo de alucinacion: como cualquier transformer generativo, puede producir contenido falso o incoherente; los benchmarks de contexto largo no eliminan inventado de hechos. No se publican datos de tasa de alucinacion.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones especificas; dado el post-entrenamiento orientado a eliminar rechazos, es esperable una menor resistencia a solicitudes sesgadas.
- Idiomas: no hay listado oficial de idiomas soportados en la informacion disponible; no se garantiza un rendimiento multilingue fuera de ingles o chino.
- Contexto: la configuracion de ejemplo usa 32.768 tokens; las pruebas de Needle a 64K no implican que toda la calidad conversacional se mantenga a esa longitud.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo original openbmb/MiniCPM5-15B-A2.5B y la naturaleza uncensored pueden implicar obligaciones adicionales de cumplimiento normativo al desplegar; revisar la licencia del modelo base.
- Integracion: es necesario aplicar la plantilla de chat correcta y la opcion enable_thinking; usar repeat-penalty por encima de 1.05 perjudica la calidad por supresion excesiva.
- Investigacion y datos: no hay informacion sobre tamaño del dataset, composicion ni regimen de RLHF; las mejoras comparadas con el modelo original provienen del autor y se basan en muestras de n=164 a n=200, por lo que los deltas, por ejemplo +3.1 en HumanEval, tienen margen de error.
- La cuantizacion Q4_K_M introduce perdida de precision frente a BF16; para tareas criticas de codigo se recomienda Q6_K o Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Adaptadores LoRA: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/minicpm5-unbound/
- API de nokeep (otros modelos sujetos a moderation): https://nokeep.ai/api?ref=hf-minicpm5
- Perfil de autor en Hugging Face: https://huggingface.co/nokeepai
- Red social X del autor: https://x.com/nokeepai
- Red social X de colaborador: https://x.com/nikshepsvn
- Red social X de colaborador: https://x.com/mad3man0
- Comunidad Discord: https://discord.gg/DPyCnbFE6b
- Fichero de sumas SHA256: SHA256SUMS en el repositorio del modelo
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
