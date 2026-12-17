# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Granite-3.3-8B-Instruct en formato BFP8 para aceleradores Tenstorrent Tensix es una cuantización comunitaria del modelo instruct de IBM, publicada por Xylolabs. El modelo base es un transformer denso de 8.000 millones de parámetros con licencia Apache 2.0, orientado a generación de texto, razonamiento, código y uso conversacional. Esta variante no cambia la arquitectura: reempaqueta los pesos en tiles Tensix con cuantización en bloque de punto flotante (`bfloat8_b`) para ejecutarse sobre NPUs Wormhole y Blackhole mediante TT-NN y `tt-metal`.

La relevancia de esta ficha radica en que permite ejecutar un modelo instruct de 8B en hardware Tenstorrent con una pérdida de calidad medida de 0,00262 de KL media frente a BF16 sobre 15.840 posiciones de texto en inglés y coreano. El repositorio ocupa 9,3 GB y se distribuye en safetensors empaquetados en formato propietario de tiles, no como pesos estándar de `transformers`, por lo que requiere el runtime `tensix-runner`.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: ibm-granite/granite-3.3-8b-instruct) |
| Parámetros totales | 8B (según el nombre del modelo base; recuento no verificado en el repo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BFP8: atención y MLP en `bfloat8_b`, resto en BF16, almacenado como tiles Tensix |
| Idiomas soportados | No disponibles en la metadata; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); desempacables a BF16 |

## Arquitectura y entrenamiento

La variante mantiene la arquitectura del modelo base Granite-3.3-8B-Instruct de IBM: un transformer denso de 8B parámetros. No se introduce ningún cambio estructural; el trabajo de Xylolabs consiste en una cuantización post-entrenamiento en bloque de punto flotante (`bfloat8_b`) aplicada a las capas de atención y MLP, dejando el resto de tensores en BF16. Los pesos resultantes se serializan como bytes de tiles Tensix consumibles directamente por TT-NN.

La evaluación de calidad reportada mide la divergencia KL media frente a BF16 sobre 15.840 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat, con un límite de 1,5 veces la referencia Q4_K_M. El valor obtenido es 0,00262. No se dispone de detalles sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en modo instruct siguiendo la plantilla de chat del modelo base.
- Razonamiento y respuesta conversacional multi-turno (capacidad heredada de Granite-3.3-8B-Instruct).
- Generación de código y matemáticas, según las capacidades del modelo base de IBM.
- Soporte multilingüe parcial: la evaluación de cuantización cubre inglés y coreano; el conjunto completo de idiomas del modelo base no está detallado en esta ficha.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole a través de `tensix-runner` sobre TT-NN 0.83.0 o superior.
- Desempacado a BF16 para inspección o conversión mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido específicas de esta variante.

## Casos de uso

- Inferencia en servidores Tenstorrent Blackhole (TT-QuietBox 2): el modelo está optimizado para ejecutarse en NPUs Tensix con 4.133 tok/s de prefill (pp512) y 26,6 tok/s de decode (tg128) a batch 1, lo que lo hace adecuado para despliegues en hardware Tenstorrent con consumo de 65,2 W en decode.
- Asistentes conversacionales autoalojados en infraestructura Tenstorrent: el formato instruct y la plantilla de chat permiten atender diálogos multi-turno en entornos con NPUs Wormhole o Blackhole sin depender de GPUs NVIDIA.
- Evaluación y benchmarking de cuantización BFP8: investigadores que comparan la fidelidad de `bfloat8_b` frente a BF16 pueden reproducir la métrica KL de 0,00262 sobre WikiText-2 y Wikipedia coreana.
- Prototipado de pipelines de inferencia con TT-NN: el paquete de tiles y `tensix-runner` sirven como referencia para integrar modelos de 8B en flujos `tt-metal` y `tt-forge`.
- Generación de texto en inglés y coreano: la evaluación de calidad cubre ambos idiomas, por lo que es una opción razonable para tareas de generación en esos idiomas sobre hardware Tenstorrent.
- Conversión y reempaquetado de pesos: el flujo de desempacado a BF16 con `tensix_bfp.packed` permite reutilizar los pesos en otras herramientas o verificar la integridad del empaquetado.
- Despliegue en entornos de bajo consumo: los 65,2 W medidos en decode a profundidad 4096 hacen viable la inferencia en nodos con restricciones energéticas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (p300c, batch 1, decode trazado sin MTP, `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0):

| Métrica | Valor |
|---|---|
| Prefill pp512 | 4.133 tok/s |
| Primer token (prompt de 512 tokens) | 123,9 ms |
| Decode tg128 | 26,6 tok/s |
| Decode a profundidad 4096 | 26,3 tok/s |
| Potencia en decode | 65,2 W |
| KL media frente a BF16 | 0,00262 (15.840 posiciones, inglés y coreano) |
| Tamaño empaquetado | 9,277 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). No está pensado para GPU convencionales en su formato empaquetado.
- VRAM estimada: no aplica en el formato Tensix; el paquete ocupa 9,277 GB en disco. Tras desempacar a BF16, el peso ronda los 16 GB, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles; el modelo requiere NPU Tenstorrent.
- Compatibilidad con GPU de consumo: no aplica en formato BFP8 Tensix; la versión BF16 desempacada podría ejecutarse en GPUs con memoria suficiente, pero no se documenta.
- Opciones de despliegue: `tensix-runner` (`e4361257` o superior) sobre TT-NN 0.83.0; desempacado con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- Latencia y throughput: 123,9 ms hasta el primer token con prompt de 512 tokens; 26,6 tok/s de decode a batch 1 en Blackhole p300c; 4.133 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8 | 8B | No disponible | Tiles Tensix BFP8 | Apache 2.0 | Hugging Face (95 descargas) |
| ibm-granite/granite-3.3-8b-instruct | 8B | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (modelo base oficial) |
| granite-3.3-8b-instruct en Q4_K_M (referencia citada) | 8B | No disponible | GGUF | Apache 2.0 | Usado como referencia de KL en la model card |

La comparativa se limita al modelo base y a la referencia Q4_K_M mencionada en la documentación; no se dispone de datos de benchmarks de tareas para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El formato de pesos es propietario de Tenstorrent (tiles Tensix); no se carga directamente con `transformers` pese a la etiqueta de la librería, y requiere `tensix-runner` `e4361257` o superior.
- La cuantización introduce una pérdida medible de calidad (KL media 0,00262 frente a BF16); en tareas sensibles a la precisión conviene validar frente al modelo base.
- El empaquetado normaliza -0.0 a +0.0, una diferencia menor pero documentada respecto al grid sin empaquetar.
- La evaluación de calidad se limita a inglés y coreano; el comportamiento en otros idiomas no está verificado en esta variante.
- No se documentan capacidades de tool calling, agentes o visión específicas de esta cuantización; deben validarse contra el modelo base.
- El proyecto es comunitario e independiente: no está afiliado ni respaldado por Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se detallan en `NOTICE` y deben conservarse.
- El recuento de parámetros de 8B proviene del nombre del modelo base y no está verificado en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md (en el repositorio de Hugging Face)
