# ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark es una cuantizacion EXL3 de 2,75 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1017, publicada por PLI Labs (ProprietaryLegal), el brazo de investigacion abierta de Proprietary Legal Intelligence. No es un ajuste fino: no se ha entrenado ningun peso nuevo. Lo que cambia respecto a la cuantizacion base de referencia (HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark) es la asignacion de bits por experto: 1.414 de los 15.360 expertos enrutados, distribuidos en 16 de las 40 capas, se reasignaron hacia los expertos que resultan mas importantes sobre texto juridico, y se alejaron de los que importan menos en ese dominio.

El modelo base es un transformer MoE de DeepSeek con capacidad de vision (pipeline image-text-to-text), ventana de contexto de 327.680 tokens, tool calling y decodificacion especulativa DSpark. La cuantizacion EXL3 permite servir un modelo de este tamano en hardware modesto: el repo ocupa 198,8 GB y esta pensado para ejecutarse en TP2 sobre dos nodos DGX Spark (GB10), con offload x86 opcional (Engram remoto, drafter en RTX 3090).

La relevancia de esta ficha esta en que demuestra una tecnica de cuantizacion consciente del dominio: en lugar de un plan de bits generico, se mide la importancia de cada experto sobre el corpus de interes y se reasignan bits en consecuencia. El resultado es una reduccion del 9,0 % en divergencia KL frente al modelo nativo sobre un panel juridico, a costa de un aumento del 1,5 % en un panel general, manteniendo exactamente el mismo tamano y formato que la cuantizacion base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower y decodificacion especulativa DSpark (familia deepseek_v41) |
| Parametros totales | no disponible (el repo pesa 198,8 GB en EXL3 2,75 bpw; el modelo nativo no se especifica en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` (exllamav3 1.6.0); expertos enrutados con bitrate propio por experto: 2 bpw (39,7 %), 3 bpw (46,1 %), 4 bpw (13,8 %), 5 bpw (0,4 %); media 2,75 bpw. Atencion EXL3 5 bpw, expertos compartidos 6 bpw, output head dense 5 bpw + expertos 2 bpw, vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis); requiere tablas Engram del repo base |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento. La arquitectura subyacente es la del DeepSeek-V4.1-Flash-1017: un transformer con mezcla de expertos (MoE) que incorpora un vision tower (pipeline image-text-to-text), un drafter DSpark para decodificacion especulativa y tablas Engram que no se incluyen en este repo y deben tomarse del repositorio base. El modelo cuenta con 40 capas y 15.360 expertos enrutados, segun los datos de asignacion de bits de la model card.

La innovacion tecnica de esta publicacion es el plan de asignacion de bits ponderado por dominio. El plan de la cuantizacion base reparte bits segun una pasada de sensibilidad sobre texto general; PLI Labs midio que ese plan no es igual de fiel sobre texto juridico (KLD de 0,0274 frente a 0,0201 en el panel general, 1,36x). Midiendo la importancia de cada experto sobre texto juridico y general, encontraron que difiere sustancialmente (Spearman mediano por capa de 0,61, solapamiento Jaccard de 0,29 en el top 10 %, fiabilidad split-half de 0,97). Reencodificaron 1.414 expertos (698 suben de bitrate, 716 bajan) usando el mismo conjunto de calibracion que la base (`cal_v3` de sudoingX), de modo que el resto de bytes son identicos a la cuantizacion de referencia. No hubo RLHF, DPO ni ajuste fino de pesos.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Entrada de imagenes (pipeline image-text-to-text): el vision tower se mantiene en BF16 sin cambios respecto a la base.
- Tool calling / function calling, segun la model card.
- Contexto largo de hasta 327.680 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa DSpark integrada para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente en la informacion, aunque el soporte de tool calling y el contexto largo lo permiten.

## Casos de uso

- Analisis de contratos y expedientes juridicos extensos: con 327.680 tokens de contexto, el modelo puede ingerir contratos completos, expedientes o conjuntos de escritos en una sola pasada y responder preguntas sobre ellos. La cuantizacion esta ponderada especificamente para reducir el error en texto juridico (KLD 0,0249 frente a 0,0274 de la base).
- Revision documental asistida en despachos: el modelo se integra en flujos de recuperacion y validacion con revision del abogado, tal como describe PLI Labs en su propuesta de producto; el contexto largo permite comparar clausulas entre documentos.
- Extraccion de datos estructurados de documentos escaneados o con imagenes: gracias al vision tower en BF16, puede procesar PDFs con contenido visual y devolver campos estructurados via tool calling.
- Despliegue en hardware de gama media-alta: al ocupar 198,8 GB en EXL3 2,75 bpw y ejecutarse en TP2 sobre dos DGX Spark (GB10), permite servir un modelo de gran tamano sin cluster de GPUs de datacenter.
- Generacion asistida de borradores juridicos: el modelo puede redactar borradores de clausulas o resumenes a partir de un contexto documental amplio, con validacion posterior por un profesional.
- Investigacion sobre cuantizacion consciente del dominio: el repo y su codigo asociado (dsv41-offload, dsv41-window-harness, dsv41-sampled-drafting) sirven como referencia reproducible para estudiar la reasignacion de bits por experto en modelos MoE.
- Atencion al cliente especializada en un dominio regulado: el contexto largo y el tool calling permiten gestionar conversaciones multi-turno con acceso a base de conocimiento y escalado a humano.

## Benchmarks y rendimiento

Los unicos datos publicados son de divergencia KL frente al modelo nativo 1017 y de top-1, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | Base (HeNryous EXL3) | Esta version | Variacion |
|---|---|---|---|
| KLD panel juridico (menor es mejor) | 0,0274 | 0,0249 | -9,0 % |
| Top-1 panel juridico | no disponible | 97,16 % | no disponible |
| KLD panel general (menor es mejor) | 0,0201 | 0,0204 | +1,5 % |
| Top-1 panel general | no disponible | 95,91 % | no disponible |
| Tamano del repo | 198,8 GB | 198,8 GB | +0,0000 % (bytes de expertos enrutados identicos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 198,8 GB en EXL3 2,75 bpw; a ello se suman 203,1 GB de tablas Engram procedentes del repo base. El despliegue de referencia usa dos nodos DGX Spark (GB10) en TP2, con offload x86 opcional (Engram remoto y drafter en una RTX 3090).
- GPU recomendadas: dos DGX Spark / GB10 como configuracion medida por el autor; no se documentan otras configuraciones validadas.
- Cabe en consumer GPU: no en una sola GPU de consumo. La configuracion medida requiere dos nodos DGX Spark mas offload opcional en RTX 3090 para el drafter.
- Opciones de despliegue: exllamav3 1.6.0 (formato EXL3 trellis). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a los repos de codigo (dsv41-offload, dsv41-window-harness) para las mediciones del stack de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | KLD juridico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (PLI Labs) | no disponible | 327.680 | EXL3 2,75 bpw | 0,0249 | MIT | Hugging Face, 53 descargas |
| HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark | no disponible | 327.680 | EXL3 2,75 bpw | 0,0274 | MIT | Hugging Face (base de esta version) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (nativo) | no disponible | 327.680 | BF16 (presumiblemente) | 0 (referencia) | MIT | Hugging Face (modelo base) |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un ajuste fino juridico: no se entreno ningun peso. El modelo no sabe nada que no supiera antes; solo desplaza el error de cuantizacion lejos del texto juridico.
- El beneficio es especifico de dominio: mejora el KLD juridico un 9,0 % pero empeora el general un 1,5 %. Para uso general, la cuantizacion base puede ser preferible.
- Las tablas Engram no estan en este repo: hay que tomarlas del repositorio base DeepSeek-V4.1-Flash-1017, lo que anade 203,1 GB y complejidad de despliegue.
- Dependencia de un stack concreto: exllamav3 1.6.0 y una configuracion de dos DGX Spark con offload x86; no se documentan otras configuraciones validadas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card no publica evaluaciones de fiabilidad factual ni de sesgos.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento en castellano.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes derivados.
- Solo 53 descargas y 1 like en el momento de la consulta: comunidad pequena, poca validacion externa independiente.
- La evaluacion publicada se limita a KLD y top-1 sobre paneles propios; no hay benchmarks estandar que permitan comparar con otras alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizacion base: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark
- Stack de serving (GitHub): https://github.com/ProprietaryLegal/DeepSeek-V4.1-Flash-2xDGX-Spark-x86-offload
- Stack de serving (Hugging Face): https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-2xDGX-Spark-x86-offload
- Coleccion de entradas: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Codigo dsv41-offload (Hugging Face): https://huggingface.co/ProprietaryLegal/dsv41-offload
- Codigo dsv41-offload (GitHub): https://github.com/ProprietaryLegal/dsv41-offload
- Harness de medicion: https://huggingface.co/ProprietaryLegal/dsv41-window-harness
- Drafting muestreado: https://huggingface.co/ProprietaryLegal/dsv41-sampled-drafting
- Post de estado 2026-10-27: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- Registro de build: https://github.com/ProprietaryLegal/dsv41-offload/blob/production/reports/build/BUILD.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- exllamav3: https://github.com/turboderp-org/exllamav3
