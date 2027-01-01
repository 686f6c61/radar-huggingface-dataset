# prabanta-dev/granite-4.2-8b-JNS

## Resumen

Granite 4.2 8B for Janas-LLM es una conversion de los pesos cuantizados de IBM Granite 4.2 8B al formato JNS, el formato nativo del motor de inferencia Janas-LLM, escrito en C por el proyecto Janas (prabanta-dev). El modelo base es `ibm-granite/granite-4.2-8b`, cuantizado por IBM como GGUF Q4_K_M y posteriormente reescrito con la herramienta `gguf2jns` para que Janas-LLM pueda leerlo en orden de carga secuencial. No se ha reentrenado ni podado nada: los pesos son identicos al GGUF original, solo cambia el contenedor.

El interes de esta publicacion es practico: permite ejecutar un modelo de 8 mil millones de parametros en CPU, GPU Intel Arc o NPU Intel AI Boost usando el motor Janas-LLM, sin depender de llama.cpp, vLLM ni Ollama. La model card documenta una verificacion de fidelidad numerica frente a llama.cpp sobre una conversacion de 300 tokens: coincidencia del token mas probable en 295 de 300 posiciones token a token en CPU, y en 252 de 256 bloques de 64 tokens en CPU y GPU.

La relevancia es limitada por ahora: el propio autor advierte que el modelo no es compatible con la version actual de Janas y Brebus (2026-12-28) ni anteriores, y requiere compilar la rama `develop` del repositorio de Janas hasta que se publique la siguiente release con soporte de la arquitectura `granite`. El repo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granite (transformer, segun el identificador de arquitectura del GGUF) |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (`granite-4.2-8b-q4km.jns`, 5.35 GB) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion disponible. El modelo deriva de `ibm-granite/granite-4.2-8b` de IBM, y la model card indica que la arquitectura declarada en el GGUF es `granite`. El autor no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; todos esos detalles corresponderian a la model card del modelo base.

La unica intervencion tecnica documentada es la conversion de formato: el archivo `granite-4.2-8b-Q4_K_M.gguf` (SHA-256 `16a9369d0805f80b7377d25d87f937a90c05dc04ad79173a52001e42c9aab311`, revision `40810e10`) se reescribe con `gguf2jns` en el orden en que Janas-LLM lee los tensores, arrastrando los metadatos. El resultado es `granite-4.2-8b-q4km.jns` de 5.35 GB con SHA-256 `789181625c7251a0b8a88cc1072570de633b38708c0028371f83966eb59849d8`. No hay cuantizacion adicional ni cambios en los pesos.

## Capacidades

- Generacion de texto en el formato de chat del propio modelo.
- Razonamiento bajo peticion ("reasons on request", segun la model card del autor).
- Llamada a herramientas (tool calling) en la notacion XML propia del modelo.
- Ejecucion local en CPU, GPU Intel Arc y NPU Intel AI Boost mediante Janas-LLM y Brebus.
- Tokenizacion verificada frente a llama.cpp sobre una conversacion, un texto con nueve alfabetos, emoji y rafagas de espacios, y un texto con marcas combinantes, joiners y contracciones (1,085 de 1,085 coincidencias).
- Soporte del chat template del modelo renderizado como Jinja2 de Python (36 de 36 conversaciones de prueba).

No se documentan capacidades de vision, audio ni una ventana de contexto concreta; ambas quedan como no disponibles.

## Casos de uso

- Inferencia en portatiles y equipos de escritorio sin GPU dedicada: el archivo JNS de 5.35 GB se carga directamente en CPU, lo que permite ejecutar un modelo de 8B en equipos con 8-16 GB de RAM libre sin instalar un stack de Python.
- Aceleracion en plataformas Intel Core Ultra: el autor verifico ejecucion en CPU, GPU Arc y NPU AI Boost (FP16) sobre un Core Ultra 9 185H, de modo que el modelo es adecuado para aplicaciones que aprovechan la NPU integrada para reducir consumo.
- Integracion en herramientas propias de Janas/Brebus: cualquier aplicacion que use el motor Janas-LLM puede consumir este archivo directamente, ya que es el formato nativo del motor, sin conversion intermedia.
- Despliegue embebido en scripts en C: al ser JNS un formato binario secuencial y el motor estar escrito en C, encaja en utilidades ligeras donde no interesa arrastrar dependencias de Python o CUDA.
- Pruebas de fidelidad de motores de inferencia: el repo documenta un metodo de comparacion de logits frente a llama.cpp, reutilizable para validar nuevas implementaciones de kernels AVX/NEON o de aceleradores.
- Reproducibilidad de benchmarks de cuantizacion: al ser una copia directa del GGUF Q4_K_M de IBM con SHA-256 publicados, sirve para reproducir resultados de cuantizacion sobre el mismo archivo exacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo publica una tabla de fidelidad numerica frente a llama.cpp (commit `4ce0974e7`) sobre el mismo archivo GGUF:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp |
|---|---:|
| CPU, token a token | 295 de 300 |
| CPU, bloques de 64 | 252 de 256 |
| GPU, bloques de 64 | 252 de 256 |
| GPU, pasada completa | logits identicos byte a byte a los de CPU |
| NPU (FP16), bloques de 64 | 249 de 256 |
| GPU y NPU a la vez, bloques de 64 | 249 de 256 |

El autor advierte que todas las posiciones que difieren en CPU son empates: en ellas los dos tokens mas probables de llama.cpp estan a menos de 0.15 de logit. No se midieron cifras de velocidad (tokens/s, latencia), por lo que el rendimiento queda sin cuantificar.

## Requisitos de hardware

- Tamanio del archivo: 5.35 GB, por lo que se necesita al menos esa cantidad de memoria o RAM libre mas la sobrecarga de contexto y KV cache.
- GPU / NPU recomendadas: el autor verifico ejecucion en Intel Core Ultra 9 185H con GPU integrada Arc y NPU AI Boost. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos especificos para NVIDIA consumer; el motor Janas-LLM no consta como soportado en CUDA segun la informacion disponible.
- Opciones de despliegue: exclusivamente Janas-LLM (motor en C de Janas). El archivo JNS no es legible por llama.cpp, vLLM, TGI ni Ollama.
- Default de carga: con la release actual de Janas/Brebus el modelo no es compatible; se requiere compilar la rama `develop`.
- Latencia y throughput: no disponibles (no se han medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| this: prabanta-dev/granite-4.2-8b-JNS | 8B | no disponible | JNS (Q4_K_M) | Apache 2.0 | Janas-LLM |
| ibm-granite/granite-4.2-8b | 8B | no disponible | safetensors | Apache 2.0 | Transformers, vLLM, etc. |
| ibm-granite/granite-4.2-8b-GGUF (Q4_K_M) | 8B | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama, etc. |

Los tres modelos comparten pesos: el JNS es una conversion directa del GGUF y este es la cuantizacion del modelo en safetensors. La diferencia es exclusivamente el motor y el formato de contenedor, no el rendimiento ni la calidad del modelo. No se dispone de datos de benchmarks para comparar contra otros 8B.

## Limitaciones y advertencias

- Incompatible con la release actual de Janas y Brebus (2026-12-28) y anteriores: solo funciona con builds de la rama `develop`. No sirve como drop-in hasta que salga la siguiente release con soporte de `granite`.
- Formato propietario: el archivo JNS solo lo lee Janas-LLM; no se puede usar con llama.cpp, vLLM, TGI, Ollama ni Transformers.
- Cuantizacion fija: solo se publica Q4_K_M; una cuantizacion mas agresiva o mayor precision requeriria convertir otros GGUF por cuenta propia.
- Proyecto con muy poca traccion: 0 descargas y 0 likes al momento de la consulta; el repositorio del motor (prabanta-dev/janas) esta bajo GPL-3.0-or-later, aunque la licencia de los archivos JNS es Apache 2.0 como el modelo base.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas para este archivo; solo se ofrece verificacion de fidelidad numerica frente a llama.cpp.
- No se documentan sesgos del modelo, cobertura idiomatica ni ventana de contexto efectiva. Cualquier uso en produccion deberia apoyarse en la model card del modelo base `ibm-granite/granite-4.2-8b`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser derivado se deben mantener las atribuciones a IBM y al proyecto Janas.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/prabanta-dev/granite-4.2-8b-JNS
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- GGUF original: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Repositorio del motor Janas: https://github.com/prabanta-dev/janas
- Rama `develop` de Janas: https://github.com/prabanta-dev/janas/tree/develop
