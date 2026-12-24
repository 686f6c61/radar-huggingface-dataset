# Xylolabs/cellgemma-e4b-QC

## Resumen

CellGemma-e4b-QC es la version cuantizada y empaquetada para NPU de Qualcomm Hexagon del modelo google/cellgemma-e4b, un modelo de lenguaje de solo decodificador derivado de Gemma 4 E4B y ajustado por Google DeepMind para predecir respuestas celulares frente a perturbaciones (farmacos, CRISPR, citoquinas). El paquete lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm, y su proposito es ejecutar el modelo sobre el acelerador Hexagon HTP v68 mediante ONNX Runtime con el proveedor QNN.

El artefacto no contiene pesos en safetensors ni GGUF, sino binarios de contexto QNN precompilados para la NPU: un decodificador de 42 capas con pesos W4A16, cabeza LM dividida en W8A16, embeddings por capa en INT8 mapeados en memoria del host y cache KV en UINT8, con longitud de contexto fijada en 1024 tokens y repartida en 6 shards sobre 3 dominios de proteccion.

Su relevancia es acotada pero concreta: demuestra que un modelo especializado en biologia computacional de ~4.000 millones de parametros efectivos puede ejecutarse en un SoC de gama media como el QCS6490 con 719 MB de RSS y 3,14 tok/s en decodificacion, lo que abre la puerta a inferencia local de prediccion de respuestas genicas sin GPU dedicada. La licencia Apache 2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo decodificador (Gemma 4 E4B), 42 capas, con decodificador de perturbaciones |
| Parametros totales | no disponible (el nombre indica E4B, parametros efectivos de ~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len fijado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 en el cuerpo del modelo, W8A16 en la cabeza LM dividida, embeddings INT8 mapeados en host, cache KV UINT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); 6 shards en 3 dominios de proteccion; repositorio de 10,1 GB |

## Arquitectura y entrenamiento

CellGemma parte de la arquitectura Gemma 4 E4B, un transformer de solo decodificador de 42 capas. Sobre esa base, Google DeepMind amplia el tokenizador con 20.000 simbolos de genes codificantes de proteinas humanos, de modo que cada gen se codifica como un unico token en lugar de fragmentarse en subpalabras. El modelo se preentreno con datos de RNA-seq unicelular no perturbado procedentes de scBaseCount, HCA y CellxGene en tareas como anotacion de tipo celular, y despues se ajusto sobre 10 conjuntos publicos de perturbacion que cubren moleculas pequenas, CRISPR simple y combinatorio, citoquinas y estudios clinicos.

El diseno operativo es de dos etapas. La etapa 1 (CellGemma) predice una lista ordenada de genes diferencialmente expresados en forma de residuo respecto a una linea base de desplazamiento medio (`+GENE` para sobreexpresados, `-GENE` para infraexpresados), de forma que el modelo solo aprende las respuestas especificas de cada perturbacion y no las compartidas. La etapa 2 la forman decodificadores MLP especificos por conjunto de datos (`decoders/<dataset>/`) que convierten esa lista ordenada y la expresion basal en vectores continuos de expresion post-perturbacion y log-fold change. La cuantizacion aplicada por Xylolabs preserva ese esquema: el cuerpo en W4A16, la cabeza LM dividida en W8A16 y los embeddings en INT8 alojados en memoria del host, con la cache KV en UINT8 para reducir la huella en la NPU.

## Capacidades

- Generacion de texto no conversacional orientada a prediccion: el modelo no es un chatbot, sino un predictor de genes diferencialmente expresados.
- Prediccion de respuestas celulares a perturbaciones: moleculas pequenas (con nombre, SMILES y concentracion), CRISPR de un gen o combinatorio, citoquinas y condiciones clinicas.
- Representacion nativa de genes: vocabulario extendido con 20.000 simbolos de genes humanos, un token por gen.
- Salida estructurada por ranking: listas de genes con signo (`+GENE` / `-GENE`) consumibles por los decodificadores de expresion.
- Ecosistema de decodificadores incluido: `tahoe`, `l1000`, `emeraldbay` y `sciplex` para moleculas pequenas; `nadig/replogle`, `vcc` y `norman` para CRISPR; `parse`, `dong` y `tisch` para citoquinas y clinica.
- Ejecucion sobre acelerador: inferencia en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No dispone de soporte documentado de tool calling, modo agente, razonamiento multi-paso, vision, audio ni capacidades multilingues (solo ingles).

## Casos de uso

- Cribado virtual de farmacos: dado un compuesto descrito por nombre, SMILES y concentracion, el modelo genera el ranking de genes residuales y el decodificador correspondiente (por ejemplo `l1000` o `tahoe`) lo convierte en un vector de log-fold change, lo que permite priorizar compuestos antes de un ensayo de laboratorio.
- Priorizacion de dianas en perturbaciones CRISPR: para un knockout simple o combinatorio, el modelo predice la firma transcripcional esperada y permite descartar combinaciones con efecto nulo o redundante.
- Analisis de estudios de citoquinas y datos clinicos: los decodificadores `parse`, `dong` y `tisch` traducen la salida del modelo a expresion continua, util para comparar condiciones de tratamiento sobre tipos celulares concretos.
- Anotacion asistida y control de calidad: con una lista basal de los 1.000 genes mas expresados como contexto, el modelo sirve para verificar si una firma observada es coherente con la perturbacion declarada en metadatos.
- Inferencia en el borde para laboratorios: al ejecutarse en un QCS6490 con 719 MB de RSS y 54,7 grados, puede desplegarse en un dispositivo de sobremesa junto al instrumento de secuenciacion para prefiltrar resultados sin enviar datos a la nube.
- Educacion e investigacion reproducible: el paquete permite reproducir el pipeline completo (etapa 1 y etapa 2) con un script (`run_gemma4_qcs6490.py`) y cuantizacion fija, lo que facilita comparativas entre datasets.
- Integracion en pipelines bioinformaticos: la salida en formato `+GENE`/`-GENE` es texto plano facil de parsear, y su contexto de 1024 tokens es suficiente para el prompt tipico compuesto por preambulo, condiciones experimentales, `Source:` y `Mean Global prediction:`.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al propio paquete cuantizado sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`, `AR=64` en prefill y `AR=1` en decode, configuracion 3-PD Multi-PD). No hay resultados de MMLU, HumanEval, GSM8K ni de evaluacion biologica en la informacion disponible.

| Hardware | Precision | Binarios de decode | Prefill (pp128) | Decode (tg32) | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + cabeza W8 | 3.076,2 MB | 65,94 tok/s | 3,14 tok/s | 719 MB / 54,7 °C |

## Requisitos de hardware

- Acelerador objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); los binarios son especificos de esa generacion de HTP.
- Huella de memoria: 3.076,2 MB de binarios de decode y 719 MB de RSS en ejecucion segun la medicion publicada.
- Almacenamiento: repositorio de 10,1 GB, descargable con `hf download`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el paquete contiene binarios de contexto QNN para NPU, no pesos portables para CUDA.
- Opciones de despliegue: `onnxruntime` junto con `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`; el script incluido es `run_gemma4_qcs6490.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 65,94 tok/s en prefill para pp128 y 3,14 tok/s en decodificacion para tg32 en el hardware citado.
- Consumo termico: 54,7 °C medidos durante la prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-QC | ~4B efectivos (E4B), 42 capas | 1024 | Binarios QNN para Hexagon NPU | 65,94 tok/s prefill, 3,14 tok/s decode en QCS6490 | Apache 2.0 |
| google/cellgemma-e4b | ~4B efectivos (E4B) | no disponible en la informacion proporcionada | Pesos del modelo base en Hugging Face | no disponible | Apache 2.0 |
| Alternativas de la misma categoria (modelos de prediccion de respuesta a perturbaciones) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con otros modelos de biologia computacional no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base, del que este paquete es una cuantizacion con relacion `quantized`.

## Limitaciones y advertencias

- El modelo es no conversacional: no debe usarse como asistente general ni para generacion de texto libre.
- Solo soporta ingles; no se documenta ningun otro idioma.
- La longitud de contexto esta fijada en 1024 tokens en los binarios QNN, lo que limita el numero de genes y condiciones que caben en el prompt.
- Los binarios estan compilados para Hexagon HTP v68 (QCS6490); no son portables a otras NPU ni a GPU sin reconversion.
- La prediccion se emite como residuo sobre un baseline de desplazamiento medio: los decodificadores y el baseline forman parte del pipeline y su omision invalida la salida continua.
- La salida de etapa 1 es un ranking de simbolos geneticos; errores de simbolo o genes fuera del vocabulario de 20.000 genes pueden producir predicciones sin sentido biologico.
- Riesgo de alucinacion sobre condiciones experimentales no representadas en los 10 conjuntos de ajuste; el modelo extrapola a partir de datos publicos, no de validacion experimental nueva.
- Licencia Apache 2.0, permisiva para uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria publica del paquete.
- El estado del paquete es reciente (creado el 20 de diciembre de 2026 y actualizado el 22 de diciembre de 2026), por lo que la API y los scripts pueden cambiar.

## Enlaces

- Paquete cuantizado: https://huggingface.co/Xylolabs/cellgemma-e4b-QC
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Revision del modelo base referenciada: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/cellgemma-e4b-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Google Gemma en GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentacion del modelo: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0: https://gemma.ai/resources/apache-2/
