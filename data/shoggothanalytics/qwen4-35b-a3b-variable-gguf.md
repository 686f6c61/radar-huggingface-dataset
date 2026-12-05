# ShoggothAnalytics/Qwen4-35B-A3B-variable-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). La ficha que nos ocupa, sin embargo, no es el modelo original sino una cuantizacion GGUF de precision variable publicada por ShoggothAnalytics bajo el identificador `Qwen4-35B-A3B-variable-GGUF`. El modelo base cuenta con 35.896.231.808 parametros totales, de los cuales se activan 8 expertos por token sobre un total de 256 expertos por capa, lo que lo situa en la categoria de modelos MoE de grano fino con un coste de inferencia muy inferior al de un denso equivalente.

La aportacion principal de esta publicacion es una estrategia de cuantizacion mixta que asigna bits de forma no uniforme: mantiene en BF16 los tensores de control criticos (mezcladores de hiperconexion `hc_*`, puertas de atencion lineal `ssm_beta_alpha` y la convolucion del PLE `ple_conv1d`), conserva el "esqueleto" del modelo (atencion, expertos compartidos y capa de salida) en Q6_K o Q8_0, y comprime agresivamente los 256 expertos por capa hasta Q2_K o incluso IQ1_M/IQ2_XXS. Ademas, separa la tabla de consulta n-grama `per_layer_token_embd` (41 GB en BF16) en un fichero GGUF independiente que llama.cpp mantiene en RAM del sistema, de modo que una misma tabla sirve para todos los backbones.

El resultado son ficheros de entre 10,8 GB y 22,1 GB que permiten ejecutar un MoE de 35B parametros en hardware de consumo, algo inviable con los pesos BF16 originales. La publicacion se marca explicitamente como "early release" (primeras pruebas el mismo dia del lanzamiento de Qwen 4) e incluye un informe de escaneo de seguridad byte a byte de todos los ficheros, con verificacion de plantilla de chat, ausencia de datos tras el bloque de pesos y comprobacion de NaN/Inf.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (SSM gates), hiperconexiones y tabla de embeddings n-grama por capa (PLE) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 8 expertos activos por token sobre 256 expertos por capa (parametros activos exactos no disponibles) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion de la model card (maximo nativo no disponible) |
| Tipos de cuantizacion | Q6_K + Q2_K (recomendada), Q6_K + IQ1_M/IQ2_XXS (experimental), Q8_0 + Q4_K (segura), Q8_0 e IQ4_NL para la tabla PLE; tensores de control en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero separado para la tabla PLE e imatrix propia |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de grano fino con 256 expertos por capa y 8 activos por token, combinada con mecanismos de atencion lineal (las puertas `ssm_beta_alpha` presentes en los tensores de control) y mezcladores de hiperconexion (`hc_*`). Incluye ademas una capa de borrador MTP (multi-token prediction) en la posicion 40, pensada para decodificacion especulativa, y una tabla de lookup n-grama por capa (`per_layer_token_embd`) de 41 GB en BF16 que actua como memoria asociativa y no como pesos densos convencionales.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, fases de RLHF/DPO): no disponible. La publicacion de ShoggothAnalytics se limita al proceso de cuantizacion: parte de los pesos BF16 oficiales de Qwen (commit `849378c8db0d4537b7c6731738147378729d8920`), calcula su propia importance matrix (`imatrix-qwen4-35b-a3b.gguf`, 0,39 GB) y aplica cuantizacion mixta con llama.cpp. La innovacion tecnica destacable es mantener en BF16 los tensores de control que `llama-quantize` estandar cuantizaria, citando el PR #33685 de llama.cpp que reporta una reduccion del 25-29 % en divergencia KL al preservarlos; tambien conserva `hc_attn_*` en BF16, que los GGUF oficiales dejan en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational` en el repo).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante la capa MTP (layer 40) incluida en los ficheros.
- Ejecucion con plantilla de chat Jinja (`--jinja`) identica a la oficial de Qwen.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: el fichero recomendado (Q6skel-Q2Kexperts, 13,7 GB, 3,06 bits/peso) permite servir un MoE de 35B parametros en una unica GPU de 16-24 GB, algo imposible con los pesos BF16 originales.
- Servicio de chat multi-turno con contexto de 32K: el ejemplo de la model card arranca `llama-server` con `-c 32768 --jinja`, adecuado para asistentes conversacionales con historial largo.
- Entornos con RAM limitada: usando la tabla PLE en IQ4_NL (11,5 GB) en lugar de Q8_0 (21,8 GB), el modelo completo cabe en maquinas de ~32 GB de RAM, segun indica el autor.
- Evaluacion comparativa de cuantizaciones: los tres backbones (Q2K, IQ1, Q4) con la misma tabla permiten medir el impacto de la precision de expertos sobre la calidad sin cambiar el resto de la pila.
- Investigacion sobre cuantizacion mixta: la publicacion documenta que tensores deben permanecer en BF16 (hiperconexiones, puertas SSM, conv PLE) y sirve como referencia reproducible para estudiar divergencia KL.
- Verificacion de cadena de suministro de modelos: el repo incluye `tools/check_gguf.py` y `tools/precheck_hub.py` para auditar ficheros GGUF antes de descargarlos, util en pipelines de seguridad de MLOps.
- Prototipado offline en portatiles con llama.cpp: al mantener la tabla PLE en RAM y no en VRAM, el consumo de GPU se reduce al backbone, facilitando pruebas locales sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las pruebas son "primeras pruebas rapidas" del dia del lanzamiento y que se esta realizando mas evaluacion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de divergencia KL medidas.

## Requisitos de hardware

- VRAM estimada: el backbone Q6skel-Q2Kexperts ocupa 13,7 GB y el Q6skel-IQ1experts 10,8 GB; el Q8skel-Q4experts sube a 22,1 GB. La tabla PLE no consume VRAM (llama.cpp la mantiene en RAM del sistema).
- RAM del sistema: 21,8 GB con la tabla PLE en Q8_0 o 11,5 GB con IQ4_NL; el autor recomienda IQ4_NL para maquinas de ~32 GB de RAM.
- GPU recomendadas: no se especifican modelos concretos; por capacidad de VRAM, los backbones de 10,8-13,7 GB caben en RTX 4080/4090 (16-24 GB) y los de 22,1 GB requieren RTX 4090 o GPUs profesionales tipo A100/H100.
- Cabe en GPU de consumo: si, al menos los ficheros Q2K e IQ1 en tarjetas de 16 GB o mas.
- Opciones de despliegue: llama.cpp v1.1.1 o superior (`llama-server` con `-ngl 99 -fa on --jinja` y el flag `--ple` para la tabla); otros motores no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35,9B (8/256 expertos activos) | no disponible | safetensors | Apache 2.0 | Requiere ~72 GB en BF16; referencia de calidad |
| Este GGUF (Q6skel-Q2Kexperts) | 35,9B (mismos activos) | 32.768 en ejemplo | GGUF, 13,7 GB | Apache 2.0 | 3,06 bits/peso, control en BF16 |
| Este GGUF (Q8skel-Q4experts) | 35,9B (mismos activos) | 32.768 en ejemplo | GGUF, 22,1 GB | Apache 2.0 | 4,91 bits/peso, opcion conservadora |
| GGUF oficiales de Qwen (mencionados) | 35,9B | no disponible | GGUF | Apache 2.0 | Dejan `hc_attn_*` en Q8_0 y cuantizan tensores de control |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion marcada como "early release": las pruebas son del mismo dia del lanzamiento de Qwen 4 y el autor anuncia mas evaluacion pendiente.
- Los ficheros IQ1 (10,8 GB, 2,41 bits/peso) son experimentales y su degradacion de calidad no esta cuantificada.
- El modelo base Qwen4-35B-A3B no documenta en esta ficha su composicion de entrenamiento, sesgos conocidos ni tasas de alucinacion: no disponible.
- Idiomas soportados no declarados; el rendimiento fuera de los idiomas del modelo base es desconocido.
- La tabla PLE en IQ4_NL introduce una perdida adicional respecto a Q8_0; el autor afirma que la diferencia es pequena pero remite a una tabla de drift no incluida en el extracto.
- Requiere llama.cpp v1.1.1 o superior y el flag `--ple`; versiones anteriores no cargaran la tabla separada.
- El escaneo de seguridad cubre los ficheros publicados, pero el autor advierte de que se han encontrado programas ocultos en otros modelos del hub: conviene verificar los SHA-256 y usar la plantilla de chat oficial con `--chat-template-file`.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben confirmarse en el repositorio de Qwen.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ShoggothAnalytics/Qwen4-35B-A3B-variable-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base citado: `849378c8db0d4537b7c6731738147378729d8920`
- PR de llama.cpp citado (#33685, tensores de control en BF16): no disponible como URL en la informacion proporcionada
- Herramientas de verificacion mencionadas (`tools/check_gguf.py`, `tools/precheck_hub.py`): incluidas en el repositorio, sin URL independiente disponible
