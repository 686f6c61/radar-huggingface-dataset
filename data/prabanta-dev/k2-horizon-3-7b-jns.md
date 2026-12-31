# prabanta-dev/K2-Horizon-3.7B-JNS

## Resumen

K2-Horizon-3.7B-JNS es la conversion al formato JNS de los pesos cuantizados del modelo K2-Horizon-3.7B, desarrollado por IFM. JNS es el formato de pesos del motor de inferencia Janas-LLM, escrito en C por el proyecto Janas (prabanta-dev), pensado para ejecutar modelos en equipos de consumo con o sin GPU, y que ademas soporta aceleracion por NPU (Intel AI Boost). El modelo original es un transformer de aproximadamente 3.7 mil millones de parametros orientado a generacion de texto, con soporte de razonamiento en tres niveles (high, medium, low) o desactivado, y de llamadas a herramientas en la notacion propia del modelo.

La relevancia de esta publicacion es acotada: no es un modelo nuevo ni un reentrenamiento, sino un cambio de contenedor. El autor convierte el GGUF Q4_K_M publicado por IFM (K2-Horizon-4B-Q4_K_M.gguf) a un unico archivo JNS de 3.16 GB mediante la herramienta gguf2jns, sin reentrenar ni podar pesos. El interes tecnico esta en la verificacion de paridad numerica frente a llama.cpp sobre el mismo archivo GGUF: con conversaciones de 300 tokens, el token mas probable coincide en 281 posiciones y las 19 restantes son empates con diferencias de logit inferiores a 0.51; en bloques de 64 tokens la coincidencia es de 241/256 en CPU y GPU, y 240/256 con NPU mas FP16 en las 36 capas.

El uso esta restringido a Janas-LLM: los archivos solo los lee ese motor, y la arquitectura `k2-horizon` no se reconoce en la release actual de Janas y Brebus (2026-12-28) ni en anteriores, por lo que hace falta una compilacion de la rama `develop`. No hay figuras de velocidad medidas ni datos de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `k2-horizon` (según identificador de arquitectura del model card; detalles internos no disponibles) |
| Parametros totales | 3.7B (nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); unico archivo JNS publicado derivado de esa cuantizacion |
| Idiomas soportados | no disponible (el model card menciona pruebas con texto de nueve sistemas de escritura) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (lectura exclusiva por Janas-LLM); origen GGUF Q4_K_M |

## Arquitectura y entrenamiento

El model card identifica la arquitectura como `k2-horizon`, la cadena de arquitectura que Janas-LLM debe reconocer a partir de la siguiente release. No se documentan en la informacion disponible el numero de capas, la dimension del modelo, el mecanismo de atencion, ni si es un transformer denso convencional con mejoras especificas. Tampoco hay informacion sobre el corpus de entrenamiento, el volumen de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

Lo que si se documenta es la capa de inferencia: el archivo JNS es el GGUF Q4_K_M de IFM reescrito por `gguf2jns` en el orden de lectura de Janas, con metadatos conservados y sin reentrenamiento ni poda. La verificacion de paridad se realizo con `llm_eval` contra los logits de llama.cpp (commit 4ce0974e7) sobre el mismo fichero GGUF, con una conversacion generada por el propio K2-Horizon-3.7B. Aspectos tecnicos verificados: coincidencia de tokenizacion en 595/595 tokens en varios textos (nueve sistemas de escritura, emoji, rachas de espacios, marcas combinantes, joiners y contracciones), y renderizado de la plantilla de chat identico al de Jinja2 de Python en 36 de 36 conversaciones. El razonamiento opera en tres niveles (high, medium, low) o desactivado, y las herramientas se invocan en la notacion propia del modelo.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat propia.
- Razonamiento configurable en tres niveles (high, medium, low) o desactivado.
- Llamadas a herramientas (tool calling) en la notacion propia del modelo.
- Multilingue en la practica sobre varios sistemas de escritura, aunque la lista oficial de idiomas no esta publicada.
- Inferencia en CPU, GPU y NPU (Intel AI Boost) a traves de Janas-LLM, con ejecucion en bloques de 64 tokens o pasada completa.
- Ejecucion en equipos de consumo con cuantizacion de 4 bits (archivo de 3.16 GB).
- No se documentan capacidades de vision, audio ni modo de pensamiento con etiquetas think explicitas; el razonamiento se controla por nivel.

## Casos de uso

- Asistencia conversacional local sin conexion: el modelo cabe en 3.16 GB en disco y puede ejecutarse en CPU o en iGPU Arc, adecuado para aplicaciones de escritorio que deben funcionar en equipos sin GPU dedicada.
- Prototipado de agentes con llamadas a herramientas: el soporte de tool calling en notacion propia permite integrarlo en flujos tipo ReAct o function calling dentro de un motor C ligero, sin dependencias de Python.
- Generacion de texto con razonamiento graduado: los tres niveles de razonamiento permiten ajustar el coste por consulta, usando nivel bajo en tareas simples y nivel alto en problemas de varios pasos.
- Inferencia hibrida con NPU en portatiles Intel Core Ultra: la verificacion del autor cubre CPU, GPU Arc, NPU (FP16 en las 36 capas) y combinaciones GPU+NPU, lo que abre la puerta a despliegues en portatiles con aceleracion heterogenea.
- Validacion y reproduccion de motores de inferencia: el uso de `llm_eval` frente a llama.cpp convierte este modelo en una referencia practica para comprobar la fidelidad numerica de implementaciones propias.
- Entornos con requisitos de licencia permisivos: la licencia Apache 2.0 permite uso comercial e integracion en productos sin obligacion de apertura de codigo.
- Experimentacion academica sobre cuantizacion de 4 bits: el modelo sirve para estudiar el efecto de Q4_K_M en la distribucion de logits, dado que el autor documenta empates frecuentes entre los dos tokens mas probables (69 de 300 posiciones dentro de 0.6 de logit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo publicado es la verificacion de paridad de tokens frente a llama.cpp sobre un archivo GGUF identico:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp |
|---|---:|
| CPU, token a token | 281 de 300 |
| CPU, bloques de 64 | 241 de 256 |
| GPU, bloques de 64 | 241 de 256 |
| GPU, pasada completa | logits identicos byte a byte a los de CPU |
| NPU, 36 de 36 capas en FP16, bloques de 64 | 240 de 256 |
| GPU y NPU combinados, bloques de 64 | 240 de 256 |

Las posiciones discrepantes son empates: en ellas los dos tokens mas probables de llama.cpp difieren en menos de 0.51 de logit. El autor advierte de que la prueba mide fidelidad numerica, no velocidad; no se ha medido throughput ni latencia.

## Requisitos de hardware

- Tamanio del archivo: 3.16 GB (`k2-horizon-3.7b-q4km.jns`), lo que permite ejecucion completamente en RAM en equipos con 8 GB o mas, segun el runtime y la longitud de contexto efectiva (no documentada).
- GPU de consumo: por el perfil de cuantizacion Q4_K_M de un modelo de 3.7B, son razonables GPUs con 4-6 GB de VRAM (RTX 3050, RTX 4060, RTX 3060), aunque la informacion disponible no incluye cifras de VRAM medidas para esta conversion.
- Aceleracion integrada: el autor validato ejecucion en iGPU Intel Arc del Core Ultra 9 185H y en la NPU AI Boost con FP16 en las 36 capas.
- GPU de datacenter (A100, H100): compatibles por capacidad, pero sin sentido practico para un modelo de 3.7B cuantizado a 4 bits.
- Opciones de despliegue: exclusivamente Janas-LLM, via el proyecto Janas (prabanta-dev/janas, GPL-3.0-or-later) y compilacion de la rama `develop` hasta que la arquitectura `k2-horizon` se incorpore a una release estable. El archivo JNS no es legible por llama.cpp, vLLM, Ollama ni TGI. Para esos motores habria que usar el GGUF original de IFM.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no se midieron figuras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-JNS (esta ficha) | 3.7B | no disponible | Q4_K_M en JNS | Apache 2.0 | Janas-LLM (exclusivo) |
| IFM/K2-Horizon-3.7B (original) | 3.7B | no disponible | no disponible | Apache 2.0 | Segun el autor, ecosistema GGUF |
| IFM/K2-Horizon-3.7B-GGUF | 3.7B | no disponible | Q4_K_M (K2-Horizon-4B-Q4_K_M.gguf) | Apache 2.0 | llama.cpp y motores compatibles con GGUF |
| Otros modelos de ~3-4B en Q4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es frente al GGUF original: identicos pesos y licencia, distinta portabilidad. El JNS ofrece integracion especifica con un motor C ligero y acceso a NPU, mientras que el GGUF es portable a llama.cpp, Ollama y vLLM. No se dispone de datos de benchmarks que permitan comparar calidad con modelos de la misma categoria.

## Limitaciones y advertencias

- Formato propietario: el archivo JNS solo lo lee Janas-LLM. Para usar Ollama, llama.cpp, vLLM o TGI se debe descargar el GGUF original de IFM.
- Incompatibilidad de version: la arquitectura `k2-horizon` no se reconoce en la release de Janas y Brebus del 2026-12-28 ni en anteriores; es necesario compilar la rama `develop`, con la inestabilidad que eso implica.
- Sin datos de velocidad: no hay cifras de latencia ni throughput; la verificacion publicada es de fidelidad numerica, no de rendimiento.
- Licencia del motor: el codigo de Janas-LLM es GPL-3.0-or-later, aunque esa licencia no se aplica a los archivos del modelo (Apache 2.0). Integrar el motor en productos comerciales puede tener implicaciones diferentes a usar solo los pesos.
- Empates numericos: con Q4_K_M el modelo produce muchos empates entre los dos tokens mas probables (69 de 300 posiciones a menos de 0.6 de logit), lo que reduce la estabilidad de la decodificacion y puede introducir diferencias entre motores.
- Sin datos de contexto, sesgos, idiomas oficiales ni alucinacion: la informacion disponible no documenta ningun estudio sobre estos aspectitos, por lo que no se puede asumir calidad multilingue ni fiabilidad en tareas de mision critica.
- Nivel de validacion bajo: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con una unica verificacion publicada por el propio autor.
- Sin garantia de soporte: la conversion es un trabajo derivado sin mantenimiento declarado; el archivo JNS puede quedar obsoleto en cuanto cambie el formato de Janas-LLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/K2-Horizon-3.7B-JNS
- Modelo base (IFM/K2-Horizon-3.7B): https://huggingface.co/IFM/K2-Horizon-3.7B
- GGUF de origen (IFM/K2-Horizon-3.7B-GGUF): https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Proyecto Janas (motor Janas-LLM): https://github.com/prabanta-dev/janas
- Rama `develop` con soporte para la arquitectura `k2-horizon`: https://github.com/prabanta-dev/janas/tree/develop
