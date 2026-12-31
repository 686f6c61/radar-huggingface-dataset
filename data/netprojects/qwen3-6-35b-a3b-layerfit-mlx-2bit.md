# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit

## Resumen

Qwen3.6-35B-A3B-LayerFit-MLX-2bit es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen3.6-35B-A3B de Alibaba, publicada por NetProjects (Paris Michalas). El modelo base es un mixture-of-experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token; esta versión lo comprime a 2 bits de media mediante LayerFit, una búsqueda por capas que asigna más bits a las partes más sensibles del modelo. El resultado ocupa 10,3 GB en disco y está pensado para ejecutarse en Apple Silicon, incluidos Mac de 16 GB de memoria unificada en modo "stretch".

La ficha relevante aquí no es solo la cuantización: se trata de un build solo-texto (sin torre de visión) que conserva la ventana de contexto de 262.000 tokens del modelo original, con el modo de razonamiento activado por defecto y licencia Apache-2.0. Frente a una cuantización uniforme de 2 bits del mismo tamaño, LayerFit reporta un 75,0 % de acuerdo top-1 con el bf16 de referencia y una KL de 0,4004, mejorando el 73,9 % y 0,4515 de la mezcla uniforme.

Su relevancia práctica es que permite cargar un MoE de 35B en un portátil Apple con 16 GB de RAM usando `mlx-lm` estándar o LM Studio, algo imposible con el modelo en bf16 (que requeriría decenas de GB). Es, por tanto, una opción de evaluación local para desarrolladores en Mac que necesitan contexto largo y razonamiento sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`) con atención lineal y bloques de atención; cuantización por capas LayerFit |
| Parametros totales | 35B (según nombre y model card; recuento no verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | 2 bits de media con precisión mixta LayerFit; router y gate del experto compartido en bf16 |
| Idiomas soportados | No disponibles (la model card menciona evaluación en inglés, otros idiomas, código, tool calls y matemáticas, sin listado oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 10,3 GB en disco, solo texto (sin torre de visión) |
| Libreria | `mlx-lm` |
| Modelo base | Qwen/Qwen3.6-35B-A3B (revisión `345d467`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de Qwen de 35B parámetros totales con unos 3B activos por token, que combina bloques de atención lineal con bloques de atención estándar y expertos enrutados más un experto compartido. NetProjects no reentrena: aplica una cuantización post-entrenamiento llamada LayerFit, que primero mide la degradación de cada componente (expertos enrutados, experto compartido, bloques de atención lineal y de atención de cada capa, embeddings y cabeza de salida) a baja precisión, y después reparte un presupuesto fijo de bits donde más reduce el error. El router y el gate del experto compartido se mantienen en bf16 para preservar el enrutamiento.

La receta exacta de cuantización está en `layerfit-recipe.json` dentro del repositorio. Según la model card, el harness de evaluación usó 32 pasajes de 512 tokens en inglés, otros idiomas, código, tool calls y matemáticas frente a una conversión MLX en bf16 del modelo original, medido en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO), por lo que esos datos quedan como no disponibles en esta ficha.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 262K tokens.
- Razonamiento en modo "thinking" activado por defecto; se puede desactivar con `enable_thinking: false` en los argumentos de la plantilla de chat (etiquetas think en el formato de chat).
- Generación de código y respuesta a instrucciones técnicas (verificado en el smoke test del autor).
- Aritmética y problemas matemáticos de cierto nivel: 18/20 en GSM8K-20 con thinking desactivado, según la model card.
- Soporte de tool calling / function calling: incluido en el conjunto de evaluación del harness (aunque no se publican resultados desglosados).
- Capacidades multilingües: el harness incluye "otros idiomas", pero no hay listado oficial de idiomas.
- No incluye visión: esta build elimina la torre de visión del modelo base.
- No se documentan capacidades de audio.

## Casos de uso

- Asistente local de contexto largo en Mac: con 262K tokens de ventana, el modelo puede resumir o analizar repositorios completos, contratos extensos o transcripciones largas sin trocear, ejecutándose en 16 GB de memoria unificada.
- Generación de código en portátil: útil para autocompletar, explicar funciones o generar tests en un flujo offline; el smoke test del autor confirma que responde y escribe código en `mlx-lm`.
- Automatización de agentes con tool calling: el modelo base soporta function calling y el harness de cuantización lo incluye, por lo que puede integrarse en pipelines de agentes locales que invocan herramientas (shell, APIs) mediante LM Studio o `mlx-lm`.
- Razonamiento matemático asistido: con thinking activado y decodificación a temperatura 1.0/top_p 0.95, es adecuado para resolver problemas paso a paso en un entorno sin conexión, aceptando la pérdida de precisión de la cuantización a 2 bits.
- Resumen y extracción de información multilingüe: aunque no hay listado oficial de idiomas, el harness del autor cubre varios idiomas distintos del inglés; encaja en tareas de extracción sobre documentación mixta.
- Prototipado y evaluación de modelos en investigación: al ocupar 10,3 GB y cargar con `mlx-lm`, permite comparar el efecto de la cuantización LayerFit frente a cuantizaciones uniformes del mismo tamaño con la misma referencia bf16.
- Chat de atención al cliente en local para pruebas: con contexto largo y modo conversacional, sirve para validar flujos multi-turno antes de desplegar en producción, siempre asumiendo la pérdida de calidad de la cuantización.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del harness del autor (medidos en un MacBook Pro M5 Max el 28 de noviembre de 2026, sobre pesos de lenguaje sin visión, 32 pasajes × 512 tokens):

| Build | Pesos LM | Acuerdo top-1 con bf16 | Error KL |
|---|---|---|---|
| Mezcla 2-bit uniforme (expertos 2-bit, atención 4-bit, resto 3-bit) | 10,3 GB | 73,9 % | 0,4515 |
| **LayerFit 2-bit (esta build)** | **10,3 GB** | **75,0 %** | **0,4004** |

Dato adicional: GSM8K-20 con thinking desactivado da 18/20 en esta build. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; para ellos, la model card remite a la ficha oficial de Qwen/Qwen3.6-35B-A3B.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 10,3 GB de pesos; la model card recomienda este build para Mac de 16 GB en modo "stretch" (cerrando aplicaciones y subiendo `iogpu.wired_limit_mb` a ~75 % de la RAM), dejando margen para macOS y prompts largos.
- Alternativas de la misma familia LayerFit: 2,5-bit (13,7 GB) para 24 GB; 3-bit (16,1 GB) para 32 GB; 4-bit (21,6 GB) para 32 GB stretch o 48 GB.
- GPU recomendadas: Apple Silicon (la model card cita un MacBook Pro M5 Max para las mediciones). No está pensado para GPUs NVIDIA/AMD: el formato MLX no es compatible con CUDA.
- ¿Cabe en GPU de consumo? En Mac de 16 GB sí (en modo stretch); en GPUs de consumo con CUDA no aplica por formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), LM Studio (etiqueta `lm-studio`), y cualquier runtime que cargue pesos MLX estándar. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B LayerFit 2-bit (esta build) | 35B totales, ~3B activos | 262K | 75,0 % top-1 frente a bf16; GSM8K-20 18/20 | Apache-2.0 | Hugging Face, MLX, solo texto |
| Qwen3.6-35B-A3B LayerFit 2,5-bit | 35B totales, ~3B activos | 262K | No disponible en la información | Apache-2.0 | Hugging Face, 13,7 GB, 24 GB de RAM |
| Qwen3.6-35B-A3B LayerFit 4-bit | 35B totales, ~3B activos | 262K | No disponible en la información | Apache-2.0 | Hugging Face, 21,6 GB, 32 GB stretch / 48 GB |
| Qwen/Qwen3.6-35B-A3B (bf16 original) | 35B totales, ~3B activos | 262K | Referencia bf16 del harness; benchmarks oficiales en su ficha | Apache-2.0 | Hugging Face, formato original |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes ni de resultados numéricos de las builds 2,5-bit y 4-bit.

## Limitaciones y advertencias

- La cuantización a 2 bits implica pérdida de calidad medible: 75,0 % de acuerdo top-1 con bf16, es decir, aproximadamente uno de cada cuatro tokens de referencia no coincide. No es adecuado para tareas que exijan fidelidad exacta al modelo original.
- El recuento de parámetros no está verificado (la propia plataforma lo advierte) y no debe inferirse VRAM o tamaño de pesos a partir del nombre del modelo.
- Solo texto: la torre de visión del modelo base se ha eliminado, por lo que no hay capacidades multimodales.
- No hay listado oficial de idiomas; la evaluación multilingüe del autor no sustituye a un benchmark por idioma.
- Riesgo de alucinación propio de modelos cuantizados a baja precisión y de MoE con enrutamiento sensible; el router y el gate permanecen en bf16, pero los expertos en 2 bits amplifican la deriva.
- Formato MLX exclusivo para Apple Silicon: en entornos Linux/CUDA no es directamente utilizable sin reconvertir.
- Licencia Apache-2.0: permite uso comercial, pero NetProjects advierte que no está afiliado a Alibaba Cloud ni al equipo de Qwen, y que LayerFit es una marca registrada de NetProjects; conviene revisar `LICENSE` y `NOTICE`.
- Las mediciones del autor se limitan a 32 pasajes de 512 tokens y a GSM8K-20; no cubren tareas largas, agentes complejos ni contexto cercano a los 262K tokens.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.4-35B-A3B (enlace citado en la model card: https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Build 2,5-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
