# steppi/Ling-3.3-flash-EXL3-3.4bpw

## Resumen

Ling-3.3-flash-EXL3-3.4bpw es una cuantizacion EXL3 en formato exllamav3 del modelo de texto inclusionAI/Ling-3.3-flash, realizada por el usuario steppi. El modelo base emplea la arquitectura `BailingMoeV3ForCausalLM` (alias `bailing_hybrid`), con 63 capas KDA y 9 capas de atencion, y una capa MoE de 512 expertos con top-8. Los pesos completos declarados en los metadatos del Hub son 119.686.906.816 parametros; el repo ocupa 239,7 GB en 35 shards con una media de 3,36 bits por parametro (objetivo 3,4) y cabezal a 6 bits.

La ficha destaca por estar dimensionada especificamente para tres NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) en paralelo de tensores TP=3 con TensorFold, e incluye un kit de despliegue (`serving/`) con el drafter oficial DSpark portado a tres nodos. Con ese drafter se miden 59,3 tok/s en codigo Python, 37,6 tok/s en ingles y entre 32,6 y 42,1 tok/s en italiano, frente a unos 28 tok/s sin decodificacion especulativa, a temperatura 0 y con el mismo texto generado.

Conviene senalar una limitacion critica: las 9 capas de atencion dispersa (CSA) se ejecutan como atencion completa, porque la conversion reconstruye su proyeccion clave/valor en el formato de Ling-3.2 y omite el indexador de tokens. Hasta unos 2.050 tokens el calculo es equivalente; por encima, esas capas atienden todo el contexto en lugar de los 2.048 tokens principales. El modelo esta orientado a servidores multi-GPU, no a equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3ForCausalLM` / `bailing_hybrid`: MoE con 63 capas KDA y 9 capas de atencion |
| Parametros totales | 119.686.906.816 (metadatos del Hub) |
| Parametros activos | no disponible (MoE con 512 expertos top-8; no se indica el numero de parametros activos) |
| Longitud de contexto | 1.048.576 tokens nativos (1M); servido a 524.288 tokens por slot con este motor |
| Tipos de cuantizacion | EXL3 a 3,36 bpw de media (objetivo 3,4 bpw), cabezal a 6 bits |
| Idiomas soportados | en, it, zh |
| Licencia | MIT |
| Formato de pesos | safetensors con cuantizacion EXL3 (libreria exllamav3); 240 GB, 35 shards |

## Arquitectura y entrenamiento

La arquitectura es un modelo hibrido MoE identificado en la model card como `bailing_hybrid` (clase `BailingMoeV3ForCausalLM`): 63 capas KDA combinadas con 9 capas de atencion completa o por bloques, y una capa MoE con 512 expertos y seleccion top-8. El modelo original se publico como inclusionAI/Ling-3.3-flash; esta ficha es una cuantizacion de esa model card oficial a 3,4 bpw con exllamav3 1.6.6, a partir del release oficial en FP8, revision `dc830a57`. El vision tower no se incluye: el modelo es solo texto.

La conversion introduce una modificacion estructural relevante. Las 9 capas de atencion dispersa (CSA) se reconstruyen en el formato de proyeccion clave/valor de Ling-3.2 y se ejecuta como atencion completa, sin el indexador de tokens. Los pesos originales del indexador se conservan en `csa-indexer.st` para motores que implementen CSA. Ademas, se incorpora un drafter oficial separado, Ling-3.3-flash-dspark, con 3 capas MLA + MoE que leen los estados ocultos del tronco tras las capas 55, 63 y 71 y proponen hasta 5 tokens por ronda con una confianza estimada. El drafter se ejecuta completo en el nodo 0, con su propia copia del lm_head, y cada borrador se verifica con el modelo completo antes de servirse. No se indica en la informacion disponible si hubo RLHF, DPO ni datos sobre el numero de tokens o composicion del entrenamiento.

## Capacidades

- Generacion de texto y modelado de lenguaje en ingles, italiano y chino.
- Razonamiento multi-paso con modo de pensamiento, que puede desactivarse (las mediciones de rendimiento se hicieron con thinking off).
- Decodificacion especulativa mediante el drafter oficial DSpark: hasta 5 borradores por ronda verificados por el modelo completo, con tasas de aceptacion del 76% en codigo, 60% y 47% en italiano y 50% en ingles.
- Procesamiento de contexto largo: ventana nativa de 1M de tokens, servida aqui a 524.288 tokens por slot; pruebas de needle-in-a-haystack con 3/3 aciertos hasta 316.341 tokens de prompt.
- Cobertura de codigo (se midio generacion de Python) e interaccion conversacional multi-turno, incluida la reanudacion de conversaciones de 29.000 tokens.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Analisis de repositorios y generacion de codigo a gran escala: con una ventana de 524.288 tokens por slot, el modelo puede recibir ficheros y documentacion extensos y generar codigo nuevo; en las pruebas, un segundo turno sobre una conversacion de 29.000 tokens arranco en 0,6 s y continuo a 53 tok/s.
- Documentacion tecnica multilingue: la combinacion de en, it y zh permite redactar y traducir manuales y especificaciones entre esos tres idiomas con el mismo modelo.
- Atencion al cliente o asistencia en italiano: el modelo mantiene conversaciones multi-turno con contexto largo y tasas de generacion de 32,6-42,1 tok/s con drafter en el nodo, adecuado para respuestas interactivas.
- Procesamiento de expedientes o contratos extensos: prestaciones de needle-in-a-haystack con aciertos 3/3 hasta mas de 316.000 tokens permiten localizar informacion en documentos muy largos.
- Despliegue en clúster de tres DGX Spark: el kit `serving/` con TensorFold en TP=3 hace viable servir un modelo de 120.000 millones de parametros en tres nodos GB10 con 128 GB de memoria unificada cada uno.
- Evaluacion e investigacion con decodificacion especulativa: el puerto de DSpark a TP=3, con metricas de coste por ronda y aceptacion de borradores, sirve como referencia para estudiar drafter/tronco en hardware GB10.
- Generacion en lote moderado: con cuatro chats simultaneos se midio un total de 53,5 tok/s sin drafter y 53,0 tok/s con drafter, util para cargas de baja concurrencia.
- Recuperacion de conversaciones con cache de prompt: la cache incluye la ventana del drafter, de modo que las continuaciones de conversaciones reanudadas pueden beneficiarse de borradores desde el primer token.

## Benchmarks y rendimiento

Mediciones en 3x DGX Spark (GB10, 128 GB) con enlaces ConnectX-7, TP=3, temperatura 0, thinking off y 400 tokens generados por respuesta.

| Escenario | Sin drafter | Con DSpark | Borradores aceptados | Tokens por ronda |
|---|---:|---:|---:|---:|
| Codigo (Python) | 28,0 tok/s | 59,3 tok/s | 299 de 393 (76%) | 3,96 |
| Italiano, prompt 1 | 28,0 tok/s | 42,1 tok/s | 238 de 398 (60%) | 2,47 |
| Ingles | 27,9 tok/s | 37,6 tok/s | 221 de 440 (50%) | 2,23 |
| Italiano, prompt 2 | 28,1 tok/s | 32,6 tok/s | 178 de 375 (47%) | 1,80 |
| 4 chats simultaneos, total | 53,5 tok/s | 53,0 tok/s | no disponible | no disponible |

| Prompt (tokens) | Tiempo hasta primer token | Prefill | Decode sin drafter | Needles encontrados |
|---:|---:|---:|---:|---:|
| 1.344 | 2,1 s | 640 tok/s | no disponible | 3/3 |
| 8.821 | 12 s | 730 tok/s | 27 tok/s | 3/3 |
| 35.305 | 49 s | 720 tok/s | 26 tok/s | 3/3 |
| 135.520 | 217 s | 625 tok/s | 22 tok/s | 3/3 |
| 316.341 | 630 s | 502 tok/s | 18 tok/s | 3/3 |

| Paso interno (una conversacion) | Tiempo |
|---|---:|
| Borrador DSpark (hasta 5 borradores, solo nodo 0) | ~10 ms |
| Verificar 1 fila (sin borradores) | ~36 ms |
| Verificar 2 / 3 / 4 filas | 43-45 / 46 / 49-51 ms |
| Verificar 5 / 6 filas | 53-60 / 59-62 ms |

Adicionalmente, el prefill se mantiene en torno a 720 tok/s de media (502 tok/s con 316.341 tokens), el modelo arranca una conversacion de 29K tokens en 0,6 s a 53 tok/s, y la carga de pesos tarda unos 3 minutos. Las respuestas son identicas con y sin drafter a temperatura 0; la comparacion a temperatura mayor no se realizo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Tres GPU o nodos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno, arquitectura aarch64) en paralelo de tensores TP=3; otros numeros de nodo no estan probados.
- Enlaces ConnectX-7 entre nodos, medidos sobre un triangulo conmutado (se necesita la lista correcta de HCA para usar switch).
- Docker con runtime NVIDIA y la imagen `nvcr.io/nvidia/pytorch:26.07-py3`.
- 240 GB de disco para los pesos en cada nodo, o un montaje NFS de solo lectura sobre CX7.
- Memoria: el drafter consume unos 7 GiB en el nodo 0 (expertos en BF16 convertidos a FP8 al cargar); cada slot de 524.288 tokens ocupa 5,3 GiB por nodo. Con 4 slots y 8 GiB reservados al sistema operativo quedan solo 1,4 GiB para cache de prompt; con `PARALLEL=3` quedan unos 6,7 GiB (calculado, no medido).
- Opciones de despliegue: exllamav3 1.6.6 con el kit `serving/` de TensorFold y el parche de DSpark (`serving/patches/`). No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- No cabe en GPU de consumo: el repo son 240 GB en 35 shards y la configuracion probada exige tres nodos GB10.
- Latencia y rendimiento estimados: prefill de 640-730 tok/s, decode de 26-28 tok/s sin drafter y de 32,6-59,3 tok/s con drafter para una conversacion; 53 tok/s agregados con cuatro chats concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-EXL3-3.4bpw (esta ficha) | 119,7 B (metadatos del Hub) | 524.288 tokens servidos / 1M nativo | 28-59,3 tok/s en 3x DGX Spark con drafter | MIT | HF, exllamav3 + TensorFold TP=3 |
| inclusionAI/Ling-3.3-flash | mismos pesos, incluido vision tower | 1M nativo | no disponible en la informacion | MIT (heredada) | HF, pesos originales |
| inclusionAI/Ling-3.3-flash-dspark | drafter auxiliar (3 capas MLA + MoE) | no aplica | acelera la generacion en esta ficha | no disponible | HF |

No se dispone en la informacion proporcionada de datos de modelos comparables de otro proveedor con el mismo tamano, ventana o licencia.

## Limitaciones y advertencias

- Las 9 capas de atencion dispersa (CSA) se ejecutan como atencion completa: mas alla de unos 2.050 tokens ignoran el indexador y atienden todo el contexto, con coste computacional mayor y comportamiento distinto al modelo original. El indexador se conserva solo como `csa-indexer.st` sin usar.
- La cuantizacion EXL3 a 3,36 bpw puede degradar la calidad respecto al release FP8 original; no se aportan mediciones de perplejidad ni benchmarks para cuantificar la perdida.
- La ganancia del drafter es solo para una conversacion concurrente: con cuatro chats simultaneos no hay mejora (53,0 frente a 53,5 tok/s) porque el drafter procesa una conversacion tras otra.
- La comparacion entre respuestas con y sin drafter solo se realizo a temperatura 0; el efecto a temperaturas de muestreo mayores no esta evaluado.
- No se documenta soporte de tool calling, vision ni audio; la model card del modelo base incluye vision tower, pero esta cuantizacion no lo incluye.
- Riesgo de alucinacion y sesgos no evaluados: la informacion no incluye estudios de sesgo, evaluaciones de seguridad ni tasas de alucinacion.
- Restricciones de licencia: el modelo base y la ficha declaran MIT; el repositorio es una cuantizacion de terceros y el uso de los pesos depende de la licencia original de inclusionAI/Ling-3.3-flash.
- En produccion con contexto máximo, la cache de prompt se reduce a 1,4 GiB con 4 slots, lo que puede obligar a releer conversaciones largas desde el inicio.
- El despliegue esta validado unicamente con tres DGX Spark GB10 y los parches de TensorFold; cualquier otro hardware o motor no ha sido probado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/steppi/Ling-3.3-flash-EXL3-3.4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter oficial: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- PR de TensorFold para DSpark: https://github.com/ashhart/TensorFold/pull/12050
- Kit de despliegue: `serving/` y `serving/README.md` dentro del repositorio del modelo
- Parches del drafter: `serving/patches/` dentro del repositorio del modelo
