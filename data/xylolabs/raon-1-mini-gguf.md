# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini GGUF es la distribucion cuantizada en formato GGUF de Raon-1-mini, un modelo de lenguaje de arquitectura MoE desarrollado originalmente por KRAFTON y convertido a llama.cpp por Xylolabs. Resuelve el problema de ejecutar un modelo de gran tamano en hardware local o de gama alta sin depender de infraestructura de inferencia propietaria, ofreciendo pesos en cuantizaciones que van de Q2_K (13,14 GB) a Q8_0 (30,69 GB).

El modelo esta orientado a generacion de texto conversacional y soporta coreano e ingles. Su relevancia actual radica en la combinacion de una arquitectura MoE con cuantizaciones validadas mediante metricas de divergencia KL y acuerdo Top-1 frente a la referencia BF16, lo que permite elegir el compromiso tamano/precision con datos objetivos. Ademas, incluye soporte de decodificacion especulativa mediante un drafter DFlash2 de KRAFTON y requiere un fork especifico de llama.cpp.

El repositorio pesa 162,7 GB en total (sumando todas las cuantizaciones y sidecars) y acumula 19.336 descargas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, segun etiquetas del repo; detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento del hub no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K con Q8_0 en 48 GB; 32.768 tokens en el ejemplo de arranque; 64K con Q4_K_S/Q6_K |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars: drafter DFlash2 en GGUF e imatrix |

## Arquitectura y entrenamiento

Raon-1-mini emplea una arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio y la model card. No se dispone de informacion publicada en la ficha sobre numero de capas, dimension de embeddings, numero de expertos, tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el esquema de atencion mas alla del uso de atencion flash (`-fa on`) en el ejemplo de decodificacion especulativa.

La innovacion tecnica documentada en esta distribucion es el proceso de cuantizacion de Xylolabs, que parte de los pesos MXFP8 liberados por KRAFTON como referencia BF16 y evalua cada cuantizacion con divergencia KL y acuerdo Top-1 sobre tres conjuntos (WikiText-2, chat y held-out). Se incluye una matriz de importancia (`Raon-1-mini.imatrix`, 164,21 MB) para las cuantizaciones IQ, y un drafter DFlash2 (`Raon-1-mini-dflash2-Q8_0.gguf`, 732,54 MB) para decodificacion especulativa con `--spec-type draft-dflash`, `--spec-draft-n-max 7` y muestreo probabilistico.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes: la model card incluye un prompt de arranque para agentes de codigo, pero no se detallan capacidades agenticas del modelo en si.
- Multilingue: coreano e ingles unicamente.
- Decodificacion especulativa mediante drafter DFlash2 compatible con llama.cpp de KRAFTON.
- Contexto extensible hasta 256K tokens con la cuantizacion Q8_0 y 48 GB de memoria.

## Casos de uso

- Asistente conversacional en coreano e ingles: el modelo gestiona dialogos multi-turno con plantilla Jinja y contexto de 32K a 256K tokens, adecuado para atencion al cliente o soporte interno en entornos donde ambos idiomas son necesarios.
- Despliegue local en estacion de trabajo con 24 GB de VRAM: usando Q4_K_S (18,7 GB) se obtiene contexto de 64K con una divergencia KL de 0,0429 en WikiText-2 y 92,0% de acuerdo Top-1, suficiente para tareas de generacion y resumen con calidad cercana a la referencia.
- Servidor de inferencia en GPU de 48 GB: con Q8_0 (30,7 GB) y contexto de 256K se pueden procesar documentos largos o historiales extensos con KL de 0,0059 y 96,9% de Top-1.
- Generacion acelerada con decodificacion especulativa: combinando Q8_0 como modelo objetivo y el drafter DFlash2 se reduce el coste por token en escenarios de baja concurrencia; conviene validar que la salida greedy coincide con la decodificacion simple, ya que los logits del objetivo cambian con el tamano de batch.
- Ajuste del compromiso precision/memoria en entornos con VRAM limitada: las cuantizaciones Q2_K (13,14 GB) y Q3_K_M (15,34 GB) permiten ejecutar el modelo en GPUs de 16-24 GB asumiendo una perdida medible de calidad (Top-1 de 79,3% y 86,9% en WikiText-2).
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: los datos de KL y Top-1 por cuantizacion y los ficheros de comparacion en `BENCHMARKS.md` permiten reproducir el analisis de degradacion por cuantizacion.
- Integracion en herramientas compatibles con endpoints: el tag `endpoints_compatible` facilita servir el modelo detras de una API compatible con clientes tipo OpenAI mediante llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16 (derivada de los pesos MXFP8):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q2_K | 13,14 GB | 0,2793 | 79,3% | 0,0875 | 86,6% | 0,1222 | 83,0% |
| Xylolabs Q3_K_M | 15,34 GB | 0,1192 | 86,9% | 0,0333 | 92,1% | 0,0415 | 89,8% |
| Xylolabs IQ4_XS | 16,21 GB | 0,0688 | 89,6% | 0,0220 | 93,1% | 0,0238 | 92,2% |
| Xylolabs Q4_K_S | 18,68 GB | 0,0429 | 92,0% | 0,0140 | 94,8% | 0,0138 | 94,2% |
| Xylolabs Q4_K_M | 19,69 GB | 0,0416 | 91,8% | 0,0133 | 94,7% | 0,0134 | 93,9% |
| Xylolabs Q5_K_M | 22,18 GB | 0,0210 | 94,0% | 0,0072 | 96,0% | 0,0066 | 95,8% |
| Xylolabs Q6_K | 25,84 GB | 0,0111 | 95,4% | 0,0050 | 96,5% | 0,0042 | 96,3% |
| Xylolabs Q8_0 | 30,69 GB | 0,0059 | 96,9% | 0,0028 | 97,9% | 0,0021 | 97,6% |

Segun la model card, Q4_K_S ocupa 1,00 GB menos que Q4_K_M y acierta mas a menudo el token de referencia mas probable en los tres textos evaluados (diferencia marginal: 0,0429 frente a 0,0416 de KL en WikiText-2).

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero, sin overhead de KV cache): Q2_K 13,14 GB; Q3_K_M 15,34 GB; IQ4_XS 16,21 GB; Q4_K_S 18,68 GB; Q4_K_M 19,69 GB; Q5_K_M 22,18 GB; Q6_K 25,84 GB; Q8_0 30,69 GB.
- Recomendaciones de la model card: 24 GB con Q4_K_S y contexto de 64K; 32 GB con Q6_K y 64K; 48 GB con Q8_0 y 256K.
- GPU consumer: las cuantizaciones de 13-19 GB entran en tarjetas de 16-24 GB (por ejemplo RTX 4090 de 24 GB) asumiendo la perdida de calidad medida; Q6_K y superiores requieren GPUs de 32-48 GB (A100 40/80, H100, A6000, L40S).
- Opciones de despliegue: llama.cpp (fork de KRAFTON, rama `raon-1-mini`, commit `e1647091` o posterior; el ejemplo compila con `GGML_CUDA=ON` y sirve con `llama-server`). Otros motores no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. Se documenta soporte de decodificacion especulativa con DFlash2 sin cifras de aceleracion.
- Dependencia critica: los ficheros requieren el fork de llama.cpp de KRAFTON; la distribucion estandar de llama.cpp no esta garantizada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de benchmarks de tareas ni referencias a modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- Requiere el fork de llama.cpp de KRAFTON (`raon-1-mini`, commit `e1647091` o superior); no se garantiza compatibilidad con builds oficiales de llama.cpp, Ollama u otros motores.
- Solo soporta coreano e ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- No se han publicado evaluaciones de calidad de tareas (razonamiento, codigo, matematicas, tool calling), por lo que el rendimiento real fuera de la fidelidad de cuantizacion es desconocido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican las cautelas habituales en modelos de lenguaje sin benchmarks publicados.
- Sesgos: no documentados en la informacion disponible.
- El recuento de parametros del hub no esta verificado y no debe usarse para inferir el tamano real del modelo; el tamano del repo (162,7 GB) incluye todas las cuantizaciones, no un unico fichero.
- Con decodificacion especulativa, la salida greedy puede diferir de la decodificacion simple porque los logits del modelo objetivo cambian con el tamano de batch.
- Las cuantizaciones Q2_K y Q3_K_M degradan notablemente la fidelidad (79,3% y 86,9% de Top-1 en WikiText-2); no son recomendables para tareas sensibles a la precision.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Espacio de model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/raon-1-mini-gguf/
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/BENCHMARKS.md
