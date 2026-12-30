# Xylolabs/Speed-2-Decider-tt-model

## Resumen

Speed-2-Decider-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de generación de texto sKT-Ai-Labs/Speed-2-Decider sobre aceleradores Tenstorrent Blackhole, concretamente en un chip P150. No se trata de un modelo entrenado desde cero, sino de un bundle de inferencia que incluye manifiesto, scripts de instalación y kernels TT-NN para servir el modelo con un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la puesta en marcha de un modelo abierto en hardware no NVIDIA: el bundle fija las versiones de `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, y carga los pesos ya cuantizados en formato `bfp8-packed` (0,94 GB) desde el repositorio Xylolabs/Speed-2-Decider-Tenstorrent-Tensix. Con solo dos comandos de `tt-model` se descarga, se sirve en el puerto 20000 y se valida con una petición de prueba.

Es relevante ahora porque permite evaluar una alternativa de silicona a GPU convencional en cargas de generación de texto con latencias medidas y reproducibles, y además documenta el rendimiento energético (vatios y julios por token) de una configuración de un solo chip en una QuietBox 2. La información disponible no detalla la arquitectura interna ni el número de parámetros del modelo base; la ficha refleja únicamente los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base sKT-Ai-Labs/Speed-2-Decider) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | `bfp8-packed` (formato bloque flotante de 8 bits para Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `bfp8-packed/` (0,94 GB), cargados por el runtime TT-NN |

Datos adicionales del bundle: hardware objetivo Blackhole P150 (1 chip), `ttnn==0.83.0`, servidor OpenAI-compatible con `max_num_seqs = 1`, y requisitos de Linux x86_64, TT-KMD >= 2.11 y `tt-model` (tenstorrent/tt-model-manager). El instalador aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Arquitectura y entrenamiento

La información publicada no describe la arquitectura del modelo base sKT-Ai-Labs/Speed-2-Decider ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la capa de ejecución: el bundle compila kernels TT-NN mediante `tensix-runner` y `tensix-kernels`, con commit fijado en `install.sh`, y los pesos se sirven en `bfp8-packed`, una representación de 8 bits en bloques propia de la pila Tensix que reduce la huella a 0,94 GB.

Un detalle operativo relevante: en el primer arranque se compilan los kernels TT-NN por longitud de prompt en la caché `.tt-cache`, de modo que el coste inicial de compilación se amortiza en peticiones posteriores. El servidor funciona en modo de petición única (`max_num_seqs = 1`), lo que simplifica la gestión de memoria del dispositivo a costa de no ofrecer batching concurrente. El changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de argumento, que el streaming mantiene listas y oculta las cadenas de parada, y que un puerto ocupado se reporta antes de cargar los pesos.

## Capacidades

- Generación de texto autoregresiva mediante un servidor HTTP compatible con la API de OpenAI (`/v1/completions` y `/v1/chat/completions`).
- Llamadas a herramientas (*tool calling*): el changelog confirma soporte y preservación de los tipos de argumento en las llamadas.
- Streaming de respuestas con gestión de listas y ocultación de cadenas de parada.
- Ventana de contexto de 4224 tokens, adecuada para prompts de instrucciones y conversaciones cortas o medianas.
- Ejecución en hardware Tenstorrent Blackhole P150 con un solo chip, sin GPU NVIDIA.
- Despliegue reproducible mediante `tt-model pull/serve/check/stop` y caché de kernels `.tt-cache`.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponible en la información publicada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: sustituir una GPU por un Blackhole P150 en un servidor de desarrollo, sirviendo el modelo con `tt-model serve` y consumiéndolo desde un cliente OpenAI estándar sin cambiar código.
- Evaluación de eficiencia energética: medir vatios y julios por token (0,063 J/tok en el perfil medido) para comparar el coste operativo de Blackhole frente a GPU en cargas de generación cortas.
- Asistentes de chat con contexto acotado: con 4224 tokens de ventana y petición única, encaja en asistentes internos de una sola conversación activa donde la latencia y la previsibilidad importan más que el throughput agregado.
- Automatización con llamadas a herramientas: el soporte de *tool calling* con tipos de argumento preservados permite integrar el modelo en flujos que consultan APIs internas o ejecutan acciones estructuradas.
- Prototipado de agentes de un solo paso: útil para validar pipelines de agentes en un entorno de bajo consumo antes de escalar a infraestructura mayor, dado que `max_num_seqs = 1` limita la concurrencia.
- Entornos de desarrollo con requisitos de soberanía de hardware: despliegue en Linux x86_64 con TT-KMD >= 2.11 en equipos QuietBox 2, manteniendo los pesos y el runtime dentro de la propia infraestructura.
- Integración en CI para comprobar regresiones de calidad: `tt-model check` permite lanzar una petición de verificación tras cada actualización del bundle, y el changelog del 30 de diciembre sugiere un ciclo de releases activo.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 60.8 | 8426.5 | 645.21 | 41.3 | 0.063 | 1 chip `bfp8-packed` (d4096: 577.58) |

ISL y OSL son la longitud de entrada y salida en tokens; TTFT es el tiempo hasta el primer token; pp es el throughput de prefilling y tg el de decodificación. El autor remite al repositorio Xylolabs/Speed-2-Decider-Tenstorrent-Tensix para divergencia KL y precisión de verificación de respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150. El perfil medido corresponde a una QuietBox 2 con 4x Blackhole `p300c` y 180 W TDP, pero la ejecución documentada usa un solo chip.
- Software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model` (tenstorrent/tt-model-manager) y SFPI 7.96.0 (el instalador lo aprovisiona si falta).
- Memoria: los pesos `bfp8-packed` ocupan 0,94 GB; no se publica VRAM ni memoria de dispositivo recomendada más allá de eso.
- GPU consumer: no aplica en la configuración documentada; el bundle está orientado a Blackhole, no a CUDA.
- Opciones de despliegue: `tt-model pull` + `tt-model serve --port 20000` (servidor HTTP OpenAI-compatible). No se documentan rutas vLLM, llama.cpp, Ollama ni TGI para estos pesos, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput medidos (perfil p150, ISL 512, OSL 128, 1 usuario): TTFT 60,8; prefilling 8426,5; decodificación 645,21; 41,3 W; 0,063 J/tok. En la variante d4096 la decodificación baja a 577,58.
- Limitación operativa: `max_num_seqs = 1` y `max_model_len = 4224`; la primera ejecución compila kernels por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni benchmarks del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas.

| Aspecto | Speed-2-Decider-tt-model | Alternativa CUDA equivalente | Alternativa en hardware Tenstorrent |
|---|---|---|---|
| Parámetros | no disponible | no disponible | no disponible |
| Contexto | 4224 tokens | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Hardware | Blackhole P150 (1 chip) | GPU NVIDIA | otros bundles `tt-model` |
| Rendimiento | TTFT 60,8; 645,21 tok/s tg; 0,063 J/tok | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican ni la arquitectura, ni el número de parámetros, ni los idiomas soportados del modelo base; cualquier evaluación de calidad depende del repositorio sKT-Ai-Labs/Speed-2-Decider.
- Ventana de contexto limitada a 4224 tokens en el servidor configurado.
- Concurrencia nula: `max_num_seqs = 1` implica que las peticiones se atienden en serie; no es adecuado para cargas con muchos usuarios simultáneos.
- La primera petición de cada longitud de prompt dispara compilación de kernels TT-NN, lo que añade latencia y ocupa espacio en `.tt-cache`.
- El rendimiento publicado se midió en una QuietBox 2 con 4x Blackhole `p300c`; los resultados en otras configuraciones pueden variar.
- Requiere TT-KMD >= 2.11 y Linux x86_64; no hay soporte documentado para otros sistemas operativos o arquitecturas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia Apache-2.0 para scripts y manifiesto del bundle y para los pesos del modelo base; se recomienda revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole y Tensix son marcas de Tenstorrent.
- El bundle fija commits concretos de `tensix-runner` y `tensix-kernels`; actualizar el runtime puede requerir reconstruir el bundle.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Speed-2-Decider-tt-model
- Pesos en formato Tensix: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-tt-model/
- Gestor de modelos de Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
