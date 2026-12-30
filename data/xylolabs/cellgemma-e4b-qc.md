# Xylolabs/cellgemma-e4b-QC

## Resumen

CellGemma E4B QC es una distribucion cuantizada del modelo google/cellgemma-e4b, publicada por Xylolabs el 20 de diciembre de 2026, orientada a la ejecucion en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El modelo base es un modelo de lenguaje decoder-only de Google DeepMind, derivado de la arquitectura Gemma 4 E4B, ajustado para predecir respuestas celulares a perturbaciones (pequenas moleculas, CRISPR, citoquinas) a partir de expresion genica basal y un desplazamiento medio global.

El repositorio de Xylolabs no contiene pesos estandar (safetensors ni GGUF): distribuye binarios de contexto QNN precompilados en seis fragmentos repartidos en tres dominios de proteccion, con pesos W4A16, cabeza LM separada en W8A16, embeddings mapeados en memoria como INT8 en el host y cache KV en UINT8 con 1024 tokens de contexto. El modelo ocupa 10,1 GB en el repositorio y esta pensado para hardware QCS6490 (DragonWing, Hexagon HTP v68).

Su relevancia es practica: permite ejecutar un modelo biologico especializado sobre NPU de bajo consumo sin recompilar para esa plataforma concreta, e incluye runners Python de controlador QNN con soporte multiconsolador (Multi-PD). Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (Gemma 4 E4B), 42 capas, etiqueta del autor: "perturbation decoder" |
| Parametros totales | No disponible explicito; la familia se denota E4B. El repo pesa 10,1 GB cuantizado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 en el cuerpo, W8A16 en la cabeza LM, embeddings INT8 mapeados en memoria, cache KV UINT8 |
| Idiomas soportados | Ingles (en). Modelo no conversacional orientado a genomas y simbolos de genes humanos |
| Licencia | Apache 2.0 (heredada de google/cellgemma-e4b) |
| Formato de pesos | Binarios de contexto QNN (onnxruntime-qnn); ficheros .onnx en el repositorio, sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base google/cellgemma-e4b es un modelo de lenguaje decoder-only de Google DeepMind construido sobre Gemma 4 E4B, con un vocabulario extendido con simbolos de genes humanos codificantes de proteinas. Fue preentrenado con datos de scRNA-seq no perturbados (scBaseCount, HCA y CellxGene) en tareas como anotacion de tipo celular, y ajustado despues en 10 conjuntos publicos de perturbaciones: moleculas pequenas (Tahoe, L1000, Emerald Bay, SciPlex), CRISPR simple y combinatorio (Nadig/Replogle, VCC, Norman), citoquinas y estudios clinicos (Parse, Dong, Tisch).

En lugar de predecir la respuesta completa, CellGemma predice el residuo respecto a una linea base de desplazamiento medio: el modelo recibe una instruccion, las condiciones experimentales, el orden de genes de expresion basal (top 1000 genes), la prediccion de desplazamiento medio global y el objetivo, y devuelve genes diferencialmente expresados en formato `+GENE` (sobreexpresado) y `-GENE` (reprimido). Un segundo componente, ExpressionDecoder, es una MLP ligera por conjunto de datos que convierte los genes ordenados y la expresion basal en vectores continuos de expresion y log-fold change. Los decoders se distribuyen por conjunto en `decoders/<dataset>/`.

Sobre el entrenamiento o la innovacion de la version cuantizada: la tarjeta no documenta datos de RLHF/DPO ni metodo de calibracion mas alla de la presion indicada. Si se documenta que los pesos no han cambiado en la actualizacion del 29 de diciembre de 2026; solo se reemplazaron `run_gemma4_qcs6490.py` y `qnn_multipd.py` para evitar cuelgues de la placa cuando la NPU rechaza un fichero de pesos.

## Capacidades

- Prediccion de respuesta celular a perturbaciones: genera listas ordenadas de genes diferencialmente expresados con signo (`+GENE`, `-GENE`).
- Procesamiento de expresion basal: toma el ranking de los 1000 genes mas expresados de una celula como contexto.
- Cobertura multi-dominio con un solo checkpoint: moleculas pequenas, CRISPR simple y combinatorio, citoquinas y estudios clinicos.
- Generacion de texto y tokenizacion gen-nativa: vocabulario extendido con simbolos de genes humanos.
- No es un modelo conversacional: no se documenta chat multi-turno ni modo de pensamiento.
- No se documenta tool calling, function calling, agentes ni vision.
- Multilingue: no (solo ingles).
- Decodificacion continua a nivel de expresion: via ExpressionDecoder especifico por conjunto de datos, no dentro del modelo.

## Casos de uso

- Seleccion de dianas en descubrimiento de farmacos: se introduce el perfil de expresion basal de una linea celular y el nombre/SMILES/concentracion de un compuesto, y el modelo devuelve los genes cuya expresion cambia especificamente; sirve para priorizar genes de respuesta frente a la media del conjunto.
- Cribado virtual de compuestos en SciPlex/Tahoe/L1000: con los decoders incluidos se obtienen vectores continuos de log-fold change para ordenar candidatos y compararlos con perfiles de referencia.
- Diseno de experimentos CRISPR combinatorios: el modelo cubre perturbaciones simples y combinatorias en Norman, Replogle/Nadig y VCC, permitiendo estimar efectos geneticos y detectar sinergias antes de la validacion humeda.
- Analisis de respuestas a citoquinas: los decoders Parse y Dong permiten estimar cambios de expresion tras estimulos de citoquinas y estudiar programas de activacion/supresion.
- Replicacion de estudios clinicos: el decoder Tisch cubre respuestas de estudios clinicos y permite contrastar predicciones con datos de pacientes.
- Integracion en sistemas de laboratorio automatizado: los binarios QNN para Hexagon HTP v68 y el runner multiconsolador permiten ejecutar inferencia local sobre un QCS6490 DragonWing (3,14 tok/s en decode) sin depender de servidores, con un consumo declarado de 719 MB de RSS y 54,7 C. Adecuado para estaciones de laboratorio autonomas.
- Validacion de pipelines bioinformaticos en remoto: con ctx_len=1024 y generacion determinista de rankings, sirve como oraculo de referencia para comparar nuevos metodos de prediccion de perturbaciones frente a un modelo publico y bajo Apache 2.0.

## Benchmarks y rendimiento

El repositorio incluido aporta datos de rendimiento de inferencia (no de calidad biologica):

| Hardware | Precision | Binarios de decode | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temperatura |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W4A16 + cabeza W8 | 3.076,2 MB | 65,94 tok/s | 3,14 tok/s | 719 MB / 54,7 C |

No se han publicado resultados de benchmarks de calidad (por ejemplo, metricas de prediccion de genes diferenciales o de reconstruccion de expresion) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no se indica procesador grafico. Segun el benchmark autor, el modelo usa alrededor de 719 MB de RSS durante la inferencia; el repositorio completo pesa 10,1 GB, aunque los binarios de decode ocupados para el perfil medido son 3.076,2 MB.
- Hardware objetivo: Qualcomm QCS6490 DragonWing con Hexagon HTP v68, mediante onnxruntime-qnn. No se documentan otras plataformas.
- GPU de escritorio: no se proporcionan requisitos ni pruebas en A100, H100 ni RTX 4090. El formato QNN no se carga directo en GPU convencionales.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` en Python; los scripts `run_gemma4_qcs6490.py` y `qnn_multipd.py` (multiconsolador, 3-PD Multi-PD con AR=64 en prefill y AR=1 en decode). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 65,94 tok/s en prefill (pp128) y 3,14 tok/s en decode (tg32) sobre QCS6490, con ctx_len=1024.
- Nota de estabilidad: desde el 29-12-2026 el runner termina con error si la NPU rechaza un fichero de pesos; la version anterior podia colgar la placa.

## Comparativa con modelos similares

No se han publicado comparativas del modelo cuantizado con alternativas. A nivel de modelo base, se puede situar frente al propio google/cellgemma-e4b:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-QC | No disponible (familia E4B) | 1024 | Binarios QNN (onnxruntime-qnn) | Apache 2.0 | Qualcomm Hexagon NPU (QCS6490) |
| google/cellgemma-e4b | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de otros modelos comparables en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no conversacional: no esta disenado para chat ni para instrucciones generales fuera de la tarea de prediccion de perturbaciones.
- Solo ingles y vocabulario centrado en simbolos de genes humanos codificantes de proteinas; no se documenta cobertura de genes no codificantes ni de otras especies.
- Contexto limitado a 1024 tokens, suficiente para el formato de prompt descrito (top 1000 genes y lista de desplazamiento), pero no para contextos largos.
- Riesgo de alucinacion: al generar rankings de genes en texto libre, el modelo puede producir simbolos inexistentes o fuera del vocabulario; la salida debe validarse contra la lista de genes conocidos.
- La prediccion es un residuo sobre un desplazamiento medio, por lo que la calidad depende de la linea base suministrada y del decoder de ExpressionDecoder correspondiente al conjunto; usar un decoder de otro conjunto de datos daria resultados incorrectos.
- Los decoders son especificos por conjunto de datos, no universal: el checkpoint unico solo cubre las predicciones de genes, no la expresion continua directamente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar NOTICE y conservar atribuciones.
- Proyecto comunitario e independiente: no esta afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated. No se ofrece soporte oficial de Qualcomm.
- Compatibilidad estricta: los binarios son para QCS6490 con HTP v68; en otro SoC o version de runtime QNN la ejecucion no esta garantizada.
- Documentacion de la version cuantizada muy escasa: sin safetensors ni GGUF, sin metodo de calibracion documentado y sin metricas de calidad.

## Enlaces

- [Ficha en Hugging Face: Xylolabs/cellgemma-e4b-QC](https://huggingface.co/Xylolabs/cellgemma-e4b-QC)
- [Modelo base: google/cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)
- [Revision del modelo base usada (6212145e0131)](https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/cellgemma-e4b-qc/)
- [Repositorio de benchmarks de NPU](https://github.com/XylolabsInc/npu-benchmarks)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [GitHub de Google Gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de CellGemma](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
- [Documentacion de CellGemma](https://gemma.ai/models/cellgemma/model-card/)
- [Pagina de Gemma de Google DeepMind](https://deepmind.google/models/gemma/)
- [Licencia Apache 2.0 de Gemma](https://gemma.ai/resources/apache-2/)
