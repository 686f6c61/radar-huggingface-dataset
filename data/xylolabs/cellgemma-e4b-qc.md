# Xylolabs/cellgemma-e4b-QC

## Resumen

cellgemma-e4b-QC es una distribucion cuantizada para NPU Qualcomm del modelo google/cellgemma-e4b, publicada por Xylolabs. Se trata de un paquete de binarios de contexto QNN (Qualcomm Neural Network) preparados para ejecutarse sobre el motor Hexagon HTP mediante onnxruntime-qnn, y no de un modelo nuevo: los pesos derivan del checkpoint base google/cellgemma-e4b (revision 6212145e0131) con licencia Apache 2.0.

CellGemma, el modelo original, es un modelo abierto de Google DeepMind construido sobre la arquitectura Gemma 4 E4B y ajustado para predecir respuestas celulares a perturbaciones en datos de secuenciacion de celula unica. No es conversacional: recibe un prompt con condiciones experimentales, una lista de genes expresados basalmente y una prediccion de desplazamiento medio, y devuelve una lista ordenada de genes diferencialmente expresados como residuo respecto a esa linea base.

La relevancia de esta variante concreta es de despliegue: permite ejecutar el modelo en hardware de bajo consumo (QCS6490 DragonWing con Hexagon HTP v68) con cuantizacion W4A16, cabecera LM en W8A16, embeddings INT8 mapeados en memoria y cache KV en UINT8, con una longitud de contexto de 1024 tokens. El repositorio ocupa 10.1 GB y se distribuye en seis shards repartidos en tres dominios de proteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer basado en Gemma 4 E4B, 42 capas (variante cuantizada para QNN) |
| Parametros totales | No disponible de forma explicita; la nomenclatura E4B del modelo base indica del orden de 4 000 millones de parametros efectivos |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 para pesos del decoder, W8A16 para la cabecera LM dividida, INT8 para embeddings por capa mapeados en host, UINT8 para la cache KV |
| Idiomas soportados | Ingles (en los metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (formato Qualcomm Hexagon), cargados via onnxruntime-qnn; no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

Este repositorio distribuye artefactos cuantizados, no un proceso de entrenamiento propio. La arquitectura subyacente corresponde a google/cellgemma-e4b: un modelo decoder-only de la familia Gemma 4 E4B cuya despues de 42 capas predicen genes diferencialmente expresados con un vocabulario extendido con simbolos de genes codificantes humanos. El modelo original fue preentrenado con datos de RNA-seq de celula unica no perturbados procedentes de scBaseCount, HCA y CellxGene en tareas como anotacion de tipo celular, y despues ajustado con diez conjuntos publicos de perturbaciones que cubren moleculas pequenas, perturbaciones CRISPR individuales y combinatorias, citoquinas y estudios clinicos.

La cuantizacion aplicada por Xylolabs mantiene los pesos del decoder en W4A16, la cabecera LM en W8A16, los embeddings por capa en INT8 con mapeo en memoria en el host y la cache KV en UINT8. El sistema original se plantea en dos etapas: Stage 1 (CellGemma) produce el ranking de genes residuales (`+GENE` regulado al alza, `-GENE` regulado a la baja) respecto a una linea base de desplazamiento medio; Stage 2 (ExpressionDecoder) son MLP ligeros especificos de dataset que convierten ese ranking junto con la expresion basal en vectores continuos de expresion post-perturbacion y log-fold change. Los decoders incluidos cubren tahoe, l1000, emeraldbay, sciplex, nadig/replogle, vcc, norman, parse, dong y tisch.

## Capacidades

- Generacion de texto restringida a la tarea de prediccion de respuesta celular a perturbaciones; el modelo es declarado explicitamente no conversacional.
- Prediccion de genes diferencialmente expresados regulados al alza y a la baja en formato de lista ordenada (`+GENE` / `-GENE`).
- Integracion con un pipeline de dos etapas junto a los ExpressionDecoder especificos de dataset para obtener LFC y expresion continua.
- Cobertura de perturbaciones de moleculas pequenas, CRISPR individual y combinatorio, citoquinas y estudios clinicos mediante un unico checkpoint de Stage 1 y decodificadores por dataset.
- Ejecucion en NPU Qualcomm Hexagon HTP via onnxruntime-qnn, con soporte de modo burst y Multi-PD (tres dominios de proteccion, seis shards).
- Soporte de procesamiento de prompt con prefill agrupado (AR=64) y decodificacion autoregresiva (AR=1).
- Sin soporte declarado de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Multilingue: no disponible; los metadatos solo declaran ingles.

## Casos de uso

- Evaluacion de pantallas de moleculas pequenas: el modelo recibe nombre de farmaco, SMILES y concentracion junto con la expresion basal de la celula y devuelve un ranking de genes residuales, util para priorizar hipotesis antes de validacion experimental en datasets tipo Tahoe, L1000, EmeraldBay o SciPlex.
- Analisis de perturbaciones CRISPR individuales y combinatorias: usando los decodificadores de Nadig/Replogle, VCC y Norman se pueden generar vectores de LFC post-perturbacion a partir de listas de genes basal y condiciones de la perturbacion, lo que permite comparar combinaciones geneticas sin ejecutar ensayos adicionales completos.
- Modelado de respuesta a citoquinas y datos clinicos: los decodificadores Parse, Dong y Tisch permiten exportar predicciones a espacio de expresion continua para escenarios inmunologicos y de estudios de cohorte.
- Anotacion y priorizacion en flujos de bioinformatica: el modelo base se preentreno con tareas de anotacion de tipo celular sobre datos scRNA-seq de scBaseCount, HCA y CellxGene, por lo que encaja como herramienta de apoyo en pipelines existentes de analisis de celula unica.
- Despliegue en laboratorio o campo con hardware de bajo consumo: los binarios QNN se ejecutan en QCS6490 DragonWing con 719 MB de RSS y 54.7 grados centigrados, lo que permite inferencia local en dispositivos embebidos sin GPU dedicada ni acceso a la nube.
- Prototipado rapido de modelos de respuesta a perturbaciones: la cuantizacion W4A16 y el formato QNN reducen la huella de 10.1 GB de repositorio a 3 076.2 MB de binarios de decodificacion, facilitando iteraciones sobre prompts de genes y comparativas de conjuntos.
- Evaluacion comparativa de enfoques de prediccion (residuo frente a expresion completa): al operar sobre los residuos respecto a una linea base de desplazamiento medio y combinarse con decodificadores MLP, sirve como banco de pruebas para medir calidad de las predicciones por dataset.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de inferencia, no de calidad predictiva. No se han publicado resultados de benchmarks de calidad (tipo MMLU, HumanEval o GSM8K) en la informacion disponible.

| Hardware | Precision | Binarios de decodificacion | Prefill (pp128) | Decode (tg32) | RSS / Temperatura |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing (Hexagon HTP v68, burst, ctx_len=1024, AR=64 prefill / AR=1 decode, 3-PD Multi-PD) | W4A16 + W8 head | 3 076.2 MB | 65.94 tok/s | 3.14 tok/s | 719 MB / 54.7 °C |

## Requisitos de hardware

- El paquete esta orientado a NPUs Qualcomm Hexagon con runtime onnxruntime-qnn; la medicion oficial se hizo en QCS6490 DragonWing con Hexagon HTP v68.
- Huella de binarios de decodificacion: 3 076.2 MB con cuantizacion W4A16 y cabecera W8A16; el repositorio completo ocupa 10.1 GB.
- Consumo de memoria en ejecucion: alrededor de 719 MB de RSS, con temperatura medida de 54.7 °C en la plataforma de referencia.
- Funcionamiento en GPU consumer (RTX 4090 y similares): no disponible; los artefactos son binarios QNN para Hexagon y no se describe una ruta de ejecucion en GPU NVIDIA o AMD.
- Opciones de despliegue: onnxruntime y onnxruntime-qnn (ruta documentada), con dependencias numpy, tokenizers menor que 1 y huggingface-hub. vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput medidos en la plataforma de referencia: 65.94 tokens por segundo en prefill con pp128 y 3.14 tokens por segundo en decodificacion con tg32.
- Punto de entrada de ejecucion: script run_gemma4_qcs6490.py incluido en el repositorio, llamado con --model-dir y --prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-QC | del orden de 4 000 millones (arquitectura E4B), cuantizado W4A16/W8 | 1024 tokens | Binarios QNN (Hexagon) | Apache 2.0 | onnxruntime-qnn en NPU Qualcomm | 65.94 tok/s prefill, 3.14 tok/s decode en QCS6490 |
| google/cellgemma-e4b | del orden de 4 000 millones (arquitectura E4B) | no disponible | safetensors (checkpoint original) | Apache 2.0 | Framework de inferencia estandar | No disponible |
| google/gemma-4-E4B | del orden de 4 000 millones (arquitectura E4B) | no disponible | no disponible | Apache 2.0 | Framework de inferencia estandar | No disponible |
| Otros modelos cuantizados para Hexagon de la misma categoria | No disponible | No disponible | Binarios QNN | No disponible | onnxruntime-qnn | No disponible |

## Limitaciones y advertencias

- Modelo no conversacional: disenado exclusivamente para prediccion de respuestas celulares a perturbaciones; no es adecuado para chat, generacion libre ni tareas generales de lenguaje.
- Idioma: los metadatos solo declaran ingles; el rendimiento en otros idiomas no esta documentado.
- Ventana de contexto limitada a 1024 tokens en esta distribucion cuantizada, lo que restringe la longitud de los prompts con listas de genes (top 1000 de expresion basal mas condiciones).
- Cuantizacion agresiva (W4A16 y embeddings INT8): puede degradar la calidad de prediccion frente al checkpoint original en float; no se han publicado evaluaciones de calidad comparativas.
- Limitacion de plataforma: los binarios son especificos de QNN y Hexagon, por lo que no son portables a otras arquitecturas de aceleracion.
- Riesgo de alucinacion en simbolos de genes o predicciones biologica no plausibles; se recomienda validacion experimental.
- Licencia Apache 2.0 heredada de google/cellgemma-e4b, con archivo NOTICE adicional; el uso comercial es posible dentro de los terminos de la licencia.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- No se han publicado resultados de benchmarks de calidad predictiva (por ejemplo, correlaciones con datos experimentales) en la informacion disponible.
- Dependencias fragiles en la ruta de ejecucion: requiere onnxruntime-qnn y una version de tokenizers menor que 1.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Xylolabs/cellgemma-e4b-QC
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Revision concreta del modelo base: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131
- Arquitectura base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/cellgemma-e4b-qc/
- Repositorio de benchmarks NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y referencias del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de lanzamiento de CellGemma: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentacion de CellGemma: https://gemma.ai/models/cellgemma/model-card/
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Apache 2.0 de Gemma: https://gemma.ai/resources/apache-2/
