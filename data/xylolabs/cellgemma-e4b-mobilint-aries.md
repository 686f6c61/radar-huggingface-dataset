# Xylolabs/cellgemma-e4b-Mobilint-ARIES

## Resumen
CellGemma E4B Mobilint ARIES es un paquete cuantizado en formato `.mxqpack` del modelo `google/cellgemma-e4b`, preparado para ejecutarse en la NPU Mobilint ARIES (MLA100). Esta variante, publicada por Xylolabs, conserva el comportamiento del modelo base y lo empaqueta para el compilador y el entorno de ejecución abiertos de ARIES, con una cuantización W8A16 (Global8) de 8,61 GB.

El modelo original, desarrollado por Google DeepMind, es un modelo de lenguaje de tipo decoder-only construido sobre la arquitectura Gemma 4 E4B y ajustado para predecir respuestas celulares a perturbaciones. Su vocabulario se amplía con símbolos de genes codificantes de proteínas humanas, y se entrena en dos fases: anotación de tipos celulares a partir de datos de scRNA-seq y ajuste fino sobre diez conjuntos de datos de perturbaciones. Forma parte de un sistema en dos etapas junto con decodificadores MLP específicos de cada dataset (`ExpressionDecoder`) que convierten las listas de genes diferencialmente expresados en vectores continuos de expresión y log-fold change.

Esta versión resulta relevante porque permite desplegar un modelo de biología celular en hardware NPU de bajo consumo: el paquete reporta 11,37 tok/s en generación y 24,14 W en el MLA100. No obstante, no es una versión conversacional ni un checkpoint de propósito general; su utilidad está acotada a la tarea de predicción de respuestas a perturbaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only basada en Gemma 4 E4B (modelo de lenguaje con vocabulario extendido de genes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8); paquete `.mxqpack` |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para Mobilint ARIES); modelo base en formato Hugging Face |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Tamano del archivo | 8,61 GB |
| Memoria DRAM de la NPU | 4,44 GiB |
| Vocabulario | 282.240 tokens |
| Libreria | mobilint |
| Modelo base | google/cellgemma-e4b (commit `6212145e01`) |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-23 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
CellGemma se basa en la arquitectura Gemma 4 E4B, un transformer decoder-only. Google DeepMind extendio el tokenizador base con simbolos de genes codificantes de proteinas humanas, de modo que el vocabulario alcanza 282.240 tokens. El preentrenamiento se realizo sobre datos de scRNA-seq sin perturbaciones procedentes de scBaseCount, HCA y CellxGene, en tareas como la anotacion de tipos celulares. Posteriormente se ajusto fino sobre diez datasets publicos de perturbaciones que cubren moleculas pequenas, CRISPR simple y combinatorio, citoquinas y estudios clinicos.

La innovacion principal del modelo es que predice el residuo respecto a una linea base de desplazamiento medio (*mean-shift*). El desplazamiento medio captura las respuestas compartidas entre perturbaciones, de modo que CellGemma solo modela las respuestas especificas de cada perturbacion. Un unico checkpoint cubre todos los datasets y tipos de perturbacion, mientras que los `ExpressionDecoder` son especificos de cada dataset. La etapa 1 predice genes diferencialmente expresados ordenados (`+GENE` para sobreexpresados, `-GENE` para infraexpresados) y la etapa 2, mediante MLP ligeros, los transforma en expresion continua y log-fold change. No se dispone de informacion sobre si hubo RLHF o DPO.

La variante de Xylolabs se compilo con `aries-open-compiler` (commit `ce5b43b`) y requiere `aries-open-runtime` (`>= 2933c50`) y `aries-open-driver` (`13c3856`). La cuantizacion W8A16 Global8 se evaluo frente a Hugging Face FP32 sobre 256 tokens de WikiText-2 y secuencias de prueba de chat, con un KL de 0,0196 en WikiText-2 (94,53 % top-1, coseno 0,99999) y un KL de 0,0099 en chat (94,92 % top-1, coseno 0,99999).

## Capacidades
- Prediccion de respuestas celulares a perturbaciones: moleculas pequenas, CRISPR simple y combinatorio, citoquinas y estudios clinicos.
- Generacion de listas ordenadas de genes diferencialmente expresados con marcas de signo (`+GENE` / `-GENE`).
- Procesamiento de entradas con condiciones experimentales (nombre de farmaco, SMILES, concentracion) y expresion basal celular (top 1.000 genes expresados).
- Integracion con decodificadores `ExpressionDecoder` especificos de dataset para obtener expresion continua y log-fold change.
- Anotacion de tipos celulares derivada del preentrenamiento en scRNA-seq.
- Generacion de texto en ingles; el modelo no es conversacional.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso
- Prediccion de respuesta a farmacos en cribado preclínico: se introduce el nombre del farmaco, su SMILES y la concentracion junto con la expresion basal de la celula, y el modelo devuelve los genes con mayor cambio de expresion para priorizar candidatos antes de validacion experimental.
- Analisis de perturbaciones CRISPR en estudios geneticos: con el gen objetivo y el tipo celular de partida, CellGemma genera el perfil de genes diferencialmente expresados que alimenta al decodificador `ExpressionDecoder` correspondiente a los datasets de CRISPR.
- Modelado de combinaciones de perturbaciones: su entrenamiento incluye CRISPR combinatorio, lo que permite explorar respuestas no aditivas de perturbaciones conjuntas sin entrenar un modelo nuevo por combinacion.
- Integracion en plataformas de biologia computacional: el paquete `.mxqpack` y el entorno `aries-rt` permiten ejecutar la inferencia en una NPU MLA100 con 24,14 W, adecuado para estaciones de laboratorio o despliegues en el borde con restricciones de energia.
- Validacion de estudios de citoquinas y datos clinicos: los decodificadores `parse`, `dong` y `tisch` permiten obtener expresion continua y LFC para este tipo de perturbaciones dentro del mismo schema de entrada.
- Reproducibilidad de benchmarks en NPU: el repositorio `npu-benchmarks` y los archivos `BENCHMARKS.md` y `MANIFEST` permiten reproducir las metricas de calidad, latencia y consumo energetico sobre MLA100.
- Evaluacion comparativa de cuantizacion: el paquete sirve de referencia para medir la perdida de calidad de W8A16 frente a FP32 en una tarea de biologia con vocabulario gene-nativo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Calidad WikiText-2 (256 tokens, vs HF FP32) | KL 0,0196; 94,53 % top-1; coseno 0,99999 |
| Calidad chat (secuencias de prueba) | KL 0,0099; 94,92 % top-1; coseno 0,99999 |
| Throughput en MLA100 | 11,37 tok/s (`tg128`) |
| TTFT a 12 tokens | 262,6 ms |
| Consumo | 24,14 W; 2,123 J/tok |
| Configuracion de medida | MLA100, PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 con prefill batcheado de 8 nucleos, M=64 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Mobilint ARIES (MLA100); el paquete esta compilado y empaquetado especificamente para esta plataforma.
- Memoria en la NPU: 4,44 GiB de DRAM para el bundle W8A16 Global8; tamano del archivo 8,61 GB.
- Entorno validado: PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- Software necesario: `aries-open-driver` y `aries-open-runtime` (`v0.1.5` o posterior) en `/dev/aries0`. Las versiones anteriores tokenizan mal los nombres de genes.
- Despliegue: `aries-rt pack-llm` con el archivo `cellgemma_e4b_w8a16o16_global8.mxqpack`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput observados: 262,6 ms de TTFT a 12 tokens y 11,37 tok/s en generacion con decodificacion greedy.
- No se dispone de datos de VRAM para GPU consumer; el paquete no esta orientado a GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-Mobilint-ARIES | Paquete cuantizado W8A16 para NPU ARIES | no disponible | no disponible | Apache-2.0 | Hugging Face, 0 descargas | 11,37 tok/s y 24,14 W en MLA100 |
| google/cellgemma-e4b | Modelo base de Google DeepMind | no disponible | no disponible | Apache-2.0 | Hugging Face, GitHub | Incluye decodificadores por dataset; uso en GPU o CPU |
| Otras variantes de CellGemma | No disponibles en la informacion proporcionada | no disponible | no disponible | Apache-2.0 | no disponible | No se han documentado en la informacion disponible |

No se dispone de modelos comparables adicionales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo no conversacional: no debe usarse como asistente general ni para dialogos abiertos.
- Entrenado y documentado para ingles (`en`); no se ha verificado el comportamiento multilingue.
- La prediccion se limita a las tareas y datasets de perturbacion incluidos; no se garantiza generalizacion a tipos de perturbacion o tejidos fuera de esos datos.
- La etapa 2 depende de decodificadores `ExpressionDecoder` especificos de dataset; usar un decodificador incorrecto invalida la prediccion de expresion.
- Riesgo de alucinacion en la generacion de genes: puede producir simbolos genicos no pertinentes o listas de genes plausibles pero incorrectas; requiere validacion biologica.
- La version de `aries-rt` debe ser `v0.1.5` o posterior; versiones previas tokenizan incorrectamente los nombres de genes.
- El paquete solo funciona en la NPU Mobilint ARIES con el driver y el runtime indicados; no hay soporte documentado para GPU ni CPU.
- Licencia Apache-2.0, compatible con uso comercial; se recomienda revisar el archivo `NOTICE` para atribuciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- El repositorio no tiene descargas ni likes en el momento de la consulta; los resultados de calidad y latencia provienen de mediciones del autor.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/cellgemma-e4b-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Commit del modelo base: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131d3744171739ea5232afc6aaa7c76
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de lanzamiento de CellGemma: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentacion de CellGemma: https://gemma.ai/models/cellgemma/model-card/
- GitHub de Gemma: https://github.com/google-gemma
- Licencia Apache 2.0: https://gemma.ai/resources/apache-2/
