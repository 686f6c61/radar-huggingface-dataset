# Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix es una cuantizacion especifica de google/gemma-4-31B-it orientada a aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El autor, Xylolabs, convierte los pesos originales a formatos de bloque de punto flotante propietarios de la arquitectura Tensix: `bfloat4_b` en las capas MLP y `bfloat8_b` en atencion, manteniendo en BF16 el LM head, embeddings, normalizaciones y la torre de vision. El resultado se almacena como tiles Tensix en el directorio `bfp4-mlp-packed/` dentro de un repositorio de 27,5 GB.

El modelo resuelve el problema de ejecutar un modelo multimodal de 31B parametros sobre hardware no-GPU (ASIC Tensix) con un formato nativo que evita reconversiones en tiempo de ejecucion. La cuantizacion combinada 4/8 bits reduce el peso de MLP a 4 bits de bloque y la atencion a 8 bits de bloque, con una perdida medida de 0,05998 de KL medio frente a BF16 y un top-1 del 92,25 % sobre 8.048 posiciones de plantilla de chat en ingles y coreano.

Su relevancia actual radica en que es una de las pocas distribuciones publicas de Gemma 4 de 31B lista para `tensix-runner` (v0.2.0 o superior), con medidas de rendimiento y consumo reales sobre Blackhole `p300c` en configuraciones de 1, 2 y 4 chips (TP1, TP2 y TP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de google/gemma-4-31B-it |
| Parametros totales | 31B (nominal, segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: MLP en `bfloat4_b`, atencion en `bfloat8_b`; LM head, embeddings, norms y vision en BF16 |
| Idiomas soportados | no disponible en la model card (evaluacion KL/top-1 sobre posiciones en ingles y coreano) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-mlp-packed/` (desempaquetables a BF16 mediante `tensix_bfp.packed unpack`); tags safetensors y transformers |
| Tamano del repositorio | 27,5 GB |
| Hardware objetivo | Tenstorrent Tensix (Blackhole `p300c`, WORMhole segun tags); no orientado a GPU convencional |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base google/gemma-4-31B-it, no un entrenamiento nuevo. Xylolabs aplica block floating point (BFP) de acuerdo con la implementacion Tensix: las matrices MLP se cuantizan a `bfloat4_b` (4 bits de mantisa con exponente compartido por bloque) y las matrices de atencion a `bfloat8_b` (8 bits con exponente compartido). Los componentes sensibles a precision — LM head, embeddings, normalizaciones y torre de vision — permanecen en BF16. La conversión emplea el pipeline del repositorio `tensix-bfp-gptq` y almacena los pesos como tiles nativos que `tensix-runner` consume sin transformacion previa.

No se proporcionan detalles sobre el dataset de entrenamiento original ni sobre el proceso de ajuste instruccional de Gemma 4 31B (RLHF, DPO, datos multilingues) mas alla del modelo base citado. La innovacion tecnica principal es el esquema de cuantizacion por bloques optimizado para el flujo de ejecucion de Tensix (`tt-metal`, `ttnn`, `tt-forge`), junto con la validacion numerica sobre capas 0, 30 y 59 que alcanzan un PCC de al menos 0,999982 frente al modelo de Transformers (32 de 32 tokens coincidentes en greedy en configuraciones de 1 y 2 chips, y `eager == traced` en 4 chips).

## Capacidades

- Generacion de texto y capacidades multimodales image-text-to-text (pipeline declarado en la model card).
- Razonamiento conversacional con plantilla de chat propietaria de Gemma (evaluado en ingles y coreano).
- Soporte de inferencia en paralelo tensorial (TP1, TP2 y TP4) sobre Blackhole.
- Decodificacion trazada (`traced decode`) con MTP desactivado en las medidas publicadas.
- Soporte de entrada de imagen mediante la opcion `--image` de `tensix-runner` v0.2.0 o superior.
- Capacidad de funcionar como modelo cuantizado compatible con `transformers` (tags de biblioteca) tras desempaquetar los tiles a BF16.
- Tool calling y modo agente: no disponible en la informacion proporcionada.

## Casos de uso

- **Inferencia multimodal sobre servidores Tenstorrent**: usar el modelo como base para aplicaciones de descripcion de imagenes o VQA en entornos con aceleradores Blackhole `p300c`, donde la cuantizacion BFP reduce el consumo frente a BF16 y el pipeline nativo evita reconversiones.
- **Asistentes conversacionales con despliegue local en 4 chips**: con 44,52 tok/s sostenidos y 38,99 tok/s con profundidad de contexto 4096 en TP4, es viable atender conversaciones multi-turno de varios usuarios simultaneos por nodo TT-QuietBox 2.
- **Prototipado en 1 chip para desarrollo**: con 18,12 tok/s de decode y 872,92 tok/s de prefill en 1 chip, permite validar prompts y plantillas de chat sin reservar un nodo completo de 4 chips.
- **Evaluacion de calidad de cuantizacion**: los datos de KL medio (0,05998) y top-1 (92,25 %) permiten comparar el impacto numerico frente a BF16 para decidir si el modelo es aceptable en una tarea concreta.
- **Pipelines de agentes con imagen y texto**: la torre de vision permanece en BF16 y el modelo acepta entradas `--image`, por lo que puede usarse en tareas que requieran leer capturas o documentos escaneados antes de generar texto.
- **Despliegue en entornos con restricciones de potencia**: con 81,4 W en 1 chip, 157,9 W en 2 chips y 273,9 W en 4 chips, encaja en instalaciones con limite termico estricto frente a GPU de consumo superior.
- **Investigacion sobre formatos de bloque**: como referencia reproducible del formato `bfloat4_b`/`bfloat8_b` de Tensix, sirve para estudiar el impacto de la precision de bloque en muestras de idiomas no ingleses (la evaluacion cubre ingles y coreano).

## Benchmarks y rendimiento

Calidad frente al modelo base BF16 (8.048 posiciones de plantilla de chat en ingles y coreano):

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,05998 |
| Top-1 (%) | 92,25 |
| PCC capas 0, 30, 59 | >= 0,999982 |
| Coincidencia greedy | 32/32 en 1 y 2 chips; `eager == traced` 32/32 en 4 chips |

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, clocks de stock, batch 1, `ttnn 0.83.0`, MTP off):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 872,92 | 18,12 | 16,80 | 17,92 | 81,4 | 4,541 |
| 2 | 1.321,06 | 30,01 | 28,28 | 31,10 | 157,9 | 5,078 |
| 4 | 1.480,48 | 40,91 | 38,99 | 44,52 | 273,9 | 6,153 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **Hardware objetivo**: aceleradores Tenstorrent Blackhole `p300c` (documentado); tags de la model card mencionan tambien Tensix y Wormhole, pero no hay medidas publicadas para Wormhole.
- **VRAM**: no aplica; el despliegue es sobre memoria On-Chip y DRAM de Tensix, no sobre GPU.
- **Configuraciones soportadas**: 1, 2 y 4 chips (TP1, TP2, TP4) mediante `tensix-runner` v0.2.0 o superior.
- **GPU de consumo**: no es un modelo pensado para ejecucion directa en GPU; puede desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` para cargar con `transformers`, pero no se reportan requisitos de VRAM ni rendimiento en ese modo.
- **Motores de despliegue**: `tensix-runner` (repositorio XylolabsInc/tensix-runner), `tensix-bfp-gptq` para desempaquetado; no hay soporte publicado en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ver tabla de rendimiento; decode sostenido de 17,92 tok/s en 1 chip y 44,52 tok/s en 4 chips; prefill de 872,92 tok/s en 1 chip y 1.480,48 tok/s en 4 chips.
- **Consumo**: 81,4 W (1 chip), 157,9 W (2 chips), 273,9 W (4 chips); energia de 4,541 a 6,153 J/tok segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix | 31B | no disponible | Tensix BFP (`bfloat4_b`/`bfloat8_b`) | 17,92 tok/s 1 chip; 44,52 tok/s 4 chips | apache-2.0 | Hugging Face, `tensix-runner` |
| google/gemma-4-31B-it | 31B | no disponible | BF16 safetensors | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Cuantizaciones GGUF/INT4 genericas de Gemma 4 31B | 31B | no disponible | GGUF, INT4/INT8 | no disponible | segun autores | no disponible |

El modelo base google/gemma-4-31B-it es la referencia directa: misma arquitectura y licencia, sin cuantizacion, ejecutable en hardware GPU/CPU con `transformers`. Las cuantizaciones GGUF o INT4 genericas no estan verificadas en la informacion disponible, por lo que no se pueden comparar numeros.

## Limitaciones y advertencias

- **Sesgos**: al ser una cuantizacion del base google/gemma-4-31B-it, hereda cualquier sesgo del modelo original; no se documentan evaluaciones de sesgo especificas.
- **Alucinacion**: la cuantizacion a `bfloat4_b` en MLP introduce una perdida medible (KL medio 0,05998, top-1 92,25 %), lo que puede incrementar errores en tareas sensibles a precision numerica.
- **Idioma**: la model card no lista idiomas soportados; la evaluacion cubre ingles y coreano, pero no hay datos de castellano ni de otros idiomas.
- **Hardware restringido**: el formato de pesos es de tiles Tensix; no es ejecutable en GPU sin desempaquetar a BF16, y no se ofrece soporte para motores habituales (vLLM, llama.cpp, Ollama, TGI).
- **Contexto**: la longitud de contexto no se indica; las medidas de rendimiento llegan a profundidad 4096, pero no confirman el maximo soportado.
- **Licencia**: apache-2.0 declarada por el modelo base, con aviso de cambios en `NOTICE`; revisar el `NOTICE` del repositorio antes de uso comercial.
- **MTP desactivado**: las medidas publicadas se obtienen con MTP off, por lo que el rendimiento en configuracion por defecto puede diferir.
- **Madurez**: repositorio con 0 descargas y 0 likes en la fecha de la ficha; dependencias de versiones especificas de `ttnn` (0.83.0) y commit concreto de los kernels.
- **Marca registrada**: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
