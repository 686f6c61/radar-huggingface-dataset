# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de aproximadamente 3.130 millones de parametros desarrollado originalmente por KRAFTON. La version publicada por Xylolabs aplica una tecnica de "abliteration" (eliminacion de la direccion de rechazo) sobre los pesos originales y los empaqueta en ocho niveles de cuantizacion para su uso con llama.cpp. El resultado es un modelo conversacional sin los filtros de rechazo tipicos, orientado a generacion de texto en coreano e ingles.

El modelo base Raon-1-nano emplea una arquitectura transformer con un bloque MTP (multi-token prediction) que, segun la model card, se elimina en estas versiones cuantizadas. La ventana de contexto que el autor documenta para los ficheros es de hasta 256K tokens con KV cache en f16, lo que resulta notable para un modelo de este tamano. La edicion de pesos consiste en una unica direccion extraida en la capa 16 (con el canal 746 anulado) que se proyecta fuera de las proyecciones de salida de atencion, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22, afectando a 51 tensores; el embedding, la cabeza de salida y el bloque MTP permanecen intactos.

Su relevancia actual radica en que ofrece un modelo pequeno, con licencia Apache 2.0 y multiples niveles de cuantizacion (desde 1,58 GB hasta 3,39 GB), pensado para ejecutarse en GPUs de consumo y en hardware con memoria unificada. La contrapartida es que requiere un fork especifico de llama.cpp (krafton-ai/llama.cpp, rama raon-1-nano) y que la compilacion solo-CPU falla con una asercion al cargar estos ficheros, por lo que es necesario compilar con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Raon-1-nano, con bloque MTP eliminado en esta version) |
| Parametros totales | 3.130.811.440 (dato de safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens con KV cache en f16 (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-nano es un transformer de unos 3.130 millones de parametros. La model card de esta distribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, que no se incluye en la informacion disponible. Lo que si se documenta es la presencia de un bloque MTP (multi-token prediction) en el modelo original, que en estas versiones GGUF se elimina explicitamente.

La innovacion tecnica de esta publicacion es el proceso de abliteration: se toma una unica direccion de rechazo en la capa 16, con el canal 746 anulado, y se proyecta fuera de 51 tensores correspondientes a las proyecciones de salida de atencion, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22. El embedding, la cabeza de salida y el bloque MTP no se modifican. Las cuantizaciones se generaron con una importance matrix (imatrix) propia, publicada como fichero independiente de 5,49 MB.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y respuesta a instrucciones (el autor evalua con thinking desactivado en sus pruebas de precision).
- Generacion de codigo y matematicas: capacidad esperable por herencia del modelo base, aunque no se documentan resultados especificos en la informacion disponible.
- Modo "sin rechazo": el proceso de abliteration elimina la direccion de rechazo, de modo que el modelo no declina peticiones que el modelo base rechazaria (el autor reporta tasas de rechazo del 0,0 % al 0,5 % en HarmBench y Alpaca).
- Soporte de contexto largo: hasta 256K tokens con KV cache en f16 segun la tabla de hardware.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con infraestructura de inferencia tipo API.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con el fichero Q4_K_M (2,08 GB) el modelo cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB, dejando espacio para el KV cache y permitiendo contextos muy largos en una sola tarjeta.
- Prototipado rapido de asistentes conversacionales: el formato GGUF y el servidor llama-server permiten levantar un endpoint compatible con la API de OpenAI en minutos, util para validar flujos conversacionales antes de invertir en modelos mayores.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con metricas de rechazo publicadas (HarmBench y Alpaca), sirve para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento sin degradar la perplejidad (KL frente al BF16 original documentada por cuantizacion).
- Generacion de texto en coreano: es uno de los pocos modelos pequenos con soporte nativo de coreano e ingles, adecuado para tareas de redaccion, resumen o traduccion en ese par de idiomas.
- Procesamiento de documentos largos: con 256K tokens de contexto y un modelo de 3,4 GB en Q8_0, se pueden analizar contratos, informes o transcripciones extensas en hardware de una sola GPU.
- Entornos con memoria unificada: la tabla del autor contempla Mac Studio M5 Max/Ultra y DGX Spark, lo que permite ejecutar el modelo en estaciones de trabajo Apple Silicon o en dispositivos compactos sin GPU dedicada.
- Fine-tuning e investigacion de cuantizacion: la publicacion incluye imatrix y graficas de KL/top-1 por nivel, lo que la convierte en una referencia util para estudiar el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (KL y top-1 frente a los pesos BF16 originales) sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de tasas de rechazo en HarmBench (200 prompts) y Alpaca (100 prompts) con thinking desactivado.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Chequeo 7 preguntas | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64 % | 0,016018 | 94,20 % | 0,008005 | 95,47 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05 % | 0,026456 | 92,39 % | 0,014428 | 93,10 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59 % | 0,044721 | 90,45 % | 0,025741 | 90,43 % | 5/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93 % | 0,048429 | 89,55 % | 0,028722 | 90,53 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84 % | 0,059420 | 88,57 % | 0,037189 | 88,86 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96 % | 0,125945 | 84,28 % | 0,082767 | 84,16 % | 6/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q2_K | 1,58 GB | 0,287412 | 73,49 % | 0,363602 | 72,75 % | 0,269059 | 72,06 % | 6/7 (BF16: 6/7) | 3,0 % | 0,0 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona una seccion de "capability vs base" pendiente de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,58 GB (Q2_K) y 3,39 GB (Q8_0) para los pesos; el KV cache en f16 para 256K tokens requiere memoria adicional considerable.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB) o RTX 5090 (32 GB) con Q8_0 y contexto de 256K; RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4-8 GB de VRAM para los pesos; el limite practico lo marca el contexto que se quiera usar.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) aparecen soportados en la tabla del autor.
- Opciones de despliegue: llama.cpp mediante el fork krafton-ai/llama.cpp (rama raon-1-nano, commit b6626358828007d0140d42399705b73bb7a6444b o posterior), compilado con CUDA; se usa llama-server con `--jinja -ngl 99 -c 32768`. La compilacion solo-CPU falla con una asercion al cargar estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible solo permite comparar entre los propios niveles de cuantizacion y con el modelo base BF16. No se aportan datos de modelos alternativos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored (Q8_0) | 3,13 B | 256K (f16 KV) | Apache 2.0 | GGUF, requiere fork de llama.cpp | Version abliterated, sin MTP |
| Raon-1-nano (BF16, base) | 3,13 B | no disponible | Apache 2.0 | Pesos originales en HF | Referencia de KL y top-1; conserva MTP |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina la direccion de rechazo, por lo que el modelo puede generar contenido que el modelo base declinaria; requiere filtros y politicas de uso externas si se despliega en produccion.
- Riesgo de alucinacion: inherente a un modelo de 3,13 B; no se documentan evaluaciones de veracidad.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Dependencia de un fork especifico de llama.cpp: no funciona con builds estandar ni con la compilacion solo-CPU, lo que complica el despliegue y la portabilidad.
- Eliminacion del bloque MTP: puede afectar a la decodificacion especulativa y al rendimiento respecto al modelo base.
- Cuantizaciones agresivas: Q2_K presenta una divergencia KL de 0,287 y un top-1 del 73,49 %, ademas de un 3,0 % de rechazos en HarmBench, lo que indica degradacion clara; Q3_K_M tambien muestra perdida notable (KL 0,0878).
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por una version sin filtros.
- El repositorio es una redistribucion de terceros (Xylolabs) sobre el trabajo de KRAFTON y hletrd; conviene verificar la procedencia y las notas (NOTICE) antes de usarlo en produccion.
- La model card no documenta sesgos conocidos, composicion del dataset ni evaluaciones de seguridad mas alla de las tasas de rechazo.

## Enlaces

- Hugging Face (esta distribucion): https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp/tree/raon-1-nano
- Benchmarks completos (BENCHMARKS.md): https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia (LICENSE): https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
