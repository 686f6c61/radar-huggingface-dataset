# Xylolabs/Llama-3.2-3B-Instruct-DX-M1

## Resumen

Llama-3.2-3B-Instruct-DX-M1 es un paquete de pesos cuantizados en INT8 del modelo meta-llama/Llama-3.2-3B-Instruct (revision `0cb88a4f764b`), empaquetado por Xylolabs en formato DXNN v9 para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo ni un fine-tuning: es una conversión de despliegue orientada a aceleradores de bajo consumo, no a GPU de datacenter.

El modelo base es un transformer denso de 3.200 millones de parámetros con 128.000 tokens de contexto, entrenado por Meta para instrucciones generales, razonamiento y código. El paquete DX-M1 lo adapta a un formato de ejecución específico (pack + grafos + directorio de prefill) con cuantización INT8, pensado para integrarse en dispositivos con NPU DEEPX DX-M1 en formato M.2.

Su relevancia es acotada pero concreta: demuestra la viabilidad de ejecutar un LLM de 3B en una NPU de borde con un footprint de 3,00 GiB en decodificación y 5,64 GiB con prefill de 16 tokens, a unos 10 tok/s de decodificación y 1.080,8 ms de TTFT. Es material de interés para ingeniería de despliegue en edge, no para investigación de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only), empaquetado DXNN v9 |
| Parametros totales | 3B (modelo base: Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; el ejemplo de uso del paquete emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Licencia Comunitaria de Llama 3.2) |
| Formato de pesos | DXNN v9 pack (directorio `pack`, `graphs`, `prefill_s16`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only denso de Meta con atención por grupos (GQA) y 128.000 tokens de contexto, afinado con instrucciones y con datos de preferencia (RLHF/DPO) en el proceso de Meta. Xylolabs no ha entrenado el modelo: ha realizado una cuantización INT8 y una compilación a grafos DXNN v9 para la NPU DEEPX DX-M1, con soporte de prefill en bloques de 16 tokens (`S = 16`).

La innovación técnica del paquete no está en la arquitectura del modelo sino en el pipeline de despliegue: compilación a supergrafos DXNN, runtime en Rust (`dx_open_llm`) y un esquema de ejecución con `--fast` y `--fast-math` orientado a reducir latencia en hardware de borde. No se dispone de información sobre el método exacto de cuantización (calibración, granularidad por canal o por tensor) ni sobre el número de tokens de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Generación de texto e instrucciones en el modelo base Llama 3.2 3B Instruct.
- Razonamiento de varios pasos y resolución de problemas de complejidad media.
- Generación y depuración de código (capacidad heredada del modelo base).
- Matemáticas básicas e intermedias (capacidad heredada del modelo base).
- Soporte multilingüe según el modelo base (8 idiomas oficiales), aunque la model card del paquete no lo detalla.
- Tool calling / function calling: no documentado en la model card del paquete; el modelo base Llama 3.2 Instruct lo soporta.
- Modo de razonamiento explícito (etiquetas think): no disponible en este paquete.
- Visión y audio: no soportados (el modelo base es solo texto).
- Ejecución en NPU DEEPX DX-M1 con runtime dx-open-runtime y prefill por bloques.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el paquete está compilado específicamente para esta NPU, con un footprint de 3,00 GiB en decodificación que permite ejecutar el modelo en un módulo M.2 de bajo consumo sin GPU dedicada.
- Asistentes locales de texto en entornos con conectividad limitada: el modelo puede atender consultas y generar respuestas en local, sin depender de la nube, con unos 10 tok/s de decodificación.
- Clasificación y resumen de documentos en el dispositivo: con contexto configurable (el ejemplo usa 512 tokens), es adecuado para resumir correos, informes o tickets en un flujo de preprocesado local.
- Generación de código en herramientas de desarrollo embebidas: el modelo base tiene capacidad de código; en un IDE o pipeline local puede sugerir fragmentos y explicar errores sin enviar código a servicios externos.
- Automatización de atención al cliente en kioscos o terminales: conversaciones multi-turno con contexto corto a medio, ejecutadas en hardware dedicado y con latencia de primer token de aproximadamente 1,08 s.
- Prototipado de pipelines de IA en edge para validar latencia, consumo y precisión antes de escalar a hardware mayor: los benchmarks del paquete (KL de WikiText-2 de 0,03548 y KL de chat de 0,01206) permiten medir la pérdida de calidad frente al modelo original.
- Evaluación de la cadena de herramientas dx-open-runtime: el paquete sirve como referencia reproducible para integrar LLMs en el runtime Rust de Xylolabs.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en DEEPX DX-M1 M.2 con `dx_open_llm`, `dxm1-open 3.2.2`, 128 tokens de entrada y 128 de salida, decodificación greedy y mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Footprint (decodificacion) | 3,00 GiB |
| Footprint (con prefill S = 16) | 5,64 GiB |
| TTFT | 1080,8 ms |
| Velocidad de decodificacion | 10,05 tok/s (99,49 ms/tok) |
| WikiText-2 KL | 0,03548 (92,9 %) |
| Chat KL | 0,01206 (97,5 %) |
| Answer check | 24/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores miden fidelidad respecto al modelo base y rendimiento en la NPU, no capacidad del modelo.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2; el paquete DXNN v9 está compilado para esta arquitectura y no es portable a GPU sin reconversión.
- Footprint de memoria: 3,00 GiB en decodificación y 5,64 GiB con prefill de 16 tokens.
- GPU recomendadas: no aplica; el paquete no está pensado para ejecutarse en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, en el formato entregado; para ejecutar el modelo base Llama 3.2 3B en GPU de consumo sería necesario usar los pesos originales en safetensors o una conversión a GGUF, no este paquete.
- Opciones de despliegue: dx-open-runtime (rama `feat/dx-llm-supergraphs`), binario `dx_open_llm` compilado con Cargo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1080,8 ms y 10,05 tok/s de decodificación en DX-M1 M.2 con la configuración indicada.
- Hilos: el ejemplo de uso emplea `--threads 6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-DX-M1 | 3B | 128.000 (base); 512 en el ejemplo | DXNN v9 INT8 / NPU DEEPX DX-M1 | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 | safetensors / GPU, CPU | llama3.2 | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct en GGUF (cuantizaciones comunitarias) | 3B | 128.000 | GGUF / llama.cpp, CPU y GPU de consumo | llama3.2 | Amplia disponibilidad |
| Qwen2.5-3B-Instruct | 3B | 32.768 | safetensors, GGUF / GPU y CPU | Apache 2.0 | Hugging Face |

La comparativa relevante es de despliegue, no de capacidad: el paquete DX-M1 solo es útil si se dispone de una NPU DEEPX DX-M1. Para cualquier otro hardware, el modelo base original o una conversión GGUF ofrecen mayor portabilidad y la misma capacidad de modelo.

## Limitaciones y advertencias

- El paquete está acoplado a la NPU DEEPX DX-M1 y al runtime dx-open-runtime; no es ejecutable en GPU estándar sin reconversión.
- La cuantización INT8 introduce pérdida de calidad medible: KL de 0,03548 en WikiText-2 (92,9 %) y 0,01206 en chat (97,5 %) respecto al modelo base.
- El ejemplo de uso fija `--ctx 512`, muy por debajo de los 128.000 tokens del modelo base; el rendimiento con contextos largos en esta NPU no está documentado.
- La model card no detalla el método de cuantización ni los datos de calibración, lo que dificulta evaluar el sesgo introducido.
- Riesgo de alucinación inherente a un modelo de 3B; no se han publicado evaluaciones de fidelidad factual en este paquete.
- La licencia llama3.2 impone restricciones de uso comercial (política de uso aceptable de Llama 3.2 y umbral de 700 millones de usuarios mensuales para licencia automática); los pesos siguen bajo la licencia upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- No se documentan idiomas soportados en la model card del paquete; la cobertura multilingüe depende del modelo base.
- El repositorio ocupa 8,3 GB, coherente con un pack de grafos y prefill, no con pesos safetensors estándar.
- No hay soporte documentado de tool calling ni de modo de razonamiento explícito en este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (rama `feat/dx-llm-supergraphs`)
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del paquete: BENCHMARKS.md dentro del repositorio de Hugging Face
- Manifiesto del paquete: MANIFEST dentro del repositorio de Hugging Face
