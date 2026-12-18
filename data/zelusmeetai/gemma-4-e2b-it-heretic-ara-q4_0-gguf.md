# zelusmeetai/gemma-4-E2B-it-heretic-ara-Q4_0-GGUF

## Resumen

`zelusmeetai/gemma-4-E2B-it-heretic-ara-Q4_0-GGUF` es una cuantizacion en formato GGUF Q4_0 del modelo `saidutta69/gemma-4-E2B-it-heretic-ara`, un derivado de la familia Gemma 4 en su variante E2B (orientada a dispositivos, con instrucciones y ajuste "heretic" segun el nombre del checkpoint base). Lo publica el usuario `zelusmeetai` y su proposito declarado es ofrecer un archivo con todos los pesos cuantizables en Q4_0 puro, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de pruebas de GPU, ya que los GGUF publicados del modelo base mezclan tipos de cuantizacion.

El artefacto pesa 2,64 GB (repositorio de 2,6 GB) y los metadatos del Hub indican 4.628.569.635 parametros de pesos completos. Se distribuye bajo licencia Apache-2.0, segun declara la model card de origen. Es relevante para desarrolladores que necesitan ejecutar un modelo conversacional en local sobre hardware modesto, NPU o GPU de consumo, con un formato de cuantizacion homogeneo que evita problemas de compatibilidad en backends que exigen bloques Q4_0.

La informacion disponible es escasa: la model card solo documenta el proceso de cuantizacion, sin detalles de arquitectura, datos de entrenamiento, idiomas ni benchmarks. Esta ficha refleja unicamente los datos verificables y marca como "no disponible" todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 E2B; detalles no publicados en la informacion disponible) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `gemma-4-E2B-it-heretic-ara-Q4_0.gguf`, 2.640.159.296 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `saidutta69/gemma-4-E2B-it-heretic-ara`. Por el nombre del checkpoint se infiere que pertenece a la familia Gemma 4 en variante E2B, con ajuste de instrucciones ("it") y un ajuste adicional denominado "heretic", pero no se publican detalles sobre tipo de transformer, atencion, capas, dimensiones ni mecanismos especiales. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: se parte del archivo `gemma-4-E2B-it-heretic-ara-Q8_0.gguf` del repositorio base (revision `71eccedfd7c97de94ed03eb2c26413f674490b03`, SHA-256 `1ec4cae6a520fe035379d6fc5441695716d172f0af8952b12577b9ebbea46921`) y se ejecuta `llama-quantize` de la release b13368 de llama.cpp con los flags `--allow-requantize --pure` y tipo `Q4_0`. El resultado conserva todos los bloques cuantizables en Q4_0, lo que permite su uso en el backend Qualcomm Hexagon (NPU) de llama.cpp y en pruebas de autoverificacion de GPU que requieren ese tipo de bloque. El archivo resultante tiene SHA-256 `adfcb652da6ec3098be90456f7f2033275f58d7bff6f9de8c65df5c44037bd0f`.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del Hub indica que el modelo esta orientado a dialogos multi-turno.
- Ajuste de instrucciones: el sufijo "it" del checkpoint base sugiere soporte de instrucciones, aunque no se detallan capacidades concretas.
- Ejecucion on-device: el tag `on-device` y el formato Q4_0 puro estan pensados para inferencia local en hardware de bajo consumo, incluida NPU Qualcomm Hexagon via llama.cpp.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el artefacto puede servirse mediante endpoints compatibles con el Hub.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en NPU Qualcomm: el Q4_0 puro es el requisito del backend Hexagon de llama.cpp, por lo que este archivo permite ejecutar el modelo en dispositivos con NPU Snapdragon sin mezclar tipos de bloque que el backend rechaza.
- Pruebas de autoverificacion de GPU: la model card menciona que el archivo se genero para el self-test de GPU de llama.cpp, que exige pesos Q4_0 homogeneos; sirve como fixture reproducible con SHA-256 publicado.
- Chat conversacional en portatil o mini-PC: con 2,64 GB de archivo, el modelo cabe en equipos con 8 GB de RAM o GPUs de consumo modestas, y el tag `conversational` lo orienta a asistentes de dialogo.
- Prototipado rapido con llama.cpp: al ser un GGUF unico con cuantizacion uniforme, se carga directamente con `llama-cli` o `llama-server` sin pasos de conversion adicionales, util para validar pipelines antes de pasar a produccion.
- Integracion en endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo detras de un servidor compatible con la API del Hub para pruebas de integracion de aplicaciones cliente.
- Evaluacion comparativa de cuantizacion: al existir el Q8_0 de origen y este Q4_0 puro, se puede medir la perdida de calidad y el ahorro de memoria entre ambos formatos en el mismo modelo base.
- Reproduccion de artefactos: la model card documenta comando, version de llama.cpp y SHA-256 de entrada y salida, lo que facilita auditar o regenerar el archivo en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF ocupa 2,64 GB; con overhead de contexto y buffers de llama.cpp se puede estimar un consumo en torno a 3-4 GB, aunque no se publican mediciones oficiales.
- GPU recomendadas: no disponible; el modelo esta etiquetado como `on-device`, por lo que el objetivo declarado son dispositivos locales, no aceleradores de datacenter.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque no hay datos oficiales de compatibilidad.
- NPU: compatible con el backend Qualcomm Hexagon de llama.cpp, que es la razon de ser del Q4_0 puro.
- Opciones de despliegue: llama.cpp (release b13368 o posterior, segun la version usada para cuantizar), `llama-cli`, `llama-server` y cualquier runtime que cargue GGUF; Ollama, vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `zelusmeetai/gemma-4-E2B-it-heretic-ara-Q4_0-GGUF` | 4.628.569.635 (metadatos Hub) | no disponible | Q4_0 puro | Apache-2.0 | Objetivo NPU Hexagon y self-test GPU |
| `saidutta69/gemma-4-E2B-it-heretic-ara` (Q8_0) | no disponible | no disponible | Q8_0 (mezcla de tipos) | Apache-2.0 | Modelo base del que deriva esta cuantizacion |
| Gemma 4 E2B oficial | no disponible en la informacion | no disponible | no disponible | no disponible | Familia de referencia segun el nombre del checkpoint |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y origen.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta arquitectura, contexto, idiomas, datos de entrenamiento ni evaluaciones; cualquier uso en produccion requiere validacion propia.
- Cuantizacion Q4_0: es un formato de 4 bits con perdida de precision respecto al Q8_0 de origen; puede degradar tareas sensibles a precision (matematicas, codigo, razonamiento largo).
- Ajuste "heretic": el nombre del checkpoint base sugiere una modificacion de las capas de rechazo o alineacion del modelo original; no se documenta el alcance de ese ajuste ni sus implicaciones de seguridad, por lo que no se recomienda en aplicaciones donde se exija un filtrado de contenido estricto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de ~4,6 mil millones de parametros, es previsible un riesgo mayor que en modelos de mayor tamano, pero no hay datos publicados.
- Idiomas: no disponible; no se puede confirmar soporte de castellano ni de otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base declara esa licencia sin documentar si el ajuste "heretic" anade restricciones adicionales.
- Cero descargas y cero likes en el Hub: no hay evidencia de uso comunitario ni de validacion externa del artefacto.
- Fecha de creacion: el Hub registra 2026-12-18; conviene verificar la integridad del archivo con el SHA-256 publicado antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/gemma-4-E2B-it-heretic-ara-Q4_0-GGUF
- Modelo base: https://huggingface.co/saidutta69/gemma-4-E2B-it-heretic-ara
- Revision del modelo base usada como fuente: `71eccedfd7c97de94ed03eb2c26413f674490b03`
- llama.cpp (herramienta de cuantizacion, release b13368): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
