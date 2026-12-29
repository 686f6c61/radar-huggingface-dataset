# wonderwind271/ioi-pretrain-gpt2-12L

## Resumen

`wonderwind271/ioi-pretrain-gpt2-12L` es un checkpoint de tipo GPT-2 con 12 capas publicado en Hugging Face por el usuario wonderwind271 el 29 de diciembre de 2026. Por el nombre del repositorio ("ioi-pretrain") y por el tamaño del archivo (0,3 GB), se trata de un modelo preentrenado desde cero, presumiblemente en el marco del benchmark IOI (Indirect Object Identification) utilizado en investigacion de interpretabilidad mecanistica, no de un modelo afinado para uso general.

El modelo cuenta con 85.636.608 parametros totales, lo que coincide aproximadamente con un GPT-2 de 12 capas y dimension oculta de 768 (la configuracion "small" clasica). No hay ningun dato publicado sobre el corpus de entrenamiento, el numero de tokens vistos, los hiperparametros ni la licencia. La model card es la plantilla autogenerada de Hugging Face sin rellenar, por lo que la practica totalidad de los campos tecnicos figuran como no disponibles.

Su relevancia es muy limitada hoy: se trata de un artefacto de investigacion sin descargas ni likes, sin documentacion y sin licencia explicita, util unicamente si se necesita reproducir un experimento concreto de interpretabilidad sobre GPT-2 de 12 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer causal decoder-only, 12 capas) |
| Parametros totales | 85.636.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; convertibles a GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `gpt2`, es decir, un transformer causal de tipo decoder-only con atencion completa y embeddings posicionales aprendidos, al estilo del GPT-2 original de OpenAI (Radford et al., 2019). Con 85,6 millones de parametros y 12 capas, la configuracion encaja con GPT-2 small (d_model = 768, 12 cabezas de atencion, vocabulario de 50.257 tokens en el caso canonico), aunque la configuracion exacta del config.json no aparece en la informacion disponible.

No hay ningun dato sobre el procedimiento de entrenamiento: ni corpus, ni numero de tokens, ni si se aplico RLHF, DPO o SFT posterior. El sufijo "pretrain" del identificador sugiere que es exclusivamente un modelo preentrenado, sin fase de alineacion. Tampoco se documenta ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, atencion Flash, etc.).

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por un prompt.
- No hay evidencia de soporte de tool calling ni de function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta ningun modo especial (thinking mode, vision, audio, etc.).
- El pipeline declarado es `text-generation` y el modelo es compatible con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub.

## Casos de uso

- Experimentos de interpretabilidad mecanistica: reproduccion de circuitos sobre tareas IOI (como el "Indirect Object Identification" de Wang et al., 2023) con un GPT-2 de 12 capas entrenado a proposito, para comparar activaciones internas con los circuitos publicados.
- Investigacion sobre formacion de capacidades: analisis de como una arquitectura GPT-2 pequena desarrolla competencias gramaticales basicas a partir de preentrenamiento puro, sin alineacion posterior.
- Punto de partida para fine-tuning academico en tareas especificas de un dominio muy acotado, aprovechando que el peso total del repo es de 0,3 GB y cabe en cualquier GPU consumer.
- Pruebas de infraestructura de despliegue: validar pipelines de vLLM, llama.cpp o TGI con un checkpoint pequeno antes de pasar a modelos mayores.
- Estudio de sesgos y memorizacion en modelos preentrenados sin instrucciones, como linea base para comparar con modelos alineados.
- Docencia y formacion: ejemplos de carga con `transformers`, generacion greedy y analisis de logits en un entorno local sin VRAM dedicada relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no contiene seccion de evaluacion, ni metricas de MMLU, HumanEval, GSM8K o perplejidad.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,2 GB en fp16 (85,6 M x 2 bytes), aproximadamente 0,08-0,17 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en GPU consumer (GTX 1050, RTX 2060, RTX 3050, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta del Hub), `llama.cpp` previa conversion a GGUF, vLLM y servidores compatibles con `endpoints_compatible`.
- Latencia y throughput: no disponibles; no hay ningun dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wonderwind271/ioi-pretrain-gpt2-12L | 85,6 M | no disponible | no disponible | Hugging Face, 0 descargas |
| GPT-2 small oficial (openai-community/gpt2) | 124 M | 1.024 tokens | MIT | Hugging Face, ampliamente disponible |
| DistilGPT-2 (distilgpt2) | 82 M | 1.024 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa con los modelos de la misma categoria destaca que este checkpoint es de tamano similar a DistilGPT-2 y algo menor que GPT-2 small, pero carece de licencia, documentacion y contexto conocido, mientras que las alternativas tienen licencias permisivas y soporte activo.

## Limitaciones y advertencias

- Model card autogenerada sin contenido: no hay informacion sobre datos, licencia, uso previsto ni restricciones.
- Licencia no disponible: no se puede acreditar derecho de uso comercial; conviene contactar al autor antes de cualquier uso en produccion.
- Sesgos desconocidos: sin documentacion sobre el corpus de entrenamiento ni evaluacion de sesgos sociales, demograficos o culturales.
- Riesgo de alucinacion alto: al ser un modelo de 85 M de parametros preentrenado sin alineacion, la generacion sera probablemente incoherente fuera de completaciones de texto corto.
- Idiomas no documentados: no hay garantia de calidad en castellano ni en ningun otro idioma.
- Contexto no documentado: no se puede planificar una integracion sin inspeccionar `config.json` para conocer n_positions.
- Repositorio sin uso: 0 descargas y 0 likes, lo que reduce la probabilidad de que el checkpoint sea reproducible sin extraer el modelo aisladamente.

## Enlaces

- Hugging Face: https://huggingface.co/wonderwind271/ioi-pretrain-gpt2-12L
- Paper referencia de GPT-2 (Radford et al., 2019): https://arxiv.org/abs/1910.09700
- Herramienta de calculo de impacto (mencionada en la model card): https://mlco2.github.io/impact
