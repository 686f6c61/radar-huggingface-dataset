# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix es una version cuantizada del modelo base Mistral-7B-v0.3 de Mistral AI, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent con arquitectura Tensix (Blackhole y Wormhole) mediante el stack tt-metal, ttnn y tt-forge. El modelo conserva la arquitectura transformer decoder-only de 7.000 millones de parametros del original, pero reemplaza los pesos en BF16 de las capas de atencion y MLP por tiles cuantizados en formatos block-floating-point propietarios de Tensix: `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits).

La relevancia de esta publicacion radica en que demuestra una via de despliegue de LLMs de 7B en hardware no-GPU con consumo moderado: el paquete `bfp4-packed` ocupa 4,466 GB y alcanza 89,21 tok/s de decodificacion sostenida en un unico chip Blackhole p300c con 86,4 W de consumo, lo que equivale a 0,969 J/token. El paquete `bfp8-packed` ofrece mayor fidelidad numerica (KL media de 0,00040 frente a BF16, frente a 0,01882 del formato de 4 bits) a cambio de mayor tamano (7,956 GB) y menor throughput.

El repositorio incluye dos carpetas de pesos empaquetados en tiles Tensix, scripts de ejecucion mediante `tensix-runner` y datos de benchmarks de rendimiento, potencia y energia en configuraciones de 1, 2 y 4 chips. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con pesos cuantizados a tiles Tensix |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base; no se especifica) |
| Tipos de cuantizacion | `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits) en block-floating-point; resto de tensores en BF16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only denso de 7.000 millones de parametros con atencion por ventanas deslizantes y GQA, publicado por Mistral AI bajo licencia Apache 2.0. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento (GPTQ) a formatos block-floating-point especificos de la arquitectura Tensix de Tenstorrent. Las capas de atencion y MLP se almacenan como tiles `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanecen en BF16.

Los pesos se distribuyen empaquetados (`packed`) y pueden desempaquetarse a BF16 mediante la herramienta `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. La evaluacion de fidelidad se realizo con KL divergence frente a BF16 sobre 8.184 posiciones de texto plano en ingles y coreano, obteniendo 0,01882 para `bfloat4_b` y 0,00040 para `bfloat8_b`. La decodificacion greedy coincide con Transformers en 32/32 casos, con una PCC minima por capa de al menos 0,999990. Los benchmarks se ejecutaron con `ttnn 0.83.0`, MTP desactivado, decodificacion trazada y batch 1.

## Capacidades

- Generacion de texto autoregresiva en modo decodificacion greedy, con coincidencia exacta verificada frente a Transformers en 32 de 32 casos.
- Razonamiento y generacion de codigo heredados del modelo base Mistral-7B-v0.3 (no se documentan capacidades adicionales especificas en esta publicacion).
- Ejecucion sobre aceleradores Tenstorrent Blackhole (TT-QuietBox 2) con escalado tensor-parallel a 2 y 4 chips.
- Soporte de dos niveles de precision seleccionables por carpeta (`bfp4-packed` y `bfp8-packed`) para equilibrar fidelidad y rendimiento.
- Desempaquetado de tiles a BF16 para inspeccion o conversion mediante `tensix_bfp.packed unpack`.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue de LLM de 7B en hardware Tenstorrent sin GPU: el paquete `bfp4-packed` cabe en 4,466 GB y se ejecuta en un unico chip Blackhole p300c con 86,4 W, lo que permite servir generacion de texto en entornos con restricciones de potencia o sin acceso a GPUs NVIDIA.
- Inferencia de bajo consumo energetico: con 0,969 J/token en configuracion de 1 chip `bfp4-packed`, el modelo es adecuado para cargas donde la eficiencia energetica por token es un criterio de seleccion, como despliegues en borde o centros de datos con presupuesto termico limitado.
- Servicio de generacion de texto en produccion con escalado horizontal: el escalado a 2 y 4 chips multiplica el throughput de prefill (de 4.008 a 8.946 tok/s en `bfp4-packed`) y de decodificacion (de 80,51 a 125,83 tok/s en tg128 d=0), permitiendo dimensionar la flota segun la carga.
- Evaluacion y prototipado de cuantizacion block-floating-point: los datos de KL divergence y los benchmarks publicados permiten comparar el impacto de `bfloat4_b` frente a `bfloat8_b` en tareas reales antes de adoptar un formato en produccion.
- Investigacion en hardware alternativo: el repositorio sirve como referencia reproducible para investigadores que quieran validar la fidelidad numerica de pesos cuantizados en Tensix frente a BF16 usando la coincidencia greedy 32/32 y la PCC por capa.
- Integracion en pipelines con `tensix-runner`: el comando `tensix-runner run` permite lanzar el modelo desde linea de comandos, lo que facilita su inclusion en scripts de evaluacion, generacion por lotes o pruebas de regresion.
- Desempaquetado y conversion de pesos: mediante `tensix_bfp.packed unpack` se pueden recuperar los tensores en BF16 para analisis, auditoria o conversion a otros formatos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| `bfp8-packed/` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| `bfp8-packed/` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 |

Metricas de fidelidad frente a BF16 (KL divergence media sobre 8.184 posiciones en ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP en `bfloat4_b`; resto BF16 | 4,466 | 0,01882 |
| `bfp8-packed/` | Atencion y MLP en `bfloat8_b`; resto BF16 | 7,956 | 0,00040 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix, validado en Blackhole p300c (TT-QuietBox 2) con `ttnn 0.83.0`.
- Memoria de dispositivo: el paquete `bfp4-packed` ocupa 4,466 GB empaquetado y el `bfp8-packed` 7,956 GB; el repositorio completo ocupa 11,9 GB.
- Escalado: soporta configuraciones de 1, 2 y 4 chips en tensor-parallel (TP2/TP4 con `FABRIC_1D_RING`).
- Consumo: 86,4 W (1 chip, `bfp4`), 151,3 W (2 chips, `bfp4`), 227,7 W (4 chips, `bfp4`); 78,7 W (1 chip, `bfp8`), 155,7 W (2 chips, `bfp8`), 249,5 W (4 chips, `bfp8`).
- No se documenta compatibilidad con GPU NVIDIA, AMD ni consumer GPU; el formato de pesos es especifico de Tensix y no es ejecutable directamente con vLLM, llama.cpp, Ollama ni TGI en su forma empaquetada.
- Opciones de despliegue: `tensix-runner` (version `ce67aea` o posterior) para ejecucion directa; `tensix_bfp.packed unpack` para desempaquetar a BF16.
- Throughput de referencia: 89,21 tok/s de decodificacion sostenida en 1 chip Blackhole con `bfp4-packed`; 133,35 tok/s con 2 chips; 134,58 tok/s con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix | 7.000 M | No disponible | Tiles Tensix `bfloat4_b`/`bfloat8_b`, hardware Tenstorrent | Apache 2.0 | Hugging Face, 52 descargas |
| mistralai/Mistral-7B-v0.3 (base) | 7.000 M | No disponible en esta ficha | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Mistral-7B-Instruct-v0.3 | 7.000 M | No disponible en esta ficha | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base es el hardware objetivo y el formato de pesos: la version de Xylolabs solo es ejecutable en aceleradores Tensix, mientras que el modelo base y la variante Instruct se despliegan en GPU mediante vLLM, TGI o llama.cpp. No hay datos de benchmarks estandar comparables en la informacion disponible para cuantificar la perdida de calidad frente a las alternativas en tareas como MMLU o HumanEval.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce una divergencia KL media de 0,01882 frente a BF16, sustancialmente mayor que la del formato `bfloat8_b` (0,00040); para tareas sensibles a la precision numerica conviene evaluar `bfp8-packed` o el modelo base en BF16.
- Los pesos estan empaquetados en tiles Tensix y no son directamente cargables por frameworks estandar de GPU; es necesario `tensix-runner` o desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- El modelo es una cuantizacion del base Mistral-7B-v0.3, no una variante instruida; no se documenta ajuste por instrucciones, RLHF ni DPO en esta publicacion.
- No se documentan capacidades de tool calling, function calling, agentes ni modo thinking; no deben asumirse.
- La evaluacion de fidelidad cubre solo 8.184 posiciones de texto plano en ingles y coreano; no hay evaluacion publicada en otros idiomas ni en tareas de razonamiento o codigo.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks se realizaron con batch 1, decodificacion greedy, MTP desactivado y `ttnn 0.83.0`; el rendimiento en otros lotes, configuraciones o versiones de software puede diferir.
- Riesgo de alucinacion inherente al modelo base Mistral-7B-v0.3, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio por los cambios introducidos respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
