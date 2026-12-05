# yujiepan/ergo-dspark-tiny-random

## Resumen

`yujiepan/ergo-dspark-tiny-random` es un checkpoint de borrador (draft) para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica el usuario yujiepan como utilidad de test y depuracion del algoritmo DSPARK implementado en SGLang, tomando como referencia el modelo base `Amazon-FMR/Ergo-dspark`. Su proposito es validar el contrato de caracteristicas entre un modelo objetivo (target) y su borrador dentro de un mismo motor de inferencia, no generar texto de calidad.

El modelo es un transformer diminuto de 5.441.417 parametros en BF16, con 4 capas, hidden size de 128 y FFN de 256. Carece deliberadamente de embeddings de tokens y de cabeza LM: hereda ambas del modelo objetivo con el que se sirve. Su capa `fc` proyecta la concatenacion de cuatro estados ocultos de 128 dimensiones del target, por lo que solo es cargable junto a `tiny-random/ergo-bf16` mediante el algoritmo especulativo DSPARK de SGLang.

Su relevancia es acotada pero practica: sirve como fixture reproducible para ingenieros que trabajan en decodificacion especulativa, permitiendo comprobar que la captura de capas del target, la proyeccion del draft, la verificacion de tokens y la captura de CUDA graphs funcionan sin necesidad de desplegar el modelo real de Amazon FMR. No debe confundirse con un modelo utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador de decodificacion especulativa, sin embedding ni LM head) |
| Parametros totales | 5.441.417 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el modelo; el ejemplo de servicio usa `--context-length 2048` |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 10,89 MB) |

## Arquitectura y entrenamiento

El checkpoint es un borrador DSPARK de 4 capas con hidden size 128 y FFN 256, atencion con 8 cabezas Q y 4 KV de dimension 64, tamano de bloque de borrador 8 y token de mascara 4. Incorpora una cabeza de confianza con caracteristicas de Markov de rango 8 y tipo vanilla. El vocabulario declarado es de 262.144 entradas, identico al del target, pero el draft no incluye matriz de embedding ni cabeza de salida: ambas se toman prestadas del modelo objetivo durante el servicio.

La capa `fc` del borrador tiene forma [128, 512] y proyecta la concatenacion de cuatro estados ocultos de 128 dimensiones extraidos de las capas [0, 1, 2, 3] del target diminuto. En el modelo Ergo original, el draft equivalente opera sobre capas [1, 16, 31, 46, 61] de 8.192 dimensiones y una `fc` de [8.192, 40.960], con 5 capas, hidden 8.192 y FFN 16.384. No hay entrenamiento real: los pesos estan inicializados aleatoriamente, por lo que las tasas de aceptacion de tokens especulativos no son significativas. El unico objetivo es verificar la integracion.

## Capacidades

- No genera texto de forma autonoma: no es un modelo causal standalone y no puede cargarse como tal.
- Actua como borrador de decodificacion especulativa para el target `tiny-random/ergo-bf16` bajo el algoritmo DSPARK de SGLang.
- Proporciona la cabeza de confianza con caracteristicas de Markov que el motor usa para decidir la aceptacion de tokens propuestos.
- Permite validar la captura de CUDA graphs y la ruta de atencion y MoE en Triton durante el servicio combinado target-draft.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias.
- Sirve como fixture de pruebas de regresion para cambios en SGLang PR #54467 y posteriores.

## Casos de uso

- Pruebas de integracion de DSPARK en SGLang: se levanta el motor con `--speculative-algorithm DSPARK` y este draft para comprobar que el contrato target-draft carga correctamente antes de probar con modelos de mayor tamano.
- Depuracion de la proyeccion `fc`: al conocer la forma exacta [128, 512] y las capas de origen [0, 1, 2, 3], permite aislar errores de concatenacion de estados ocultos sin ruido de pesos entrenados.
- Validacion de captura de CUDA graphs: el ejemplo verificado en H20 con grafos CUDA por defecto sirve para detectar regresiones en la compilacion de grafos del motor.
- Pruebas de CI en entornos con recursos limitados: sus 10,89 MB de pesos permiten ejecutar el pipeline completo de decodificacion especulativa en nodos modestos, algo inviable con el Ergo completo de 6,48 GB.
- Verificacion de compatibilidad de drivers y librerias CUDA: el autor documenta el uso de una libreria de compatibilidad CUDA 13 en `LD_LIBRARY_PATH` para hosts con driver R535, un escenario reproducible con este checkpoint.
- Desarrollo de nuevas cabezas de confianza o variantes de mascara: al ser un draft aleatorio con la misma estructura que el real, sirve de plantilla para experimentar con el rango de Markov o el tipo de cabeza sin coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que, al estar inicializado aleatoriamente, los tokens especulativos y las tasas de aceptacion no son significativos; la unica comprobacion es que el contrato de caracteristicas carga, la verificacion se ejecuta y las CUDA graphs se capturan.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el draft en BF16 (10,89 MB de pesos mas estados de activacion del target diminuto).
- GPU verificada: H20 con SGLang PR #54467, grafos CUDA por defecto y rutas Triton de atencion y MoE.
- Cabe holgadamente en cualquier GPU consumer; el ejemplo usa `--mem-fraction-static 0.2` y `--max-running-requests 4`.
- Despliegue: exclusivamente mediante SGLang con el algoritmo especulativo DSPARK; no es compatible con llama.cpp, Ollama, vLLM ni TGI al requerir el contrato target-draft.
- En hosts con driver anterior a CUDA 13 (por ejemplo, nodos R535) es necesario anteponer una libreria de compatibilidad CUDA 13 en `LD_LIBRARY_PATH`.
- Latencia y throughput: no disponibles; sin significado con pesos aleatorios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yujiepan/ergo-dspark-tiny-random | 5,44 M | no disponible | Draft DSPARK para target diminuto | no disponible | Hugging Face |
| Amazon-FMR/Ergo-dspark | no disponible (checkpoint de 3,24B elementos BF16) | no disponible | Draft DSPARK para Ergo | no disponible | Hugging Face |
| tiny-random/ergo-bf16 | no disponible | no disponible | Target diminuto de 4 capas | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: no produce salidas coherentes ni tasas de aceptacion representativas.
- No es un modelo causal standalone: no tiene embedding de tokens ni LM head y su `fc` espera la concatenacion de cuatro estados de 128 dimensiones del target, por lo que fallara si se carga solo.
- Solo funciona con el target `tiny-random/ergo-bf16` y con la implementacion DSPARK de SGLang; no es portable a otros motores.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial o redistribucion.
- No hay informacion sobre sesgos, idiomas ni calidad de generacion porque el modelo no genera texto de forma autonoma.
- El repositorio se genero con DeepSeek-V4.1-Flash segun la model card; conviene revisar los ficheros `.meta/` antes de confiar en la reproducibilidad.
- No usar en produccion bajo ninguna circunstancia: es una utilidad de test.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/ergo-dspark-tiny-random
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Target diminuto: https://huggingface.co/tiny-random/ergo-bf16
- Codigo de creacion: https://huggingface.co/yujiepan/ergo-dspark-tiny-random/blob/main/.meta/create_model.py
- Estructura del modelo: https://huggingface.co/yujiepan/ergo-dspark-tiny-random/blob/main/.meta/model.log
- Entorno: https://huggingface.co/yujiepan/ergo-dspark-tiny-random/blob/main/.meta/env.json
- SGLang PR #54467: https://github.com/sgl-project/sglang/pull/54467
