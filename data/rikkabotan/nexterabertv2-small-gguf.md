# RikkaBotan/NexteraBERTv2-small-gguf

## Resumen

NexteraBERTv2-small-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-small, un encoder preentrenado con cabeza de masked language modeling (MLM) desarrollado por el investigador independiente japones RikkaBotan. El modelo base cuenta con 62.050.518 parametros y esta orientado a tareas de fill-mask en ingles, siguiendo la estela de la familia BERT pero con una arquitectura propia denominada NexteraBERTv2.

La relevancia de este repositorio radica en que ofrece el modelo en seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), reduciendo el tamano de 240,1 MiB en F32 hasta 44,4 MiB en Q4_K_M, con una perdida de precision medida y documentada. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

Un caveat importante es que estos GGUF usan el contenedor y los formatos de cuantizacion de ggml (los mismos que llama.cpp), pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (NexteraBERTv2), con cabeza MLM |
| Parametros totales | 62.050.518 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder preentrenado con cabeza de masked language modeling, etiquetado como `nexterabert_v2` y `encoder` en los metadatos del Hub. La arquitectura concreta (numero de capas, dimensiones de atencion, mecanismo de atencion) no esta detallada en la informacion disponible; solo se conoce el total de 62.050.518 parametros y que la cuantizacion se aplica unicamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings, mientras que las normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float de 32 bits.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la cuantizacion se genero con la herramienta NexteraBERTv2.cpp y que las filas de los tensores K-type deben ser multiplos de 256 pesos, aplicando la regla de llama.cpp de usar el tipo uniforme mas cercano para el resto de filas.

## Capacidades

- Relleno de mascaras (fill-mask): prediccion del token enmascarado en una secuencia de texto en ingles.
- Representaciones contextuales de texto derivadas del encoder, utiles como base para tareas downstream.
- Procesamiento en ingles exclusivamente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- El pipeline declarado en el Hub es `fill-mask`.

## Casos de uso

- Relleno de texto y autocompletado en ingles: dado un texto con un token enmascarado, el modelo predice la palabra mas probable; el ejemplo de la model card ("The capital of France is [MASK].") ilustra este uso.
- Extraccion de caracteristicas para clasificacion downstream: el encoder puede servir como backbone congelado o afinado para tareas de clasificacion de texto en ingles.
- Prototipado en entornos con recursos muy limitados: la version Q4_K_M ocupa 44,4 MiB, lo que permite ejecutar inferencia en CPU o en GPU consumer de gama baja para pruebas rapidas.
- Evaluacion de cuantizacion: los archivos permiten comparar el impacto de cada nivel de cuantizacion frente al modelo fp32 usando las metricas de acuerdo y coseno publicadas.
- Integracion en pipelines de NLP educativos o de investigacion: al ser un modelo pequeno con licencia MIT, es adecuado para experimentos docentes sobre masked language modeling.
- Validacion de la herramienta NexteraBERTv2.cpp: sirve como caso de prueba para verificar la carga y descompresion de pesos GGUF en PyTorch mediante `python/nexterabert_v2_gguf.py`.

## Benchmarks y rendimiento

La model card publica resultados de precision de la cuantizacion frente al modelo fp32, evaluados sobre 1370 ejemplos de validacion (posiciones enmascaradas) y ejecutando cada archivo descomprimido en el mismo modelo PyTorch. Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Archivo | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 41,90 | - | - |
| F32 | 41,90 | 99,93 | 1,0000 |
| F16 | 41,90 | 99,93 | 1,0000 |
| Q8_0 | 42,19 | 98,54 | 1,0000 |
| Q6_K | 41,82 | 95,99 | 0,9997 |
| Q5_K_M | 41,53 | 93,43 | 0,9993 |
| Q4_K_M | 41,39 | 87,52 | 0,9977 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SQuAD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 44,4 MiB (Q4_K_M) y 240,1 MiB (F32) solo para los pesos; el consumo real anadira el overhead de PyTorch y del proceso de descompresion.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada para este tamano; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: la carga se realiza con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime a PyTorch. No es compatible con vLLM, llama.cpp, llama-server, llama-embedding, Ollama ni TGI, ya que estas herramientas no reconocen la arquitectura NexteraBERTv2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-small-gguf | 62.050.518 | No disponible | MIT | GGUF | Encoder MLM en ingles; requiere NexteraBERTv2.cpp |
| BERT-base (referencia) | ~110M | 512 | Apache 2.0 | safetensors/PyTorch | Encoder MLM estandar, ampliamente soportado |
| DistilBERT-base (referencia) | ~66M | 512 | Apache 2.0 | safetensors/PyTorch | Encoder MLM destilado, tamano comparable |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento de NexteraBERTv2-small frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No es compatible con el ecosistema llama.cpp pese a usar formato GGUF: requiere la herramienta propietaria NexteraBERTv2.cpp para cargar los pesos.
- El modelo es un encoder MLM, no un generador de texto conversacional; su uso esta limitado a tareas de fill-mask y extraccion de representaciones.
- Riesgo de alucinacion en predicciones de tokens enmascarados, especialmente en contextos ambiguos o fuera de dominio.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 hasta el 87,52 %, lo que puede degradar tareas sensibles a la precision.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el modelo base y la herramienta de carga deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small
- Herramienta NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
