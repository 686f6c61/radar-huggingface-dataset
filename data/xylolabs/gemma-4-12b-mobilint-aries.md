# Xylolabs/gemma-4-12B-Mobilint-ARIES

## Resumen

Xylolabs/gemma-4-12B-Mobilint-ARIES es un paquete cuantizado del modelo base google/gemma-4-12B, empaquetado en formato `.mxqpack` para ejecutarse en la NPU Mobilint ARIES (MLA100) mediante el compilador `aries-open-compiler` y el runtime `aries-open-runtime`. Lo publica Xylolabs Inc. como proyecto comunitario independiente, sin afiliacion con Mobilint, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de desplegar un LLM de 12B de parametros (solo decodificador de texto, modelo base preentrenado) en hardware de inferencia de bajo consumo: ofrece dos variantes, una W8A16 Global8 de 13,07 GB que ocupa 11,18 GiB de DRAM en la NPU y otra W4A16 mixta con pesos W8 selectivos de 10,48 GB que ocupa 8,77 GiB. En una MLA100 por PCIe 4.0 x8 alcanza 4,89 tok/s (W8A16) y 6,13 tok/s (W4A16) con un consumo medido de 25 W.

Es relevante ahora porque demuestra un flujo completo de cuantizacion y empaquetado para una NPU dedicada con numeros verificables de calidad (KL de 0,0020 frente a FP32 y 72,4 % en MMLU para la variante W8A16), algo poco comun en el ecosistema de aceleradores especializados. La ventana de contexto y la arquitectura interna del modelo base no figuran en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base preentrenado, segun el paquete derivado) |
| Parametros totales | 12B (derivados del nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 Global8 y W4A16 mixta con W8 selectivo en capas criticas |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (Mobilint ARIES / MLA100) |

Tamano del repositorio: 23,5 GB. Variante W8A16: 13,07 GB en disco, 11,18 GiB de DRAM en la NPU. Variante W4A16: 10,48 GB en disco, 8,77 GiB de DRAM en la NPU.

## Arquitectura y entrenamiento

El artefacto es una distribucion cuantizada del modelo google/gemma-4-12B en su revision `1a2c772939`, que el autor identifica como modelo base preentrenado y solo decodificador de texto. No se describe en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, uso de MoE, datos de entrenamiento, regimen de ajuste como RLHF o DPO), por lo que esos datos deben consultarse en la ficha original de Google.

La innovacion del paquete esta en el flujo de cuantizacion y empaquetado para NPU: se generan bundles `.mxqpack` con el `aries-open-compiler` (v0.1.0) para ejecutarse sobre `aries-open-runtime` (v0.1.5 o superior) y `aries-open-driver` (v0.1.0). La variante W8A16 usa cuantizacion de pesos a 8 bits con activaciones a 16 bits y agregacion Global8; la variante W4A16 emplea pesos a 4 bits con activaciones a 16 bits y promueve a W8 los pesos mas sensibles con un esquema mixto. El prefill esta optimizado por lotes con `M=128` en configuracion de 8 nucleos Global8, y la decodificacion se evalua en modo greedy.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base google/gemma-4-12B, sin ajuste instructivo adicional.
- Soporte multilingue, con evaluacion explicita en ingles y coreano.
- Inferencia optimizada en NPU Mobilint ARIES (MLA100) via runtime `aries-rt`.
- Dos perfiles de precision para balancear huella de memoria y calidad (W8A16 frente a W4A16).
- Muestreo greedy documentado en las pruebas; no se detallan capacidades adicionales como tool calling, agentes, vision o razonamiento extendido en la informacion disponible.
- Al ser un modelo base preentrenado, no incorpora un modo de chat ni etiquetas `think` en el paquete descrito.

## Casos de uso

- Inferencia de bajo consumo en borde: ejecucion de un LLM de 12B en una MLA100 con 25 W medidos, apta para entornos donde la restriccion es energetica y no de latencia.
- Sustitucion de GPU en appliances dedicados: despliegue del modelo en un sistema con Ryzen 5 9600X y 64 GB DDR5, sin tarjeta grafica, para generacion de texto local.
- Evaluacion y prototipado de cuantizacion: comparar W8A16 y W4A16 sobre la misma NPU usando las metricas KL y MMLU publicadas para decidir el compromiso calidad/memoria.
- Autocompletado y generacion de texto en ingles y coreano: continuaciones de prompt con hasta 32 tokens en las pruebas oficiales, utiles en asistentes de redaccion locales.
- Validacion de pipelines de compilacion para NPU: el flujo `hf download` + `aries-rt pack-llm` sirve como referencia reproducible para empaquetar otros modelos en `.mxqpack`.
- Investigacion de paridad numerica: los valores de KL (0,0020 y 0,0521) y de coincidencia top-1 frente a FP32 permiten auditar el impacto de la cuantizacion en un caso real.
- Procesamiento por lotes de documentos: el prefill por lotes con `M=128` y un TTFT de 4,74 s a 512 tokens permite alimentar prompts largos en tareas de resumen o extraccion offline.

## Benchmarks y rendimiento

Evaluacion en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, 8 nucleos Global8, prefill por lotes `M=128`, decodificacion greedy). Calidad medida con KL sobre 256 tokens de WikiText-2 y prompts EN+KO frente a FP32, y con un subconjunto fijo de 1.000 preguntas zero-shot de MMLU ejecutado en la tarjeta (BF16 de referencia: 72,4 %).

| Variante | Precision | Tamano | DRAM en NPU | KL WikiText | Top-1 WikiText | KL Chat | Top-1 Chat | MMLU | Tok/s | TTFT@512 | Potencia | Consumo |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma4_12b_w8a16o16_global8.mxqpack` | W8A16 (Global8) | 13,07 GB | 11,18 GiB | 0,0020 | 98,8 % | 0,0019 | 98,4 % | 72,4 % | 4,89 | 4,74 s | 25,2 W | 5,16 J/tok |
| `w4a16/gemma4_12b_w4a16o16_mixedw8_global8.mxqpack` | W4A16 mixta (Global8) | 10,48 GB | 8,77 GiB | 0,0521 | 94,9 % | 0,0831 | 88,3 % | 70,5 % | 6,13 | 4,58 s | 25,0 W | 4,08 J/tok |

La variante W8A16 iguala la referencia BF16 en MMLU (72,4 %) con una degradacion practicamente nula en KL; la W4A16 reduce el uso de DRAM en un 21,6 % y mejora el throughput un 25,4 %, a cambio de 1,9 puntos de MMLU y un KL de un orden de magnitud mayor.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), interfaz PCIe 4.0 x8, firmware 1.2.8.
- DRAM en la NPU: 11,18 GiB para W8A16 y 8,77 GiB para W4A16.
- Sistema de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- No se soporta despliegue en GPU consumer (RTX 4090 y similares) en la informacion disponible: el formato `.mxqpack` es especifico de la NPU ARIES.
- Software: `aries-open-compiler` v0.1.0, `aries-open-runtime` v0.1.5 o superior y `aries-open-driver` v0.1.0.
- Despliegue: `hf download` del repositorio y ejecucion con `aries-rt pack-llm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 4,89 tok/s (W8A16) y 6,13 tok/s (W4A16), con TTFT de 4,74 s y 4,58 s para prompts de 512 tokens.
- Eficiencia energetica: 25,2 W y 5,16 J/tok para W8A16; 25,0 W y 4,08 J/tok para W4A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Mobilint-ARIES (W8A16) | 12B | no disponible | MMLU 72,4 %, 4,89 tok/s en MLA100 | Apache 2.0 | Hugging Face, formato `.mxqpack` |
| Xylolabs/gemma-4-12B-Mobilint-ARIES (W4A16 mixta) | 12B | no disponible | MMLU 70,5 %, 6,13 tok/s en MLA100 | Apache 2.0 | Hugging Face, formato `.mxqpack` |
| google/gemma-4-12B (base, BF16) | 12B | no disponible | MMLU 72,4 % en MLA100 | no disponible en esta ficha | Hugging Face |
| Alternativas cuantizadas para GPU consumer | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar con paquetes cuantizados equivalentes (GGUF, AWQ, GPTQ) de otros modelos del mismo tamano, ya que no se proporcionan datos de esos artefactos.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado para instrucciones: no cabe esperar un comportamiento de asistente ni seguridad conversacional sin ajuste adicional.
- La ventana de contexto no esta documentada en la informacion disponible; no debe asumirse un valor concreto.
- La cuantizacion W4A16 degrada la calidad de forma medible: KL de 0,0521 en WikiText-2 y 0,0831 en chat, con un 88,3 % de coincidencia top-1 en chat frente a FP32.
- El rendimiento es bajo en terminos absolutos (4,89 a 6,13 tok/s) y el TTFT ronda los 4,6-4,7 s para 512 tokens; no es adecuado para interaccion en tiempo real exigente.
- Dependencia estricta de hardware y software propietario de Mobilint (MLA100, `aries-open-runtime` v0.1.5 o superior, `aries-open-driver` v0.1.0), lo que limita la portabilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria amplia.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- Riesgo de alucinacion y sesgos propios del modelo base google/gemma-4-12B; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La licencia Apache 2.0 del paquete no exime de revisar los terminos del modelo base google/gemma-4-12B antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B (revision `1a2c7729392586f5ecddae8807ee2ef741eabb9a`)
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (referenciado en la model card)
- Documentacion adicional en el repositorio: `BENCHMARKS.md` y `MANIFEST`
