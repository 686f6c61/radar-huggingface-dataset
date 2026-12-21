# Xylolabs/LFM3-1.7B-DX-M1

## Resumen

LFM3-1.7B-DX-M1 es una distribucion cuantizada y compilada de LiquidAI/LFM3-1.7B preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1. No es un modelo nuevo: los pesos provienen del modelo base de LiquidAI (1.700 millones de parametros, arquitectura Liquid Foundation Model) y se han convertido a grafos DXNN ejecutables mediante el runtime dx-open-runtime, con cuantizacion GPTQ de 6 bits en la mayoria de las matrices y 8 bits en las proyecciones de atencion y convolucion de la ruta de prompt; los embeddings permanecen en BF16 en el host.

El interes practico de esta ficha es que documenta un caso real de despliegue en acelerador de borde: el repositorio ocupa 3,1 GB, contiene 221 grafos DXNN y cabe en 2,41 GiB de memoria del dispositivo. Sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4) mide 278 ms hasta el primer token y 40,1 ms por token (24,9 tokens/s) con prompt de 128 tokens y generacion greedy de 128 tokens en lote 1.

La relevancia actual es doble: por un lado, muestra el estado de la cadena de herramientas para llevar un transformer de 1,7B a una NPU de bajo consumo con perdida de precision acotada (divergencia KL de 0,036 en chat y 0,047 en WikiText-2 frente a FP32); por otro, permite evaluar si un modelo de este tamano con cuantizacion agresiva mantiene calidad suficiente para inferencia local en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LiquidAI/LFM3-1.7B (familia Liquid Foundation Model), compilado a grafos DXNN para NPU DEEPX DX-M1; la arquitectura interna detallada del base no se especifica en la informacion disponible |
| Parametros totales | 1.700 millones (1.7B, segun el identificador y el modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ de 6 bits en la mayoria de pesos; 8 bits en proyecciones de atencion y convolucion de la ruta de prompt; embeddings en BF16 en host |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (campo license: other, license_name: lfm1.0) |
| Formato de pesos | Grafos DXNN (221 grafos) mas carpeta pack con tokenizer.json; no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento propio: es una conversion del checkpoint LiquidAI/LFM3-1.7B (revision f382538cba9c) a grafos DXNN para la NPU DX-M1. El proceso de conversion aplica cuantizacion GPTQ de 6 bits a la mayoria de las matrices y mantiene 8 bits en las proyecciones de atencion y convolucion usadas en la ruta de prompt, mientras que la capa de embeddings se queda en BF16 y se ejecuta en el host. El resultado son 221 grafos que ocupan 2,41 GiB en el dispositivo, lo que implica que la cuantizacion reduce el peso muy por debajo de los 3,4 GB que ocuparian 1,7B parametros en FP16.

La innovacion tecnica destacable no esta en el modelo sino en el pipeline de despliegue: el runtime dx-open-runtime expone un binario dx_open_llm con opciones de prefill por grafos de 128 filas (--prefill), reparto del trabajo de prompt entre hilos del host (--threads 4, que baja el tiempo al primer token de 303 ms a 278 ms) y modo --fast con el driver dxm1-open, ademas de un parametro de espera activa (--spin-us 2000) que afecta a la latencia. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en modo greedy o muestreo, con decodificacion token a token sobre la NPU.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base LFM3-1.7B, si bien no se documentan evaluaciones especificas en este repositorio.
- Prompt processing acelerado mediante grafos de 128 filas, pensado para entradas de hasta ese tamano por pasada.
- Ejecucion en hardware de borde: la inferencia se realiza en la NPU DX-M1 con el host encargado del tokenizador y de los embeddings en BF16.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no esta relleno.

## Casos de uso

- Inferencia local en dispositivos de borde: el modelo cabe en 2,41 GiB de memoria de una tarjeta DX-M1 M.2 y entrega 24,9 tokens/s, lo que permite generar respuestas de 128 tokens en unos 5 segundos sin depender de la nube en equipos con Ryzen 5 9600X o similares.
- Asistentes embebidos con presupuesto termico limitado: el benchmark se midio con arranques a 70 °C o menos, un regimen compatible con cajas cerradas o equipos industriales donde una GPU dedicada no es viable.
- Clasificacion y resumen de documentos cortos: con prompts de hasta 128 tokens procesados por los grafos de prefill, encaja en tareas de extraccion de campos, etiquetado o resumen de entradas breves en pipelines de ingestion.
- Prototipado de aplicaciones de texto en tiempo real: 278 ms hasta el primer token es un valor aceptable para interfaces conversacionales de un solo turno o para autocompletado asistido.
- Evaluacion de cuantizacion agresiva en produccion: la divergencia KL de 0,036 (chat) y 0,047 (WikiText-2) y la coincidencia top-1 del 92,7% y 88,2% permiten usar este repositorio como referencia para decidir si 6 bits GPTQ es suficiente en una tarea concreta.
- Despliegue de bajo consumo en kioscos o terminales: al no requerir GPU y ejecutarse sobre NPU con driver dxm1-open, es adecuado para terminales de atencion en punto de venta o paneles informativos con generacion de texto acotada.
- Integracion en suites de runtime propietarias: el binario dx_open_llm y el formato pack con tokenizer.json facilitan incrustar el modelo en aplicaciones C/C++ que ya usan dx-open-runtime.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6), host Ryzen 5 9600X, driver dxm1-open 3.2.2, 128 tokens de prompt, 128 tokens de salida greedy, lote 1, mediana de 5 ejecuciones iniciadas a 70 °C o menos:

| Metrica | Valor |
|---|---:|
| Tiempo hasta el primer token | 278 ms |
| Tiempo por token de salida | 40,1 ms (24,9 tokens/s) |
| Memoria del dispositivo | 2,41 GiB (221 grafos) |
| Divergencia KL frente a FP32, chat / WikiText-2 | 0,036 / 0,047 |
| Coincidencia top-1 frente a FP32, chat / WikiText-2 | 92,7% / 88,2% |

Notas del autor: las filas de precision evaluan la ruta de los tokens generados (grafos de decode); los grafos de prompt obtienen 0,028 / 0,031 de divergencia KL. Con un solo hilo en el host, el tiempo hasta el primer token sube a 303 ms. No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe Gen3 x4), con firmware 2.7.6 y driver dxm1-open 3.2.2 para el modo --fast.
- Memoria del dispositivo: 2,41 GiB para los 221 grafos DXNN; el repositorio completo ocupa 3,1 GB en disco.
- Host: se probo con un Ryzen 5 9600X; se recomienda al menos 4 hilos para el prefill (--threads 4) y memoria suficiente para los embeddings en BF16.
- No cabe en GPU de consumo en este formato: los pesos estan en grafos DXNN, no en safetensors ni GGUF, por lo que no se puede cargar directamente en llama.cpp, Ollama, vLLM o TGI.
- Despliegue: binario dx_open_llm de dx-open-runtime, con soporte de --prefill, --fast y --spin-us; el flujo de uso esta documentado en el Model Zoo de Xylolabs y en el repositorio dx-open-suite.
- Latencia y throughput: 278 ms al primer token y 24,9 tokens/s en las condiciones del benchmark; no hay datos de latencia para otros tamanos de prompt o lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-DX-M1 | 1,7B | no disponible | Grafos DXNN para NPU DX-M1, GPTQ 6/8 bits | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | Pesos originales del modelo base | LFM Open License v1.0 | Hugging Face (modelo base) |
| Cuantizaciones GGUF de LFM3-1.7B | 1,7B | no disponible | GGUF para CPU/GPU via llama.cpp | LFM Open License v1.0 | no disponible en la informacion proporcionada |

La comparativa se limita al mismo modelo base en distintos formatos: este repositorio no compite en calidad con otros modelos, sino en portabilidad hacia una NPU concreta. No se dispone de datos de benchmarks de los formatos alternativos para comparar rendimiento.

## Limitaciones y advertencias

- Dependencia de hardware: solo se ejecuta en NPU DEEPX DX-M1 con el runtime dx-open-runtime; no es utilizable en GPU, CPU o Apple Silicon sin reconvertir los pesos.
- Cuantizacion agresiva: 6 bits GPTQ en la mayoria de matrices provoca una divergencia KL de 0,036-0,047 y una coincidencia top-1 del 88,2-92,7% frente a FP32, lo que puede degradar tareas sensibles a la precision (codigo, matematicas, hechos raros).
- Contexto no documentado: no se indica la longitud de contexto del modelo base ni si los grafos de prefill de 128 filas limitan el prompt efectivo; conviene verificarlo antes de usarlo con entradas largas.
- Idiomas no declarados: el campo de idiomas esta vacio en el repositorio, por lo que no hay garantia de calidad fuera del idioma principal del modelo base.
- Licencia: LFM Open License v1.0 con campo license: other; hay que revisar LICENSE y NOTICE antes de uso comercial, ya que puede incluir condiciones especificas de atribucion o restricciones.
- Proyecto comunitario: el autor declara no estar afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Madurez: repositorio con 0 descargas y 0 likes, creado en diciembre de 2026; no hay evidencia de uso en produccion ni de soporte a largo plazo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta conversion; al tratarse de un modelo de 1,7B cuantizado, el riesgo es mayor que en modelos de mayor tamano.
- Sin datos de sesgo: no se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision del modelo base usada: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Suite dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
