# Xylolabs/Llama-3.2-1B-Instruct-DEEPX

## Resumen

Llama-3.2-1B-Instruct-DEEPX es un paquete de pesos cuantizados de `meta-llama/Llama-3.2-1B-Instruct` preparado por Xylolabs para ejecutarse en la NPU de borde DEEPX DX-M1 mediante el runtime dxrt y el formato DXNN v9. No es un modelo nuevo: mantiene la arquitectura y los pesos originales de Llama 3.2 1B Instruct, pero los reempaqueta en dos variantes, W8 (8 bits) y W6 (6 bits), con grafos de prefill optimizados para el acelerador.

Su relevancia es practica: permite ejecutar un LLM de 1.200 millones de parametros en una NPU de bajo consumo con 1,29 GiB de memoria ocupada en la NPU y una latencia de 269,1 ms hasta el primer token (prompt de 128 tokens, runtime v0.7.4, 28 de diciembre de 2026). Es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd., y su publico objetivo son desarrolladores que integran inferencia local en dispositivos de borde con hardware DX-M1.

El repositorio ocupa 4,5 GB e incluye el pack W8 principal, el pack W6 auxiliar, grafos de prompt, tokenizador y ficheros de manifiesto. La licencia de los pesos sigue siendo la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct), empaquetado en grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 1.240 millones (modelo base Llama 3.2 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; el ejemplo de ejecucion usa `--ctx 512` |
| Tipos de cuantizacion | W8 (8 bits, pack principal) y W6 (6 bits, directorio `w6/`) |
| Idiomas soportados | No disponibles (heredados del modelo base Llama 3.2, sin listado explicito en la model card) |
| Licencia | Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy |
| Formato de pesos | DXNN v9 (packs propietarios de dxrt), con grafos de prompt en `graphs/` y `w6/graphs/`, tokenizador en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 1B Instruct, un transformer decoder-only de 1.240 millones de parametros publicado por Meta. Xylolabs no entrena desde cero: aplica un proceso de cuantizacion y empaquetado (el repositorio enlaza la herramienta `tensix-bfp-gptq`) para generar packs DXNN v9 ejecutables en la NPU DX-M1. El pack W8 usa grafos de prompt de 64 filas en `graphs/`; el pack W6 usa grafos de 16 filas en `w6/graphs/` y un directorio de prefill `w6/prefill_s16`.

El proceso de cuantizacion ha sido iterado: el changelog del 24 de diciembre de 2026 indica la sustitucion de 83 ficheros de pesos, lo que redujo la divergencia de WikiText-2 (KL) de 0,0160 a 0,0021. El 27 de diciembre se introdujeron grafos de prompt de 64 filas y el 28 de diciembre se paso de 377,7 ms a 269,1 ms hasta el primer token con el runtime v0.7.4. No se documentan datos de entrenamiento adicionales, RLHF ni DPO propios, ya que provienen del modelo base de Meta.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat de Llama 3 (etiquetas `start_header_id|`, `end_header_id|` y `eot_id`).
- Razonamiento basico, matematicas y generacion de codigo heredados del modelo base Llama 3.2 1B Instruct.
- Ejecucion en NPU DX-M1 con prefill acelerado (`--prefill`) y decodificacion token a token.
- Dos niveles de precision seleccionables: W8 (mayor fidelidad) y W6 (menor huella de memoria).
- Tokenizador incluido en el repo (`pack/tokenizer.json`) para construir prompts fuera del runtime.
- Ejecucion desde linea de comandos con `dx_open_llm` (runtime dx-open-runtime v0.7.4) y soporte de opciones `--fast`, `--fast-math`, `--spin-us` y `--threads`.
- No se documentan capacidades de vision, audio, tool calling ni modo think en la informacion disponible.

## Casos de uso

- Asistente conversacional local en dispositivos de borde con NPU DX-M1: el modelo responde en formato chat de Llama 3 y el runtime permite fijar el contexto (por ejemplo, `--ctx 512`) para mantener conversaciones con historial acotado en memoria de NPU.
- Clasificacion y extraccion de informacion en texto corto en cajas o equipos industriales: con W6 el pack reduce el uso de memoria respecto a W8 y permite ejecutar la tarea en la NPU sin depender de la nube.
- Generacion asistida de codigo en entornos sin conexion: el modelo hereda la capacidad de codigo del base Instruct y puede integrarse en herramientas locales de autocompletado para prompts de pocas lineas.
- Prototipado de pipelines de IA generativa sobre hardware DEEPX: el repo incluye grafos de prompt, manifiesto y scripts de instalacion que permiten validar el flujo completo (descarga, tokenizacion, prefill y decodificacion) antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones W8 frente a W6: los benchmarks publicados (KL en WikiText-2, KL en chat y tasa de aciertos en 33 preguntas) sirven para decidir que pack desplegar segun la tolerancia a perdida de calidad.
- Chat de soporte de baja latencia con primer token inferior a 300 ms: los 269,1 ms medidos con prompt de 128 tokens encajan en interfaces interactivas donde la percepcion de inmediatez es critica.
- Investigacion sobre cuantizacion de LLM para NPU: el changelog y los ficheros BENCHMARKS.md y MANIFEST.json documentan el efecto de cambios en pesos y grafos, util como referencia reproducible.

## Benchmarks y rendimiento

Rendimiento de inferencia (W8, 128 tokens de prompt y 128 de salida, dx-open-runtime v0.7.4, 28 de diciembre de 2026):

| Filas de prompt | Primer token (ms) | Decodificacion (ms/token) | Memoria en NPU |
| --- | ---: | ---: | ---: |
| 64 | 269,1 | 35,75 | 1,29 GiB |

Referencia externa: DEEPX v0.4.3 alpha reporta 249 ms hasta el primer token en su PC.

Calidad de cuantizacion frente al modelo en FP32:

| Pack | WikiText-2 KL / top-1 (4.088 filas) | Chat KL / top-1 (484 filas) | Aciertos (FP32: 22/33) |
| --- | ---: | ---: | ---: |
| W8 | 0,0021 / 96,9% | 0,0149 / 94,0% | 23/33, ninguno perdido |
| W6 (`w6/`) | 0,0081 / 94,7% | 0,0424 / 93,4% | 21/33, uno perdido |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1. El runtime indicado es dx-open-runtime v0.7.4 con el paquete dxm1-open.
- Memoria en NPU: 1,29 GiB con el pack W8 y grafos de 64 filas (dato medido en el benchmark oficial).
- Sistema operativo y CPU: Ubuntu 26.04 x86-64 con AVX2/FMA y `curl`.
- Dependencias de software: `hf` (huggingface-hub) para la descarga, `uv` 0.14.0 y `tokenizers<1` para generar los IDs del prompt.
- GPU: no se requiere GPU; la ejecucion se delega en la NPU DX-M1. No se documenta soporte para GPU consumer (RTX 4090, etc.) ni para aceleradores alternativos.
- Opciones de despliegue: dx-open-runtime con el binario `dx_open_llm`, usando `--pack`, `--graphs`, `--prefill`, `--ids`, `--ctx`, `--max-new`, `--threads` y `--output`. Para W6 se indica `--prefill-dir model/w6/prefill_s16`.
- Throughput y latencia: 35,75 ms/token en decodificacion y 269,1 ms hasta el primer token con prompt de 128 tokens en el entorno de prueba del autor.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Llama-3.2-1B-Instruct-DEEPX (W8/W6) | 1,24 B | No disponible (ejemplo con 512) | DXNN v9 para NPU DX-M1 | Llama 3.2 Community License | Hugging Face (Xylolabs), 0 descargas en el momento de la consulta |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens (modelo base) | Safetensors, ejecutable en GPU/CPU | Llama 3.2 Community License | Hugging Face (Meta) |
| Llama-3.2-1B-Instruct cuantizado en GGUF | 1,24 B | 128.000 tokens (modelo base) | GGUF, llama.cpp en CPU/GPU | Llama 3.2 Community License | Multiples repositorios comunitarios |

La ventaja diferencial del pack DEEPX frente al modelo base y a las cuantizaciones GGUF es la ejecucion nativa en la NPU DX-M1 con grafos de prefill dedicados; su desventaja es la dependencia exclusiva del runtime dxrt y del hardware DEEPX.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en NPU DEEPX DX-M1 con dx-open-runtime; no hay ruta de ejecucion en GPU consumer ni en CPU generica documentada.
- Cuantizacion agresiva en W6: la KL en WikiText-2 sube de 0,0021 a 0,0081 y la KL en chat de 0,0149 a 0,0424, con un acierto menos en la bateria de 33 preguntas (21/33 frente a 23/33).
- Longitud de contexto: no se documenta el limite maximo soportado por los packs; el ejemplo usa `--ctx 512`, muy por debajo de los 128.000 tokens del modelo base. No asumir contexto largo.
- Riesgo de alucinacion: es un modelo de 1,24 B parametros; su fiabilidad en tareas factuales complejas es limitada y no debe usarse como fuente de verdad sin verificacion.
- Idiomas: no se publica listado en la model card; debe verificarse el comportamiento multilingue antes de desplegar en produccion fuera del ingles.
- Licencia: los pesos siguen bajo la Llama 3.2 Community License y la Llama 3.2 Acceptable Use Policy; el uso comercial esta permitido con las condiciones de dicha licencia, incluida la clausula de uso aceptable y las obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a esa empresa.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y el changelog muestra cambios de pesos y grafos muy recientes (24, 27 y 28 de diciembre de 2026); conviene fijar una version concreta y validar el fichero MANIFEST.json antes de produccion.
- Sin soporte documentado de tool calling, agentes, vision ni modo think; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-DEEPX
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Benchmark de DEEPX v0.4.3 alpha: https://community.deepx.ai/t/88
- Politica de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy
