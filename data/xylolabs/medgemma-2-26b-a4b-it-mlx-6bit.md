# Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit

## Resumen

MedGemma 2 26B A4B IT MLX 6bit es una cuantizacion en 6 bits del modelo google/medgemma-2-26B-A4B-it, realizada por Xylolabs con el formato MLX de Apple para su uso con mlx-lm y mlx-vlm. El modelo base es un Mixture-of-Experts multimodal (texto e imagen) desarrollado por Google sobre la arquitectura Gemma 4, orientado a aplicaciones sanitarias y con una ventana de contexto amplia (los pesos cuantizados ocupan 21.651 GB en disco).

El interés de esta variante reside en que permite ejecutar en hardware Apple Silicon un modelo MoE de 26B parametros totales con una degradacion de calidad medida y acotada frente al BF16 original: 0,133846 de KL en WikiText-2, 0,101730 en chat y 0,110569 en texto reservado, con una concordancia Top-1 del 86,24%, 90,50% y 88,30% respectivamente. Existen versiones hermanas en 3, 4 y 8 bits del mismo autor, lo que permite ajustar el equilibrio entre huella de memoria y fidelidad.

La relevancia actual es doble: por un lado, Google esta empujando modelos medicos abiertos bajo su marco HAI-DEF; por otro, la cuantizacion OBS en 6 bits ofrece un punto intermedio razonable entre el 4 bits (15,346 GB) y el 8 bits (27,957 GB) para despliegues locales o privados sobre macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura Gemma 4, sin modificaciones respecto al base), componente multimodal texto-imagen |
| Parametros totales | 26B (segun nombre del modelo base; los metadatos de HF indican que el recuento no esta verificado) |
| Parametros activos | Aproximadamente 4B por token (variante A4B) |
| Longitud de contexto | La model card original menciona contexto de hasta 128K tokens para la variante E4B; para la variante 26B A4B el dato aparece truncado en el texto disponible, por lo que no se puede confirmar de forma completa |
| Tipos de cuantizacion | 6 bits (pesos cuantizados con OBS; codificadores de vision SigLIP y de audio en BF16 sin cuantizar) |
| Idiomas soportados | No disponibles en los metadatos del repo |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use, licencia "other" de Google con politica de uso prohibido |
| Formato de pesos | Safetensors en formato MLX (libreria mlx, pipeline mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Gemma 4 sin cambios estructurales y se presenta como un Mixture-of-Experts con enrutamiento disperso: 26B parametros totales y aproximadamente 4B activos por token. Es multimodal de entrada texto-imagen (pipeline image-text-to-text) y, segun la model card del cuantizador, el checkpoint original incluye tambien un codificador de audio, que en esta cuantizacion se mantiene en BF16 al igual que el codificador de vision SigLIP.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO durante el ajuste de instrucciones. Respecto al proceso de cuantizacion, Xylolabs indica una metodologia de dos pasadas (two-pass OBS + reajuste de escala y sesgo) y preservacion en BF16 de los encoders multimodales. Las mediciones de fidelidad se realizaron en una GPU NVIDIA H200 con PyTorch comparando frente al BF16 de referencia en WikiText-2, un conjunto de chat y texto reservado, obteniendo una KL media de 0,110569 y una concordancia Top-1 media del 88,30% en 6 bits.

## Capacidades

- Generacion de texto y respuesta conversacional de tipo instrucciones en el dominio medico.
- Comprension de imagenes medicas junto a texto (pipeline image-text-to-text), con codificador de vision SigLIP en BF16.
- Razonamiento clinico orientado a flujos de trabajo reales, segun la model card del modelo base que describe un salto de pregunta-respuesta pasiva a modelos con capacidad de razonamiento.
- Capacidades de audio: la model card del cuantizador menciona un codificador de audio mantenido en BF16, aunque no se especifican las tareas concretas soportadas.
- Multilingue: los idiomas no estan disponibles en los metadatos; no se puede confirmar el soporte mas alla de lo que indique la documentacion de Gemma 4.
- Soporte de tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a la redaccion de informes radiologicos: el modelo puede recibir una imagen medica y un historial textual y devolver un borrador estructurado de hallazgos, aprovechando el codificador de vision en BF16 para no degradar la percepcion visual.
- Triaje documental en consultas: clasificacion y resumen de notas clinicas e informes de laboratorio en un entorno local sobre Apple Silicon, evitando enviar datos de pacientes a la nube.
- Apoyo a la formacion medica: generacion de explicaciones y preguntas de repaso a partir de casos e imagenes, con contexto suficiente para incluir un caso completo en una sola ventana.
- Desarrollo de aplicaciones sanitarias sobre macOS: prototipado rapido con mlx-vlm mediante el comando `python -m mlx_vlm.generate`, util para equipos que trabajan en portatiles Mac sin acceso a GPU dedicadas.
- Despliegue en servidor on-premise de pequeno hospital: la variante de 26B MoE con ~4B activos por token reduce el coste por token frente a un modelo denso de 26B, y el formato de 21,651 GB cabe en estaciones de trabajo con 32 GB de memoria unificada.
- Investigacion en IA medica: evaluacion comparativa de cuantizaciones (3, 4, 6 y 8 bits) usando la tabla de KL y Top-1 publicada, como referencia para estudios de compresion y calidad.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la fidelidad de la cuantizacion frente al BF16, medidos en NVIDIA H200 con PyTorch. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6bit | 21.651 GB | 0.133846 (86.24%) | 0.101730 (90.50%) | 0.110569 (88.30%) |
| Xylolabs MLX 3-bit | 12.953 GB | 0.262191 (79.31%) | 0.318644 (82.16%) | 0.223417 (82.44%) |
| Xylolabs MLX 4-bit | 15.346 GB | 0.239316 (80.50%) | 0.286998 (83.30%) | 0.212312 (83.40%) |
| Xylolabs MLX 8-bit | 27.957 GB | 0.113084 (87.44%) | 0.071283 (92.26%) | 0.097301 (89.24%) |

## Requisitos de hardware

- Fragmento de texto sin contenido.
- VRAM o memoria unificada estimada: al menos ~22 GB solo para pesos; con cache KV y margen de ejecucion conviene disponer de 32 GB o mas de memoria unificada en Apple Silicon. El repo ocupa 21,7 GB.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra). Para el modelo base en BF16 se recomienda hardware NVIDIA de gama alta (las mediciones de referencia se hicieron en H200).
- ¿Cabe en GPU de consumo? En Apple Silicon con 32 GB o mas de memoria unificada, si. En GPUs NVIDIA consumer de 24 GB (RTX 4090) el checkpoint MLX no es directamente ejecutable; haria falta una cuantizacion GGUF o AWQ en otro formato.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` para Apple Silicon. vLLM, llama.cpp, Ollama y TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 6bit | 26B MoE (~4B activos) | Hasta 128K en la variante E4B; dato no confirmado para A4B | HAI-DEF Terms of Use | MLX safetensors 6-bit | Hugging Face (552 descargas) |
| google/medgemma-2-26B-A4B-it | 26B MoE (~4B activos) | No disponible | HAI-DEF Terms of Use | Safetensors BF16 | Hugging Face (modelo base de Google) |
| MedGemma 2 4B (E4B) | 4B efectivos | Hasta 128K | HAI-DEF Terms of Use | Safetensors | Hugging Face (variante oficial para edge) |
| Xylolabs medgemma-2-26B-A4B-it MLX 8bit | 26B MoE (~4B activos) | Igual que el base | HAI-DEF Terms of Use | MLX safetensors 8-bit (27,957 GB) | Hugging Face |

## Limitaciones y advertencias

- Licencia HAI-DEF Terms of Use: incluye restricciones de uso de la seccion 3.2 y una politica de uso prohibido que aplica a cualquier usuario o redistribuidor. Es imprescindible revisarla antes de un uso comercial o de integrarla en un producto.
- Es un modelo de dominio medico: no debe usarse como sustituto del criterio clinico; la model card del proyecto MedGemma esta orientada a acelerar el desarrollo de aplicaciones, no a diagnóstico autonomo.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en un entorno sanitario donde una respuesta incorrecta puede tener consecuencias graves. Se recomienda supervision humana.
- La cuantizacion en 6 bits introduce una degradacion mensurable frente al BF16: KL de 0,133846 en WikiText-2 y 0,101730 en chat, con concordancia Top-1 del 86,24% y 90,50%.
- Los codificadores de vision y audio permanecen en BF16, por lo que la huella de memoria no escala proporcionalmente con el ratio de cuantizacion de los pesos del lenguaje.
- Idioma y cobertura linguistica: no disponibles en los metadatos; no se puede garantizar el comportamiento en castellano.
- El formato MLX limita el despliegue a macOS con Apple Silicon; no es portable a servidores Linux o Windows con GPU NVIDIA sin reconvertir.
- La longitud exacta de contexto de la variante 26B A4B no aparece completa en la informacion proporcionada.
- La libreria `mlx-vlm` referenciada en el quickstart apunta a un repositorio de terceros (Neywa-Labs/mlx-vlm), no a un canal oficial de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-6bit/
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 3 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Documentacion del modelo Gemma: https://gemma.ai/models/
