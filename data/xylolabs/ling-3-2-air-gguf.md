# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con unos 127.500 millones de parametros totales, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y de mantener conversaciones multi-turno. Su proposito es permitir la ejecucion local del modelo original mediante llama.cpp en CUDA, Metal o CPU, con distintos niveles de cuantizacion que van desde Q8_0 (135,63 GB) hasta Q2_K (45,87 GB).

La relevancia de esta publicacion radica en que hace accesible un modelo MoE multimodal de gran tamano en entornos donde no es viable servir los pesos en BF16, ofreciendo ademas una tabla de degradacion medida frente a los pesos originales (divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y datos held-out). El repositorio incluye tambien los proyectores multimodales `mmproj` en Q8_0 y F16, necesarios para el procesamiento de imagenes, y un fichero de imatrix para las cuantizaciones de menor precision.

El modelo esta etiquetado para ingles y chino, se distribuye bajo licencia MIT y requiere llama.cpp b11156 o superior. El repositorio ocupa 678,8 GB en total y acumula 11.949 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 127.486.405.600 (127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; proyectores mmproj en Q8_0 y F16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base, inclusionAI/Ling-3.2-air, emplea una arquitectura Mixture-of-Experts, con 127.486.405.600 parametros totales registrados en los metadatos del Hub. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje; en la distribucion GGUF este componente se entrega por separado como fichero `mmproj` (Q8_0 de 597,56 MB o F16 de 874,64 MB).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o mecanismos de atencion lineal. Tampoco se especifica el numero de expertos ni cuantos se activan por token. La unica informacion cuantitativa de calidad procede de la propia cuantizacion: Xylolabs publica la divergencia KL y el acuerdo top-1 de cada nivel de cuantizacion frente a los pesos originales en BF16, lo que permite estimar el coste de precision de cada opcion.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Procesamiento de imagen y texto combinados (image-text-to-text), mediante los ficheros `mmproj` Q8_0 o F16.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de este tamano, aunque no se documentan explicitamente en la informacion disponible.
- Soporte multilingue limitado a ingles y chino segun las etiquetas del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local con imagenes: usando `llama-server` con `--mmproj` se puede desplegar un chatbot que recibe capturas de pantalla o fotografias y responde en ingles o chino, con una ventana configurada de 32.768 tokens en el ejemplo oficial.
- Analisis de documentos escaneados en entornos sin conexion: el modelo puede procesar imagenes de paginas y extraer o resumir su contenido, ejecutandose en CPU o GPU consumer con cuantizaciones Q4_K_M o inferiores.
- Prototipado de investigacion en multimodalidad: la disponibilidad de ocho niveles de cuantizacion con metricas KL permite estudiar el impacto de la precision en tareas vision-lenguaje sin necesidad de GPUs de datacenter.
- Despliegue en estaciones de trabajo con una sola GPU de 80 GB: la variante Q4_K_M (77,56 GB) o IQ4_XS (71,07 GB) cabe en una A100/H100 de 80 GB, permitiendo servir el modelo con llama.cpp y `-ngl 99`.
- Evaluacion comparativa de cuantizaciones: los datos de WikiText-2 KL, Chat KL y Held-out KL publicados permiten seleccionar el nivel de cuantizacion segun la tolerancia a perdida de calidad (por ejemplo, Q5_K_M mantiene un 94,85% de top-1 en WikiText-2 frente al 95,93% de Q8_0).
- Generacion de codigo y texto tecnico bilingue ingles-chino: para equipos que trabajan con documentacion en ambos idiomas y necesitan inferencia local sin dependencia de API externas.
- Fine-tuning o adaptacion posterior: al estar bajo licencia MIT y en formato GGUF, es posible integrarlo en pipelines de llama.cpp para tareas de generacion aumentada por recuperacion (RAG) con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente a los pesos BF16 originales:

| Quant | Partes | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4 | 135,63 GB | 0,013439 | 95,93% | 0,019299 | 95,65% | 0,012510 | 94,92% |
| Q6_K | 3 | 111,43 GB | 0,016179 | 95,49% | 0,020734 | 95,33% | 0,014010 | 94,78% |
| Q5_K_M | 3 | 97,59 GB | 0,020138 | 94,85% | 0,025993 | 95,02% | 0,014973 | 94,45% |
| Q4_K_M | 3 | 77,56 GB | 0,039148 | 92,78% | 0,029733 | 94,29% | 0,023111 | 93,28% |
| Q4_K_S | 2 | 75,67 GB | 0,049425 | 91,79% | 0,040147 | 93,10% | 0,031694 | 91,94% |
| IQ4_XS | 2 | 71,07 GB | 0,057970 | 91,07% | 0,045265 | 92,37% | 0,036878 | 91,00% |
| Q3_K_M | 2 | 61,50 GB | 0,127627 | 87,21% | 0,085816 | 89,53% | 0,075933 | 87,98% |
| Q2_K | 1 | 45,87 GB | 0,257141 | 81,54% | 0,134314 | 86,28% | 0,135815 | 83,80% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 45,87 GB (Q2_K) y 135,63 GB (Q8_0) solo para los pesos, mas el proyector multimodal (597,56 MB en Q8_0 o 874,64 MB en F16) y la cache KV para el contexto configurado. Con `-c 32768` la cache KV anade varios GB adicionales.
- GPU recomendadas: H100 o A100 de 80 GB para Q4_K_M, IQ4_XS o Q4_K_S; para Q8_0 y Q6_K se requiere multi-GPU o GPUs con 141 GB (H200) o superior.
- GPU consumer: ninguna GPU consumer actual (hasta 24-48 GB) puede alojar los pesos completos en una sola tarjeta. Es posible el offload parcial a CPU con `-ngl`, aunque el rendimiento caera de forma significativa.
- Opciones de despliegue: llama.cpp (requiere b11156 o superior), llama-server con `--jinja` y `--mmproj`; Ollama, vLLM o TGI no estan documentados para esta distribucion GGUF concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se recomienda `-ngl 99` para descargar todas las capas en GPU y `-c 32768` como contexto de partida.
- Almacenamiento: el repositorio completo ocupa 678,8 GB; cada cuantizacion individual va de 45,87 GB a 135,63 GB repartida en 1 a 4 ficheros.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-GGUF (Xylolabs) | 127,5 mil millones (MoE) | no disponible (ejemplo con 32.768) | MIT | GGUF | Cuantizaciones Q2_K a Q8_0, multimodal |
| inclusionAI/Ling-3.2-air (original) | 127,5 mil millones (MoE) | no disponible | MIT | pesos originales (BF16) | Modelo base del que deriva esta cuantizacion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion para el modelo base ni para las cuantizaciones.
- Perdida de calidad por cuantizacion: Q3_K_M y Q2_K muestran degradaciones notables (top-1 de 87,21% y 81,54% en WikiText-2 respectivamente); no se recomiendan para tareas sensibles a la precision.
- Requisitos de version: llama.cpp b11156 o superior es obligatorio; versiones anteriores pueden no cargar los ficheros correctamente.
- Contexto: la longitud de contexto maxima del modelo no esta documentada; el valor de 32.768 del ejemplo es una configuracion de ejecucion, no necesariamente el limite del modelo.
- Licencia MIT: permite uso comercial, pero el fichero NOTICE debe conservarse y nombra al modelo fuente (inclusionAI/Ling-3.2-air).
- Parametros activos y numero de expertos no documentados: dificulta estimar el coste real de inferencia por token en comparacion con modelos densos.
- El repositorio no incluye evaluaciones de seguridad, sesgos ni comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/blob/main/BENCHMARKS.md
