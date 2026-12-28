# RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon

## Resumen

HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon es una cuantizacion comunitaria en formato GGUF del modelo base Qwen4-35B-A3B, publicada por RagingGirlAI. El objetivo declarado es ejecutar un modelo grande en equipos con 32 GB de memoria, en particular portatiles con Qualcomm Snapdragon X bajo Linux (ARM64), aunque los ficheros son GGUF estandar compatibles con llama.cpp. La cuantizacion sigue una receta generada mediante un proceso que el autor denomina RSI (recursive self-improvement): un agente construye una version, la mide y genera la siguiente.

El repositorio separa el modelo principal (20,5 GB, Q4_K_M con calibracion imatrix) de una tabla de n-gramas de 11,5 GB que se recomienda mantener en el SSD con `--lazy-mode on`, de un proyector de vision Q8_0 (0,6 GB) y de un modelo draft de 1,1 GB para decodificacion especulativa con MTP. El modelo base es de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, y hereda las capacidades multimodal y conversacional de Qwen4-35B-A3B.

Su relevancia actual es practica: demuestra como combinar cuantizacion imatrix, decodificacion especulativa MTP y offloading de estructuras auxiliares a disco permite acercarse a la inferencia local de un MoE de 35B en un equipo de 32 GB, algo que con pesos en FP16 o BF16 seria inviable en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, segun metadatos del modelo base) |
| Parametros totales | 55.518.065.792 en los pesos cuantizados del repo; 35B nominales segun nombre del modelo base (3B activos) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 32768 tokens en el comando de ejemplo de llama-server |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (proyector de vision), Q4_K (modelo draft) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) |

Ficheros incluidos en el repositorio:

| Fichero | Funcion | Tamano (GB) |
|---|---|---:|
| `HexaDragon-Qwen4-35B-A3B-RSI-80-Q4_K_M-00001-of-00002.gguf` | Modelo principal | 20,5 |
| `HexaDragon-Qwen4-35B-A3B-RSI-80-Q4_K_M-00002-of-00002.gguf` | Tabla de n-gramas (permanece en SSD) | 11,5 |
| `mmproj-Qwen4-35B-A3B-Q8_0.gguf` | Proyector de vision | 0,6 |
| `mtp-HexaDragon-Qwen4-35B-A3B-Q4_K.gguf` | Modelo draft para decodificacion especulativa | 1,1 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B de Qwen, una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Este repositorio no reentrena el modelo: aplica una cuantizacion Q4_K_M con calibracion imatrix, siguiendo una receta denominada `RSI-80` obtenida por un proceso de busqueda iterativo asistido por agente sobre la variante Chiseled del mismo modelo. Segun la model card, el proceso de RSI se ejecuto efectivamente sobre la variante Chiseled, no sobre este modelo, cuya receta se limito a heredar.

La innovacion tecnica del paquete se concentra en el despliegue: separa la tabla de n-gramas (11,5 GB) del modelo principal para poder cargarla de forma perezosa desde SSD, incorpora un proyector multimodal Q8_0 para entrada de imagenes y texto, y anade un modelo draft MTP de 1,1 GB que habilita decodificacion especulativa (`--spec-type draft-mtp`) en llama.cpp. La model card tambien menciona un motor propio, HexaDragon-32GB (directorio `engine-omarchy`, con codigo fuente), que reparte la ejecucion entre CPU, NPU y GPU en Snapdragon X bajo Linux (Omarchy); el port a Windows (`engine-windows`) esta vacio a fecha de publicacion.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino.
- Capacidad multimodal de entrada: imagen y texto (`image-text-to-text`), mediante el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Decodificacion especulativa con modelo draft MTP, que acelera la generacion en llama.cpp.
- Inferencia local en dispositivos ARM64 Snapdragon X con 32 GB de memoria y en otros equipos compatibles con llama.cpp.
- Ejecucion mediante motor propio HexaDragon-32GB con reparto de carga entre CPU, NPU y GPU (solo Linux/Omarchy; sin version Windows).
- No hay informacion disponible sobre tool calling, uso de agentes, modo de razonamiento extendido ni otras capacidades especificas.

## Casos de uso

- Asistente local multimodal en portatil Snapdragon X: carga de los GGUF con `llama-server` o con el motor HexaDragon para procesar imagenes y texto sin conexion, aprovechando la ventana de 32768 tokens y el offloading de la tabla de n-gramas a SSD para mantenerse dentro de los 32 GB de RAM.
- Analisis de capturas y documentos en escritorio: el proyector de vision permite alimentar capturas de pantalla o fotos junto con instrucciones de texto para extraer informacion o resumir contenido en un equipo sin GPU dedicada.
- Generacion de texto acelerada en CPU/NPU ARM: el modelo draft MTP reduce el coste por token en hardware sin aceleradores graficos potentes, adecuado para tareas interactivas de redaccion o chat.
- Prototipado de aplicaciones con LLM en local con llama.cpp: uso del servidor OpenAI-compatible de `llama-server` para integrar un MoE de 35B en pipelines de desarrollo con licencia Apache 2.0.
- Evaluacion de tecnicas de cuantizacion en investigacion: el paquete sirve como caso reproducible de cuantizacion imatrix con receta generada por agente y de decodificacion especulativa MTP.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, permite procesar texto e imagenes sensibles sin salida a servidores externos.
- Documentacion y soporte en ingles y chino: generacion y traduccion de textos tecnicos en los dos idiomas cubiertos por el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete completo ocupa 33,7 GB en disco; la model card asume maquinas de 32 GB de RAM y recomienda mantener la tabla de n-gramas (11,5 GB) en SSD con `--lazy-mode on`.
- Modelo principal Q4_K_M: 20,5 GB de pesos, mas margen para KV cache y estado de inferencia con contexto de 32768 tokens.
- Modelo draft MTP: 1,1 GB adicionales si se usa decodificacion especulativa.
- Proyector de vision: 0,6 GB adicionales si se usan imagenes.
- Hardware objetivo: equipos Qualcomm Snapdragon X con 32 GB (ARM64) bajo Linux; tambien funciona en otros equipos compatibles con llama.cpp b13489 o superior.
- El motor propio HexaDragon-32GB usa CPU, NPU y GPU conjuntamente; el port a Windows no esta disponible.
- Opciones de despliegue: `llama-server` de llama.cpp con `--spec-type draft-mtp`, `--load-mode none`, `--lazy-mode on` y `-c 32768`; la model card no menciona otros motores (vLLM, TGI, Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon | 35B totales / 3B activos | 32768 (ejemplo) | GGUF Q4_K_M | Apache 2.0 | Cuantizacion comunitaria con MTP y proyector de vision |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | pesos originales | no disponible en la informacion | Modelo original; requiere mas memoria sin cuantizar |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | igual | no disponible | GGUF | no disponible en la informacion | Variante del mismo autor usada para medir la receta RSI |
| Otras alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card advierte explicitamente de que las respuestas pueden ser incorrectas (riesgo de alucinacion especifico del modelo).
- Solo se declaran ingles y chino; no hay soporte documentado de castellano.
- El dado de parametros del Hub (55.518.065.792) no coincide con los 35B nominales del nombre y del modelo base; conviene verificarlo antes de planificar memoria.
- La receta de cuantizacion se midio sobre la variante Chiseled; la model card indica que este modelo solo se comprobo brevemente.
- Si se mantiene la tabla de n-gramas en RAM en lugar de usar `--lazy-mode on`, se supera con facilidad la memoria de los equipos objetivo.
- Requiere llama.cpp b13489 o superior; versiones anteriores no soportaran alguno de los parametros del ejemplo.
- El motor HexaDragon solo esta disponible y documentado para Linux (Omarchy); el port a Windows esta vacio.
- Sin informacion disponible sobre sesgos conocidos.
- Licencia Apache 2.0, sin restricciones de uso comercial declaradas; revisar `NOTICE` para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Chiseled del autor: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/blob/main/LICENSE
- Atribuciones: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/blob/main/NOTICE
- Motor propio (Linux): https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/tree/main/engine-omarchy
- Motor (Windows, pendiente): https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/tree/main/engine-windows
- Omarchy (distribucion Linux mencionada): https://omarchy.org
- Discusiones/discussions: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/discussions
