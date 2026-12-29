# Xylolabs/Llama-3.2-3B-Instruct-DX-M1

## Resumen

Llama-3.2-3B-Instruct-DX-M1 es un empaquetado de 8 bits (formato DXNN v9) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por Xylolabs y especificamente ajustado para ejecutarse en la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo base es un transformer denso de 3B parametros de Meta, orientado a instrucciones y conversacion, y aqui se entrega cuantizado en INT8 para un acelerador de muy bajo consumo.

El paquete incluye grafos de inferencia (prefill y decodificacion) y un tokenizador; no es un checkpoint generico de Hugging Face: requiere la libreria `dxrt` y el runtime de Xylolabs, que a la fecha de la ficha solo documenta soporte para Ubuntu 26.04 x86-64 con AVX2/FMA y la NPU DX-M1. La relevancia actual reside en que habilita un asistente de 3B parametros en hardware de borde, con 3,24 GiB de memoria de NPU para una ventana de contexto de 512 tokens segun los datos del autor.

La ventana de contexto practica en este empaquetado esta limitada a 512 tokens (aunque el modelo base admite hasta 128K); los benchmarks publicados por el autor miden latencia, throughput y fidelidad respecto al modelo original, no capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, base meta-llama/Llama-3.2-3B-Instruct), cuantizado INT8 en formato DXNN v9 para NPU DX-M1 |
| Parametros totales | 3B (modelo base; el paquete pesa 6,9 GB en el repo, incluyendo grafos y tokenizador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en este empaquetado (modelo base: hasta 128K segun documentacion de Llama 3.2) |
| Tipos de cuantizacion | INT8 (DXNN v9, 8-bit) |
| Idiomas soportados | no disponibles en la model card (el modelo base Llama 3.2 esta oficialmente soportado en 8 idiomas, segun Meta) |
| Licencia | llama3.2 (Llama 3.2 Community License + Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | DXNN pack (`.pack`/grafo DXRT); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de un artefacto de *deployment* y no de un modelo entrenado desde cero: el enunciado del autor indica que es un "8-bit DXNN v9 pack of meta-llama/Llama-3.2-3B-Instruct" (commit `0cb88a4f764b`), para DEEPX DX-M1 con dx-open-runtime. La cuantizacion a INT8 se genera con el tooling BFP-GPTQ de Xylolabs (repo `tensix-bfp-gptq`), pero la model card no detalla el dataset de calibracion, el metodo exacto de cuantizacion por capa ni si se aplica correccion de errores o descarga de activaciones.

El modelo base Llama 3.2 3B Instruct es un transformer denso con Grouped Query Attention, entrenado por Meta con ajuste por instrucciones (SFT) y optimizacion preferencial (RLHF/DPO), segun documentacion publica de Meta. No hay en la informacion proporcionada datos sobre tokens de preentrenamiento, mezcla del dataset o innovaciones especificas de entrenamiento; el cambio introducido por Xylolabs es exclusivamente de empaquetado e inferencia. Los grafos de prompt soportan un lote de 64 filas segun el changelog del 27 de diciembre de 2026.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato de chat oficial de Llama 3 (`start_header_id`, `eot_id`).
- Razonamiento y respuesta a instrucciones en el marco de un modelo de 3B parametros.
- Generacion de codigo y matematicas basicas (heredado del modelo base, con el limite de precision de un 3B cuantizado).
- Tool calling y function calling segun el formato instruct de Llama 3.2 (no documentado en la model card de este empaquetado).
- Capacidades multilingues segun el modelo base (8 idiomas oficiales de Llama 3.2), no verificadas en este pack.
- Capacidad especial: ejecucion en NPU DEEPX DX-M1 via dx-open-runtime, con modos `--prefill` y `--fast`, y control de `--ctx`, `--max-new`, `--threads`.

## Casos de uso

- Asistentes de borde en tiempo casi real: el paquete esta disenado para correr en la NPU DX-M1 con 3,24 GiB de memoria y 11,40 tok/s de decodificacion, lo que permite un chatbot local en dispositivos o kioscos sin GPU ni nube.
- Automatizacion de atencion al cliente en local: con la plantilla de chat oficial y hasta 512 tokens de contexto, encaja en mensajes cortos y respuestas de 128 tokens (el ejemplo de la model card).
- Clasificacion y resumen de textos cortos en dispositivos empotrados: el presupuesto de 512 tokens permite resumen de correos, titulares o transcripciones breves en hardware de bajo consumo.
- Prototipos y pruebas de concepto de edge computing: util para equipos que evaluan el SDK dx-open-runtime y la NPU DX-M1 con un modelo conocido antes de comprar hardware.
- Generacion de respuestas en entornos aislados (air-gapped): al ejecutarse integramente en local con hardware dedicado, encaja en entornos con restriccion de conectividad o de privacidad.
- Agente coherente con el propio empaquetado: la model card anima a pasar el prompt de quickstart a un agente de codigo, de modo que uno de los casos reales es servir de banco de pruebas para generacion automatizada de scripts de instalacion y reproducibilidad.
- Inferencia por lotes de baja latencia (64 filas) para clasificacion o generacion masiva de completados cortos, gracias a los grafos de prompt de 64 filas introducidos el 27/12/2026.

## Benchmarks y rendimiento

Datos publicados por el autor (DX-M1, contexto 512, 128 tokens de prompt y 128 de salida greedy, dx-open-runtime v0.7.4, 28 de diciembre de 2026):

| Metrica | Valor |
|---|---:|
| Primer token | 699,5 ms |
| Decodificacion | 11,40 tok/s (87,74 ms/token) |
| Memoria NPU | 3,24 GiB |
| WikiText-2 KL / top-1 | 0,00132 / 98,63% |
| Chat KL / top-1 | 0,00230 / 99,38% |
| Respuestas correctas | 26/33 |

Referencia adicional del autor: DEEPX v0.4.3 alpha reporta 590 ms al primer token en su propio PC. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (requerida; el pack DXNN v9 no esta pensado para ejecucion en CPU/GPU generica).
- Memoria de NPU: 3,24 GiB en el benchmark del autor con contexto 512.
- CPU host: Ubuntu 26.04 x86-64 con execucao AVX2/FMA, segun la guia de instalacion.
- Software: dx-open-runtime v0.7.4 (script de instalacion precompilado), libreria `dxrt`, y utilidades de la suite `dx-open-suite`.
- GPU: no aplica; no hay soporte documentado para CUDA/ROCm en este empaquetado.
- Cabe en consumer GPU: no procede; es un despliegue especifico para NPU.
- Latencia y throughput estimados: 699,5 ms hasta el primer token y 11,40 tok/s de decodificacion (greedy, contexto 512).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-DX-M1 (este) | 3B | 512 tokens (pack) | NPU DEEPX DX-M1, dxrt | llama3.2 | Repo Hugging Face + runtime Xylolabs |
| meta-llama/Llama-3.2-3B-Instruct (original) | 3B | hasta 128K | GPU/CPU genericos | llama3.2 | Repo oficial de Meta |
| Llama-3.2-3B-Instruct cuantizado en GGUF (terceros) | 3B | variable | CPU/GPU (llama.cpp) | llama3.2 | Repos comunitarios |
| Qwen2.5-3B-Instruct | 3B | 32K | GPU/CPU genericos | Apache-2.0 | Repo oficial de Alibaba |

No se han publicado en la informacion disponible resultados comparativos de rendimiento entre este pack y los modelos anteriores.

## Limitaciones y advertencias

- La ventana de contexto del empaquetado es de 512 tokens; no aprovecha los 128K del modelo base.
- La cuantizacion INT8 introduce una deriva medible: KL de 0,00132 en WikiText-2 y de 0,00230 en chat, con 26/33 respuestas correctas en la evaluacion del autor.
- Riesgo de alucinacion propio de un modelo de 3B parametros, agravado por la cuantizacion; no hay evaluaciones de robustez publicadas.
- Dependencia fuerte de hardware y software: solo documentado en Ubuntu 26.04 x86-64 con DX-M1 y runtime v0.7.4; no hay soporte anunciado en otros sistemas.
- Licencia: Llama 3.2 Community License con la Acceptable Use Policy de Meta; el uso comercial requiere revisar las restricciones del titular de los derechos (Meta), no de Xylolabs.
- Aviso de marcas del autor: proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.
- El repo incluye un NOTICE de cambios de empaquetado; conviene leerlo antes de redistribuir el pack.
- El changelog muestra cambios de grafos de prompt y de runtime con el tiempo (v0.7.4 el 28/12/2026); hay riesgo de rotura si se mezclan versiones de runtime y grafos.
- Descargas 0 y likes 0 en el momento de la ficha: no hay validacion de la comunidad ni comparativas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-deepx/
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso de Llama 3.2: https://www.llama.com/llama3_2/use-policy
