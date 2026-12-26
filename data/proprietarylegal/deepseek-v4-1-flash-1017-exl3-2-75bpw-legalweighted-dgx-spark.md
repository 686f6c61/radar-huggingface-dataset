# ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark es una cuantizacion de un modelo de DeepSeek (arquitectura Mixture-of-Experts, segun las etiquetas del repo, con torre de vision y drafter especulativo DSpark) publicada por PLI Labs (ProprietaryLegal). Se trata de una variante de la cuantizacion EXL3 de 2,75 bits por peso de HeNryous, con una asignacion de bits ponderada hacia los expertos mas relevantes en texto juridico: 1.414 de los 15.360 expertos enrutados, repartidos en 16 de las 40 capas, fueron recodificados para reducir el error de cuantizacion en ese dominio. No es un ajuste fino ni un entrenamiento de pesos; es una redistribucion del presupuesto de bits.

Su relevancia radica en que, con el mismo tamano y formato que la cuantizacion base, mejora la fidelidad en el dominio legal (KLD frente a los pesos nativos baja de 0,0274 a 0,0249, un -9,0 %) a costa de un ligero empeoramiento general (0,0201 a 0,0204, +1,5 %). Esta empaquetado para ejecutarse con exllamav3 en configuracion TP2 sobre dos nodos DGX Spark (GB10), con una ventana maxima de 327.680 tokens, entrada de imagen, tool calling y decodificacion especulativa. El repo ocupa 198,8 GB y requiere ademas las dos tablas Engram del modelo base de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (deepseek_v41), con torre de vision y drafter especulativo DSpark; formato EXL3 trellis |
| Parametros totales | no disponible (el repo ocupa 198,8 GB cuantizado a 2,75 bpw medio en expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` (exllamav3 1.6.0); expertos enrutados con bitrate propio: 2 bpw (39,7 %), 3 bpw (46,1 %), 4 bpw (13,8 %), 5 bpw (0,4 %), media 2,75 bpw; atencion y expertos compartidos 5 bpw, cabeza de salida 6 bpw, drafter DSpark denso 5 bpw + expertos 2 bpw, torre de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis), sin GGUF |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1017` (revision `1bae0e10`, licencia MIT), una arquitectura MoE con 40 capas y 15.360 expertos enrutados, ademas de tablas Engram (fuera de este repo), torre de vision y un drafter DSpark para decodificacion especulativa. Esta ficha no documenta el proceso de entrenamiento original de DeepSeek (tokens de preentrenamiento, mezcla de datos, RLHF o DPO): esos datos no estan disponibles en la informacion proporcionada.

Lo que diferencia a esta variante es la cuantizacion post-entrenamiento. Partiendo de la cuantizacion EXL3 2,75 bpw de HeNryous, se midio la importancia de cada experto enrutado en texto legal frente a texto general: el coeficiente de correlacion de rangos de Spearman mediano por capa es de 0,61 y la superposicion del top 10 % tiene un Jaccard de 0,29. A partir de ese analisis, 1.414 expertos de 16 capas (2 a 10, 12, 14 a 18 y 25) cambiaron de bitrate (698 subieron, 716 bajaron) y se recodificaron con el mismo conjunto de calibracion que el modelo base (`cal_v3`). El resto de archivos es identico byte a byte a la cuantizacion base, por lo que el tamano total en bytes de los expertos enrutados no cambia. No existe ajuste fino ni entrenamiento de pesos.

## Capacidades

- Generacion de texto y razonamiento de proposito general, segun la model card del modelo base y la cuantizacion de referencia.
- Razonamiento y redaccion sobre texto juridico con menos degradacion de cuantizacion que la version base (mejora de KLD del 9 % en el panel legal).
- Tool calling y function calling, indicados como caracteristicas heredadas del modelo base.
- Entrada de imagen (pipeline `image-text-to-text`), con torre de vision en BF16 sin cuantizar.
- Decodificacion especulativa mediante el drafter DSpark incluido.
- Manejo de contexto largo gracias a la ventana de 327.680 tokens (utilizable por encima de 320.000, segun la model card).
- Soporte multilingue: no disponible (la model card no detalla idiomas).

## Casos de uso

- Revision de contratos con contexto completo: un contrato o un expediente de cientos de paginas cabe en la ventana de 327.680 tokens, lo que permite analisis de coherencia y clausulas cruzadas sin chunking.
- Extraccion estructurada de datos juridicos con tool calling: el modelo puede invocar funciones para volcar partes, fechas y obligaciones a un esquema, integrándose en pipelines de extraccion.
- Asistencia a abogados con recuperacion aumentada: la cuantizacion esta optimizada para texto legal, por lo que la generacion de borradores y resumenes es mas fiel a los pesos nativos que la cuantizacion base.
- Procesamiento de documentos escaneados con OCR previo: la torre de vision permite analizar imagenes de paginas junto con texto, adecuado para expedientes digitalizados.
- Analisis de expedientes con razonamiento largo: la ventana extendida y el drafter especulativo permiten cadenas de razonamiento de varios pasos manteniendo latencia razonable en hardware local.
- Despliegue local en estudios juridicos con baja conectividad: el formato EXL3 y el tamano de 198,8 GB lo hacen viable en dos DGX Spark, sin depender de APIs externas.
- Evaluacion de impacto de cuantizacion para investigadores: sirve como caso de estudio reproducible de asignacion de bits por dominio, con manifiesto de checksums y receta publicada.

## Benchmarks y rendimiento

| Metrica | Baseline EXL3 2,75 bpw | Esta variante | Diferencia |
|---|---|---|---|
| KLD frente a nativo 1017, panel legal | 0,0274 | 0,0249 | -9,0 % (mejor) |
| Top-1 de acuerdo, panel legal | no disponible | 97,16 % | no disponible |
| KLD frente a nativo 1017, panel general | 0,0201 | 0,0204 | +1,5 % (peor) |
| Top-1 de acuerdo, panel general | no disponible | 95,91 % | no disponible |

Panel general: panel KLD de sudoingX (199 conversaciones, 254.846 posiciones puntuadas). Panel legal: datos propios de PLI Labs, no detallados en la informacion disponible. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicados en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no disponible como cifra exacta. El repo ocupa 198,8 GB y las tablas Engram del base suman 203,1 GB adicionales, por lo que se necesitan al menos unos 400 GB de memoria agregada para cargar el modelo completo.
- Hardware de referencia: dos nodos DGX Spark (GB10) en TP2, segun la model card.
- Cabe en GPU de consumo individual: no; esta dimensionado para el par de DGX Spark.
- Opciones de despliegue: exllamav3 (1.6.0), con el proyecto DGX sPLIce (offload x86, Engram remoto, drafter en RTX 3090) y el build DGX 2X AmPLIfy para el modelo 1214. No se documenta soporte para vLLM, llama.cpp ni Ollama (el formato EXL3 no es GGUF).
- Latencia y throughput: no disponibles; la model card no publica cifras.
- Nota de mantenimiento: el build publicados que servia estos pesos (DGX sPLIce) esta retirado; se recomienda DGX 2X AmPLIfy con el modelo 1214 para instalaciones nuevas.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | KLD legal | KLD general | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta variante (LegalWeights, 2,75 bpw) | 198,8 GB + 203,1 GB Engram | 327.680 | 0,0249 | 0,0204 | MIT | Hugging Face |
| HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark (baseline) | 198,8 GB + Engram | 327.680 | 0,0274 | 0,0201 | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (nativo) | no disponible | 327.680 | 0 (referencia) | 0 (referencia) | MIT | Hugging Face |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval) para ninguno de los tres en la informacion proporcionada, por lo que no se puede comparar en esas metricas.

## Limitaciones y advertencias

- No es un modelo ajustado con datos juridicos: no aprende legislacion ni jurisprudencia nueva; solo desplaza el error de cuantizacion en ese dominio.
- La mejora en texto legal tiene un coste pequeno pero real en texto general (+1,5 % de KLD); no es una cuantizacion universalmente mejor.
- Requiere descargar las dos tablas Engram del repo base de DeepSeek-V4.1-Flash-1017; sin ellas el modelo no arranca.
- El build de servidor original (DGX sPLIce) esta retirado; el despliegue debe replicarse con el codigo de exllamav3 o migrar al modelo 1214 con DGX 2X AmPLIfy.
- Riesgo de alucinacion: inherente al modelo base; no se publica informacion sobre mitigaciones especificas en esta variante.
- Sesgos conocidos y cobertura linguistica: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la cuantizacion intermedia (ambas MIT segun la model card).
- Solo funciona con el ecosistema EXL3/exllamav3; no es portable a llama.cpp ni a motores que requieran GGUF.
- Consumo de memoria agregada superior a 400 GB entre pesos cuantizados y Engram: no es apto para estaciones de trabajo individuales.
- Evaluacion: los KLD reportados provienen de paneles propios y de terceros, sin benchmarks publicos estandarizados; conviene validar con datos propios antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizacion base de HeNryous: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark
- Codigo DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Build sustituto (2x DGX Spark, modelo 1214): https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repo x86 offload: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-2x-DGX-Spark-x86-offload
- Coleccion de entradas: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Receta de sudoingX: https://github.com/sudoingX/dgx-spark-deepseek-v41
- exllamav3: https://github.com/turboderp-org/exllamav3
- Web de PLI Labs: https://proprietarylegal.ai/labs.html
- Web de Proprietary Legal Intelligence: https://proprietarylegal.ai
