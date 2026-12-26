# paulccg/Loyal-6GB-MTP-GGUF

## Resumen
Loyal-6GB-MTP-GGUF es un paquete GGUF de 6,40 GB publicado por el usuario paulccg que combina el modelo Loyal 6GB de LoyalAI (27B parámetros según la nomenclatura del modelo base) con una capa de multi-token prediction (MTP) para decodificación especulativa en llama.cpp. El objetivo es añadir drafting especulativo sin descargar un fichero draft independiente: la capa predictora reutiliza los pesos de entrada y salida de Loyal, lo que ahorra 1,44 GB en disco frente a instalar el draft Q4_0 separado de ggml-org.

El modelo está pensado para ejecución en CPU con llama.cpp (release b13638) y cuantización ternaria TQ1_0, con un plan de buffers de 6,28 GiB a 2K de contexto y caché F16. La relevancia actual radica en que permite probar decodificación especulativa en hardware sin GPU con un único fichero, aunque las mediciones del propio autor muestran que la ganancia de velocidad es marginal en CPU: la mediana del ratio de decodificación es 1,0196 con draft de 1 token y 0,9995 con draft de 2 tokens, con 705 de 1.058 sugerencias aceptadas.

El repo tiene 1.583 descargas y 3 likes, licencia Apache 2.0, y declara explícitamente que no hay resultados de GPU, móvil ni contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de multi-token prediction (MTP) para decodificación especulativa; base derivada de LoyalAI/loyal-6gb y ggml-org/Qwen3.8-27B-GGUF |
| Parametros totales | No disponible de forma verificada (el recuento del repo es sin verificar; el modelo base se denomina 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens en la configuración de ejemplo y en los benchmarks del autor |
| Tipos de cuantizacion | TQ1_0 (ternaria); el draft MTP procede de un Q4_0 de ggml-org |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único fichero de 6,40 GB; variante sin MTP de 6,16 GB) |

## Arquitectura y entrenamiento
La ficha describe un merge de pesos: el modelo objetivo es Loyal 6GB en cuantización ternaria TQ1_0 y la capa predictora MTP se construye a partir de los pesos de entrada y salida de Loyal, en lugar de usar el draft Q4_0 independiente de ggml-org. El resultado es un GGUF único que contiene todos los pesos, con soporte de `--spec-type draft-mtp` y `--spec-draft-n-max` en llama-server. El conversor (`add-mtp.mjs`, Node.js 22 o superior, sin dependencias npm) permite añadir la capa MTP a una copia local descargando solo los últimos 239 MB del draft y verificando cada chunk utilizado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card únicamente documenta el proceso de fusión y las pruebas de inferencia en CPU con llama.cpp b13638, cuatro hilos, contexto 2K, caché F16, un slot y decodificación greedy con thinking desactivado.

## Capacidades
- Generación de texto conversacional en formato chat, con plantilla de chat de Qwen y opción de thinking activable o desactivable mediante `enable_thinking`.
- Decodificación especulativa integrada mediante MTP, con límite configurable de tokens draft (1, 2 o 4).
- Ejecución en CPU con llama.cpp, sin necesidad de GPU (`-ngl 0 -ngld 0`).
- Compatibilidad con el ecosistema llama.cpp: llama-server, llama-cli y el formato GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo.

## Casos de uso
- Chat local en CPU sin GPU: el fichero de 6,40 GB se carga con llama-server y un plan de buffers de 6,28 GiB a 2K de contexto, adecuado para equipos con 8 GB de RAM libre y sin acelerador gráfico.
- Evaluación de decodificación especulativa: permite comparar el draft MTP integrado frente al draft Q4_0 separado de ggml-org en el mismo entorno, con el protocolo de benchmark publicado por el autor.
- Despliegue en entornos con almacenamiento limitado: al compartir los pesos de entrada y salida con el predictor, se ahorran 1,44 GB frente a la instalación de dos ficheros (6,40 GB frente a 7,84 GB).
- Integración en pipelines de CI para pruebas de regresión de inferencia: el conversor y el benchmark offline (`which-gguf` release `mtp-speed-v1.0`) permiten reproducir las mediciones sin conexión.
- Prototipado de asistentes conversacionales con thinking desactivado: la configuración de ejemplo arranca el servidor en 127.0.0.1:8080 con `--reasoning off` y `enable_thinking:false`, útil para respuestas directas.
- Conversión de modelos Loyal existentes: el conversor en navegador (Chrome o Edge) o en terminal añade MTP a una copia local de Loyal 6GB sin subir el modelo a ningún servicio.

## Benchmarks y rendimiento
El autor publica mediciones en CPU Linux x86-64 con llama.cpp b13638, cuatro hilos, contexto 2K, caché F16, un slot, decodificación greedy y thinking desactivado, sobre 100 peticiones cronometradas y diez prompts ejecutados dos veces por configuración:

| Limite de draft | Ratio mediano de decodificacion | Tokens/s agrupados | Prompts mas rapidos | Aceptados / propuestos | RAM pico |
|---|---:|---:|---:|---:|---:|
| Desactivado | 1,0000 | 2,017 | — | — | 6,31 GiB |
| Integrado · 1 | 1,0196 | 2,008 | 6 / 10 | 539 / 693 | 6,62 GiB |
| Integrado · 2 | 0,9995 | 1,859 | 5 / 10 | 705 / 1.058 | 6,62 GiB |
| Integrado · 4 | 0,8660 | 1,502 | 4 / 10 | 813 / 1.666 | 6,64 GiB |
| Separado · 2 | 0,9750 | 1,838 | 4 / 10 | 705 / 1.054 | 8,01 GiB |

Un ratio superior a 1 indica mayor velocidad. En el prompt de potencias de dos la decodificación se aceleró un 17,9 % con draft integrado de dos tokens; en el aviso de biblioteca se ralentizó un 23,3 %. Con límite de cuatro tokens la mediana cayó un 13,4 %. No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- RAM/VRAM estimada: 6,04 GiB de buffers planificados para Loyal TQ1_0 sin MTP, 6,28 GiB con MTP integrado y 7,61 GiB con draft separado, todos a 2K de contexto y caché F16.
- RAM pico medida durante dos prompts cortos: 6,24 GiB (sin MTP), 6,61 GiB (MTP integrado) y 8,00 GiB (draft separado).
- GPU recomendadas: no disponible; el autor indica que no hay pruebas en GPU, móvil ni contexto largo.
- Cabe en GPU de consumo: no verificado. El único entorno probado es CPU Linux con cuatro hilos.
- Opciones de despliegue: llama.cpp release b13638 (llama-server, llama-cli). No se documentan vLLM, TGI, Ollama ni otras.
- Latencia y throughput estimados: mediana de 2,017 tokens/s sin draft y 2,008 tokens/s con draft de un token en el entorno CPU descrito; el throughput cae a 1,502 tokens/s con límite de cuatro.
- Espacio en disco: 6,40 GB para el fichero combinado; 7 GB libres recomendados durante la conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el entorno del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-6GB-MTP-GGUF (este) | No verificado (base 27B) | 2.048 | 2,008 tok/s con draft 1; 6,62 GiB pico | Apache 2.0 | GGUF, 6,40 GB |
| Loyal-6GB-TQ1_0-GGUF (sin MTP) | Igual que el base | 2.048 | 2,017 tok/s; 6,31 GiB pico | Apache 2.0 | GGUF, 6,16 GB |
| Loyal TQ1_0 + draft Q4_0 de ggml-org | Igual que el base + draft | 2.048 | 1,838 tok/s con draft 2; 8,01 GiB pico | Apache 2.0 | Dos ficheros, 7,84 GB |

La diferencia principal entre las tres variantes es el consumo de disco y RAM: el paquete combinado ahorra 1,44 GB en disco y unos 1,4 GiB de RAM pico frente al draft separado, con un rendimiento en CPU prácticamente equivalente al modelo sin MTP.

## Limitaciones y advertencias
- El propio autor recomienda el fichero de 6,16 GB sin MTP para un primer chat, porque la ganancia de velocidad del draft integrado es marginal en CPU (ratio mediano 0,9995 con dos tokens).
- El recuento de parámetros del repo no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- No hay mediciones en GPU, dispositivos móviles ni contextos largos; el contexto probado es de 2K tokens.
- El protocolo de benchmark usa decodificación greedy, thinking desactivado y prompts cortos; los resultados no garantizan el comportamiento en conversaciones reales.
- Los prompts de prueba de cableado (suma y conteo) alcanzaron el límite de 32 tokens en la respuesta de conteo, por lo que no evalúan aceptación en diálogo real.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el draft de ggml-org tienen sus propias condiciones que deben revisarse por separado.
- La ejecución requiere llama.cpp b13638 o posterior para soportar `--spec-type draft-mtp`; versiones anteriores no reconocerán la capa MTP.
- El plan de buffers de 6,28 GiB no incluye el sistema operativo, prompts largos ni otros programas; hay que reservar memoria adicional.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/paulccg/Loyal-6GB-MTP-GGUF
- Descarga directa del GGUF: https://huggingface.co/paulccg/Loyal-6GB-MTP-GGUF/resolve/main/Loyal-6GB-TQ1_0-MTP.gguf?download=true
- Modelo base LoyalAI/loyal-6gb: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo base ggml-org/Qwen3.8-27B-GGUF: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- Variante sin MTP: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF
- Herramienta de conversión en navegador: https://paul-cch.github.io/which-gguf/loyal-6gb/#convert
- Comparativa de memoria: https://paul-cch.github.io/which-gguf/loyal-6gb/#mtp
- Resultados por prompt: https://paul-cch.github.io/which-gguf/mtp-speed/
- Benchmark offline: https://github.com/paul-cch/which-gguf/releases/tag/mtp-speed-v1.0
- Conversor en terminal: https://paul-cch.github.io/which-gguf/loyal-6gb/loyal-converter.zip
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Protocolo de benchmark: https://github.com/paul-cch/which-gguf/blob/3d4397e4d9f8a825202224a250723c34917a3a21/tools/mtp/benchmark.md#fixed-loyal-protocol
