# Xylolabs/Ornith-1.5-9B-Mobilint-ARIES

## Resumen

Ornith-1.5-9B-Mobilint-ARIES es una version cuantizada en formato `.mxqpack` del modelo de texto `ornith-ai/Ornith-1.5-9B`, empaquetada por Xylolabs para ejecutarse en la NPU Mobilint ARIES (MLA100). El empaquetado aplica cuantizacion de pesos en 8 bits con activaciones en 16 bits (`w8a16o16`) y una granularidad global de grupo 8, lo que comprime el modelo hasta un fichero de 10,07 GB que requiere 7,43 GiB de DRAM en la NPU.

El modelo resultante conserva la licencia MIT del original y se distribuye a traves de la libreria `mobilint`, con runtime `mblt-open-runtime` (`aries-rt` en version 0.7.1 o superior) y driver `aries-open-driver` (0.2.0 o superior) sobre Linux x86-64. Es relevante porque demuestra la ruta para desplegar un modelo de ~9.000 millones de parametros en aceleradores NPU de bajo consumo (23,2 W durante la decodificacion) manteniendo una fidelidad alta respecto al original en FP32 (KL de 0,0036 y 0,0034 sobre WikiText-2 y chat, y precision top-1 del 98,4 % y 98,0 %).

El autor indica que el modelo base esta construido sobre la arquitectura Qwen3.5, según la licencia upstream Apache 2.0 incluida en el repositorio. El repositorio ocupa 10,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (heredada del modelo base ornith-ai/Ornith-1.5-9B); el repositorio lo etiqueta como `qwen3_5` |
| Parametros totales | ~9.000 millones (inferido de la nomenclatura `9B`; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos a 8 bits, activaciones a 16 bits, salida a 16 bits (`w8a16o16`) con granularidad global de grupo 8, en contenedor `.mxqpack` |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo original heredado en MIT); componentes upstream Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | `.mxqpack` (paquete propietario del runtime Mobilint `aries-rt`); fichero `ornith15_9b_w8a16o16_global8.mxqpack` de 10,07 GB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo original ni del paquete cuantizado: no se proporcionan datos como numero de tokens, composicion del dataset, fases de preentrenamiento, SFT, RLHF o DPO. Lo unico documentado es la relacion de linaje: el modelo se empaqueta desde `ornith-ai/Ornith-1.5-9B` (revision `489cb97981b8654bcfcf30ce1f94ed1b62e07b53`) y el propio paquete se etiqueta como `qwen3_5`, con la licencia upstream de Qwen3.5 (Apache 2.0) incluida en el repositorio como `UPSTREAM_QWEN_LICENSE`. Es, por tanto, una arquitectura transformer de la familia Qwen3.5.

La innovacion tecnica documentada es el pipeline de cuantizacion y empaquetado: un build `w8a16o16` con agrupacion global 8, medido contra el original en FP32. Los datos de fidelidad publicados en la model card son una perdida KL de 0,0036 sobre WikiText-2 y 0,0034 en chat (256 tokens, cuanto menor mejor), con precision top-1 del 98,4 % y 98,0 % respectivamente en esas mismas evaluaciones.

## Capacidades

- Generacion de texto en modo chat mediante la interfaz `pack-llm --chat` del runtime `aries-rt`.
- Modo de razonamiento controlable: por defecto responde directamente; el parametro `--thought-stub false` activa el pensamiento. La model card menciona "etiquetas think" asociadas a este modo.
- Generacion con limite explicito de tokens (`--max-tokens 512` en el ejemplo oficial).
- Cuantizacion de 8 bits de pesos con activaciones de 16 bits que preserva la precision top-1 por encima del 98 % respecto al FP32.
- Ejecucion en NPU Mobilint ARIES (MLA100) con 7,43 GiB de DRAM.
- El resto de capacidades del modelo base (codigo, matematicas, tool calling, agentes, multilingue) no estan documentadas en la model card: no disponible.

## Casos de uso

- Inferencia de bajo consumo en edge: el paquete consume 23,2 W durante la decodificacion y cabe en 7,43 GiB de DRAM de la NPU, por lo que es adecuado para servidores pequenos o dispositivos remotos donde el consumo importa.
- Chat local con razonamiento opcional: con `--chat` y el interruptor de pensamiento (`--thought-stub false`) se puede exprimir un modo directo de baja latencia y un modo razonado cuando la tarea lo exige.
- Despliegue en Windows/Linux con NPU dedicada: el runtime Linux x86-64 documentado permite integrar el modelo en estaciones de trabajo con ARIES acoplada por USB4 (la propia card indica que las medidas se tomaron con la tarjeta en un dock USB4).
- Prototipado rapido de asistentes de dominio: el fichero `.mxqpack` se descarga con `hf download` y se lanza con una sola orden `aries-rt pack-llm`, lo que agiliza entornos de evaluacion de precisión de 8 bits frente a alternativas GPU.
- Comparativa de calidad de cuantizacion: los ficheros `accuracy-by-size.csv`, `BENCHMARKS.md` y `MANIFEST` del repo permiten reproducir evaluaciones KL y top-1 frente al FP32 original, util para decidir el tamano de compresion aceptable.
- Integracion agente automatizada: la model card propone un prompt de arranque rapido para agentes de codigo ("Run … with mblt-open-runtime. Follow 'Slowstart for humans' on its card"), que ejecutan la instalacion y la descarga de forma automatica.
- Uso comercial con licencia MIT: al mantener MIT sobre el modelo base y Apache 2.0 sobre el componente Qwen3.5, se puede usar en productos comerciales siempre que se cumplan los ataques de atribucion de ambas licencias (avisos de copyright y NOTICE).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fichero evaluado | `ornith15_9b_w8a16o16_global8.mxqpack` |
| Tamano | 10,07 GB |
| DRAM en NPU | 7,43 GiB |
| KL frente a FP32, WikiText-2 | 0,0036 |
| KL frente a FP32, chat | 0,0034 |
| Top-1, WikiText-2 | 98,4 % |
| Top-1, chat | 98,0 % |
| Tokens por segundo (decode) | 7,12 tok/s |
| Tiempo al primer token | 1.004 ms |
| Consumo durante decode | 23,2 W |
| Condiciones | 512 tokens generados tras un prompt de 128 tokens, tarjeta en dock USB4; la KL se mide sobre 256 tokens contra el original en FP32 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son unicamente metricas de fidelidad respecto al FP32 original y de rendimiento del runtime.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) obligatoria: el paquete `.mxqpack` no es un formato generico y no carga en GPU ni en CPU sin el runtime `aries-rt`.
- DRAM en la NPU: 7,43 GiB segun la model card.
- Almacenamiento: fichero de 10,07 GB; repositorio completo de 10,1 GB.
- Consumo medido: 23,2 W en fase de decode.
- Software: Linux x86-64, `aries-open-driver` >= v0.2.0 y `mblt-open-runtime` entregando `aries-rt` >= v0.7.1; instalacion con el script oficial `install.sh --prebuilt --version v0.7.1`.
- No cabe en GPU de consumo (RTX 4090, etc.) sin reconversion a un formato alternativo, que no esta documentada.
- Opciones de despliegue: `aries-rt pack-llm` del repositorio `XylolabsInc/mblt-open-runtime`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 7,12 tok/s en decode y 1.004 ms hasta el primer token, con la tarjeta en un dock USB4.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Hardware objetivo | Precisión frente a FP32 | Licencia |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Mobilint-ARIES (este) | `.mxqpack` w8a16o16 | 10,07 GB, 7,43 GiB DRAM | NPU Mobilint ARIES (MLA100) | KL 0,0036 / 0,0034, top-1 98,4 % / 98,0 % | MIT (upstream Apache 2.0) |
| ornith-ai/Ornith-1.5-9B | pesos del hub original (FP16/FP32 segun revision) | no disponible | GPU/CPU generica | referencia | MIT |
| Otros modelos Qwen3.5 de ~8-9B cuantizados | no disponible | no disponible | GPU | no disponible | Apache 2.0 |

No se han provisto datos de modelos comparables en la busqueda disponible; solo se puede contrastar con el modelo base del propio linaje.

## Limitaciones y advertencias

- El paquete solo esta soportado por la NPU Mobilint ARIES (MLA100) y el runtime `aries-rt` en Linux x86-64; no es portable a otras plataformas con los formatos habituales (GGUF, safetensors, etc.).
- La model card no documenta idiomas soportados, longitud de contexto, politicas de seguridad, sesgos ni tasas de alucinacion del modelo base.
- La fidelidad se ha medido con KL y top-1 sobre WikiText-2 y chat (256 tokens); no hay evaluaciones sobre tareas generativas (codigo, matematicas, tool calling), por lo que el impacto de la cuantizacion en esas tareas es desconocido.
- Aviso legal explicito del autor: proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- Las metricas de velocidad (7,12 tok/s, 1.004 ms al primer token) se midieron con una configuracion concreta (dock USB4, prompt de 128 tokens, 512 tokens generados); en otra configuracion pueden variar.
- Licencia MIT y Apache 2.0: el uso comercial es posible, pero exige conservar avisos de copyright, el NOTICE y la licencia upstream de Qwen3.5.
- Modelo recien publicado (2026-12-29) y con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B (revision `489cb97981b8654bcfcf30ce1f94ed1b62e07b53`)
- Runtime `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime (v0.7.1)
- Driver `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver (v0.2.0)
- Proyecto Tensix BFP GPTQ (assets y referencia del pipeline): https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de benchmarks del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`
- Licencia: `LICENSE` (MIT) y `UPSTREAM_QWEN_LICENSE` (Apache 2.0); aviso en `NOTICE`
