# saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ

## Resumen

`saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ` es una copia cuantizada a 4 bits de `Qwen/Qwen2.5-Coder-7B-Instruct`, el modelo de codigo de 7.000 millones de parametros de Alibaba Cloud. La cuantizacion la ha realizado Saraswati Systems LLP, que ha convertido las capas lineales de los 28 bloques transformer a enteros de 4 bits mediante un cuantizador propio que combina escalado sensible a activaciones al estilo AWQ con redondeo GPTQ. La arquitectura, el entrenamiento y el tokenizador son los del modelo original; no se ha hecho ningun ajuste fino ni reentrenamiento.

El interes de esta publicacion es que reduce el peso de los pesos a 5,57 GB en un unico fichero safetensors, con un formato compatible con el cargador estandar de AWQ (`quant_method: awq`, `version: gemm`, 4 bits, tamano de grupo 128 con punto cero), de modo que puede ejecutarse con `transformers` y `gptqmodel` en hardware modesto. El autor la presenta explicitamente como una publicacion de investigacion amateur con pruebas limitadas: los benchmarks publicados se han medido con un motor de inferencia propio, no con `transformers`, y no son comparables con las puntuaciones oficiales de MultiPL-E o HumanEval-X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (28 bloques), decodificador autoregresivo |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base se denomina 7B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits, AWQ con redondeo GPTQ, grupo 128 con punto cero (`quant_method: awq`, `version: gemm`) |
| Idiomas soportados | Ingles (`en` declarado en tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, un unico fichero de 5,57 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-Coder-7B-Instruct original. No hay entrenamiento nuevo: Saraswati Systems LLP ha tomado los pesos BF16 del modelo base y ha cuantizado las capas lineales de los 28 bloques transformer a 4 bits. El procedimiento combina escalado de activaciones al estilo AWQ con redondeo GPTQ, y produce tensores con los mismos nombres, tipos y formas que el build oficial `Qwen/Qwen2.5-Coder-7B-Instruct-AWQ`, con la diferencia de que aqui todo esta en un solo fichero en lugar de repartirse en dos.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible. La model card unicamente documenta el proceso de cuantizacion y las mediciones de fidelidad respecto al modelo base: una divergencia KL media de 0,0104 nats frente a los 0,0124 del build AWQ oficial, medida sobre 2.048 posiciones en 64 conversaciones de codigo reservadas (28.067 tokens), con un 97,8 % de coincidencia en el token top-1 con el modelo base.

## Capacidades

- Generacion de codigo en Python, C++ y Java, segun los benchmarks publicados por el autor.
- Generacion de texto conversacional en formato chat (`conversational`, `chat` en los tags).
- Razonamiento y resolucion de problemas de programacion (MBPP, HumanEval-X).
- Capacidad multilingue limitada al ingles en la metadata del repositorio.
- Compatibilidad de carga con el ecosistema AWQ de `transformers` y con `gptqmodel`.
- Etiquetas think: no se mencionan en la informacion disponible para este modelo.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en el editor: el modelo puede integrarse en extensiones tipo IDE para sugerir funciones y corregir errores, con la ventaja de que en 4 bits ocupa 5,57 GB y puede cargarse en GPU de consumo.
- Generacion de tests unitarios: a partir de una firma de funcion o de un fragmento de codigo, el modelo produce casos de prueba en Python, C++ o Java, aprovechando su rendimiento medido en MBPP y HumanEval-X.
- Traduccion entre lenguajes de programacion: los resultados en MultiPL-E (`mbpp-cpp`, `mbpp-java`) y HumanEval-X sugieren uso para portar fragmentos entre Python, C++ y Java en tareas de migracion de codigo.
- Asistente de chat tecnico en local: al ser una copia cuantizada del modelo Instruct, puede gestionar conversaciones de soporte sobre programacion en entornos sin conexion o con requisitos de privacidad.
- Prototipado e investigacion en cuantizacion: el repositorio sirve como referencia reproducible para estudiar el efecto de AWQ+GPTQ sobre un modelo de codigo, con metricas de divergencia KL y comparaciones pareadas incluidas.
- Evaluacion de pipelines de inferencia: util para probar cargadores AWQ, motores propios o integraciones con `transformers` 5.x y `gptqmodel` antes de desplegar el modelo oficial.
- Despliegue en entornos con VRAM limitada: para tareas de generacion de codigo en estaciones de trabajo con una sola GPU de gama media, donde el modelo BF16 no cabria comodamente.

## Benchmarks y rendimiento

Resultados publicados por el autor (pass@1, problemas resueltos / problemas planteados, una ejecucion greedy por celda, prompts en formato chat, temperatura 0, maximo 768 tokens nuevos, ejecutor de tests propio):

| Benchmark | Lenguaje | Este modelo | AWQ oficial | Base sin cuantizar |
|---|---|---|---|---|
| MBPP, split de test saneado | Python | 219 / 257 | 215 / 257 | 219 / 257 (una ejecucion) |
| MultiPL-E `mbpp-cpp` | C++ | 272 / 397 | 260 / 397 | 266 / 397 (una ejecucion) |
| MultiPL-E `mbpp-java` | Java | 242 / 331 | 244 / 331 | 244 / 331 (una ejecucion) |
| HumanEval-X | Python | 144 / 164 | 143 / 164 | no ejecutado |
| HumanEval-X | C++ | 121 / 164 | 118 / 164 | no ejecutado |
| HumanEval-X | Java | 134 / 164 | 135 / 164 | no ejecutado |

Fidelidad respecto al modelo base (divergencia KL de la distribucion del siguiente token, 2.048 posiciones en 64 conversaciones de codigo reservadas):

| Metrica | Este modelo | AWQ oficial |
|---|---|---|
| KL media (nats) | 0,0104 | 0,0124 |
| Mediana | 0,0008 | 0,0014 |
| Mayor divergencia en una posicion | 1,05 | 0,96 |
| Mismo token top-1 que el base | 97,8 % | 96,5 % |

Advertencias del propio autor: las diferencias entre builds 4 bits son de unos pocos problemas y estan dentro del ruido (las pruebas de signo pareadas no son significativas; la mayor, C++ MBPP, tiene p bilateral de aproximadamente 0,06). Las cifras no son comparables con las puntuaciones publicadas oficialmente porque usan prompts de chat, un ejecutor de tests propio y exclusiones (55 problemas de MultiPL-E Java que requieren `javatuples`, dos problemas de HumanEval-X C++ que requieren Boost). Los resultados de HumanEval-X de este modelo se ejecutaron tres veces el 2026-12-23: C++ y Java fueron identicos y Python oscilo entre 144 y 145.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,57 GB solo para los pesos en 4 bits; hay que anadir la cache KV y el overhead del runtime, por lo que en la practica se necesita algo mas de 6 GB.
- GPU recomendadas: el autor solo documenta pruebas en CPU con `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0 y `gptqmodel` 7.15.0; no se publican mediciones en GPU concretas.
- GPU de consumo: por tamano de pesos, cabria en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070), siempre que el runtime AWQ/GPTQ sea compatible; no hay confirmacion empirica en la informacion disponible.
- Opciones de despliegue: `transformers` con `gptqmodel` (ruta AWQ en transformers 5.x), y compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` en los tags del repositorio. No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (saraswatisystems) | 7B (no verificado) | 4 bits AWQ+GPTQ, 5,57 GB, un fichero | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-Coder-7B-Instruct-AWQ | 7B | 4 bits AWQ oficial, dos ficheros | no disponible | Apache 2.0 | Hugging Face, build oficial |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | BF16 sin cuantizar | no disponible | Apache 2.0 | Hugging Face, modelo base |

Frente al AWQ oficial, este build obtiene una KL media menor (0,0104 frente a 0,0124) y un 97,8 % de coincidencia top-1 frente al 96,5 %, pero con una mayor divergencia maxima en una sola posicion (1,05 frente a 0,96) y diferencias de rendimiento en tareas dentro del ruido estadistico. Frente al base sin cuantizar, las puntuaciones en MBPP son equivalentes dentro de la significacion estadistica.

## Limitaciones y advertencias

- Publicacion amateur: el autor la describe como una "hobby research release" con poca bateria de pruebas; no hay garantia de calidad de produccion.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en la informacion disponible.
- Idiomas: la metadata declara solo ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Contexto: la longitud de contexto del modelo base no se indica en la informacion proporcionada, por lo que no puede asumirse.
- Benchmarks no comparables: los resultados usan prompts de chat, un ejecutor de tests propio y conjuntos recortados; no deben citarse frente a puntuaciones oficiales de MultiPL-E o HumanEval-X.
- Ruido estadistico: las diferencias frente al AWQ oficial y al base no son significativas; el autor lo reconoce explicitamente.
- Sesgo de evaluacion: la KL menor de este modelo puede estar favorecida porque los textos de validacion proceden de los mismos datasets que sus textos de calibracion, mientras que la calibracion del build oficial es desconocida.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio no incluye garantias ni soporte.
- Compatibilidad: requiere importar `gptqmodel` antes de `from_pretrained` en `transformers` 5.x; no se documenta soporte en otros motores de inferencia.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Build AWQ oficial: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-AWQ
- Licencia: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ/blob/main/LICENSE
- Paper de referencia (arXiv:2409.12186): https://arxiv.org/abs/2409.12186
