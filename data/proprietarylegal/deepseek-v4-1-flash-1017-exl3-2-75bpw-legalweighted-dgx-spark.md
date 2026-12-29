# ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark es una cuantizacion EXL3 de 2,75 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1017, publicada por ProprietaryLegal (PLI Labs) y orientada a hardware DGX Spark con GPU GB10. Se trata de un modelo MoE (mezcla de expertos) multimodal de tipo image-text-to-text, con un maximo de contexto de 327.680 tokens y soporte de tool calling, decodificacion especulativa (DSpark) y entrada de imagenes. El repositorio ocupa 198,8 GB y requiere ademas dos particiones Engram de 203,1 GB tomadas del repositorio base original.

La innovacion concreta de esta variante frente a su linea base (la cuantizacion de HeNryous) es una reasignacion de bits guiada por importancia legal: 1.414 de los 15.360 expertos enrutados, repartidos en 16 de las 40 capas, se han recodificado con una tasa de bits distinta para favorecer a los expertos mas relevantes en texto juridico. El resultado es una reduccion del 9,0 % en la divergencia KL frente a los pesos nativos en un panel legal (de 0,0274 a 0,0249), con un coste de solo +1,5 % en el panel general (de 0,0201 a 0,0204).

Es relevante ahora porque demuestra que la asignacion de bits en cuantizaciones agresivas de modelos MoE puede ajustarse a un dominio concreto sin cambiar el tamano ni el formato, manteniendo el mismo runtime y el mismo contexto. Advertencia importante: no es un ajuste fino legal, no se ha entrenado ningun peso y el modelo no adquiere conocimiento juridico nuevo; solo desplaza el error de cuantizacion fuera del texto legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con torre de vision, expertos compartidos, decodificador especulativo DSpark y tablas Engram |
| Parametros totales | No disponible (15.360 expertos enrutados en 40 capas; 1.414 enrutados re-codificados) |
| Parametros activos | No disponible |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` (exllamav3 1.6.0): 2,75 bpw medio en expertos enrutados (2 bpw 39,7 % / 3 bpw 46,1 % / 4 bpw 13,8 % / 5 bpw 0,4 %); atencion 5 bpw; expertos compartidos / output head 6 bpw; drafter DSpark denso 5 bpw + expertos 2 bpw; torre de vision en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) + RELEASE_MANIFEST.json con SHA-256; requiere dos shards Engram externos del repo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DeepSeek V4.1 Flash: un transformer con mezcla de expertos de 40 capas y 15.360 expertos enrutados, ademas de expertos compartidos, torre de vision para entrada image-text-to-text y un drafter DSpark para decodificacion especulativa. El contexto maximo es de 327.680 tokens. No se ha realizado entrenamiento adicional: esta variante solo re-codifica pesos ya cuantizados, por lo que no hay datos de corpus de entrenamiento, RLHF, DPO ni innovaciones de preentrenamiento propias de este repositorio.

El proceso de construccion parte de la cuantizacion base de HeNryous (revision `86f85253`), cuyo plan de bits se calculo con una pasada de sensibilidad sobre texto general. PLI Labs midio la importancia de cada experto sobre texto legal y general y encontro que la importancia difiere de forma sustancial: la mediana de Spearman por capa es 0,61 y el solapamiento del 10 % superior es de solo Jaccard 0,29, con una Spearman split-half de 0,97. A partir de ahi se recodificaron 1.414 expertos (698 suben de tasa de bits, 716 bajan) en las capas 2-10, 12, 14-18 y 25, usando el conjunto de calibracion `cal_v3` de sudoingX. El unico archivo de plan modificado es `exl3_moe_plan.json`; el resto de archivos del manifiesto son identicos byte a byte a la linea base.

## Capacidades

- Generacion de texto, razonamiento y matematicas en contexto largo (hasta 327.680 tokens).
- Generacion y analisis de codigo, incluido tool calling / function calling.
- Entrada de imagenes (pipeline image-text-to-text) mediante torre de vision en BF16.
- Razonamiento multi-paso y soporte de agentes con llamadas a herramientas.
- Decodificacion especulativa nativa con el drafter DSpark.
- Soporte multilingue: no disponible (los idiomas no se especifican en la informacion proporcionada).
- Capacidades especiales: etiquetas think no confirmadas en la informacion disponible; no se menciona soporte de audio.

## Casos de uso

- Revision y analisis de contratos: el modelo procesa documentos juridicos de decenas de miles de tokens en una sola pasada gracias a su ventana de 327.680 tokens, reduciendo el chunking y la perdida de referencias cruzadas.
- Recuperacion de informacion legal con RAG: combinado con un sistema de retrieval, permite responder preguntas sobre jurisprudencia o clausulas citando fragmentos de contexto extensos.
- Automatizacion de agentes de investigacion juridica: el soporte de tool calling permite encadenar busquedas en bases de datos legales, extraccion de clausulas y sumarizacion en un flujo multi-paso.
- Generacion de codigo para pipelines documentales: puede escribir y depurar scripts de extraccion, normalizacion o clasificacion de documentos legales, integrinandose en CI/CD via function calling.
- Analisis multimodal de documentos escaneados: la torre de vision permite extraer informacion de PDFs escaneados, formularios y sellos sin un OCR externo obligatorio.
- Despliegue en on-premise con dos DGX Spark: su cuantizacion a 2,75 bpw y el empaquetado TP2 permiten servir el modelo en infraestructura local con GPU GB10, sin depender de la nube.
- Evaluacion de cuantizaciones para dominio legal: sirve como referencia de como la reasignacion de bits afecta la fidelidad de un MoE en un dominio concreto, util para equipos que ajustan despliegues propios.

## Benchmarks y rendimiento

| Metrica | Linea base | LegalWeighted | Variacion |
|---|---|---|---|
| KLD vs nativo 1017, panel legal | 0,0274 | 0,0249 | −9,0 % |
| KLD vs nativo 1017, panel general | 0,0201 | 0,0204 | +1,5 % |
| Top-1 agreement, panel legal | no disponible | 97,16 % | no disponible |
| Top-1 agreement, panel general | no disponible | 95,91 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son divergencias KL y acuerdos top-1 medidos con la implementacion de referencia de sudoingX frente a los pesos nativos de DeepSeek-V4.1-Flash-1017.

## Requisitos de hardware

- VRAM estimada: 198,8 GB de pesos en este repositorio mas 203,1 GB de tablas Engram del repositorio base, para un total de aproximadamente 402 GB en disco.
- GPU recomendadas: dos nodos DGX Spark (GB10) en configuracion TP2; la documentacion citada menciona tambien una RTX 3090 como drafter en el build original DGX sPLIce (retirado).
- GPU de consumo: no cabe en una unica GPU consumer; el requisito minimo documentado es el par de DGX Spark.
- Opciones de despliegue: exllamav3 (1.6.0) con TP2; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3 no es compatible con ellos por defecto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato y bits | Contexto | Licencia | Estado |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark (este) | EXL3 2,75 bpw | 327.680 | MIT | 587 descargas, actualizado 26/12/2026 |
| HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark (linea base) | EXL3 2,75 bpw | 327.680 | MIT | Repositorio base de esta variante; KLD legal 0,0274 |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (nativo) | BF16 | 327.680 | MIT | Referencia de calidad; requiere mucho mas espacio |
| DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 | EXL3 TP2 | no disponible | no disponible | Build sustituto recomendado por el autor para dos DGX Spark |

## Limitaciones y advertencias

- No es un ajuste fino legal: no se ha entrenado ningun peso y el modelo no incorpora conocimiento juridico nuevo; solo reduce el error de cuantizacion en texto legal.
- El build original DGX sPLIce que sirvio estos pesos esta retirado; el autor recomienda migrar a DGX 2X AmPLIfy con el modelo 1214.
- Las dos tablas Engram no estan incluidas en el repositorio y deben descargarse por separado del repositorio base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la divergencia KL frente al nativo en el panel legal es de 0,0249, con un top-1 del 97,16 %, lo que implica un 2,84 % de desacuerdo.
- Idiomas soportados no especificados; el comportamiento fuera del ingles no esta validado en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo hereda cualquier restriccion aplicable al repositorio base de DeepSeek-V4.1-Flash-1017, que tambien figura como MIT.
- Requiere un stack de despliegue especifico (exllamav3 1.6.0) y no es portable a motores de inferencia habituales como vLLM o llama.cpp.
- La cuantizacion a 2,75 bpw es agresiva: el panel general empeora un 1,5 % en KLD, por lo que no es la mejor opcion para cargas generalistas.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark
- Linea base: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark
- Modelo base nativo: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build sustituto recomendado: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Codigo del build DGX sPLIce (retirado): https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Repositorio de despliegue en Hugging Face: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-2xDGX-Spark-x86-offload
- Coleccion de todos los builds: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Receta de inferencia sudoingX: https://github.com/sudoingX/dgx-spark-deepseek-v41
- Motor de inferencia exllamav3: https://github.com/turboderp-org/exllamav3
- Organizacion PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio del autor: https://proprietarylegal.ai
