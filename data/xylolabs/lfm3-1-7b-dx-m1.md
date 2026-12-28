# Xylolabs/LFM3-1.7B-DX-M1

## Resumen

LFM3-1.7B-DX-M1 es una distribucion cuantizada y compilada de LiquidAI/LFM3-1.7B preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No es un modelo entrenado desde cero, sino un paquete de grafos DXNN (221 grafos) y pesos que permiten la inferencia de un modelo de 1.7B de parametros en hardware de borde de bajo consumo, sin depender de una GPU dedicada.

El problema que resuelve es la brecha entre modelos pequenos de calidad razonable y aceleradores NPU con soporte limitado de operadores: Xylolabs publica los grafos ya compilados, los pesos cuantizados y un runtime abierto con CLI (`dx_open_llm`) para que el despliegue en una tarjeta DX-M1 sea reproducible. La relevancia actual esta en la tendencia de llevar inferencia de LLM a NPUs de borde, donde el cuello de botella es el soporte de software y no la capacidad de computo.

La cuantizacion es 6-bit GPTQ con proyecciones de atencion y convolucion en 8-bit para la ruta de prompt, manteniendo embeddings en BF16 en el host. El paquete ocupa 3.1 GB en el repositorio y 2.41 GiB en memoria de dispositivo. La ficha no dispone de datos sobre longitud de contexto nativa ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B; empaquetado como grafos DXNN para NPU DX-M1) |
| Parametros totales | 1.7B (segun nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ 6-bit (pesos); atencion y convolucion 8-bit para prompt; embeddings en BF16 en host |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | Grafos DXNN empaquetados (pack) + `tokenizer.json`; repo de 3.1 GB; runtime `dx-open-runtime` |
| Libreria | `dx-open-runtime` |
| Hardware objetivo | NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) |
| Memoria de dispositivo | 2.41 GiB (221 grafos) |
| Host minimo | Ubuntu 26.04 x86-64, AVX2/FMA, `dxm1-open` |
| Version del runtime referenciada | v0.7.2 (script de instalacion); benchmarks con v0.5.0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada en la ficha sobre la arquitectura interna de LFM3-1.7B (si es transformer, hibrilo SSM, etc.), ni sobre tokens de entrenamiento, composicion del dataset, post-entrenamiento (RLHF/DPO) o innovaciones tecnicas del modelo base. La model card solo indica que deriva de LiquidAI/LFM3-1.7B en el commit `f382538cba9c99c6706a608e91c567c7b530b751` y que se trata de un proceso de cuantizacion (`base_model_relation: quantized`).

Lo que si se documenta es la pipeline de empaquetado: el modelo se traduce a grafos DXNN ejecutables en la NPU DX-M1, con dos rutas diferenciadas (graficos de 128 filas para `--prefill` y graficos de decode), cuantizacion GPTQ a 6 bits excepto proyecciones de atencion y convolucion a 8 bits en la ruta de prompt, y embeddings mantenidos en BF16 en el host. El paquete contiene 221 grafos en total.

## Capacidades

- Generacion de texto autoregresiva mediante `dx_open_llm --lfm3`, con soporte de `--prefill` y `--max-new`.
- Formato de chat estilo ChatML: la model card muestra el uso de `im_start`, `im_end` y etiquetas think en el prompt de ejemplo, lo que sugiere soporte de modo de razonamiento por etiquetas think.
- Inferencia en NPU DX-M1 con reduccion de memoria a 2.41 GiB, apta para dispositivos de borde.
- Runtime abierto con CLI y libreria (`dx-open-runtime`), instalable mediante script en Ubuntu x86-64.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo en la informacion disponible.
- No se documenta longitud de contexto soportada ni limites de secuencia.

## Casos de uso

- Asistentes de chat locales en dispositivos de borde: el modelo puede gestionar conversaciones multi-turno en una NPU DX-M1 con 2.41 GiB de memoria de dispositivo, lo que permite integrar un LLM en equipos sin GPU dedicada. El prompt de ejemplo de la model card usa el formato ChatML con etiquetas think.
- Clasificacion y extraccion de informacion en tiempo real: con 268 ms hasta el primer token y 40.1 ms por token, es adecuado para tareas de extraccion de campos o resumen de documentos cortos en pipelines de borde donde la latencia es aceptable para procesamiento por lotes.
- Generacion asistida en herramientas de escritorio: al ejecutarse sobre una NPU de bajo consumo en un host x86-64 con AVX2/FMA, puede alimentar autocompletado o reescritura de texto en aplicaciones de escritorio sin saturar la CPU.
- Prototipado de pipelines con runtime abierto: `dx-open-runtime` y las instrucciones de instalacion publicadas permiten reproducir un entorno de inferencia completo para evaluar la NPU DX-M1 antes de comprometerse con un despliegue mayor.
- Automatizacion mediante agentes de codigo: la model card incluye un prompt pensado para que un agente de programacion instale y ejecute el modelo, lo que facilita la integracion en entornos de desarrollo automatizados.
- Evaluacion comparativa de cuantizacion GPTQ en NPU: los datos de KL divergence (0.036/0.047) y top-1 agreement (92.7%/88.2%) frente a FP32 permiten usar este paquete como referencia al evaluar otros modelos cuantizados para DX-M1.
- Inferencia en servidores de bajo coste con multiples tarjetas DX-M1: al no requerir GPU, se puede escalar horizontalmente con tarjetas M.2 y hosts economicos para cargas de generacion de texto moderadas.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.8.1), host Ryzen 5 9600X, driver `dxm1-open` 3.2.2, 128 tokens de prompt y 128 de salida greedy, batch 1, runtime v0.5.0, media de 4 ejecuciones iniciadas a 70 °C o menos:

| Metrica | Valor |
|---|---|
| Time to first token | 268 ms |
| Time per output token | 40.1 ms (24.9 tokens por segundo) |
| Memoria de dispositivo | 2.41 GiB (221 grafos) |
| KL divergence vs FP32 (chat / WikiText-2) | 0.036 / 0.047 |
| Top-1 agreement vs FP32 (chat / WikiText-2) | 92.7% / 88.2% |
| Prefill con `--prefill`, 4 threads, spin-us 2000 | 303 ms hasta el primer token (firmware 2.7.6, runtime v0.1.0 de desarrollo, mediana de 5 ejecuciones) |

Notas de la model card: las filas de accuracy puntuan la ruta de los tokens generados (grafos de decode); los grafos de prompt puntuan 0.028 / 0.031. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks similares en la informacion disponible.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4). Es el hardware objetivo y no se documenta soporte para otras NPU o GPU.
- Memoria de dispositivo: 2.41 GiB ocupados por los 221 grafos del paquete.
- Host: Ubuntu 26.04 x86-64 con AVX2/FMA, driver `dxm1-open` y `curl`. Los benchmarks se midieron en un Ryzen 5 9600X.
- No se documenta ejecucion en GPU de consumo (RTX 4090, etc.) ni en A100/H100; el paquete es especifico de DX-M1.
- Despliegue: `dx-open-runtime` v0.7.2 via `install.sh --prebuilt --version v0.7.2`; descarga con `huggingface-hub`; ejecucion con `dx_open_llm --lfm3 --pack model/pack --graphs model/graphs`.
- Latencia y throughput: 268 ms hasta el primer token y 24.9 tokens por segundo en la configuracion de benchmark.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| LFM3-1.7B-DX-M1 (Xylolabs) | 1.7B | No disponible | GPTQ 6-bit / 8-bit attn-conv | NPU DX-M1 | LFM Open License v1.0 | 24.9 tok/s en DX-M1; top-1 agreement 92.7% |
| LiquidAI/LFM3-1.7B | 1.7B | No disponible en esta ficha | No cuantizado (FP) | GPU/CPU | LFM Open License v1.0 | No disponible en esta ficha |
| Otros paquetes cuantizados GPTQ de modelos 1.7B | 1.7B | No disponible | GPTQ | GPU | Variable | No disponible |

No hay comparativas de rendimiento directo con modelos alternativos en la informacion proporcionada. La diferencia clave frente al modelo base es el destino de ejecucion: DX-M1 en lugar de GPU/CPU, con una perdida de fidelidad medida en KL divergence 0.036-0.047 y un 92.7% de acuerdo top-1 en chat.

## Limitaciones y advertencias

- **Hardware muy especifico**: el paquete solo se ejecuta en la NPU DEEPX DX-M1 con `dx-open-runtime`. No es portable a GPU, CPU ni otras NPU sin reconversion.
- **Perdida de fidelidad por cuantizacion**: KL divergence frente a FP32 de 0.036 (chat) y 0.047 (WikiText-2), con 92.7% y 88.2% de acuerdo top-1. Puede degradar tareas sensibles a precision numerica o razonamiento largo.
- **Repositorio con 0 descargas y 0 likes** en el momento de redactar la ficha, creado el 14 de diciembre de 2026 y actualizado el 27 de diciembre de 2026: es un paquete muy reciente, con poca validacion comunitaria.
- **Dependencias de version exactas**: los scripts citan `dx-open-runtime` v0.7.2 y `dxm1-open` 3.2.2, y Ubuntu 26.04; incompatibilidades de version pueden romper el flujo.
- **Licencia LFM Open License v1.0**: es una licencia "other" con terminos propios; hay que revisar el fichero LICENSE y NOTICE antes de uso comercial.
- **Sin datos de contexto ni idiomas**: no se puede garantizar el comportamiento en conversaciones largas ni en idiomas distintos del entrenado.
- **Aviso de marcas**: proyecto comunitario independiente de Xylolabs, no afiliado ni respaldado por DEEPX Co., Ltd. DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- **Riesgo de alucinacion**: no se documenta ninguna mitigacion especifica en la informacion disponible.
- **Rendimiento medido en condiciones concretas** (tarjeta M.2, PCIe Gen3 x4, host Ryzen 5 9600X, firmware 2.8.1): el throughput puede variar en otros hosts o configuraciones termicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime (tag v0.7.2): https://github.com/XylolabsInc/dx-open-runtime
- Repositorio dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
- Fichero BENCHMARKS.md y LICENSE referenciados en la model card (en el repositorio de Hugging Face del modelo).
