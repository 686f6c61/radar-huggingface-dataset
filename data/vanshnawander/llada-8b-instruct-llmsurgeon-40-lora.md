# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40-LoRA

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-40-LoRA es un adaptador LoRA entrenado sobre el checkpoint podado vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40, una variante de LLaDA-8B-Instruct (modelo de difusion de gran escala para texto de 8B parametros) comprimida mediante la tecnica LLM Surgeon. El adaptador se entrena de forma secuencial sobre los splits de WikiText-2, C4 y Alpaca, y finalmente se fusiona en el checkpoint podado, con los factores LoRA enmascarados para que las filas y columnas podadas permanezcan exactamente a cero, siguiendo el enfoque de LLM Surgeon.

El interes radica en que demuestra un flujo completo de compresion mas adaptacion para modelos de difusion de texto: se reduce el checkpoint original, se recupera calidad con un LoRA secuencial y se publican evaluaciones detalladas que incluyen perplejidad en C4 y WikiText2, ademas de tareas como ARC, BoolQ, PIQA, OpenBookQA, WinoGrande y tinyGSM8k. Es un modelo de investigacion, con 141 descargas y 14 likes en el momento de la consulta, orientado a validar metodologias de poda sobre arquitecturas de difusion.

La relevancia actual es doble: por un lado, aporta datos reproducibles sobre la degradacion y recuperacion de un modelo de difusion de 8B tras poda; por otro, muestra como aplicar LoRA sobre checkpoints podados sin reintroducir pesos en las dimensiones eliminadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de texto (LLaDA), transformer encoder con codificacion enmascarada; adaptador LoRA fusionado |
| Parametros totales | 8B nominales (LLaDA-8B-Instruct); el checkpoint esta podado por LLM Surgeon, sin dato exacto de parametros tras poda |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors con custom_code (requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de LLaDA-8B-Instruct, un modelo de difusion para generacion de texto que, a diferencia de los transformers autoregresivos, genera mediante un proceso de denoising iterativo sobre secuencias enmascaradas. La evaluacion incluida en la model card refleja esta peculiaridad: HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising, donde LLaDA produce un unico bloque de 512 tokens. Esto implica una latencia sensiblemente mayor que la decodificacion autoregresiva clasica.

Sobre el checkpoint podado por LLM Surgeon (vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40) se entreno un unico adaptador LoRA de forma secuencial: primero WikiText-2, despues C4 y por ultimo Alpaca. El adaptador final se fusiono en el checkpoint podado, enmascarando los factores LoRA para que las filas y columnas eliminadas permanezcan exactamente a cero. Los adaptadores intermedios y finales estan bajo `adapters/`, y la configuracion y revisiones de origen se registran en `finetune_manifest.json`. Se indica que la verificacion de recarga y forward paso correctamente. No se detallan hiperparametros de LoRA (rango, alpha), numero de tokens de entrenamiento, uso de RLHF o DPO, ni la composicion exacta de los datos de Alpaca.

## Capacidades

- Generacion de texto no autoregresiva mediante difusion (denoising iterativo).
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado en ARC, OpenBookQA, BoolQ, PIQA, WinoGrande).
- Evaluacion de generacion de codigo (HumanEval) y aritmetica elemental (tinyGSM8k), aunque con rendimiento muy bajo en el ultimo.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Modo thinking o capacidades especiales: no disponible; la unica particularidad es el proceso de difusion y las 512 iteraciones de denoising empleadas en las evaluaciones.

## Casos de uso

- Investigacion en compresion de modelos de difusion: usar este checkpoint como referencia para medir cuanto rendimiento se recupera con LoRA secuencial tras la poda LLM Surgeon, comparando perplejidad en C4 y WikiText2.
- Validacion de pipelines de poda y adaptacion: servir de ejemplo reproducible de fusion de LoRA con mascaras en filas y columnas podadas, aplicable a otros transformers podados.
- Experimentacion con generacion por difusion de texto: evaluar el comportamiento de LLaDA en tareas controladas de longitud fija (por ejemplo, generacion de 512 tokens en el proceso de denoising) en entornos academicos.
- Analisis de latencia y costo computacional: medir el compromiso entre pasos de denoising y calidad de salida frente a modelos autoregresivos de 8B, como insumo para estudios de eficiencia.
- Benchmarking de inferencia con `trust_remote_code`: uso en entornos de evaluacion donde se requiere cargar modelos con codigo personalizado y verificar el forward pasado sobre pesos safetensors.
- Estudio de degradacion en razonamiento aritmetico: el resultado de tinyGSM8k (exact_match estricto de 0.0055) es un caso de analisis de como la poda impacta tareas sensibles a la precision numerica.

## Benchmarks y rendimiento

Evaluacion publicada en la model card, configuracion BF16, seed 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado). Pesos fijados a la revision a9419c523a40.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 27.889486 |
| ppl:wikitext2 | perplexity | 13.496407 |
| arc_challenge | acc | 0.366894 |
| arc_challenge | acc_norm | 0.419795 |
| arc_easy | acc | 0.612374 |
| arc_easy | acc_norm | 0.568182 |
| boolq | acc | 0.769419 |
| openbookqa | acc | 0.232000 |
| openbookqa | acc_norm | 0.340000 |
| piqa | acc | 0.670294 |
| piqa | acc_norm | 0.671926 |
| tinyGSM8k | exact_match strict | 0.005529 |
| tinyGSM8k | exact_match flexible | 0.050660 |
| winogrande | acc | 0.640884 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible. La model card indica que las puntuaciones de benchmark se publican por separado y que los benchmarks ausentes estan pendientes, no son cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo es de 16.3 GB, lo que sugiere pesos en BF16, aunque no se debe inferir el numero exacto de parametros ni VRAM a partir del contador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; un modelo nominal de 8B en BF16 tipicamente requeriria al menos 16 GB de VRAM, pero este dato no esta confirmado en la ficha.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion usa 512 pasos de denoising para 512 tokens, lo que indicaria una latencia elevada frente a decodificacion autoregresiva, aunque no se reportan numeros de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-LLMSurgeon-40-LoRA (este) | 8B nominales (podado) | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face, 141 descargas |
| vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40 | 8B nominales (podado) | No disponible | No disponible | No disponible | Hugging Face, checkpoint base |
| LLaDA-8B-Instruct | 8B | No disponible en esta busqueda | No disponible | No disponible | Hugging Face (referencia) |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas; solo se identifica la relacion jerarquica con el checkpoint base y el modelo original.

## Limitaciones y advertencias

- El modelo ha sido podado, por lo que es esperable una degradacion respecto al LLaDA-8B-Instruct original; el bajo resultado en tinyGSM8k (0.0055 strict, 0.0507 flexible) sugiere una capacidad aritmetica muy limitada.
- El rendimiento en tareas de opcion multiple es modesto (por ejemplo, openbookqa acc de 0.232), lo que desaconseja su uso en aplicaciones de razonamiento de alta fiabilidad.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio y anade riesgos de seguridad en produccion.
- No se dispone de informacion sobre sesgos, alucinacion especifica, contexto maximo ni cuantizaciones oficiales.
- El proceso de generacion por difusion con cientos de pasos de denoising implica un coste de latencia alto y una planificacion de despliegue distinta a la de modelos autoregresivos.
- Los benchmarks ausentes estan pendientes, no son ceros; conviene consultar los JSON crudos para conocer la configuracion exacta de cada evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40-LoRA
- Modelo base: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
