# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer de mezcla de expertos (MoE) con unos 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La publica el usuario netprojects (Paris Michalas, NetProjects), sin afiliacion con NVIDIA, y esta optimizada para ejecutarse en Apple Silicon mediante la libreria mlx-lm.

El modelo base esta disenado para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1M de tokens. Esta variante emplea la receta propia LayerFit v3, que combina busqueda del rango de redondeo por grupo de pesos con retroalimentacion de error GPTQ, y ocupa 15,2 GB en disco. El atractivo principal es que permite ejecutar un MoE de 30B en Macs de 24 GB de memoria unificada manteniendo una fidelidad alta frente a los pesos BF16 originales.

La ficha se centra en esta build cuantizada; los datos de arquitectura y capacidades provienen de la model card del autor de la cuantizacion y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Mamba (tipo `nemotron_h`), 23 capas de expertos con 128 expertos por capa |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | Hasta 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | 3 bits en expertos; 8 bits en atencion, Mamba, experto compartido, embeddings y capa de salida; BF16 en routers y normas |
| Idiomas soportados | No disponible (la model card menciona texto multilingue en la calibracion, sin lista de idiomas) |
| Licencia | OpenMDW 1.1 (heredada del modelo base de NVIDIA) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de NVIDIA con arquitectura `nemotron_h`: combina capas de atencion, capas Mamba y 23 capas de expertos con 128 expertos cada una, activando unos 3B de parametros por token. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

Esta build no reentrena el modelo: aplica una cuantizacion post-entrenamiento con LayerFit v3. La receta busca el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, y redondea con retroalimentacion de error GPTQ (Frantar et al., ICLR 2023, arXiv:2210.17323). Al tener 128 expertos por capa, cada experto se redondea sobre el texto que realmente se enruta hacia el, y se conserva el redondeo mas cercano al original en texto reservado. El texto de calibracion mezcla respuestas del propio modelo, texto general, codigo y varios idiomas, incluido el conjunto de calibracion de oMLX (Apache-2.0). La receta completa esta en `layerfit-recipe.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo "thinking" activado por defecto: la respuesta empieza con razonamiento que termina en etiquetas think; se puede desactivar con `enable_thinking=False` en `apply_chat_template`.
- Programacion agentica y uso de herramientas (tool calling / function calling), con API compatible con OpenAI mediante `mlx_lm.server`.
- Razonamiento multi-paso para agentes.
- Capacidades multilingues (la calibracion incluye varios idiomas, pero no se detalla la lista).
- Soporte de contexto largo de hasta 1M tokens segun el modelo base.
- No se mencionan capacidades de vision ni de audio.

## Casos de uso

- Asistente de programacion local en Mac: con tool calling y modo thinking, el modelo puede resolver tareas de codigo en un flujo agente, ejecutando herramientas mediante `mlx_lm.server` y su API compatible con OpenAI.
- Agentes autonomos multi-paso en portatil: la ventana de hasta 1M tokens permite mantener el historial completo de una tarea larga sin truncar, algo util para agentes que iteran sobre repositorios o documentos extensos.
- Analisis de documentacion tecnica: la build mantiene un 88,9% de coincidencia de siguiente token en documentos frente a BF16, por lo que es adecuada para resumen y preguntas sobre manuales y especificaciones.
- Atencion al cliente automatizada en local: conversaciones multi-turno con contexto largo, sin enviar datos a la nube, aprovechando el despliegue en Apple Silicon.
- Razonamiento matematico asistido: el modo thinking permite resolver problemas paso a paso; en GSM8K (50 preguntas) esta build obtiene 47/50, cercano a los 48/50 de la version 4-bit.
- Prototipado y evaluacion de modelos en Mac de 24 GB: permite probar un MoE de 30B con 3B activos en hardware de consumo antes de desplegar en servidores.
- Generacion de codigo en pipelines locales de CI/CD en estaciones Mac: integrable via `mlx_lm.generate` en scripts Python.

## Benchmarks y rendimiento

Datos de la model card, medidos en un MacBook Pro M5 Max (128 GB) el 19 de diciembre de 2026 contra los pesos BF16 de NVIDIA ejecutados en MLX, sobre texto no usado para construir las builds:

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| Plain 4-bit, mismo tamano | 18,9 GB | 95,6% | 90,8% | 0,020 | 0,054 | 48/50 | 20,8 GB |
| oQ4e (dsif2012) | 18,9 GB | 96,7% | 92,1% | 0,012 | 0,040 | no disponible | no disponible |
| **LayerFit 3-bit (esta build)** | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| Plain 3-bit, mismo tamano | 15,2 GB | 92,7% | 85,5% | 0,060 | 0,130 | 45/50 | 17,2 GB |
| oQ3.5e (masaomi346) | 15,2 GB | 94,7% | 88,7% | 0,032 | 0,084 | no disponible | no disponible |

KL mas bajo indica mayor cercania al modelo original. No se publican resultados de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida en las pruebas: 17,2 GB para esta build de 15,2 GB en disco.
- Encaja en Mac con 24 GB de memoria unificada, segun la tabla de compatibilidad del autor.
- Para Mac de 32 GB o mas, el autor recomienda la build LayerFit 4-bit (18,9 GB, 20,8 GB de pico).
- Hardware de pruebas: MacBook Pro M5 Max de 128 GB; no hay datos de rendimiento en otros chips.
- Despliegue: `mlx-lm` (chat, generacion y servidor OpenAI-compatible con tool calls).
- Existen ficheros GGUF para llama.cpp en un repositorio separado del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (LayerFit 3-bit MLX) | 30B totales / ~3B activos | Hasta 1M (modelo base) | 3 bits (MLX) | OpenMDW 1.1 | Hugging Face, 15,2 GB |
| LayerFit 4-bit MLX (mismo autor) | 30B / ~3B activos | Hasta 1M | 4 bits (MLX) | OpenMDW 1.1 | Hugging Face, 18,9 GB |
| oQ3.5e (masaomi346) | 30B / ~3B activos | Hasta 1M | 3,5 bits (MLX) | OpenMDW 1.1 | Hugging Face, 15,2 GB |
| GGUF llama.cpp (mismo autor) | 30B / ~3B activos | Hasta 1M | GGUF | OpenMDW 1.1 | Hugging Face |

Frente a oQ3.5e, esta build obtiene mejor coincidencia de siguiente token en respuestas propias (95,2% frente a 94,7%) y mejor KL en ambos conjuntos (0,026 frente a 0,032; 0,083 frente a 0,084). Frente a la version 4-bit, sacrifica algo de fidelidad (KL 0,026 frente a 0,012) a cambio de 3,7 GB menos de disco y 3,6 GB menos de memoria pico, lo que habilita Macs de 24 GB.

## Limitaciones y advertencias

- Es una cuantizacion a 3 bits: la fidelidad al BF16 original es menor que en 4 bits (KL 0,026 frente a 0,012 en respuestas propias) y puede degradar tareas sensibles a precision.
- El rendimiento en GSM8K de esta build (47/50) es ligeramente inferior al de la build 4-bit (46/50 frente a 48/50 en el 4-bit plano); los numeros por build no son monotonicos, por lo que conviene validar en la tarea concreta.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir de el.
- Riesgo de alucinacion propio de un modelo de lenguaje; no se documentan tasas especificas.
- Sesgos: la model card indica que se incluyen las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA, pero no se detallan.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos antes de uso comercial; no se resume aqui su alcance.
- Solo funciona en Apple Silicon con MLX; para otros entornos hay que usar los GGUF o el modelo base.
- El modo thinking esta activado por defecto y consume tokens adicionales; desactivarlo con `enable_thinking=False` si se busca respuesta directa.
- No hay lista de idiomas soportados publicada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una build reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Ficheros GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Codigo GPTQ: https://github.com/IST-DASLab/gptq
- LayerFit en GitHub: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
