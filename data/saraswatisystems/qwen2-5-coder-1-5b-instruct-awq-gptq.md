# saraswatisystems/Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ

## Resumen

Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ es una copia cuantizada a 4 bits del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Cloud, publicada por Saraswati Systems LLP. La arquitectura, el entrenamiento y el tokenizador son propiedad de Alibaba; el trabajo de Saraswati Systems consiste exclusivamente en la cuantizacion de las capas lineales de los 28 bloques transformer a enteros de 4 bits mediante un cuantizador propio que combina escalado activation-aware al estilo AWQ con redondeo GPTQ.

El modelo resuelve el problema de desplegar un modelo de generacion de codigo de 1.500 millones de parametros en entornos con memoria muy limitada: el fichero de pesos ocupa 1,61 GB, lo que permite ejecutarlo en CPU o en GPU de gama baja. Es relevante porque demuestra que una cuantizacion casera puede acercarse e incluso superar ligeramente en algunas tareas al build AWQ oficial de Qwen, manteniendo la compatibilidad de formato con los loaders estandar.

Se trata de un lanzamiento de investigacion tipo hobby, con pruebas limitadas, orientado a desarrolladores que necesitan un asistente de codigo ligero y desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con 28 bloques (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (modelo base); cuantizado a 4 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit, formato AWQ (`quant_method: awq`, `version: gemm`, group size 128, con zero point) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1,61 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen2.5-Coder-1.5B-Instruct, que emplea una arquitectura transformer Qwen2 de 28 bloques. Saraswati Systems LLP no ha reentrenado ni hecho fine-tuning: ha convertido las capas lineales de esos 28 bloques a enteros de 4 bits con un cuantizador propio que combina escalado activation-aware (estilo AWQ) con redondeo GPTQ. El resultado mantiene los mismos nombres, tipos y formas de tensor que el repositorio oficial Qwen/Qwen2.5-Coder-1.5B-Instruct-AWQ, de modo que cualquier loader compatible con aquel deberia leer este.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base, ya que esos datos pertenecen a Alibaba Cloud y no aparecen en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es precisamente el metodo de cuantizacion: segun las mediciones del autor, la divergencia KL media respecto al modelo base es de 0,0226 nats frente a 0,0388 del build AWQ oficial, con un 96,0 % de coincidencia en el token top-1 frente al 94,9 % del oficial.

## Capacidades

- Generacion de texto y codigo en ingles, con formato conversacional (chat).
- Generacion de codigo en Python, C++ y Java, segun los benchmarks reportados (MBPP, MultiPL-E, HumanEval-X).
- Razonamiento de codigo y resolucion de problemas de programacion en un solo turno.
- Capacidad conversacional multi-turno (etiqueta `conversational` en los metadatos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo cabe en 1,61 GB de pesos y puede ejecutarse en CPU o GPU de gama baja, lo que lo hace adecuado para asistentes locales de autocompletado en Python, C++ y Java sin depender de la nube.
- Generacion de funciones y tests unitarios: con prompts en formato chat y temperatura 0, el modelo resuelve problemas de MBPP y HumanEval-X con tasas de acierto comparables al build AWQ oficial (168/257 en MBPP Python), por lo que sirve para generar borradores de funciones y casos de prueba.
- Prototipado rapido en entornos sin GPU: al cargarse con `transformers` y `gptqmodel` en CPU, permite experimentar con generacion de codigo en portatiles o contenedores sin acelerador.
- Educacion y aprendizaje de programacion: el modelo puede explicar y generar fragmentos de codigo en ingles en un entorno local, sin coste de API y con licencia Apache 2.0.
- Integracion en pipelines de generacion de codigo por lotes: su tamano reducido permite procesar muchos prompts en paralelo en una sola GPU consumer, aunque el throughput no esta documentado.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de divergencia KL y comparativas frente al build AWQ oficial, por lo que es util como caso de estudio para investigadores que comparan metodos de cuantizacion 4-bit.

## Benchmarks y rendimiento

Resultados de tareas de programacion (pass@1, problemas resueltos / problemas planteados), medidos por el autor con su propio motor de inferencia, prompts en formato chat, temperatura 0 y un maximo de 768 tokens nuevos:

| Benchmark | Lenguaje | Este modelo | AWQ oficial | Base (sin cuantizar) |
|---|---|---|---|---|
| MBPP, split de test sanitizado | Python | 168 / 257 | 162 / 257 | 164 / 257 |
| MultiPL-E `mbpp-cpp` | C++ | 207 / 397 | 176 / 397 | 216 / 397 |
| MultiPL-E `mbpp-java` | Java | 192 / 331 | 198 / 331 | 193 / 331 |
| HumanEval-X | Python | 116 / 164 | 108 / 164 | 117 / 164 |
| HumanEval-X | C++ | 71 / 164 | 76 / 164 | 74 / 164 |
| HumanEval-X | Java | 96 / 164 | 101 / 164 | 105 / 164 |

Metricas de cercania a la distribucion del modelo base (2.048 posiciones en 64 conversaciones de codigo, 28.067 tokens):

| Metrica | Este modelo | AWQ oficial |
|---|---|---|
| Divergencia KL media (nats) | 0,0226 | 0,0388 |
| Mediana | 0,0026 | 0,0052 |
| Mayor divergencia en una posicion | 8,83 | 4,29 |
| Mismo token top-1 que el base | 96,0 % | 94,9 % |

Advertencias del propio autor sobre estas cifras: una sola ejecucion greedy por celda, sin pass@k ni dispersion entre semillas; la mayoria de diferencias estan dentro del ruido estadistico (en HumanEval-X dos builds del mismo modelo discrepan tipicamente en 11 a 23 problemas por lenguaje, por lo que una brecha neta inferior a 7-9 problemas no es distinguible del azar); la ventaja en MBPP C++ (207 frente a 176) se explica porque 60 de las 397 respuestas del build oficial alcanzaron el limite de 768 tokens con bucles que repiten lineas `#include`; los resultados no son comparables con puntuaciones publicadas porque el harness y los prompts son propios; las celdas del modelo base en HumanEval-X provienen de una sola ejecucion no verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 1,61 GB en 4 bits; con overhead de activaciones y KV cache, el modelo es desplegable en GPUs con 4 GB o menos de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU, segun las pruebas del autor con `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0 y `gptqmodel` 7.15.0.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales.
- Opciones de despliegue: `transformers` con `gptqmodel` (probado por el autor, en CPU); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI; vLLM, llama.cpp y Ollama no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MBPP Python, pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Saraswati Systems) | 1.5B, 4-bit AWQ/GPTQ | no disponible | 168 / 257 | Apache 2.0 | Hugging Face, 45 descargas |
| Qwen2.5-Coder-1.5B-Instruct-AWQ (oficial) | 1.5B, 4-bit AWQ | no disponible | 162 / 257 | Apache 2.0 | Hugging Face, organizacion Qwen |
| Qwen2.5-Coder-1.5B-Instruct (base BF16) | 1.5B, BF16 | no disponible | 164 / 257 | Apache 2.0 | Hugging Face, organizacion Qwen |

El modelo base sin cuantizar ocupa aproximadamente cuatro veces mas memoria que las versiones 4-bit; el build AWQ oficial tiene el respaldo de la organizacion Qwen, mientras que esta version es un lanzamiento de investigacion con pruebas limitadas. En las metricas publicadas por el autor, este modelo supera ligeramente al AWQ oficial en MBPP Python y HumanEval-X Python, y esta por debajo en HumanEval-X C++ y Java, con diferencias mayoritariamente dentro del ruido estadistico.

## Limitaciones y advertencias

- Es un lanzamiento de investigacion tipo hobby con pruebas limitadas; el propio autor recomienda leer las advertencias antes de confiar en el modelo.
- Los benchmarks se midieron con un harness propio y prompts en formato chat, por lo que no son comparables con puntuaciones publicadas de HumanEval-X o MultiPL-E.
- Una sola ejecucion greedy por celda: no hay pass@k ni dispersion entre semillas, y la mayoria de diferencias frente al AWQ oficial no son estadisticamente significativas.
- La mayor divergencia en una sola posicion respecto al modelo base es de 8,83 nats, superior a la del build oficial (4,29), lo que indica que la menor KL media no se traduce en una mejora uniforme.
- Idioma limitado al ingles segun los metadatos; no hay informacion sobre rendimiento en castellano.
- Riesgo de alucinacion en generacion de codigo: el modelo puede producir bucles repetitivos (el autor documenta respuestas del build oficial atrapadas repitiendo lineas `#include` hasta el limite de tokens).
- No se dispone de informacion sobre sesgos conocidos, soporte de tool calling ni longitud de contexto maxima.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una cuantizacion no verificada por el autor original, conviene validar el comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Build AWQ oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-AWQ
- Licencia: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ/blob/main/LICENSE
- Paper referenciado (arXiv:2409.12186): https://arxiv.org/abs/2409.12186
