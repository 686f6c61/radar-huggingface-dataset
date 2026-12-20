# Pabloelique/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct, desarrollado originalmente por Qwen (Alibaba Cloud) y convertido a formato GGUF por el usuario Pabloelique. Se trata de un modelo de lenguaje conversacional de 494 millones de parametros (aproximadamente 0,5B) disenado para ejecucion local en equipos con recursos limitados, sin necesidad de conexion a Internet ni de enviar datos a servicios externos.

El modelo base emplea una arquitectura transformer densa con capacidad de instrucciones (instruct) y soporta los idiomas espanol e ingles. Su principal relevancia practica radica en que las cuantizaciones Q8_0 (506,5 MiB) y Q4_K_M (379,4 MiB) permiten desplegar un asistente conversacional funcional en portatiles, Raspberry Pi o servidores modestos mediante llama.cpp o LM Studio, con velocidades superiores a 120 tokens por segundo en Apple Silicon.

Este repositorio tiene un caracter marcadamente educativo: fue creado como practica del modulo RA3 de FIAG (2o DAM) y no cuenta con descargas ni validacion de la comunidad. Las versiones cuantizadas conservan la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5, modelo base Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (8,50 bits/peso) y Q4_K_M (6,35 bits/peso); paso intermedio F16 no publicado |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de 494 millones de parametros desarrollado por Qwen (Alibaba Cloud). Al tratarse de una adaptacion cuantizada, este repositorio no aporta informacion sobre el proceso de entrenamiento del modelo base: no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, datos que corresponderian a la model card oficial de Qwen/Qwen2.5-0.5B-Instruct y que no se incluyen en la informacion disponible.

La innovacion tecnica de este repositorio es el proceso de conversion y cuantizacion realizado con llama.cpp (binarios de Homebrew 1.2.0, build 13368, commit 7b923e60a; script de conversion del commit f81a5a7). La cuantizacion Q4_K_M presenta una particularidad relevante: llama-quantize advierte de que 144 de 290 tensores requieren cuantizacion de respaldo, porque las cuantizaciones K usan bloques de 256 y muchas matrices del modelo tienen filas de 896, por lo que esos tensores se almacenan en Q5_0 o Q8_0. Esto explica que el promedio efectivo sea de 6,35 bits por peso en lugar de los aproximadamente 4,9 teoricos de Q4_K_M. Los ficheros GGUF incluyen la plantilla de chat embebida, por lo que no requiere configuracion manual.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, con soporte de instrucciones (modelo Instruct).
- Conversacion multi-turno mediante plantilla de chat incluida en el GGUF.
- Razonamiento basico y tareas sencillas de comprension; el autor reporta 6 aciertos sobre 8 en un conjunto de validacion de 8 preguntas (5 del profesor y 3 de empresa) a temperatura 0.
- Ejecucion completamente local y offline, sin enviar datos a terceros.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con LM Studio y llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistente local en portatil sin conexion: el modelo puede gestionar conversaciones basicas en espanol o ingles ejecutandose integramente en CPU con llama.cpp (`llama-cli -m qwen05-q4_k_m.gguf -cnv`), lo que lo hace adecuado para entornos aislados o con requisitos de privacidad estrictos.
- Prototipado educativo de pipelines de IA: por su tamano reducido (379 a 506 MiB) y su licencia Apache 2.0, permite a estudiantes y desarrolladores experimentar con conversion a GGUF, cuantizacion y despliegue local sin coste de infraestructura.
- Clasificacion y resumen de textos cortos: con 0,5B de parametros puede etiquetar correos, resumir parrafos breves o extraer informacion simple en aplicaciones donde la latencia importa mas que la precision.
- Generacion de respuestas en formularios y chatbots de bajo riesgo: integrable en LM Studio mediante `lms import qwen05-q4_k_m.gguf`, util para demos internas o asistentes de FAQ con respuestas acotadas.
- Automatizacion de tareas de texto en servidores modestos: la version Q4_K_M (379,4 MiB) cabe en equipos con poca RAM y permite procesar lotes de textos sencillos con throughput alto (138,7 tokens/s en Apple Silicon segun el autor).
- Banco de pruebas para evaluar cuantizaciones: las dos versiones publicadas (Q8_0 y Q4_K_M) permiten comparar el impacto de la cuantizacion en calidad (6/8 aciertos en ambas) y velocidad (126,0 frente a 138,7 tokens/s) en un caso real.

## Benchmarks y rendimiento

El autor publica una validacion propia con `validar_modelo.py` (8 preguntas: 5 del profesor y 3 de empresa, temperatura 0) servida con LM Studio en un MacBook Air con Apple Silicon:

| Version | Aciertos | Tokens/s |
|---|---|---|
| Q8_0 | 6/8 | 126,0 |
| Q4_K_M | 6/8 | 138,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5 GB para Q8_0 (506,5 MiB de pesos) y 0,4 GB para Q4_K_M (379,4 MiB), mas el overhead del runtime y del contexto.
- GPU recomendadas: no se especifican; el autor lo ejecuta en CPU/Apple Silicon (MacBook Air). Cualquier GPU consumer con al menos 1 GB de VRAM libre puede alojarlo, aunque no se aportan datos de rendimiento en GPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, integradas con suficiente memoria compartida), asi como en Raspberry Pi y portatiles modestos.
- Opciones de despliegue: llama.cpp (`llama-cli -m qwen05-q4_k_m.gguf -cnv`), LM Studio (`lms import qwen05-q4_k_m.gguf`), y cualquier runtime compatible con GGUF (Ollama, text-generation-webui, etc., aunque no se documentan explicitamente).
- Latencia y throughput: 126,0 tokens/s con Q8_0 y 138,7 tokens/s con Q4_K_M en Apple Silicon segun la validacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Pabloelique/Qwen2.5-0.5B-Instruct-GGUF | 494M | No disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 494M | No disponible | Apache 2.0 | safetensors | Hugging Face, modelo oficial |
| Qwen2.5-1.5B-Instruct (GGUF) | 1,5B | No disponible | Apache 2.0 | GGUF | Hugging Face, cuantizaciones oficiales y de terceros |

La comparativa se limita a variantes de la misma familia Qwen2.5, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto en la informacion proporcionada para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Tamano muy reducido (0,5B): el autor advierte que sirve para respuestas cortas y tareas sencillas, pero se equivoca en razonamientos largos, calculos y datos concretos.
- Alucinacion en datos factuales y legales: ambas versiones fallan una suma sencilla (17 + 25 = 32) y se inventan leyes cuando se les pregunta por el RGPD; no debe usarse para datos legales o numericos sin revision humana.
- Cuantizacion Q4_K_M con respaldo: 144 de 290 tensores se almacenan en Q5_0 o Q8_0, lo que eleva el promedio a 6,35 bits/peso y reduce la ganancia de compresion esperada.
- Posible degradacion en codigo: el autor observa mas fallos en una funcion de numeros primos con cuantizaciones a 4 bits que con 8 bits.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-20, sin validacion externa de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Qwen (Alibaba Cloud) y el repositorio solo aporta la conversion y cuantizacion.
- No usar para decisiones importantes sin revisar la respuesta.
- No se documentan limitaciones de contexto ni de idioma mas alla del soporte declarado de espanol e ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pabloelique/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (repositorio del runtime y script de conversion): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
