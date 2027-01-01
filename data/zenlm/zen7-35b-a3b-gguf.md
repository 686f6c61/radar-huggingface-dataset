# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 Base 35B-A3B · GGUF es la distribucion cuantizada en formato GGUF del modelo Zen 7 Base 35B-A3B, un modelo de lenguaje de arquitectura MoE hibrida desarrollado por Zen LM junto con Hanzo AI y la Zoo Labs Foundation. El paquete ofrece cinco cuantizaciones del modelo de lenguaje (Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0) mas una tabla de embeddings separada (PLE-Q8_0) y una matriz auxiliar de pesos de recurrencia, disenado para ejecutarse en runtimes GGUF como llama.cpp, hanzo-engine u Ollama. La ficha del Hub declara 20.480.458.752 parametros en los pesos completos y un repositorio de aproximadamente 263,5 GB, aunque la model card cifra el conjunto real de los 7 ficheros en 142.904.800.475 bytes.

El modelo resuelve el acceso a una arquitectura de mezcla de expertos de 40 capas con 8 expertos enrutados por token sobre 256, una ventana declarada de 1.048.576 posiciones y una capa PLE (embedding separado) ubicada en la capa 2 del configuracion. Es relevante ahora porque los pesos se publican bajo licencia Apache-2.0 con soporte multilingue (ingles, chino y otros idiomas), lo que permite evaluar e integrar un MoE de gran contexto en infraestructura propia sin restricciones comerciales adicionales, aunque el propio autor advierte de que no acompana informe de benchmarks.

La informacion publica disponible es limitada: no hay resultados de evaluacion, no se especifica el tamano exacto de los parametros activos y la certificacion de formato emparejado figura como no verificada. Esta ficha recoge solo lo que consta en la model card y en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 capas, 8 expertos enrutados por token de 256, mas capa PLE (embedding separado) y pesos de recurrencia (`zen7_loop_weights.safetensors`) |
| Parametros totales | 20.480.458.752 (metadatos del Hub para los pesos completos); el nombre comercial indica 35B-A3B, la cifra de parametros activos no esta confirmada en la documentacion |
| Parametros activos | No disponible (el nombre "35B-A3B" sugiere ~3B activos, sin cifra oficial en la model card) |
| Longitud de contexto | 1.048.576 posiciones (configuracion); la model card advierte de que el limite posicional no garantiza calidad de recuperacion a esa longitud |
| Tipos de cuantizacion | GGUF Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0; tabla de embeddings PLE-Q8_0 | PLE-Q8_0 y matriz de pesos de recurrencia en safetensors |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo cuantizado) y safetensors (pesos auxiliares de recurrencia) |

Tamano de los ficheros de la cuantizacion:

| Fichero | Rol | Bytes |
|---|---|---:|
| `Zen7-35B-A3B-PLE-Q8_0.gguf` | Tabla de embeddings | 21.760.490.368 |
| `Zen7-35B-A3B-Q2_K.gguf` | Modelo de lenguaje | 13.640.878.720 |
| `Zen7-35B-A3B-Q3_K_M.gguf` | Modelo de lenguaje | 17.550.782.592 |
| `Zen7-35B-A3B-Q4_K_M.gguf` | Modelo de lenguaje | 22.111.139.456 |
| `Zen7-35B-A3B-Q6_K.gguf` | Modelo de lenguaje | 29.597.731.712 |
| `Zen7-35B-A3B-Q8_0.gguf` | Modelo de lenguaje | 38.219.227.840 |
| `extras/zen7_loop_weights.safetensors` | Pesos de recurrencia | 24.549.787 |

Total del repositorio segun la model card: 142.904.800.475 bytes en 7 ficheros.

## Arquitectura y entrenamiento

La configuracion publicada (`config.json`) describe una arquitectura hibrida de mezcla de expertos (MoE) con 40 capas, 8 expertos enrutados por token seleccionados de un total de 256, una capa de embedding separada identificada como `ple_layer_ids = [2]` y un limite de 1.048.576 posiciones. El paquete GGUF incluye una matriz de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes) y una tabla de embeddings separada que la model card denomina PLE, lo que indica un esquema de embedding desacoplado del bloque de lenguaje y un mecanismo de recurrencia o "loop" adicional al transformer estandar.

En los ficheros GGUF, el campo `ple.layers` contiene `[1]` y los seis tensores adaptadores PLE se ubican bajo `blk.1`; el autor advierte de que hay que comprobar la numeracion de capas del runtime antes de usar la tabla separada, ya que la configuracion JSON referencia la capa 2. No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion posteriores. El autor remite a un modelo distinto, Zen 7 Mini, para la variante de precision mixta con expertos ternarios, lo que sugiere que este paquete usa expertos en precision estandar en las cuantizaciones GGUF.

## Capacidades

- Generacion de texto en modo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento de multiples pasos no confirmado en documentacion: la model card no detalla capacidades de agente ni de tool calling.
- Multilenguaje: soporte declarado de ingles, chino y otros idiomas.
- Contexto largo nominal de 1.048.576 posiciones, con la advertencia expresa del autor de que el limite posicional no garantiza calidad de recuperacion en toda esa ventana.
- Compatibilidad con `endpoints_compatible` segun las etiquetas del Hub.
- Pesos de recurrencia auxiliares (`zen7_loop_weights.safetensors`) para el mecanismo de bucle del modelo.
- No se documentan capacidades de vision, audio, generacion de codigo especifica ni matemáticas avanzadas.

## Casos de uso

- Procesamiento de documentos largos en local: la ventana declarada de 1.048.576 posiciones permite cargar corpus extensos (expedientes, contratos, manuales tecnicos), aunque conviene validar experimentalmente la calidad de recuperacion en distancias superiores a unas decenas de miles de tokens antes de confiar en ese limite.
- Asistentes conversacionales multilingues en pmara propia: la licencia Apache-2.0 permite desplegar el modelo en instalaciones cerradas y ofrecer atencion al cliente en ingles y chino sin coste de licencia, con la cuantizacion Q4_K_M como equilibrio de tamano.
- Evaluacion interna de arquitecturas MoE hibridas: el paquete expone pesos de recurrencia y tabla PLE separada, util para grupos de investigacion que quieran estudiar el comportamiento del enrutado de 8 de 256 expertos o del mecanismo de bucle con pesos propios.
- Entornos sin GPU de gama alta: las cuantizaciones Q2_K (13,6 GB) y Q3_K_M (17,6 GB) permiten ejecutar el modelo con llama.cpp en equipos de 32 a 64 GB de RAM o en GPUs de consumo de 24 GB, priorizando memoria sobre fidelidad.
- Generacion de texto en pipelines batch: mediante hanzo-engine o llama.cpp en servidor, el modelo puede generar resumenes, clasificaciones o reescrituras sobre lotes documentales con la cuantizacion Q6_K o Q8_0 cuando la precision importa.
- Experimentacion academica reproducible: la model card proporciona `SHA256SUMS` y un procedimiento `hf download` con `--revision` para fijar snapshots, lo que facilita citar resultados de investigadores que reproducen la misma cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente: "No benchmark report for this package accompanies the weights".

## Requisitos de hardware

Estimaciones derivadas de los tamanos de fichero que constan en la model card, sin datos empiricos publicados por el autor:

- VRAM para inferencia segun cuantizacion:
  - Q2_K: 13,6 GB de pesos; sumando la tabla PLE-Q8_0 (21,8 GB) el conjunto completo ronda los 35,4 GB. Si la tabla PLE se carga en memoria, no cabe en una GPU de 24 GB.
  - Q3_K_M: 17,6 GB + tabla PLE (21,8 GB) ≈ 39,4 GB.
  - Q4_K_M: 22,1 GB + tabla PLE ≈ 43,9 GB.
  - Q6_K: 29,6 GB + tabla PLE ≈ 51,4 GB.
  - Q8_0: 38,2 GB + tabla PLE ≈ 60,0 GB.
  - Los pesos de recurrencia (24,5 MB) son irrelevantes en memoria.
- GPUs recomendadas: H100 80 GB o A100 80 GB para las cuantizaciones Q6_K y Q8_0 con tabla PLE; A100 40 GB o A6000 48 GB para Q4_K_M; RTX 4090 24 GB solo si la tabla PLE se ubica en RAM o en disco mapeado, con penalizacion de latencia.
- Equipos de consumo: con Q2_K o Q3_K_M y la tabla PLE en memoria del sistema, es viable en equipos con 64 GB de RAM y GPU de 16-24 GB; sin GPU, solo en CPU con tiempos de generacion elevados.
- Opciones de despliegue: llama.cpp y hanzo-engine (etiqueta `hanzo-engine`), Ollama combinando modelo y tabla PLE, y en el formato original no cuantizado vLLM o TGI sobre safetensors (no incluidos en este repositorio). El autor senala que hay que verificar la numeracion de capas (`ple.layers`) en el runtime elegido.
- Latencia y throughput: no disponible. No se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de variantes equivalentes con informacion verificable en la documentacion proporcionada. La propia model card menciona Zen 7 Mini como hermano con expertos ternarios en precision mixta, pero no aporta parametros, contexto ni licencia de ese modelo. Cualquier comparacion cuantitativa con otros MoE publicos seria especulativa, por lo que se indica como no disponible.

| Modelo | Parametros | Contexto | Benchmark | Licencia |
|---|---|---|---|---|
| Zen 7 Base 35B-A3B GGUF | 20.480.458.752 (metadatos) | 1.048.576 | No disponible | Apache-2.0 |
| Zen 7 Mini 35B-A3B GGUF | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia de benchmarks oficiales: no hay resultados publicados que permitan estimar calidad real en tareas de razonamiento, codigo o matematicas.
- Advertencia del autor sobre el contexto: 1.048.576 posiciones es el limite posicional, no una garantia de recuperacion de informacion a esa distancia; conviene verificar con tareas de retrieval de aguja en pajar.
- Tabla PLE separada: el modelo requiere cargar dos ficheros y ajustar la numeracion de capas (`ple.layers = [1]` en GGUF frente a `ple_layer_ids = [2]` en JSON). Una configuracion incorrecta del runtime degrada o invalida la inferencia.
- Certificacion de formato emparejado no verificada, segun la propia model card.
- Riesgo de alucinacion: no se documenta mitigacion ni dataset de alineacion (sin mencion a RLHF o DPO).
- Sesgos: no hay informacion disponible sobre composicion del dataset de entrenamiento, filtraje ni evaluaciones de sesgo.
- Idiomas: el soporte declarado es ingles, chino y multilingue, sin lista exhaustiva ni garantia de calidad en idiomas distintos de los dos principales.
- Licencia Apache-2.0: permisiva para uso comercial, con obligacion de incluir avisos de copyright y la licencia, y de hacer constar cambios; revisar `NOTICE` del repositorio para atribuciones.
- Tamano del repositorio: 263,5 GB en el Hub y 142,9 GB de ficheros efectivos; descarga y verificacion requieren espacio en disco y tiempo considerables.
- Origen del modelo: si el autor escribe 20.480.458.752 parametros en los metadatos pero el nombre comercial indica 35B-A3B, conviene confirmar el dato en el modelo base antes de dimensionar infraestructura.
- No se documenta soporte de tool calling, agentes ni thinking mode, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 Mini 35B-A3B GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Configuracion: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/blob/main/config.json
- Sumas de verificacion: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/NOTICE
- Web del proyecto: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
