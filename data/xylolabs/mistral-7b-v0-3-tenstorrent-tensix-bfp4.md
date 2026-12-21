# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs en formato de tiles Tensix (`bfloat4_b` y `bfloat8_b`) para su ejecucion en aceleradores Tenstorrent (arquitectura Tensix, incluyendo Blackhole). No es un modelo nuevo: es un checkpoint derivado del Mistral-7B-v0.3 oficial, reempaquetado para hardware de Tenstorrent mediante el ecosistema `tt-metal`/`ttnn` y la herramienta `tensix-runner`.

El repo contiene dos carpetas independientes: `bfp4-packed/` (4,466 GB empaquetados, atencion y MLP en `bfloat4_b`, resto de tensores en BF16) y `bfp8-packed/` (7,956 GB, atencion y MLP en `bfloat8_b`). La cuantizacion se realiza con block floating point (BFP), una tecnica que agrupa valores en bloques con exponente compartido, lo que reduce el error frente a cuantizacion escalar por tensor. Segun el autor, la divergencia KL media frente a BF16 es de 0,01882 para BFP4 y 0,00040 para BFP8 sobre 8.184 posiciones de texto plano en ingles y coreano.

Su relevancia es de nicho: sirve para desplegar un modelo de 7B en hardware Tenstorrent con un consumo y una latencia medidos (hasta 89,21 tok/s de decodificacion sostenida en un chip Blackhole `p300c` a 86,4 W con BFP4). No esta pensado para GPU convencionales ni para inferencia generica con transformers sin el runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-v0.3); pesos empaquetados como tiles Tensix con block floating point |
| Parametros totales | 7B (modelo base Mistral-7B-v0.3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 declara 32.768 tokens, pero este dato no aparece en la ficha del repo) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion y MLP; resto de tensores en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); conversibles a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only de 7.000 millones de parametros con atencion por ventana deslizante y atencion agrupada por consultas (GQA), entrenado por Mistral AI. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento a formato block floating point orientada a los tiles Tensix de Tenstorrent. En concreto, las capas de atencion y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanece en BF16.

La innovacion tecnica es el empaquetado BFP en tiles Tensix: los valores se agrupan en bloques que comparten exponente, lo que permite representaciones de 4 y 8 bits con menor perdida de precision que la cuantizacion uniforme. El autor reporta una KL media frente a BF16 de 0,01882 (BFP4) y 0,00040 (BFP8) sobre 8.184 posiciones de texto plano en ingles y coreano. En Blackhole `p300c`, la decodificacion greedy coincide con Transformers en 32 de 32 tokens en todas las configuraciones, con un PCC minimo por capa de 0,999990. No se menciona RLHF, DPO ni datos de entrenamiento adicionales; toda la informacion de entrenamiento corresponde al modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano segun la evaluacion del autor; el resto de idiomas no esta documentado en la ficha.
- Razonamiento, codigo y matematicas heredados del modelo base Mistral-7B-v0.3 (no se documentan evaluaciones especificas en este repo).
- Decodificacion greedy verificada token a token frente a Transformers (32/32 en todas las configuraciones probadas).
- Ejecucion en hardware Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`, con soporte de tensor parallel (TP2 y TP4) en Blackhole.
- Compatibilidad con `tensix-runner` para carga directa de tiles empaquetados y con `tensix_bfp.packed unpack` para reconstruir BF16.
- No se documenta soporte de tool calling, function calling, modo think, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un modelo de 7B en Blackhole `p300c` o configuraciones multi-chip (TP2/TP4) usando `tensix-runner`, con throughput medido de hasta 89,21 tok/s sostenidos en un chip con BFP4.
- Servicio de generacion de texto con restriccion energetica: el perfil BFP4 en un chip consume 86,4 W y 0,969 J/tok en decodificacion sostenida, adecuado para entornos donde la eficiencia energetica por token es el criterio principal.
- Evaluacion de cuantizacion BFP: el repo sirve como banco de pruebas para medir el impacto de `bfloat4_b` frente a `bfloat8_b` (KL 0,01882 frente a 0,00040) en tareas de texto en ingles y coreano.
- Prototipado de pipelines de IA en hardware no-GPU: integracion en flujos de investigacion que ya usan `tt-metal`/`ttnn` y necesitan un modelo de referencia de 7B con licencia permisiva.
- Preprocesado y generacion de texto en lote con prefill rapido: el rendimiento pp512 medido (4.008,45 tok/s en un chip con BFP4; 8.946,90 tok/s en cuatro chips) favorece escenarios de prompts largos con poca generacion.
- Reempaquetado y estudio de formatos Tensix: uso de `tensix_bfp.packed unpack` para convertir los tiles a BF16 y analizar el efecto de la cuantizacion en capas concretas.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y derivar de Mistral-7B-v0.3, puede servir como punto de partida si se descomprime a BF16, aunque el repo no documenta ese flujo.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| `bfp8-packed/` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| `bfp8-packed/` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 |

Calidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones en ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 4,466 | 0,01882 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 7,956 | 0,00040 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, en particular Blackhole `p300c` (180 W TDP) segun las mediciones del autor; tambien se menciona Wormhole como marca de Tenstorrent en el aviso de marcas, sin datos de rendimiento.
- VRAM en GPU convencional: no aplica; los pesos estan empaquetados como tiles Tensix y requieren el runtime `tensix-runner` o desempaquetado previo a BF16 con `tensix_bfp.packed unpack`.
- Tamano en disco: 4,466 GB para `bfp4-packed/` y 7,956 GB para `bfp8-packed/`; el repo completo ocupa 11,9 GB.
- Configuraciones multi-chip: soporte de tensor parallel TP2 y TP4 en Blackhole con `FABRIC_1D_RING`.
- Opciones de despliegue: `tensix-runner` (carga directa de tiles), `tt-metal`/`ttnn` 0.83.0, `tt-forge`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en un chip con BFP4 se alcanzan 89,21 tok/s sostenidos con 0,969 J/tok, y en cuatro chips 134,58 tok/s con 1,692 J/tok.
- Consumo: entre 78,7 W y 249,5 W segun carpeta y numero de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 (este) | 7B | No disponible | Tiles Tensix BFP4/BFP8, Tenstorrent Blackhole | Apache 2.0 | Hugging Face, 52 descargas |
| mistralai/Mistral-7B-v0.3 (base) | 7B | No disponible en esta ficha (el modelo base declara 32.768 tokens) | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, modelo oficial de Mistral AI |
| Mistral-7B-v0.3 cuantizado en GGUF (p. ej. Q4_K_M) | 7B | Igual que el base | GGUF, llama.cpp/Ollama, CPU y GPU consumer | Apache 2.0 | Amplia disponibilidad en la comunidad |

La comparativa se limita al modelo base y a cuantizaciones genericas de la comunidad; no se dispone de datos de otros modelos empaquetados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta atado al ecosistema Tenstorrent: sin `tensix-runner` o sin desempaquetar a BF16 no puede ejecutarse en GPU o CPU convencionales.
- La cuantizacion BFP4 introduce una divergencia KL de 0,01882 frente a BF16, unas 47 veces mayor que BFP8 (0,00040); para tareas sensibles a precision conviene usar `bfp8-packed/`.
- La evaluacion de calidad se limita a 8.184 posiciones de texto plano en ingles y coreano; no hay evaluaciones de tareas (razonamiento, codigo, matematicas) ni de otros idiomas.
- No se documenta la longitud de contexto efectiva de este empaquetado; debe verificarse frente al modelo base antes de usarlo en produccion.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido; no asumir esas capacidades.
- Riesgo de alucinacion heredado del modelo base Mistral-7B-v0.3, no mitigado por la cuantizacion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero debe citarse mistralai/Mistral-7B-v0.3 y revisar el archivo `NOTICE` con los cambios introducidos.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Los benchmarks de rendimiento se han medido en configuraciones concretas (batch 1, MTP desactivado, `ttnn 0.83.0`, relojes de fabrica) y pueden no trasladarse a otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
