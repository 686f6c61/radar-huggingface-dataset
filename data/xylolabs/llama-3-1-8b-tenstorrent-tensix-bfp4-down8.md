# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una cuantizacion de meta-llama/Llama-3.1-8B publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo entrenado desde cero: son los pesos del Llama 3.1 8B original almacenados como tiles Tensix empaquetados, con una precision por carpeta, de modo que el hardware pueda ejecutar la inferencia a traves de la pila tt-metal, ttNN y tt-forge.

La variante BFP4 aplica `bfloat4_b` (block floating point de 4 bits) a las proyecciones de atencion y a las matrices gate y up del MLP, deja la proyeccion down del MLP en `bfloat8_b` y mantiene el resto de tensores en `bf16`. El empaquetado ocupa 6,985 GB y reporta un KL medio de 0,03860 frente al modelo original y la carpeta BFP8 (9,535 GB) reporta 0,00095.

Es relevante porque permite ejecutar un modelo de 8B con ventana de 128.000 tokens sobre aceleradores Tenstorrent en lugar de GPU, con mediciones publicadas de throughput (pp512, tg128) y eficiencia energetica (J/token) en Blackhole p300c, incluidos resultados con tensor parallel a 2 y 4 chips. La carpeta BFP8 prioriza fidelidad numerica; la BFP4 prioriza velocidad y consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del Llama 3.1 8B base, cuantizado en block floating point y empaquetado en tiles Tensix |
| Parametros totales | Modelo base Llama 3.1 8B; numero exacto de parametros del paquete no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No indicada en la informacion disponible; el modelo base Llama 3.1 8B soporta 128K tokens |
| Tipos de cuantizacion | `bfloat4_b` (atencion y MLP gate/up), `bfloat8_b` (MLP down en BFP4; atencion y MLP en BFP8), `bf16` para el resto; carpeta alternativa `bfp8-packed` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License, con Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); safetensors como formato declarado en la libreria `transformers`; descompresion a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.1 8B (transformer decoder-only con RoPE, GQA y MLP SwiGLU). No hay preentrenamiento ni ajuste por RLHF/DPO propio del autor: el trabajo de Xylolabs es exclusivamente de cuantizacion y empaquetado para el layout de tiles de Tensix. El esquema de cuantizacion es block floating point: bloques de valores que comparten exponente con mantisa reducida (`bfloat4_b` y `bfloat8_b`), lo que se adapta a las operaciones matriciales nativas de las unidades Tensix.

La innovacion concreta de esta ficha es la asignacion asimetrica de precision: la variante BFP4 penaliza mas el coste computacional de las matrices de atencion y de gate/up, y protege la proyeccion down del MLP con 8 bits, equilibrio que se traduce en el KL medio de 0,03860. La carpeta BFP8 mantiene todas las matrices de atencion y MLP en `bfloat8_b` y reduce el KL a 0,00095. Se documenta una correspondencia greedy-32 con `transformers` en 32 de 32 casos y una PCC minima por capa de al menos 0,999978 en las configuraciones 1c, 2c y BFP4 4c. No se indica el numero de tokens usado para calibrar la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en la linea del Llama 3.1 8B base.
- Razonamiento, codigo y matematicas heredados del modelo base, sujetos a la degradacion introducida por la cuantizacion BFP4.
- Multilingue en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion en modo traced decode en ttNN; el decode con MTP aparece desactivado en las mediciones publicadas.
- Paralelismo de tensor (tensor parallel) a 2 y 4 chips Blackhole.
- Capacidades de tool calling o modos de razonamiento extendido no verificadas en la informacion disponible para esta cuantizacion.

## Casos de uso

- Inferencia en hardware Tenstorrent: el paquete esta pensado para ejecutarse con `tensix-runner` sobre Wormhole o Blackhole, evitando GPU para el mismo modelo de 8B.
- Servicio con baja huella energetica: las mediciones en Blackhole p300c reportan 1,101 J/token con 1 chip en BFP4 y 1,564 J/token en BFP8, util para despliegues donde la eficiencia energetica es un criterio de seleccion.
- Comparacion de precisiones en produccion: permite desplegar BFP4 para latencia y BFP8 para fidelidad numerica sobre el mismo codigo, eligiendo la carpeta segun tolerancia al error.
- Escalado con tensor parallel: con 2 chips BFP4 se alcanzan 98,83 tokens/s en tg128 y con 4 chips 118,14 tokens/s, util para servir varios usuarios concurrentes en un rack Tenstorrent.
- Evaluacion de cuantizaciones en investigacion: los valores de KL medio (0,03860 frente a 0,00095) sirven como punto de referencia para medir el impacto de block floating point de 4 y 8 bits sobre Llama 3.1 8B.
- Prototipos multilingues: al cubrir en, de, fr, it, pt, hi, es y th, es adecuado para pruebas de generacion en espanol o hindi sin salir del hardware Tenstorrent.
- Pipeline de CI con decodificacion greedy reproducible: la coincidencia 32/32 con `transformers` permite usarlo como oraculo de salida textual en pruebas de regresion.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c con limite de 180 W por placa, batch 1 y decode traced normal (MTP desactivado), sobre tt-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| `bfp4-packed/` | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Metricas de fidelidad publicadas:

| Carpeta | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 6,985 | 0,03860 |
| `bfp8-packed/` | 9,535 | 0,00095 |

El KL cubre 8.184 posiciones de test de WikiText-2 y de Wikipedia en coreano (texto plano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, en las lineas Wormhole y Blackhole; las mediciones publicadas corresponden a Blackhole p300c (180 W por placa) y TT-QuietBox 2 con 1, 2 y 4 chips.
- Huella en disco: 6,985 GB para `bfp4-packed/` y 9,535 GB para `bfp8-packed/`; el repositorio completo ocupa 14,4 GB.
- No hay datos publicados de VRAM para GPU: el modelo esta empaquetado para Tensix y no se ofrece una version GGUF ni safetensors estándar en la model card; la descompresion a BF16 se realiza con `tensix-bfp-gptq`.
- Despliegue: `tensix-runner` (etiqueta v0.4.0 de `tensix-kernels`) y oTensix, donde el nombre corto es `llama3.1-base:8b`; tambien existe una guia en modelzoo.xylolabs.com.
- Latencia y throughput: segun la tabla anterior, entre 54,05 y 118,14 tokens/s en tg128 segun carpeta y numero de chips.
- La primera ejecucion compila los kernels y tarda mas que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 | 8B (base), cuantizado BFP4/BFP8 | No indicado (base 128K) | KL medio 0,03860; tg128 57,48 tokens/s en 1 chip Blackhole | Llama 3.1 Community License | Hugging Face, 12 descargas |
| Xylolabs Llama-3.1-8B-Tenstorrent-Tensix BFP8 (`bfp8-packed/`) | 8B (base), `bfloat8_b` | No indicado (base 128K) | KL medio 0,00095; tg128 54,05 tokens/s en 1 chip | Llama 3.1 Community License | Mismo repositorio |
| meta-llama/Llama-3.1-8B | 8B | 128K | Benchmark de tareas no incluido en esta informacion | Llama 3.1 Community License | Hugging Face |
| Otras cuantizaciones de Llama 3.1 8B para GPU (GGUF, AWQ, GPTQ) | 8B | 128K | No disponible en esta informacion | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce un KL medio de 0,03860, unas 40 veces mayor que el de BFP8; no es recomendable cuando la precision numerica sea critica.
- La carpeta BFP4 degrada mas las proyecciones de atencion y gate/up, lo que puede afectar tareas sensibles a la precision como matematicas o generacion de codigo, aunque no se publican benchmarks de tarea que lo cuantifiquen.
- El paquete esta atado al layout de tiles Tensix y a la pila tt-metal/ttNN/tt-forge; no es un checkpoint estandar que se pueda cargar directamente en vLLM, llama.cpp u Ollama.
- Las mediciones se tomaron con batch 1 y MTP desactivado; el throughput en produccion con batching o con MTP habilitado no esta documentado.
- Los tensores que no son de atencion ni MLP permanecen en `bf16`, por lo que el ahorro de memoria es parcial.
- El esquema de cuantizacion se calibro con texto de WikiText-2 y Wikipedia en coreano; el comportamiento en otros dominios o idiomas no se reporta.
- Herencia directa de los sesgos y el riesgo de alucinacion del Llama 3.1 8B base, sin evaluaciones de seguridad propias del autor.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: el uso comercial esta permitido con condiciones, no es una licencia permisiva sin restricciones.
- Proyecto comunitario independiente, sin afiliacion, respaldo o patrocinio de Tenstorrent Inc.
- El repositorio lleva 12 descargas y 0 likes; el soporte comunitario y el ecosistema de terceros son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
