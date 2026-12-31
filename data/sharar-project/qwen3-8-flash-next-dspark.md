# sharar-project/Qwen3.8-Flash-Next-DSpark

## Resumen

Qwen3.8-Flash-Next-DSpark es un modelo borrador (draft model) de decodificacion especulativa publicado por el usuario sharar-project y disenado para acelerar la inferencia de `nvidia/Qwen3.8-Flash-Next-NVFP4` en SGLang. Implementa el algoritmo DSpark (variante de decodificacion especulativa con cabecera Markov de rango 256 y cabecera de confianza) con 5 capas decoder de 664,6 millones de parametros en BF16, entrenadas con SpecForge contra el modelo objetivo cuantizado en NVFP4.

La particularidad de esta revision es que todas las capas de atencion usan una ventana deslizante de 2.048 tokens, de modo que la cache KV del borrador permanece acotada aunque el contexto crezca hasta 128K o mas. Ademas, incorpora una fase de ajuste fino sobre sesiones de agente de programacion generadas por el propio modelo objetivo a partir de `nvidia/Open-SWE-Traces`. El modelo esta pensado exclusivamente como componente de aceleracion: no genera respuestas por si mismo y necesita el modelo objetivo y el paquete `qwen38_dspark_sglang` para funcionar.

Es relevante ahora porque la decodificacion especulativa de un solo token de borrador convencional pierde eficacia en contextos largos de agentes de codigo, y esta propuesta demuestra que un borrador con ventana deslizante puede mantener tasas de aceptacion estables en 32K-64K tokens consumiendo solo 1,3 GB de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 5 capas, todas con `sliding_attention` (ventana de 2.048 tokens), cabecera Markov vanilla de rango 256 y cabecera de confianza; lee capas objetivo 1, 12, 23, 34 y 45 y comparte embedding y LM head con el modelo objetivo (no incluidos) |
| Parametros totales | 664.569.857 (664,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2.048 tokens por capa; entrenado con sesiones de agente de hasta 32.768 tokens y evaluado con contextos de 0-128K (servidor configurado con `--context-length 131584`) |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); el modelo objetivo asociado usa NVFP4 |
| Idiomas soportados | No disponibles (depende del modelo objetivo `nvidia/Qwen3.8-Flash-Next-NVFP4`) |
| Licencia | other |
| Formato de pesos | safetensors, con codigo adicional (`qwen38_dspark_sglang`) para SGLang |

## Arquitectura y entrenamiento

El borrador sigue el esquema DSpark: 5 capas decoder que reciben los estados ocultos intermedios de las capas 1, 12, 23, 34 y 45 del modelo objetivo y comparten su embedding y su LM head. Cada capa emplea atencion de ventana deslizante de 2.048 tokens (`layer_types` y `sliding_window` en `config.json`), lo que mantiene la cache KV del borrador acotada independientemente de la longitud del contexto. En cada capa capturada se toma la media de las 4 ramas de hyper-connection de la entrada de la capa, que es exactamente el formato con el que se entreno el borrador. El tamano de bloque entrenado es 7 (ancho de verificacion 8), con cabecera Markov de rango 256 y cabecera de confianza.

El entrenamiento se realizo con SpecForge en modo DSpark online, con estados ocultos emitidos en streaming por el objetivo (TP2 NVFP4) hacia un entrenador DP2 sobre 4x H100, con 512 anclas por muestra. Consta de tres etapas: (1) respuestas originales de UltraChat-200k y Open-PerfectBlend (split de entrenamiento del 95%, unas 1,56 M de conversaciones), batch global 64, longitud maxima 4.096, schedule coseno, detenida en el paso 56.000; (2) respuestas escritas por el objetivo, con warm-start de la etapa 1, sobre 387.390 conversaciones de Open-PerfectBlend regeneradas por Qwen3.8-Flash-Next en modo no-thinking (temperature 1.0, top-p 0.95, top-k 20), learning rate 6e-4, hasta el paso 12.000; (3) sesiones de agente de programacion, con 95.596 sesiones de `nvidia/Open-SWE-Traces` v1.2 escritas por el objetivo en modo thinking, con harnesses OpenHands, SWE-agent y mini-SWE-agent sobre tareas reales de SWE-rebench-V2 y Scale-SWE.

En la etapa 3, cada sesion se renderiza una sola vez con la plantilla de chat del objetivo, conservando herramientas y el razonamiento de cada turno, y las filas se cortan al final del ultimo turno dentro de 32.768 tokens. El 81% de las filas terminan dentro del 10% del limite, y el total de filas suma 2,9 millones de millones de tokens (dato truncado en la model card). La aceptacion en sesiones retenidas dejo de mejorar tras el paso 1.000 (3,65 en el paso 1.000, 3,61 en el 1.400, 3,70 en el 1.600) y el entrenamiento se detuvo en el paso 1.955; la revision publicada es el checkpoint del paso 1.800.

## Capacidades

- Aceleracion de decodificacion especulativa por bloques (block size 7, ancho de verificacion 8) sobre `nvidia/Qwen3.8-Flash-Next-NVFP4` en SGLang 0.5.21.
- Captura de estados ocultos auxiliares del objetivo mediante el paquete `qwen38_dspark_sglang`, que parchea en tiempo de carga `Qwen4ExpModel`, `Qwen4ExpVLModel` y `Qwen4ExpForConditionalGeneration`.
- Ventana deslizante de 2.048 tokens que mantiene la cache KV del borrador acotada con contextos largos.
- Cabecera de confianza para predecir la aceptacion de tokens por paso de verificacion.
- Entrenado especificamente para cargas de agente de programacion: sesiones multi-turno con llamadas a herramientas y razonamiento think.
- No genera respuestas por si mismo: no es un modelo de chat ni de instrucciones, y no tiene capacidades de vision, audio, tool calling ni multilingues propias; hereda la distribucion del modelo objetivo.

## Casos de uso

- Servidores de agente de programacion (OpenHands, SWE-agent, mini-SWE-agent): el borrador acelera la decodificacion de sesiones multi-turno con contexto de 0 a 128K tokens gracias a su ventana deslizante de 2.048 tokens, que evita que la cache KV del borrador crezca con el historial.
- Despliegue de alto rendimiento de Qwen3.8-Flash-Next en SGLang: se usa como `--speculative-draft-model-path` junto al objetivo NVFP4 con TP2 y DSpark, con un add-on que habilita la captura de estados ocultos que SGLang estandar no soporta para `qwen4_exp`.
- Inferencia interactiva con latencia baja en batch 1: en contextos por debajo de 32K la aceptacion iguala o supera hasta un 16% a la mejor configuracion de la cabecera MTP integrada en el objetivo.
- Evaluacion comparativa de estrategias de especulacion: sirve para medir aceptacion por paso de verificacion en RULER 32K, RULER 64K, MRCR y AgentLongBench con una memoria de borrador constante.
- Investigacion sobre borradores con atencion de ventana deslizante: permite estudiar la perdida de aceptacion en contextos muy largos (la brecha frente a MTP se concentra por encima de 32K tokens) en un entorno reproducible con SpecForge.
- Prototipado de pipelines de evaluacion de agentes con trazas SWE: el borrador sigue la distribucion de trazas de `nvidia/Open-SWE-Traces`, por lo que es adecuado en entornos de generacion de parches y trazas estilo SWE-rebench-V2.

## Benchmarks y rendimiento

Tokens aceptados por paso de verificacion (block size 7, una peticion a la vez, checkpoint del paso 1.800):

| Prueba | Tokens aceptados por paso |
|---|---|
| RULER 32K | 2,91 |
| RULER 64K | 2,77 |
| MRCR | 3,08 |
| AgentLongBench | 3,41 |

Comparativa interna reportada por el autor (medida en el paso 1.600):

| Escenario | Borrador DSpark | Referencia |
|---|---|---|
| Sesiones de agente retenidas, 0-128K | 3,70 | 2,69 antes del ajuste con agentes (+37%); 4,24 de la cabecera MTP del objetivo en 7 pasos (-13%) |
| Chat, matematicas y codigo | 4,55 | 4,75 (-4% frente al borrador anterior) |

Nota: la aceptacion con block size 3 no se ha medido para esta revision, y el limite de 4 tokens por paso de verificacion de la atencion dispersa QSA en SGLang estandar obliga a usar `--speculative-dspark-block-size 3` sin un build parcheado.

## Requisitos de hardware

- Pesos del borrador: 664,6 M de parametros en BF16, repo de 1,3 GB. Cabe con holgura en cualquier GPU consumer con 6 GB o mas de VRAM libre junto al objetivo; el coste relevante no es el borrador, sino el modelo objetivo NVFP4.
- Configuracion de referencia del autor: 4x H100 para entrenamiento (TP2 NVFP4 para el objetivo y DP2 para el entrenador) y servidores de evaluacion H100 con TP2.
- No se proporcionan mediciones de VRAM total del despliegue ni de GPU consumer concretas; con cuantizacion NVFP4 del objetivo el conjunto es desplegable en GPUs de datacenter y, en principio, en RTX 4090/5090 con cuantizacion, aunque no hay datos publicados para confirmarlo.
- Motor de despliegue: SGLang 0.5.21 exclusivamente. El paquete `qwen38_dspark_sglang` rechaza cargarse en cualquier otra version y provoca un `Ignore import error when loading qwen38_dspark_sglang...` sin efecto real.
- Flota de evaluacion usada: `--speculative-dspark-block-size 7 --max-running-requests 32 --mem-fraction-static 0.88 --dtype bfloat16 --attention-backend fa3 --enforce-disable-flashinfer-allreduce-fusion --disable-radix-cache`, con `--context-length 131584` para sesiones de agente.
- Throughput y latencia absolutos: no disponibles; solo se publican ratios de aceptacion, con la afirmacion de que por debajo de 32K de contexto decodifica igual o hasta un 16% mas rapido que la mejor configuracion MTP en batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion por paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-DSpark (este) | 664,6 M (5 capas) | Ventana deslizante 2.048; entrenado hasta 32K, evaluado hasta 128K | 2,91-3,41 en 32K-128K; 4,55 en chat/math/code; 3,70 en agentes | other | Hugging Face, repo de 1,3 GB |
| Revision DSpark anterior (chat general, sin ajuste de agentes) | Mismo tamano | Mismo esquema | 2,69 en agentes; 4,75 en chat/math/code | other | No referenciada por URL en la informacion disponible |
| Cabecera MTP integrada en Qwen3.8-Flash-Next-NVFP4 | No disponible (cabecera del objetivo) | No disponible | 4,24 en agentes a 7 pasos | No disponible | Forma parte del modelo objetivo `nvidia/Qwen3.8-Flash-Next-NVFP4` |
| Otros borradores EAGLE/DFlash para la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: necesita `nvidia/Qwen3.8-Flash-Next-NVFP4` como objetivo y comparte con el su embedding y su LM head, que no estan incluidos en este repositorio.
- Solo funciona con SGLang 0.5.21. Otras versiones cargan el modelo sin errores visibles pero DSpark no se activa.
- La aceptacion publicada (3,70) corresponde al paso 1.600; esta subida es el paso 1.800, del que solo se midio la tabla de ventana de atencion. No se indica la causa exacta de la detencion en el paso 1.955.
- Con SGLang estandar hay que usar block size 3 por el limite de 4 tokens por paso de la atencion dispersa QSA; la aceptacion con block size 3 no se ha medido.
- El rendimiento en chat, matematicas y codigo empeora un 4% respecto al borrador anterior (4,55 frente a 4,75): es un compromiso deliberado por mejorar el caso de uso de agentes.
- Sigue siendo un 13% peor que la cabecera MTP integrada en sesiones de agente, con la mayor parte de la brecha por encima de 32K tokens de contexto; en aplicaciones con contexto superior a 32K puede no compensar frente a MTP.
- La ventana deslizante de 2.048 tokens limita la informacion que el borrador puede atender por capa, lo que explica en parte la perdida de aceptacion en contextos muy largos.
- Licencia `other`: no se detallan los terminos en la informacion disponible, por lo que el uso comercial requiere revisar la licencia del repositorio y la del modelo base.
- Idiomas soportados no disponibles y dependientes del modelo objetivo.
- Riesgo de alucinacion no evaluado de forma especifica para el borrador; al ser un componente de decodificacion especulativa, la salida final la valida el modelo objetivo.
- Sesgos no evaluados ni documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sharar-project/Qwen3.8-Flash-Next-DSpark
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Dataset de trazas de agente: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- SpecForge (entrenamiento): https://github.com/sgl-project/SpecForge
