# prabanta-dev/MiniCPM5-2B-JNS

## Resumen

MiniCPM5-2B-JNS es una conversion del modelo openbmb/MiniCPM5-2B (OpenBMB) al formato JNS, el formato de pesos del motor de inferencia Janas-LLM, escrito en C por el proyecto Janas y pensado para equipos ordinarios con o sin GPU. El autor de la conversion es prabanta-dev y la publica en el espacio de modelos de Hugging Face como repositorio suelto, no como un modelo nuevo.

No hay reentrenamiento ni poda: es la cuantizacion Q4_K_M publicada por OpenBMB en formato GGUF, reescrita con la herramienta `gguf2jns` en el orden de lectura que espera Janas-LLM y con los metadatos arrastrados. El archivo unico ocupa 1,56 GB, coherente con un modelo de 2B parametros cuantizado a 4 bits.

Su relevancia es niche: no es un lanzamiento de modelo sino un artefacto de interoperabilidad que permite ejecutar MiniCPM5-2B en un motor alternativo a llama.cpp, con validacion numerica frente a la salida de llama.cpp sobre la misma cuantizacion. Solo es legible por Janas-LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de openbmb/MiniCPM5-2B; es un transformer base reescrito en formato JNS) |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) convertida a JNS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (archivo `minicpm5-2b-q4km.jns`) |

## Arquitectura y entrenamiento

El modelo subyacente es openbmb/MiniCPM5-2B, del que no se proporcionan detalles de arquitectura, composicion del dataset, tokens de entrenamiento ni proceso de post-entrenamiento (RLHF, DPO) en la informacion disponible. Esta ficha debe considerarse descriptiva de la conversion, no del modelo original.

Lo que si queda documentado es el proceso de conversion: se parte de `MiniCPM5-2B-Q4_K_M.gguf` de openbmb/MiniCPM5-2B-GGUF (revision `8ad02b78`) y se reescribe con `gguf2jns` en el orden de lectura de Janas-LLM. El autor declara explicitamente que no se reentreno ni se podo nada, y que la licencia del motor (GPL-3.0-or-later) no se propaga a los archivos de pesos. El tokenizer y la notacion de herramientas se leen desde la siguiente version de Janas; el modelo no es compatible con la release actual (2026-12-28) ni con anteriores, y requiere una build de la rama `develop`.

La validacion es fundamentalmente numerica: el token mas probable segun Janas-LLM coincide con el de llama.cpp (commit 4ce0974e7) en 294 de 300 posiciones token a token sobre una conversacion de 300 tokens; en bloques de 64 tokens, 252 de 256 en CPU y GPU, y 255 de 256 con las capas en FP16 en la NPU. El tokenizer reproduce los tokens de llama.cpp en una prueba de nueve escrituras, emoji y secuencias de espacios (223 de 223), y la plantilla de chat se renderiza igual que con Jinja2 en 36 de 36 conversaciones.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento activable o desactivable desde la plantilla de chat (modo think del modelo base, segun la descripcion de la plantilla).
- Llamada a herramientas en la notacion propia del modelo (tools calling con la notacion de MiniCPM5).
- Compatibilidad de chat template con MiniCPM5-15B-A2.5B.
- Inferencia en CPU, GPU (Arc) y NPU (AI Boost) dentro de Janas-LLM.
- Multilingue: no documentado en la informacion disponible.

## Casos de uso

- **Inferencia local en portatil sin GPU**: con 1,56 GB de pesos Q4_K_M, el modelo cabe en CPU y en la iGPU de un Intel Core Ultra, util para prototipos y uso offline sin depender de un servidor.
- **Despliegue en motor alternativo a llama.cpp**: equipos que ya usan Janas-LLM para otros modelos pueden añadir este artefacto y mantener un unico motor con la validacion frente a llama.cpp como referencia.
- **Sandbox de desarrollo**: permite experimentar con la plantilla de chat y la notacion de herramientas de MiniCPM5-2B en un entorno de ejecucion ligero antes de mover el modelo a produccion.
- **Aplicaciones de texto con requisitos de latencia moderados** en equipsos de sobremesa con CPU/GPU modestas, siempre que se acepte la falta de metricas de rendimiento publicadas.
- **Verificacion de portabilidad de cuantizaciones**: util como caso de prueba para comparar logits de distintos motores sobre los mismos pesos Q4_K_M.
- **Uso en entornos de investigacion**: evaluacion de la diferencia numerica entre Janas-LLM y llama.cpp sobre un modelo pequeño con la misma cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Lo unico publicado por el autor son medidas de concordancia con llama.cpp sobre la misma cuantizacion, no de calidad del modelo:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Coincidencia con llama.cpp |
|---|---:|
| CPU, token a token | 294 de 300 |
| CPU, bloques de 64 | 252 de 256 |
| GPU (productos), bloques de 64 | 252 de 256 |
| GPU, pasada completa | logits identicos byte a byte a los de la CPU |
| NPU, capas completas (FP16), bloques de 64 | 255 de 256 |
| GPU y NPU juntos, bloques de 64 | 255 de 256 |

El autor advierte que no se midieron cifras de velocidad (no hay latencia ni throughput publicados).

## Requisitos de hardware

- **VRAM estimada**: los pesos ocupan 1,56 GB en Q4_K_M; no se indica VRAM minima explicita.
- **GPU recomendadas**: no hay recomendaciones publicadas; el autor probo con Intel Core Ultra 9 185H con Arc GPU y AI Boost NPU.
- **Consumer GPU**: cabe teoricamente en cualquier GPU con al menos 2 GB libres por la cuantizacion, pero no hay confirmacion en la informacion disponible.
- **Despliegue**: exclusivamente Janas-LLM (el archivo JNS no lo lee llama.cpp ni vLLM); requiere la rama `develop` de Janas.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| prabanta-dev/MiniCPM5-2B-JNS | 2B (Q4_K_M) | no disponible | JNS | Apache 2.0 | Janas-LLM |
| openbmb/MiniCPM5-2B | 2B | no disponible | safetensors | Apache 2.0 | transformers |
| openbmb/MiniCPM5-2B-GGUF | 2B (Q4_K_M) | no disponible | GGUF | Apache 2.0 | llama.cpp |

En la informacion disponible no hay modelos comparables fuera de estos tres derivados de la misma base. Diferencias clave: este artefacto solo funciona en Janas-LLM en su rama `develop`, mientras que el GGUF original funciona en llama.cpp y el safetensors en transformers.

## Limitaciones y advertencias

- **Solo compatible con Janas-LLM en rama `develop`**: no es compatible con la release actual (2026-12-28) ni con anteriores, y JNS solo lo lee Janas-LLM.
- **Sin benchmarks de calidad**: no hay resultados de MMLU, HumanEval o GSM8K del modelo base publicados en la informacion disponible.
- **Sin datos de contexto ni de idiomas**: la longitud de contexto y los idiomas soportados no estan documentados en la ficha.
- **Riesgo de alucinacion**: inherente a los modelos de 2B parametros; no hay informacion que cuantifique este riesgo.
- **Licencia**: Apache 2.0 sobre los pesos, heredada del original; la herramienta de conversion es GPL-3.0-or-later, pero el autor aclara que esa licencia no aplica a los archivos.
- **Sin metricas de rendimiento**: el autor no midio velocidad, solo numeros de coincidencia.
- **Cero traccion**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y solo una conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/MiniCPM5-2B-JNS
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Cuantizacion GGUF de origen: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- Rama `develop` de Janas: https://github.com/prabanta-dev/janas/tree/develop
