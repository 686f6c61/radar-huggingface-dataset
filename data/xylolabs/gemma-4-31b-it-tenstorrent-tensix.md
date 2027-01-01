# Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix es una cuantizacion del modelo multimodal google/gemma-4-31B-it preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). Convierte los pesos originales a formatos de bloque de punto flotante propios del hardware: `bfloat4_b` para las capas MLP y `bfloat8_b` para la atencion, manteniendo en BF16 el cabezal LM, los embeddings, las normas y el codificador de vision.

El repositorio ocupa 27,5 GB empaquetados y se distribuye como tiles nativos de Tensix, no como safetensors convencionales, aunque la libreria declarada sea `transformers`. Su relevancia radica en que permite desplegar un modelo de 31.000 millones de parametros con capacidades de imagen y texto sobre hardware no-GPU, con una fidelidad declarada de 0,05998 de KL media respecto a BF16 y un 92,25 % de Top-1 sobre 8.048 posiciones de chat en ingles y coreano.

La licencia declarada es Apache 2.0, heredada del modelo base, y el proyecto es una iniciativa comunitaria independiente sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base google/gemma-4-31B-it; pesos cuantizados a tiles Tensix |
| Parametros totales | 31B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (mencionado en el calculo de cache de 29,5 GB) |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion), BF16 (LM head, embedding, normas, vision); block-floating-point |
| Idiomas soportados | no disponible (la evaluacion de fidelidad cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-mlp-packed/` (no safetensors estandar; el repo declara `safetensors` como tag) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint google/gemma-4-31B-it. No se ha entrenado desde cero: Xylolabs aplica un esquema de cuantizacion en bloque de punto flotante (block-floating-point) especifico para los tiles de matriz de Tensix, con precision reducida en las capas MLP (`bfloat4_b`) y en la atencion (`bfloat8_b`), y BF16 en los componentes sensibles (embeddings, LM head, normas y vision). Los pesos se almacenan directamente como tiles Tensix empaquetados y pueden desempaquetarse a BF16 mediante `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq.

La validacion publicada mide la divergencia respecto a BF16 en 8.048 posiciones de plantilla de chat: KL media de 0,05998 y Top-1 del 92,25 %. Para las capas 0, 30 y 59 se reporta una correlacion PCC igual o superior a 0,999982 y coincidencia greedy 32/32 con Transformers en configuraciones de 1, 2 y 4 chips. No hay informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto en modo chat (plantilla de conversacion del modelo base).
- Entrada de imagen y texto (pipeline `image-text-to-text`); las imagenes se procesan con la bandera `--image` en tensix-runner.
- Razonamiento y conversacion multi-turno hasta 32K tokens de contexto.
- Despliegue en modo traced decode con kernels compilados para Tensix; el modo MTP (multi-token prediction) aparece desactivado en las mediciones.
- Evaluacion en ingles y coreano confirmada por la medicion de fidelidad de cuantizacion.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Inferencia en servidores Tenstorrent Blackhole: el modelo esta empaquetado como tiles nativos, por lo que es la opcion directa para desplegar Gemma 4 31B sobre TT-QuietBox 2 sin portar pesos. Con 1 chip se alcanzan 17,92 tok/s sostenidos; con 4 chips, 44,52 tok/s.
- Despliegue de bajo consumo energetico: las mediciones reportan 4,541 J/token en 1 chip y 273,9 W en 4 chips, adecuado para entornos con restricciones termicas o electricas.
- Procesamiento de imagenes con descripcion o VQA: el codificador de vision se mantiene en BF16 y el pipeline es image-text-to-text, por lo que puede usarse para describir imagenes o responder preguntas sobre ellas en el mismo runtime.
- Chat multi-turno con contexto largo: la cache para 32K ocupa 29,5 GB y requiere al menos 2 chips, lo que permite conversaciones largas en un unico nodo TT-QuietBox 2.
- Evaluacion de tecnicas de cuantizacion en bloque: el repositorio publica KL y Top-1 frente a BF16, sirviendo como referencia reproducible para investigar BFP4/BFP8 en hardware Tensix.
- Integracion en pipelines de agentes de codigo: la model card proporciona un prompt listo para que un agente descargue y ejecute el modelo con tensix-runner, util para automatizar entornos de pruebas.

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente a BF16 sobre 8.048 posiciones de chat (ingles y coreano):

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,05998 |
| Top-1 (%) | 92,25 |
| Tamano empaquetado (GB) | 27,537 |

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, batch 1, traced decode, MTP off, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 872,92 | 18,12 | 16,80 | 17,92 | 81,4 | 4,541 |
| 2 | 1.321,06 | 30,01 | 28,28 | 31,10 | 157,9 | 5,078 |
| 4 | 1.480,48 | 40,91 | 38,99 | 44,52 | 273,9 | 6,153 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo empaquetado ocupa 27,537 GB. Un chip Blackhole tiene 32 GB, por lo que 1 chip basta para el modelo con 4.096 tokens de contexto; con cache para 32K (29,5 GB) se necesitan 57,1 GB en total, es decir, al menos 2 chips.
- GPU recomendadas: no aplica; el formato de tiles Tensix esta pensado para Tenstorrent Blackhole (TT-QuietBox 2, `p300c`).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; los pesos no estan en GGUF ni en safetensors estandar. Seria necesario desempaquetar a BF16 con tensix_bfp para usar otra via, sin datos de rendimiento publicados.
- Opciones de despliegue: tensix-runner v0.4.0 o posterior; kernels via tensix-kernels v0.4.0; en oTensix el alias corto es `gemma4-it:31b`.
- Latencia y throughput: ver tabla de benchmarks; el primer arranque compila kernels y es mas lento.
- Energia: 4,541 J/token con 1 chip y 6,153 J/token con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix | 31B | 32K | Tiles Tensix (BFP4/BFP8) | Tenstorrent Blackhole | Apache 2.0 |
| google/gemma-4-31B-it | 31B | no disponible | BF16 (safetensors) | GPU/CPU convencional | Apache 2.0 |
| Otras cuantizaciones de gemma-4-31B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos cuantizados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son tiles Tensix empaquetados; no se cargan con `transformers` estandar pese al tag `safetensors`, y requieren tensix-runner o desempaquetado previo.
- La cuantizacion a `bfloat4_b` en MLP introduce perdida de fidelidad: KL media de 0,05998 y Top-1 del 92,25 % frente a BF16.
- Rendimiento de decodificacion bajo (17,92 tok/s con 1 chip); el modo traced requiere compilacion previa de kernels en el primer arranque.
- Contexto largo (32K) exige al menos 2 chips por el tamano de la cache (29,5 GB).
- La evaluacion de fidelidad solo cubre ingles y coreano; no hay datos de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.
- El proyecto es comunitario e independiente, sin soporte ni afiliacion con Tenstorrent Inc.
- Licencia Apache 2.0 heredada del base model; deben respetarse los terminos de Google para gemma-4-31B-it y citarlo segun indica el NOTICE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
