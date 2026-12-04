# renatoschust/gama-qwen3.5-35b-a3b-gguf

## Resumen

gama-qwen3.5-35b-a3b-gguf es una distribucion en formato GGUF de un checkpoint fusionado (LoRA merge) del modelo Qwen3.5-35B-A3B de Alibaba Qwen, adaptado por renatoschust en el marco del proyecto GAMA para experimentos de uso de herramientas (tool calling) en lengua bosnia. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.505.251.456 parametros totales y una etiqueta de tamano interna de 256x2,6B, lo que sugiere 256 expertos de aproximadamente 2,6 mil millones de parametros cada uno.

El artefacto publicado contiene una unica cuantizacion Q4_K_M de 21.713.462.944 bytes (unos 21,7 GB), con 753 tensores y arquitectura declarada en los metadatos GGUF como `qwen35moe`. La adaptacion LoRA se orienta a prompts de agente y llamadas a funciones en bosnio, un idioma de bajos recursos que rara vez aparece en el entrenamiento de modelos frontera.

La relevancia de esta ficha es doble: por un lado, ofrece una via practica de ejecutar un MoE de 35B en hardware de consumo mediante cuantizacion de 4 bits; por otro, ilustra el patron habitual de los derivados comunitarios, donde la licencia declarada (Apache 2.0) debe verificarse contra los terminos del modelo base antes de cualquier uso comercial. No hay evaluacion publicada para esta build cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (metadatos GGUF: `qwen35moe`) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (la etiqueta `size_label` 256x2,6B sugiere 256 expertos de ~2,6B, pero no se confirma el numero de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Bosnio (`bs`) declarado; capacidades multilingues del modelo base no verificadas en esta build |
| Licencia | Apache 2.0 (declarada en el fichero; verificar terminos del modelo base) |
| Formato de pesos | GGUF (`gama-qwen3.5-35b-a3b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un transformer con capas de mezcla de expertos, segun la arquitectura registrada en el GGUF (`qwen35moe`). El artefacto aqui descrito no es un entrenamiento desde cero ni un ajuste completo, sino la fusion de un adaptador LoRA sobre ese base, seguida de cuantizacion a Q4_K_M. Los metadatos internos identifican el checkpoint fusionado como `Gama_Merged16` y registran las etiquetas `gama`, `qwen3.5`, `moe` y `lora`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento del LoRA, la composicion del dataset bosnio, ni si se emplearon tecnicas de RLHF o DPO en el ajuste. El autor remite al repositorio `gamai-io/agentmujo-training` para el codigo de entrenamiento, el dataset y el metodo de evaluacion, y publica una nota metodologica explicita (`EVAL_METHOD.md`) sobre la honestidad de las cifras. La unica innovacion tecnica documentada es la propia cadena de procedencia: metadatos GGUF legibles y verificables en lugar de afirmaciones no comprobables.

## Capacidades

- Generacion de texto conversacional en bosnio, orientada a prompts de agente.
- Tool calling y function calling: el ajuste LoRA se describe explicitamente como adaptacion para uso de herramientas en bosnio.
- Razonamiento multi-paso dentro de flujos de agente, segun la intencion declarada del proyecto GAMA.
- Capacidades heredadas del modelo base Qwen3.5-35B-A3B (codigo, matematicas, razonamiento general): no verificadas en esta build cuantizada.
- Plantilla de chat aplicable mediante `apply_chat_template` del tokenizador, con formato de mensajes rol/contenido.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de atencion al cliente en bosnio: el modelo puede mantener conversaciones multi-turno con la plantilla de chat del tokenizador y responder en el idioma objetivo, aunque la ventana de contexto efectiva debe medirse empiricamente al no estar declarada.
- Automatizacion de consultas de inventario y precios: el ejemplo de la model card ("Provjeri zalihu artikla XHD211 i reci cijenu") refleja un caso de tool calling contra un ERP o base de datos, donde el modelo emite la llamada y el sistema ejecuta la consulta.
- Agentes de backoffice para administracion publica o banca en Bosnia y Herzegovina: el ajuste linguistico reduce la friccion de prompts en un idioma de bajos recursos frente a modelos genericos.
- Prototipado de pipelines de agentes en local: al caber en 21,7 GB, permite iterar sobre diseno de herramientas y prompts sin coste de API, usando llama.cpp u Ollama.
- Evaluacion comparativa de cuantizacion: util para medir la degradacion de calidad de Q4_K_M frente al modelo sin cuantizar en tareas de function calling, un experimento que el propio autor senala como pendiente.
- Generacion de codigo y scripts en entornos con requisitos de soberania de datos: al ejecutarse en infraestructura propia, evita enviar prompts a servicios externos, condicionado a validar la licencia del modelo base.
- Investigacion linguistica sobre bosnio: corpus de prueba para estudiar el comportamiento de un MoE de 35B ajustado con LoRA en un idioma eslavo meridional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la informacion disponible. La model card declara explicitamente que no hay evaluacion publicada para esta build cuantizada y advierte de que la cuantizacion puede alterar la calidad de salida.

Las cifras que el autor publica corresponden a otras lineas del proyecto, no a este modelo:

| Benchmark | Resultado | Ambito |
|---|---|---|
| ScreenSpot-Pro | 1.355/1.581 = 85,71 % | Linea de computer-use (`cua`), no este modelo |
| gama-mandate | version 1.0.58 | Evidencia de acciones firmadas para agentes, no este modelo |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,7 GB solo para los pesos en Q4_K_M, mas overhead de contexto KV; en la practica, entre 23 y 26 GB para ventanas de contexto moderadas (estimacion, no medida publicada).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue comodo con contexto largo.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 (24 GB) con contexto limitado y descarga parcial de capas a CPU; en GPUs de 16 GB o menos sera necesario offloading parcial.
- Opciones de despliegue: llama.cpp (`llama-cli -ngl 99`), Ollama mediante Modelfile, y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Parametros de muestreo sugeridos por los metadatos: temperature 1.0, top_p 0.95, top_k 20.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| gama-qwen3.5-35b-a3b-gguf | 35,5B totales (MoE) | no disponible | GGUF Q4_K_M | Apache 2.0 (verificar base) | Ajuste LoRA para bosnio, sin evaluacion publicada |
| Qwen/Qwen3.5-35B-A3B | 35,5B totales (MoE) | no disponible | safetensors | Apache 2.0 | Modelo base sin ajustar; referencia de calidad y contexto |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Sin evaluacion publicada: el autor declara que no hay benchmarks de esta build cuantizada; no debe asumirse paridad con el modelo sin cuantizar.
- Riesgo de alucinacion: la model card niega cualquier garantia de fiabilidad factual o de seguridad; las salidas deben verificarse antes de actuar sobre ellas.
- Cobertura linguistica estrecha: solo se declara bosnio; el rendimiento en castellano, ingles u otros idiomas no esta verificado en esta build.
- Contexto no documentado: al no declararse la longitud de contexto, el dimensionado de memoria y el diseno de prompts multi-turno requieren medicion empirica.
- Licencia: aunque el fichero registra Apache 2.0, el autor recomienda consultar los terminos de Qwen/Qwen3.5-35B-A3B antes de redistribuir o usar comercialmente; la licencia del derivado no puede ser mas permisiva que la del base.
- Procedencia del ajuste: no se documentan volumen ni composicion del dataset LoRA, lo que dificulta auditar sesgos introducidos en el ajuste.
- Uso previsto limitado a experimentacion: no es un artefacto listo para produccion sin una evaluacion propia.
- Cifras del proyecto no aplicables: los resultados de ScreenSpot-Pro y gama-mandate pertenecen a otras lineas del proyecto GAMA y no deben citarse como rendimiento de este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renatoschust/gama-qwen3.5-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Codigo de entrenamiento y dataset: https://github.com/gamai-io/agentmujo-training
- Metodologia de evaluacion: https://github.com/gamai-io/agentmujo-training/blob/main/benchmark/EVAL_METHOD.md
- Repositorio de la linea computer-use: https://github.com/gamai-io/cua
- DOI benchmark ScreenSpot-Pro (linea `cua`): https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas `gama-mandate`: https://doi.org/10.5281/zenodo.24732646
