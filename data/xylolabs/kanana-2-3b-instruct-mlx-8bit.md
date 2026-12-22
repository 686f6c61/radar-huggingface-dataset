# Xylolabs/kanana-2-3b-instruct-MLX-8bit

## Resumen

kanana-2-3b-instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo instruct kakaocorp/kanana-2-3b-instruct, desarrollado por Kakao (Corea del Sur) dentro de su segunda generacion de Small Language Models (Kanana-2 SLM). El modelo original es un transformer de 3.000 millones de parametros entrenado desde cero sobre clusters de TPU y ajustado mediante supervised fine-tuning y reinforcement learning para mejorar el seguimiento de instrucciones y el razonamiento. Esta variante concreta la publica Xylolabs y esta pensada para ejecucion en Apple Silicon mediante la libreria MLX.

El modelo original destaca por su soporte nativo de contexto largo de hasta 32.768 tokens, un tokenizador Kanana-2 que mejora mas de un 30% la eficiencia de tokenizacion en coreano respecto a la generacion anterior, y una arquitectura hibrida de atencion con Sliding Window Attention (SWA) en proporcion 3:1 frente a capas de atencion completa. La cuantizacion a 8 bits reduce el peso del repositorio a 3,38 GB manteniendo una divergencia KL media de 0,00296 frente al modelo BF16 de referencia y un 97,42% de acuerdo top-1.

Su relevancia practica radica en que permite desplegar un modelo instruct de calidad razonable con contexto de 32K en equipos con memoria unificada limitada, sin necesidad de GPU dedicada, a costa de una perdida de precision muy pequena respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (Sliding Window Attention 3:1 y atencion completa), YaRN en capas de atencion completa y RoPE en capas SWA |
| Parametros totales | 3B (modelo base kanana-2-3b-instruct) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 8 bits (MLX); el mismo autor publica variantes de 6, 4 y 3 bits |
| Idiomas soportados | No disponibles en la informacion proporcionada; el modelo base enfatiza coreano e ingles |
| Licencia | Kanana Open License (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors, libreria mlx (repo de 3,4 GB) |

## Arquitectura y entrenamiento

El modelo base kanana-2-3b-instruct es un transformer preentrenado desde cero por Kakao sobre clusters de TPU y posteriormente refinado con supervised fine-tuning y reinforcement learning. La innovacion arquitectonica principal es el uso de Sliding Window Attention en un esquema hibrido 3:1: tres capas de atencion de ventana deslizante (tamano de ventana 1024) por cada capa de atencion completa. Esto reduce las lecturas de KV-cache por token y, segun la model card, disminuye el uso de KV-cache hasta un 72,7% en contexto de 32K frente a un modelo solo de atencion completa. Las capas de atencion completa aplican YaRN y las capas SWA mantienen RoPE, lo que preserva el contexto de largo alcance sin renunciar a la eficiencia de la atencion local.

El tokenizador Kanana-2 mejora mas de un 30% la eficiencia de tokenizacion en coreano respecto a la generacion anterior. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo DPO u otras tecnicas de alineacion mas alla del RL mencionado. Kakao indica que no se utilizaron datos de usuarios de Kakao ni en preentrenamiento ni en postentrenamiento.

Esta variante de Xylolabs aplica cuantizacion de 8 bits en MLX sobre los pesos del modelo instruct. La evaluacion de precision se realizo en una GPU NVIDIA H200 con el modelo BF16 como referencia, sobre 80 fragmentos de WikiText-2, 35 de chat sintetico y 39 de prosa reservada, a 512 tokens.

## Capacidades

- Generacion de texto conversacional e instrucciones en un solo turno y multiturno.
- Razonamiento y seguimiento de instrucciones reforzado mediante SFT y RL.
- Contexto largo nativo de hasta 32.768 tokens, adecuado para documentos extensos y conversaciones largas.
- Tokenizacion optimizada para coreano (mas de 30% de mejora de eficiencia respecto a la generacion anterior).
- Capacidades multilingues: no se detallan los idiomas exactos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con contexto de hasta 32K tokens, lo que permite mantener el historial completo de una sesion de soporte sin truncar y responder con coherencia en coreano e ingles.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y un peso de 3,38 GB en 8 bits, es viable resumir o extraer informacion de contratos, informes o articulos en un Mac con memoria unificada, sin enviar datos a la nube.
- Asistente de escritura en coreano: el tokenizador Kanana-2 reduce el coste de tokenizacion en coreano mas de un 30%, lo que abarata y acelera la generacion de borradores, correos y resenas en ese idioma.
- Clasificacion y extraccion de informacion estructurada: el modelo instruct puede recibir instrucciones para devolver JSON o campos concretos a partir de texto libre, integrándose en pipelines de procesamiento por lotes ejecutados en Apple Silicon.
- Prototipado rapido en portatiles: al ejecutarse con MLX en chips Apple, permite a desarrolladores probar prompts y flujos conversacionales sin GPU dedicada ni costes de API.
- Chatbot embebido en aplicaciones de escritorio macOS: la cuantizacion de 8 bits y el formato MLX facilitan empaquetar el modelo dentro de una aplicacion nativa con inferencia local y sin dependencia de red.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tablas de divergencia KL y acuerdo top-1 entre cuantizaciones de 8, 6, 4 y 3 bits, util para elegir el equilibrio entre tamano y fidelidad en despliegues con restricciones de memoria.

## Benchmarks y rendimiento

La model card de esta cuantizacion publica metricas de fidelidad frente al modelo BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval). Se midieron sobre 80 fragmentos de WikiText-2, 35 de chat sintetico y 39 de prosa reservada, a 512 tokens, en una GPU NVIDIA H200.

| Modelo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| kanana-2-3b-instruct-MLX-8bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42% | 7/7 |
| kanana-2-3b-instruct-MLX-6bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89% | 7/7 |
| kanana-2-3b-instruct-MLX-4bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79% | 7/7 |
| kanana-2-3b-instruct-MLX-3bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03% | 6/7 |

La variante de 3 bits esta indicada para entornos con memoria muy limitada. No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 3,4 GB para los pesos en 8 bits, mas la memoria del KV-cache. Con contexto de 32K y atencion hibrida SWA, el KV-cache se reduce hasta un 72,7% frente a un modelo de atencion completa, segun la model card.
- GPU recomendadas: al ser un formato MLX, el despliegue natural es en Apple Silicon (chips M1, M2, M3 y M4 con memoria unificada de 8 GB o mas). La evaluacion de precision se realizo en una NVIDIA H200, pero esta variante concreta esta orientada a MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada. No es un formato pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: libreria MLX y `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/kanana-2-3b-instruct-MLX-8bit --prompt "Hello"`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-MLX-8bit (esta ficha) | 3B | 32.768 | MLX 8 bits, safetensors | Kanana Open License | Hugging Face, 38 descargas |
| kanana-2-3b-instruct (original) | 3B | 32.768 | safetensors BF16 | Kanana Open License | Hugging Face (Kakao) |
| kanana-2-1.3b-instruct | 1,3B | 32.768 | safetensors | Kanana Open License | Hugging Face (Kakao) |
| kanana-2-3b-instruct-MLX-4bit | 3B | 32.768 | MLX 4 bits | Kanana Open License | Hugging Face (Xylolabs) |

Frente al modelo original en BF16, esta cuantizacion reduce el peso de forma sustancial (3,38 GB) con una divergencia KL media de 0,00296 y un 97,42% de acuerdo top-1. Frente a la variante de 4 bits del mismo autor, ofrece mayor fidelidad (0,00296 frente a 0,04791 de KL media) a cambio de 1,39 GB adicionales de peso. La variante de 1,3B de Kakao es la alternativa de menor tamano de la misma familia, derivada del 3B mediante poda en cascada y destilacion. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web, puede reflejar sesgos de esos datos.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible. En tareas factuales conviene verificar las salidas, especialmente con cuantizacion agresiva (3 bits).
- Limitaciones de contexto o idioma: el contexto maximo es de 32.768 tokens; superarlo puede degradar la calidad. Los idiomas exactos soportados no se detallan, aunque el modelo base enfatiza coreano e ingles. La cuantizacion de 8 bits introduce una divergencia pequena pero no nula frente al BF16.
- Restricciones de licencia: la Kanana Open License es una licencia "other" distinta de las licencias permisivas habituales; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Caveats para produccion: esta variante esta en formato MLX, por lo que no es directamente ejecutable en GPUs NVIDIA sin conversion. La cuantizacion de 3 bits del mismo autor pierde bastante fidelidad (77,03% de acuerdo top-1) y solo deberia usarse en entornos con memoria muy limitada. El numero de descargas (38) y likes (0) indica un uso muy incipiente, sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Variante 6 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit/blob/main/BENCHMARKS.md
- Datos brutos de precision: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit/blob/main/accuracy-by-size.csv
