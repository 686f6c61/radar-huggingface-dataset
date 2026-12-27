# Xylolabs/cellgemma-e4b-Mobilint-ARIES

## Resumen
Este repositorio contiene una cuantizacion y empaquetado especificos para acelerador hardware del modelo google/cellgemma-e4b, realizado por Xylolabs Inc. (autor: Jiyong Youn / hletrd). Se trata de un bundle `.mxqpack` para la NPU Mobilint ARIES (MLA100), en precision W8A16 (configuracion Global8), generado con el compilador aries-open-compiler y destinado al runtime aries-open-runtime. CellGemma es un modelo no conversacional de Google DeepMind construido sobre la arquitectura Gemma 4 E4B y ajustado para predecir respuestas celulares ante perturbaciones a partir de expresion genica basal.

El modelo base amplia el vocabulario del tokenizer con simbolos de genes humanos codificantes de proteinas, alcanzando 282.240 tokens. Se entreno sobre datos de scRNA-seq no perturbados (scBaseCount, HCA, CellxGene) y diez conjuntos publicos de perturbaciones que incluyen moleculas pequenas, CRISPER simple y combinatorio, citocinas y estudios clinicos. El bundle ocupa 8,61 GB en disco y 4,44 GiB de DRAM en la NPU, y mantiene una fidelidad frente a FP32 de 94,53% top-1 en WikiText-2.

La relevancia de este repositorio es doble: por un lado demuestra la viabilidad de ejecutar un modelo biologico especializado de ~4B de parametros en una NPU de bajo consumo (24,14 W y 2,123 J/token); por otro, ofrece una alternativa de despliegue local y cuantizada del modelo base de Google, con licencia Apache-2.0 y metricas de calidad frente a la referencia FP32 publicadas en documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B) con vocabulario extendido gene-native |
| Parametros totales | no disponible (modelo base identificado como E4B en la nomenclatura de Gemma 4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 con configuracion Global8 (empaquetado .mxqpack para NPU) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | mxqpack (formato propietario de Mobilint ARIES) |

Datos adicionales del bundle: tamano en disco de 8,61 GB (4,44 GiB de DRAM en NPU); revisor de benchmark propietario BENCHMARKS.md y MANIFEST incluidos en el repositorio; libreria de carga: mobilint; requisito de runtime: aries-rt >= v0.1.5, aries-open-driver 13c3856 y aries-open-runtime >= 2933c50.

## Arquitectura y entrenamiento
El modelo base es CellGemma, construido sobre la arquitectura Gemma 4 E4B (decoder-only transformer). Extiende el tokenizer del modelo base con simbolos de genes humanos codificantes de proteinas, lo que eleva el vocabulario a 282.240 tokens y permite manipular nombres de genes como tokens nativos. El pretraining se realizo sobre datos de scRNA-seq de una sola celula no relacionados con perturbaciones de scBaseCount, HCA y CellxGene, en tareas como anotacion de tipo celular. Posteriormente se realizo un fine-tuning sobre diez conjuntos publicos de perturbaciones que incluyen tratamientos con moleculas pequenas, perturbaciones CRISPR individuales y combinatorias, citocinas y estudios clinicos.

CellGemma opera como sistema de dos etapas. La etapa 1 (`CellGemma`) predice genes diferencialmente expresados en forma de ranking residual: `+GENE` para genes sobreexpresados y `-GENE` para genes subexpresados, partiendo de una linea base de tipo mean shift. La etapa 2 (`ExpressionDecoder`) consiste en decodificadores MLP especificos por dataset que mapean la salida de ranking de la etapa 1 y la expresion basal a vectores continuos de expresion post-perturbacion y log-fold change (LFC). Los decodificadores incluidos cubren moleculas pequenas (tahoe, l1000, emeraldbay, sciplex), perturbaciones genicas CRISPR (nadig/replogle, vcc, norman) y citocinas y estudios clinicos (parse, dong, tisch).

Por lo que respecta al artefacto cuantizado, el bundle ha sido producido con `aries-open-compiler` (commit ce5b43b) y ejecutado con `aries-open-runtime` (>= 2933c50) sobre `aries-open-driver` (13c3856). La cuantizacion es de tipo W8A16 con configuracion Global8, orientada a 8 nucleos en prefill batcheado `M=64`. La calidad reportada frente a FP32 de referencia es de KL 0,0196 en WikiText-2 (94,53% top-1, coseno 0,99999) y KL 0,0099 en secuencias de chat (94,92% top-1, coseno 0,99999).

## Capacidades
- Generacion de texto no conversacional en ingles, orientada a tareas de prediccion de respuestas celulares a perturbaciones.
- Prediccion de genes diferencialmente expresados en formato de ranking con signo (`+GENE` para supraexpresion, `-GENE` para subexpresion).
- Procesamiento de condiciones experimentales expresadas como texto (nombre de farmaco, SMILES, tipo celular, concentracion, perturbacion).
- Razonamiento sobre expresion genica basal y perturbaciones en el espacio de vocabulario gene-native (282.240 tokens).
- Pre-training y fine-tuning sobre datos biologicos de scRNA-seq y diez datasets de perturbacion.
- Inferencia optimizada para NPU Mobilint ARIES MLA100 con cuantizacion W8A16 y soporte de prefill batcheado Global8.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo no conversacional).
- Capacidades multilingues: solo ingles.
- Modo thinking: no disponible.

## Casos de uso
- Prediccion de respuesta a farmacos en cribado preclinico: dado un compuesto identificado por nombre o SMILES y un tipo celular de partida, el modelo genera el ranking de genes diferencialmente expresados y los decodificadores MLP de etapa 2 lo convierten en vectores de expresion y LFC, lo que permite priorizar candidatos antes de ensayos de laboratorio.
- Diseno de experimentos CRISPR: el modelo cubre datasets de perturbaciones CRISPR simples y combinatorias (`nadig/replogle`, `vcc`, `norman`), por lo que puede usarse para simular el efecto transcripcional de un knockout antes de lanzar la libreria experimental.
- Analisis de citocinas y estudios clinicos: con los decodificadores de `parse`, `dong` y `tisch`, el modelo puede estimar firmas de expresion en escenarios de inmunologia o respuesta clinica a partir de informacion basal, útil para hipotesis mecanisticas.
- Integracion en pipelines bioinformaticos offline: al ejecutarse en una NPU MLA100 con ~24 W y ~11 tok/s, encaja en estaciones dedicadas o sistemas de laboratorio con requisitos de confidencialidad, sin depender de APIs en la nube.
- Validacion de coherencia transcripcional: el ranking `+GENE`/`-GENE` y su valoracion frente a FP32 (94,53% top-1 en WikiText-2) permiten usarlo como comprobacion rapida en pipelines de cuantificacion de RNA-seq antes de confirmar un resultado experimental.
- Plataforma de prototipado biologico en NPU: util para desarrolladores que necesitan probar inferencia cuantizada de modelos de dominio biologico sobre hardware en el borde (Mobilint MLA100) con un bundle reproducible y con hashes en MANIFEST.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible relativos a MMLU, HumanEval, GSM8K u otros benchmarks generales. Las unicas metricas publicadas son las de fidelidad de la cuantizacion frente a FP32 y las de rendimiento en NPU:

| Metrica | Valor |
|---|---|
| WikiText-2 KL | 0,0196 |
| WikiText-2 top-1 | 94,53% |
| WikiText-2 coseno | 0,99999 |
| Chat KL | 0,0099 |
| Chat top-1 | 94,92% |
| Chat coseno | 0,99999 |
| Throughput (tg128) | 11,37 tok/s |
| TTFT@12 | 262,6 ms |
| Consumo | 24,14 W |
| Energia por token | 2,123 J/tok |

Condiciones de medida: Mobilint MLA100, PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 con 8 nucleos en prefill batcheado `M=64`, evaluado sobre 256 tokens de WikiText-2 y secuencias de chat frente a Hugging Face FP32.

## Requisitos de hardware
- Acelerador especifico: NPU Mobilint ARIES MLA100 (PCIe 4.0 x8 recomendado).
- DRAM en NPU: 4,44 GiB para el bundle Global8 W8A16.
- Tamano en disco del repositorio: 8,61 GB.
- Software necesario: aries-open-driver (commit 13c3856), aries-open-runtime >= 2933c50 y aries-rt >= v0.1.5 (las versiones anteriores tokenizaban mal los nombres de genes).
- Sistema de referencia usado en las mediciones: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, firmware NPU 1.2.8.
- GPU recomendadas: no disponible. El bundle esta especificamente empaquetado para NPU; no se documenta despliegue en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: aries-rt (`aries-rt pack-llm`), aries-open-runtime y aries-open-driver.
- Latencia y throughput: 11,37 tok/s en `tg128`, TTFT@12 262,6 ms, 24,14 W, 2,123 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-Mobilint-ARIES | no disponible (base E4B) | no disponible | apache-2.0 | NPU Mobilint MLA100 | 11,37 tok/s, 24,14 W, 94,53% top-1 frente a FP32 |
| google/cellgemma-e4b | no disponible (base E4B) | no disponible | apache-2.0 | GPU/CPU via HF (formato original) | FP32 de referencia; sin cuantizar en el bundle |
| gemma 4 E4B (base) | E4B en nomenclatura | no disponible | apache-2.0 | No disponible | no disponible |

## Limitaciones y advertencias
- Modelo no conversacional: no esta disenado para chat ni para instrucciones generales; su salida util se limita al formato ranking de genes `+GENE`/`-GENE` y a su interpretacion mediante los decodificadores de etapa 2.
- Idioma unico: solo ingles, segun la model card.
- Requiere hardware especifico: el bundle `.mxqpack` solo es cargable por `aries-rt` y el driver de Mobilint ARIES; no se documenta compatibilidad con llama.cpp, vLLM, TGI ni Ollama.
- Sensibilidad a la version del runtime: las versiones de `aries-rt` anteriores a v0.1.5 tokenizan incorrectamente los nombres de genes, lo que degrada la precision del vocabulario gene-native.
- Riesgo de alucinacion: no se documenta explicitamente en la model card, pero al ser un modelo generativo debe considerarse la posibilidad de predicciones funcionalmente plausibles pero biologicamente incorrectas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Se trata de un proyecto comunitario de Xylolabs Inc., no afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- Los decodificadores (`ExpressionDecoder`) son especificos por dataset; el uso de un decodificador para un dataset distinto al de entrenamiento degrada la calidad de la prediccion continua.
- Licencia Apache-2.0: se permite uso comercial respetando la atribucion y las notas de NOTICE.

## Enlaces
- Hugging Face del bundle: https://huggingface.co/Xylolabs/cellgemma-e4b-Mobilint-ARIES
- Modelo base en Hugging Face: https://huggingface.co/google/cellgemma-e4b
- Revision concreta del modelo base: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131d3744171739ea5232afc6aaa7c76
- Compilador: https://github.com/XylolabsInc/aries-open-compiler (commit ce5b43b)
- Runtime: https://github.com/XylolabsInc/aries-open-runtime (>= 2933c50)
- Driver: https://github.com/XylolabsInc/aries-open-driver (13c3856)
- Benchmarks del bundle: BENCHMARKS.md en el repositorio (path relativo en la raiz del repo)
- Manifiesto y hashes: MANIFEST en el repositorio
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP/GPTQ (imagenes de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de lanzamiento de CellGemma: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentacion de modelo CellGemma: https://gemma.ai/models/cellgemma/model-card/
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Apache-2.0 referenciada: https://gemma.ai/resources/apache-2/
