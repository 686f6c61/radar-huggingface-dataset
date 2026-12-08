# Xylolabs/Kolibri-1.1-MLX-4bit

## Resumen

Kolibri-1.1-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Aleph-Alpha/Kolibri-1.1, realizada por Xylolabs para su ejecucion eficiente en hardware Apple Silicon. Se trata de un modelo de generacion de texto con arquitectura de mezcla de expertos (MoE) de 75.112 millones de parametros totales, empaquetado en un repositorio de 43,6 GB, lo que permite su despliegue en equipos con memoria unificada de 64 GB o superior.

El modelo base, Kolibri-1.1, procede de Aleph-Alpha y esta orientado a generacion de texto y conversacion en aleman e ingles. Esta version cuantizada busca preservar la calidad del modelo original en BF16 reduciendo el peso a aproximadamente la mitad, con una divergencia KL media de 0,049 en WikiText-2 y un acuerdo top-1 del 91,22 %, segun los datos publicados por el autor de la conversion.

La relevancia actual de esta ficha radica en que permite ejecutar un MoE de gran tamano en un Mac Studio sin necesidad de GPUs dedicadas, manteniendo una ventana de contexto de hasta 256K tokens segun la tabla de compatibilidad de hardware de la model card. La licencia Apache 2.0 facilita su uso comercial, aunque hereda las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 75.112.646.912 (75,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existe variante 8 bits del mismo autor |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Kolibri-1.1 emplea una arquitectura de mezcla de expertos (MoE) con 75.112 millones de parametros totales, segun los datos reales de los archivos safetensors. La conversion a MLX realizada por Xylolabs mantiene la topologia del modelo original y aplica cuantizacion a 4 bits sobre los pesos, generando un artefacto de 43,61 GB frente a los 79,85 GB de la variante de 8 bits.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original utilizo RLHF o DPO. La model card de esta conversion se limita a documentar el proceso de cuantizacion, las metricas de fidelidad respecto a los pesos BF16 originales y las instrucciones de ejecucion con mlx-lm 0.32.2, e incluye la recomendacion de usar `--trust-remote-code`. La innovacion tecnica destacable de esta ficha es la propia cuantizacion MLX: el autor publica metricas de divergencia KL y acuerdo top-1 por conjunto de evaluacion (WikiText-2, chat, held-out y aleman) para justificar la perdida de calidad.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado text-generation y tag conversational.
- Razonamiento y respuesta en aleman e ingles, unicos idiomas declarados en la model card.
- Ejecucion local en Apple Silicon mediante la libreria MLX y mlx-lm.
- Soporte de contextos largos de hasta 256K tokens en configuraciones de memoria unificada de 64 GB o mas.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es exclusivamente de texto.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional en aleman para atencion al cliente: el modelo puede mantener dialogos multi-turno en su idioma nativo declarado, con contexto de hasta 256K tokens que permite arrastrar historiales largos de conversacion sin truncar.
- Generacion de documentacion tecnica bilingue aleman-ingles: util para equipos que redactan manuales en ambos idiomas y necesitan coherencia terminologica dentro de una misma sesion con contexto extenso.
- Procesamiento de documentos largos en local: con 256K tokens de contexto y 43,6 GB de peso, permite resumir o extraer informacion de contratos y expedientes en un Mac Studio sin enviar datos a la nube.
- Prototipado e investigacion en Apple Silicon: desarrolladores que quieren evaluar un MoE de 75 mil millones de parametros en hardware de escritorio pueden usar mlx-lm para experimentar con prompts y temperaturas sin infraestructura GPU.
- Generacion de texto en pipelines offline: al ejecutarse integramente en local, encaja en entornos con requisitos de privacidad donde no se permite salida de datos.
- Evaluacion comparativa de cuantizaciones: investigadores pueden contrastar esta variante de 4 bits con la de 8 bits del mismo autor usando las metricas KL y top-1 publicadas para decidir el equilibrio entre memoria y fidelidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a los pesos originales en BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 43,61 GB | 79,85 GB |
| WikiText-2 KL | 0,049350 | 0,037269 |
| WikiText-2 top-1 | 91,22 % | 92,941 % |
| Chat KL | 0,041060 | 0,030178 |
| Chat top-1 | 92,37 % | 94,039 % |
| Held-out KL | 0,047258 | 0,034909 |
| Held-out top-1 | 90,35 % | 92,490 % |
| Aleman KL | 0,036535 | 0,024459 |
| Aleman top-1 | 91,77 % | 93,471 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 43,61 GB de pesos en 4 bits; se recomienda memoria unificada de 64 GB para dejar margen al contexto y al runtime.
- Hardware validado en la model card: Mac Studio M5 Max con 64 GB (4 bits, contexto 256K), Mac Studio M5 Ultra con 96 GB o mas y Mac Studio M5 Max con 128 GB (8 bits, contexto 256K).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el formato MLX; requeririan otra conversion (por ejemplo GGUF o safetensors estandar).
- Cabe en GPU de consumo: no en el formato actual; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`) con `--trust-remote-code`; vLLM, llama.cpp, Ollama y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Kolibri-1.1-MLX-4bit | 75,1 mil millones (MoE) | 256K | 4 bits MLX | Apache 2.0 | Apple Silicon |
| Xylolabs/Kolibri-1.1-MLX-8bit | 75,1 mil millones (MoE) | 256K | 8 bits MLX | Apache 2.0 | Apple Silicon |
| Aleph-Alpha/Kolibri-1.1 (original) | 75,1 mil millones (MoE) | no disponible | BF16 | Apache 2.0 | GPU generica |

La comparativa con modelos de otros autores de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman e ingles; no se declaran otros idiomas, por lo que el rendimiento en castellano no esta garantizado.
- La cuantizacion a 4 bits introduce perdida de fidelidad medible: acuerdo top-1 del 91,22 % en WikiText-2 frente al BF16, inferior al 92,941 % de la variante de 8 bits.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Requiere `--trust-remote-code` en mlx-lm, lo que implica ejecutar codigo del repositorio; conviene revisar los archivos antes de usarlo en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA o AMD sin reconversion.
- Licencia Apache 2.0, pero sujeta a los terminos de la model card del modelo original Aleph-Alpha/Kolibri-1.1, que deben revisarse para uso comercial.
- El modelo base referenciado en los tags (Aleph-Alpha/Bienenelfe-1.1) difiere del indicado en la model card (Aleph-Alpha/Kolibri-1.1); conviene verificar la procedencia exacta de los pesos antes de un despliegue critico.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Benchmarks completos: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
