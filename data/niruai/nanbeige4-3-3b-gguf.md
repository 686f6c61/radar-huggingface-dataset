# niruai/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, un modelo de lenguaje compacto de aproximadamente 3.000 millones de parametros (4.169.800.704 pesos totales segun los metadatos del Hub) desarrollado originalmente por Nanbeige y redistribuido en cuantizaciones por NIRU AI, un laboratorio independiente con sede en India centrado en IA open source para dispositivos de borde. El paquete incluye 15 ficheros GGUF con cuantizaciones que van desde BF16 (8,34 GB) hasta IQ1_M (1,27 GB), ademas de la matriz de importancia (`imatrix.dat`) empleada para generar las cuantizaciones de baja precision.

El modelo esta orientado a generacion de codigo, uso de herramientas y tareas de multiples pasos, con un modo de razonamiento opcional (etiquetas think). Su relevancia actual radica en que permite ejecutar un modelo conversacional bilingue (ingles y chino) en CPU, portatiles, moviles y GPUs de consumo, con licencia Apache 2.0 y compatibilidad con llama.cpp, llama-server, LM Studio y Ollama.

Esta ficha documenta la version cuantizada de NIRU AI, no el modelo base original; los detalles de arquitectura y entrenamiento provienen de la model card del repositorio y, cuando un dato no aparece en la informacion disponible, se indica explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura del modelo base; el repositorio solo indica que es un modelo de lenguaje de 3B con modo de razonamiento opcional) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); etiquetado comercialmente como 3B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q3_K_S, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M (las cuantizaciones de 3 bits o menos estan guiadas por matriz de importancia) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp a partir de los pesos BF16 originales) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones ocultas ni datos de entrenamiento). Lo unico documentado es que se trata de un modelo de 3B orientado a codigo, tool use y tareas multi-paso, con un modo de pensamiento opcional, y que los pesos originales se distribuyen en BF16. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion si esta documentado: los pesos originales se convirtieron primero a GGUF BF16 (conversion sin perdida, ya que el origen es BF16) y despues se cuantizaron con `llama-quantize`. Los ficheros por debajo de Q4 se generaron con una matriz de importancia (`imatrix.dat`) calculada sobre 3,33 millones de tokens de calibracion (6.511 fragmentos de 512 tokens), ejecutada sobre los pesos Q8_0 en 2x T4 y fusionada. La matriz se publica abiertamente para que la comunidad pueda generar sus propias cuantizaciones con `llama-quantize --imatrix imatrix.dat`. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo y asistencia a la programacion.
- Uso de herramientas (tool calling) y tareas de multiples pasos, segun la descripcion del modelo base.
- Modo de razonamiento opcional (etiquetas think), que alarga las respuestas frente al chat estandar.
- Ejecucion en dispositivos de borde: CPU, portatiles, moviles y hardware de bajo coste mediante llama.cpp.
- Compatibilidad con llama-cli, llama-server, LM Studio y Ollama (importacion de GGUF).
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de programacion local en portatil: con Q4_K_M (2,57 GB) o Q6_K (3,42 GB) se puede ejecutar un asistente de codigo offline en un portatil sin GPU dedicada, usando llama-cli o LM Studio, con la ventaja de no enviar codigo a servicios externos.
- Agente de multiples pasos en hardware de borde: el modelo base esta orientado a tool use y tareas multi-paso, por lo que puede encadenar llamadas a herramientas en un servidor llama-server desplegado en un dispositivo con poca memoria (por ejemplo, IQ3_S o IQ2_M en equipos con 2-3 GB de RAM libre).
- Chat conversacional bilingue ingles-chino: para aplicaciones de atencion al cliente o soporte en entornos donde se mezclan ambos idiomas, con cuantizaciones Q6_K o Q8_0 si la memoria lo permite.
- Prototipado rapido en investigacion: el fichero BF16 (8,34 GB) permite servir de base para re-cuantizar con la matriz de importancia publicada y experimentar con distintos niveles de compresion sin partir de los pesos originales.
- Despliegue en moviles y dispositivos empotrados: las variantes IQ2_XXS (1,37 GB) e IQ1_M (1,27 GB) permiten ejecutar el modelo en entornos con menos de 2 GB de memoria, aceptando perdida de calidad en razonamiento y codigo.
- Educacion y demostraciones offline: el modo de razonamiento opcional y el bajo requisito de memoria lo hacen adecuado para talleres y demos en aulas con equipos modestos, usando llama-server como backend local.
- Generacion de codigo en pipelines internos sin conexion: integrado via llama-server con una API compatible con OpenAI, puede sustituir a modelos en la nube en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni similares, y solo menciona que cada fichero fue sometido a una prueba basica ("smoke test") con llama-cli antes de subirlo.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamano del fichero mas 1-2 GB para la ventana de contexto, segun la propia model card. Ejemplos: BF16 ~8,34 GB + contexto; Q8_0 ~4,43 GB; Q6_K ~3,42 GB; Q4_K_M ~2,57 GB; Q3_K_M ~2,17 GB; IQ3_S ~2,00 GB; IQ2_M ~1,66 GB; IQ1_M ~1,27 GB.
- GPU recomendadas: no se especifican modelos concretos. La calibracion de la matriz de importancia se ejecuto en 2x NVIDIA T4, lo que indica que el flujo de cuantizacion cabe en GPUs de gama media con 16 GB.
- GPU de consumo: si, las cuantizaciones Q4_K_M e inferiores caben en GPUs de consumo con 4-8 GB de VRAM (por ejemplo, series RTX xx60/xx70), y las variantes IQ2/IQ3 caben en GPUs de 2-4 GB. No se dan nombres de modelo concretos en la informacion disponible.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio y Ollama mediante importacion de GGUF. La model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card solo advierte de que el modo de pensamiento genera salidas mas largas que el chat estandar.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas en la informacion disponible. Como referencia estructural, se compara con alternativas de tamano similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | ~3B (4,17B pesos) | No disponible | Apache 2.0 | GGUF (15 cuantizaciones) | Ingles y chino, tool use, modo think |
| Qwen2.5-3B-Instruct (GGUF) | ~3B | No disponible en esta ficha | Apache 2.0 | GGUF | Referencia habitual de 3B multilingue |
| Llama-3.2-3B-Instruct (GGUF) | ~3B | No disponible en esta ficha | Licencia Llama 3.2 | GGUF | Ingles principalmente, requiere aceptar licencia |

Los datos de Qwen2.5-3B y Llama-3.2-3B se incluyen solo como contexto de categoria; no se dispone de comparativas de rendimiento verificadas frente a Nanbeige4.3-3B en la informacion proporcionada.

## Limitaciones y advertencias

- Re-cuantizacion comunitaria: no hubo entrenamiento adicional ni evaluacion mas alla de una prueba basica; la calidad depende del proceso de cuantizacion y de la matriz de importancia.
- Perdida de calidad progresiva por debajo de 3 bits, mas visible en razonamiento y codigo; IQ1_M se describe como experimental y solo para demos.
- El modo de pensamiento produce salidas mas largas, lo que aumenta el consumo de contexto y la latencia.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de sesgos.
- Puede requerir una version reciente de llama.cpp para cargar los ficheros; la model card recomienda actualizar si falla la carga.
- Licencia Apache 2.0: permite uso comercial, pero el credito corresponde a los autores originales del modelo base; este repositorio solo aporta las conversiones cuantizadas.
- Los requisitos de memoria son estimaciones del autor; deben verificarse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niruai/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Instagram de NIRU AI: https://www.instagram.com/niruailab
