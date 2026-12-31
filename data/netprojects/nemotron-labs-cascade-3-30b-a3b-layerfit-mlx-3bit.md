# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por netprojects para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-lm. El modelo original es un mixture-of-experts (MoE) de 30.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens.

La relevancia de esta build concreta reside en su receta de cuantizacion LayerFit v3: en lugar de redondear cada grupo de pesos de forma independiente, busca el rango de redondeo de cada grupo segun la importancia de cada entrada en texto de muestra. En las 23 capas de expertos (128 expertos por capa), cada experto se redondea con el texto que realmente se enruta hacia el. El resultado es un repositorio de 15,2 GB que segun el autor reduce la KL de 0,060 a 0,026 en las respuestas propias del modelo y de 0,130 a 0,083 en documentos frente al redondeo independiente del mismo tamano.

La build esta pensada para Macs de 24 GB de memoria unificada y funciona en la version estandar de mlx-lm sin necesidad de codigo remoto. La model card indica que el tool calling funciona correctamente y que el modelo mantiene el 95,2 % de coincidencia en el siguiente token sobre respuestas propias y el 88,9 % sobre documentos respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida Mamba + attention (tipo `nemotron_h`), con 23 capas de expertos y 128 expertos por capa |
| Parametros totales | 30B (segun la model card del modelo base; recuento no verificado) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | 3 bits en expertos; 8 bits en attention, Mamba, expertos compartidos, embeddings y capa de salida; BF16 en routers y normas. Receta LayerFit v3 documentada en `layerfit-recipe.json` |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | MLX + safetensors (requiere libreria `mlx` / `mlx-lm`) |

Otros datos del repositorio: tamano del repo 15,2 GB, 789 descargas y 1 like en el momento de la consulta, creado el 19 de diciembre de 2026 y actualizado el 30 de diciembre de 2026, con pipeline de `text-generation` y tag `custom_code`.

## Arquitectura y entrenamiento

El modelo base, Nemotron-Labs-Cascade-3-30B-A3B, es un transformer hibrido de tipo MoE que combina capas Mamba y capas de attention con un bloque de expertos por capa. Segun la model card, dispone de 23 capas de expertos, cada una con 128 expertos, y activa aproximadamente 3.000 millones de parametros por token. La etiqueta `nemotron_h` identifica la arquitectura hibrida de NVIDIA, que intercala estado recurrente (SSM) con attention para reducir el coste de atencion a contextos muy largos, lo que permite sostener la ventana de 1 millon de tokens declarada.

La model card de esta build no documenta detalles del entrenamiento del modelo base: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o reinforcement learning con verificadores. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o attention lineal. La informacion disponible se centra en el proceso de cuantizacion LayerFit v3: busqueda del rango de redondeo de cada grupo de pesos ponderando la importancia de las entradas en texto de muestra que mezcla respuestas del propio modelo, texto general, codigo y varios idiomas, incluyendo el set de calibracion de oMLX (Apache-2.0). Cada experto se redondea sobre el texto que le es enrutado y conserva el redondeo mas cercano al original sobre texto retenido para evaluacion. El script de la receta puede consultarse en el repositorio de LayerFit.

## Capacidades

- Generacion de texto conversacional y de proposito general en tareas de razonamiento, segun los tags del repositorio (`reasoning`, `conversational`, `text-generation`).
- Uso de herramientas y function calling: la model card indica que el tool calling funciona en esta build de 3 bits.
- Flujos agenticos y razonamiento en varios pasos, que es el uso principal declarado por NVIDIA para el modelo base.
- Programacion agentica: el modelo base fue disenado para generacion y edicion de codigo assistida por agentes.
- Contexto largo: 1 millon de tokens declarados para el modelo base, lo que permite tareas de repositorios completos o conversaciones multi-turno extensas, siempre que la memoria disponible lo permita.
- Capacidades multilingues: no hay lista oficial de idiomas; la receta de calibracion menciona "varios idiomas", pero no se especifica cuales.
- No hay evidencia en la informacion disponible de capacidades de vision, audio ni modos de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se integra en `mlx-lm` y expone tool calling, por lo que se puede conectar a herramientas de edicion de archivos y ejecucion de comandos en un flujo agentico de desarrollo sin salida a la nube.
- Atencion al cliente multi-turno de contexto extenso: la ventana de 1M tokens del modelo base permite mantener historiales de conversacion y documentacion de producto en el prompt, aunque en una Mac de 24 GB el contexto practico estara limitado por la memoria KV y de estado recurrente.
- Analisis de codigo en repositorios completos: con 1M de tokens declarados y 3B de parametros activos, cabe evaluar su uso para revisiones de codigo, resumenes de cambios y deteccion de inconsistencias en proyectos medianos.
- Pipelines de agentes con herramienta local: al ser un modelo MoE de 3B activos, la latencia por token es menor que en un modelo denso de 30B, lo que favorece bucles de razonamiento con varias llamadas a herramientas.
- Razonamiento y resolucion de problemas matematicos basicos: la build obtiene 47/50 en GSM8K (50 preguntas) segun la tabla del autor, lo que indica una calidad util para tareas escolares o de verificacion simple, sin garantizar precision en problemas mas dificiles.
- Prototipado y evaluacion en I+D: investigadores que quieran probar modelos MoE hibridos con contexto largo en entornos Apple pueden usar esta build como aproximacion barata al modelo original antes de escalar a GPU.
- Generacion asistida en entornos sin conexion: el paquete completo son 15,2 GB, por lo que es viable ejecutarlo en portatiles Apple fuera de red para tareas de redaccion tecnica, resumen y traduccion no critica.

## Benchmarks y rendimiento

La model card de esta build publica una tabla de fidelidad respecto al modelo original y una evaluacion reducida de GSM8K con 50 preguntas, comparando variantes LayerFit, builds "Plain" del mismo tamano y builds publicas de terceros. Los datos relevantes para esta build:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico en los tests |
|---|---|---|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 15,2 GB | 95,2 % | 88,9 % | 0,026 | 0,083 | 47/50 | 17,2 GB |
| Plain 3-bit mismo tamano | 15,2 GB | 92,7 % | 85,5 % | 0,060 | 0,130 | 45/50 | 17,2 GB |
| oQ3.5e (masaomi346) | 15,2 GB | 94,7 % | 88,7 % | 0,032 | 0,084 | no disponible | no disponible |
| LayerFit 4-bit | 18,9 GB | 96,7 % | 92,2 % | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit TCQ 2,5-bit | 11,4 GB | 94,1 % | 86,8 % | 0,036 | 0,114 | 47/50 | 13,5 GB |
| LayerFit 2-bit | 11,5 GB | 91,2 % | 81,9 % | 0,090 | 0,221 | 47/50 | 13,5 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completo, MT-Bench, etc.) en la informacion disponible, ni del modelo base ni de esta build. La evaluacion de GSM8K con 50 preguntas tiene una incertidumbre estadistica alta y no es comparable con la cifra publica de GSM8K completo.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB de RAM en Apple Silicon, segun la tabla de compilaciones del autor; el repo ocupa 15,2 GB y la memoria pico observada en los tests es de 17,2 GB.
- Compilaciones alternativas segun el Mac: 32 GB usa la build de 4 bits (18,9 GB), 48 GB la de 6 bits (26,2 GB) y 64 GB o mas la de 8 bits (33,6 GB). Para equipos de 18 GB hay builds de 2,5 y 2 bits.
- GPU dedicadas (A100, H100, RTX 4090): los pesos estan en formato MLX, por lo que no son directamente utilizables en CUDA. Para GPU NVIDIA hay una publicacion GGUF del mismo autor (`netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF`) para llama.cpp.
- Despliegue en Mac: `mlx-lm` en su version estandar, sin `--trust-remote-code` (solo las variantes TCQ requieren `--trust-remote-code`). Para linux/GPU: llama.cpp con GGUF, o vLLM/TGI si se dispusiera de una conversion en safetensors compatible, no incluida en este repositorio.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo ni de latencia en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Cascade 3 30B-A3B LayerFit MLX 3-bit) | 30B | ~3B | 1M | OpenMDW 1.1 | Repo HF de 15,2 GB, libreria mlx |
| Cascade 3 30B-A3B LayerFit MLX 4-bit | 30B | ~3B | 1M | OpenMDW 1.1 | Repo HF de 18,9 GB |
| Cascade 3 30B-A3B-oQ3.5e (masaomi346) | 30B | ~3B | 1M | no disponible en esta ficha | Repo HF de 15,2 GB |
| Cascade 3 30B-A3B original (NVIDIA) | 30B | ~3B | 1M | openmdw-1.1 | Repo HF de NVIDIA en formato original |

No se dispone en la informacion proporcionada de cifras de rendimiento del modelo base ni de otros modelos MoE de tamano similar para una comparacion numerica de benchmarks. La unica comparacion cuantitativa disponible es la tabla de fidelidad del autor incluida arriba, que compara variantes del mismo modelo base.

## Limitaciones y advertencias

- Cuantizacion agresiva de 3 bits en los expertos: la build mantiene el 88,9 % de coincidencia en el siguiente token sobre documentos, lo que implica una divergencia del 11,1 % respecto al original en ese dominio. Puede afectar tareas sensibles a la precision sintactica o aritmetica.
- Evaluacion limitada: los unicos datos publicados son 50 preguntas de GSM8K y metricas de fidelidad (KL y coincidencia de token); no hay MMLU, HumanEval ni evaluaciones con herramientas.
- Contexto de 1M tokens: la ventana declarada pertenece al modelo base; en una Mac de 24 GB el contexto practico estara muy por debajo de esa cifra por consumo de memoria.
- Idiomas no documentados: no hay lista oficial de idiomas soportados; el castellano no esta verificado.
- Riesgo de alucinacion: como cualquier LLM generativo sin datos de evaluacion exhaustiva, no se puede descartar, y la cuantizacion puede aumentar la tasa de errores en tareas de razonamiento.
- Licencia: OpenMDW 1.1 con `license: other`; las condiciones exactas estan en https://openmdw.ai/license/1-1/ y deben revisarse antes de uso comercial.
- Dependencia de plataforma: los pesos MLX solo son utilizables en Apple Silicon mediante mlx-lm; para GPU NVIDIA u otros entornos hay que usar la publicacion GGUF o convertir.
- `custom_code`: el repositorio incluye codigo remoto propio, por lo que conviene auditarlo antes de ejecutarlo en produccion, aunque la model card indica que la build funciona en mlx-lm estandar.
- Build no oficial de NVIDIA: el autor es netprojects, no el desarrollador del modelo base; para uso critico conviene validar contra el modelo original.
- Comportamiento en tool calling: la model card afirma que funciona, pero no se publican metricas de tasa de exito en llamadas a herramientas con este nivel de cuantizacion.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta LayerFit (codigo): https://github.com/internet-projects/layerfit
- Set de calibracion oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Builds hermanas: LayerFit 8-bit https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit, 6-bit https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit, 4-bit https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit, 2,5-bit https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit, TCQ 2,5-bit https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit, 2-bit https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit, TCQ 1,75-bit https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Publicacion GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Builds publicas de terceros citadas: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e, https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e, https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e, https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Indice de builds del autor: https://huggingface.co/netprojects
