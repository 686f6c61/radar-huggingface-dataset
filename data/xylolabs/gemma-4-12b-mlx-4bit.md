# Xylolabs/gemma-4-12B-MLX-4bit

## Resumen
`Xylolabs/gemma-4-12B-MLX-4bit` es una conversion a formato MLX y cuantizacion de 4 bits del modelo `google/gemma-4-12B`, realizada por Xylolabs. El modelo original pertenece a la familia Gemma 4 de Google DeepMind, disenada para ejecucion local con arquitectura hibrida (dense y MoE en las variantes superiores), ventana de contexto de hasta 256K tokens y soporte multimodal nativo (texto, imagen, video y audio en los modelos E2B, E4B y 12B).

Esta variante concreta mantiene unicamente los pesos de texto en MLX, lo que la hace adecuada para entornos Apple Silicon (macOS) mediante la libreria `mlx-lm`. Con 6,9 GB de tamano de repositorio y una tasa de bits inferior a 4,5 bpw, ocupa aproximadamente la mitad del espacio de la variante de 8 bits y un 68% del de 6 bits, a costa de una perdida notable de fidelidad respecto a BF16 (KL de divergencia de 0,054 en WikiText-2 frente a 0,004 del 8-bit).

La relevancia practica de este modelo reside en permitir ejecutar un modelo de 12B parametros en portatiles Apple con memoria unificada limitada, manteniendo la arquitectura Gemma 4 (razonamiento con modos de thinking configurables, function calling nativo y soporte de system prompt). No obstante, la cuantizacion de 4 bits introduce degradacion medible en calidad respecto a las variantes de 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Unified (transformer multimodal; los pesos distribuidos aqui son solo de texto en formato MLX) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre indica 12B, sin verificar) |
| Parametros activos | No disponible (el modelo base 12B es presumiblemente dense, no MoE, pero no se confirma en la ficha) |
| Longitud de contexto | Hasta 256K tokens segun la model card del modelo base (no confirmado especificamente para esta cuantizacion) |
| Tipos de cuantizacion | 4 bits (superior a 4,5 bpw segun el autor); familia de cuantizaciones del mismo autor: 3, 4, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; no se detallan en la ficha de esta variante |
| Licencia | Apache License 2.0 |
| Formato de pesos | MLX en safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B` pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas dense y Mixture-of-Experts en distintas variantes (E2B, E4B, 12B, 26B A4B y 31B). La version 12B es multimodal sin encoder separado: procesa texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio de forma nativa, lo que Google denomina diseno "encoder-free". Incluye modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system`.

Xylolabs ha convertido los pesos a MLX y aplicado cuantizacion de 4 bits (por debajo de 4,5 bpw). La model card reporta evaluaciones sobre WikiText-2, un conjunto de chat y un conjunto held-out frente a los pesos MLX BF16 del propio modelo base, con metricas de divergencia KL y acuerdo top-1. No se proporciona informacion sobre el proceso de entrenamiento (numero de tokens, mezcla de datos, RLHF, DPO o datos especificos de la cuantizacion, como calibracion o metodo exacto de redondeo). El autor enlaza un repositorio `tensix-bfp-gptq` en los recursos graficos de la model card, lo que sugiere un pipeline de cuantizacion propio, aunque el metodo no se detalla.

## Capacidades

- Generacion de texto en mas de 140 idiomas segun la model card del modelo base.
- Razonamiento con modos de thinking configurables (etiquetas think) en toda la familia Gemma 4.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones previas, con function calling nativo.
- Soporte de `system` prompt nativo para interacciones estructuradas.
- En el modelo base: comprension de imagen con resolucion y relacion de aspecto variable, video y audio (las capacidades multimodales no estan presentes en esta exportacion de pesos: la propia model card indica "Text-only MLX weights").
- Contexto de hasta 256K tokens en el modelo base (los modelos pequenos de la familia tienen 128K).
- Pensado para ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- **Asistente de codigo local en macOS**: ejecutar `mlx_lm.generate` o un servidor MLX-LM dentro de un MacBook con memoria unificada, usando function calling para integrar herramientas locales (shell, editores, navegacion de ficheros) sin enviar codigo a la nube.
- **Atencion al cliente en dispositivo**: conversaciones multi-turno con historial largo aprovechando el contexto extendido del modelo base, desplegadas en portatiles de soporte o quioscos sin dependencia de API.
- **Procesamiento de documentos con contexto largo**: analisis de manuales, contratos o documentacion tecnica que requieren decenas de miles de tokens en un solo prompt, en equipos con 16-24 GB de memoria unificada.
- **Generacion y revision de codigo en pipelines locales**: integracion en flujos de CI/CD autoalojados en Apple Silicon para revisar diffs o generar tests, con la ventaja de privacidad al no salir el codigo de la maquina.
- **Asistente de investigacion con razonamiento**: tareas de analisis y sintesis donde el modo de thinking mejora la calidad de la respuesta, en entornos donde la cuantizacion de 4 bits supone la unica forma de ejecutar un modelo de 12B en local.
- **Prototipado rapido de agentes**: empleo de la API de `mlx-lm` para iterar sobre disenos de agentes multi-paso en local antes de desplegar en infraestructura mayor.

## Benchmarks y rendimiento

La model card del autor presenta metricas de fidelidad frente a los pesos MLX BF16 del modelo base, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,896 | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | - |
| Xylolabs MLX 6-bit | 10,107 | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| Xylolabs MLX 8-bit | 12,652 | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | - |
| Xylolabs MLX 3-bit | 5,978 | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria**: el repositorio ocupa 6,9 GB; la model card de cuantizacion indica "below 4.5 bpw; for memory-limited setups", lo que sugiere un objetivo de alrededor de 8-10 GB de memoria unificada para inferencia con margen para KV cache.
- **GPU recomendadas**: exclusivamente Apple Silicon (M1/M2/M3/M4) con memoria unificada, dado que la libreria `mlx` no soporta GPUs NVIDIA o AMD. No se proporcionan recomendaciones de GPU por parte del autor.
- **Consumer GPU**: no aplica en el sentido tradicional; si en portatiles y sobremesas Apple con al menos 16 GB de memoria unificada recomendados para contexto largo.
- **Despliegue**: `mlx-lm` version 0.32.2 o superior, con ejemplo rapido `mlx_lm.generate --model Xylolabs/gemma-4-12B-MLX-4bit --prompt "The capital of Australia is"`. No es compatible con vLLM, llama.cpp, Ollama ni TGI (formato MLX).
- **Latencia y throughput**: no se proporcionan cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B MLX 4-bit | 12B (no verificado) | Hasta 256K en el base | KL WikiText-2 0,054; top-1 91,54% frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs gemma-4-12B MLX 6-bit | 12B | Hasta 256K en el base | KL 0,005; top-1 96,69% | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs gemma-4-12B MLX 8-bit | 12B | Hasta 256K en el base | KL 0,004; top-1 97,52% | Apache 2.0 | Hugging Face, formato MLX |
| google/gemma-4-12B (BF16) | 12B | Hasta 256K | Referencia de fidelidad | Apache 2.0 | Hugging Face |

La comparacion natural es entre las propias cuantizaciones del autor: frente a la variante de 6 bits, la de 4 bits multiplica por mas de 10 la divergencia KL en WikiText-2 y pierde 5 puntos porcentuales de acuerdo top-1, a cambio de ahorrar unos 3,2 GB de memoria. Frente a BF16 no se han publicado metricas de tareas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion de 4 bits degrada la calidad de forma apreciable: 91,54% de acuerdo top-1 frente a BF16 en WikiText-2 y 88,82% en el conjunto held-out, frente a mas del 97% en 6 y 8 bits.
- Solo contiene pesos de texto: no incluye las capacidades multimodales (imagen, video, audio) que el modelo base `google/gemma-4-12B` si ofrece.
- Exclusiva para Apple Silicon; no es utilizable con motores de inferencia estandar en GPUs NVIDIA ni con runtimes tipo vLLM, Ollama o llama.cpp.
- El registro de parametros no esta verificado segun la propia ficha; no debe inferirse el tamano real ni la memoria a partir de la etiqueta 12B.
- No se detalla el metodo de cuantizacion ni la calibracion; tampoco si se han preservado todas las capas (por ejemplo, embeddings o cabezas de salida) en mayor precision.
- No se dispone de datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad especificas para esta variante.
- La licencia Apache 2.0 permite uso comercial; debe conservarse el fichero LICENSE y el NOTICE proporcionados.
- El prompt de la model card invita a "dar este prompt a un agente de codigo"; no debe ejecutarse sin revision humana.

## Enlaces

- Modelo: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variantes 3, 6 y 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit, https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit, https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Documento de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion sugerido por la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Github de Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
