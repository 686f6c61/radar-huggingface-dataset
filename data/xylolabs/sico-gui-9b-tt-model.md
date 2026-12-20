# Xylolabs/Sico-GUI-9B-tt-model

## Resumen

Sico-GUI-9B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-9B (9B parámetros, familia Qwen3) sobre aceleradores Tenstorrent Blackhole, concretamente en una chip P150 y en configuraciones multi-chip p300 y p300x2. No es un modelo nuevo: es un bundle de pesos cuantizados en bfp8-packed (12,18 GB) junto con scripts y manifiesto para servirlo mediante un servidor HTTP compatible con la API de OpenAI, usando tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El interés del paquete es de infraestructura más que de modelado: ofrece una vía reproducible para servir un modelo de 9B en hardware Tenstorrent con cuantización de bloque bfp8 y métricas de rendimiento publicadas por perfil (TTFT, tokens por segundo, vatios y julios por token). El modelo base está orientado a generación de texto y, por su nombre y procedencia, a tareas de interfaz gráfica y automatización de GUI, aunque en este bundle el endpoint HTTP solo sirve texto.

La licencia del modelo es MIT y los scripts del bundle son Apache-2.0. El proyecto es una iniciativa comunitaria independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según etiqueta `qwen3` del bundle); detalles internos del modelo base no disponibles |
| Parametros totales | 9B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens en el servidor HTTP del bundle (`max_model_len = 4224`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp8-packed (formato de bloque de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp8-packed (12,18 GB), cargados desde Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Sico-GUI-9B, un modelo de 9B parámetros de la familia Qwen3 según las etiquetas del repositorio. La model card del bundle no documenta la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería al repositorio del modelo base, no disponible en la información proporcionada.

La innovación técnica del paquete está en la capa de ejecución: pesos cuantizados en bfp8-packed (formato de bloque propio de Tenstorrent), kernels TT-NN compilados por longitud de prompt en `.tt-cache` en el primer arranque, y un servidor HTTP compatible con OpenAI construido sobre tensix-runner y tensix-kernels con ttnn 0.83.0. El despliegue requiere Linux x86_64, una Blackhole P150, TT-KMD >= 2.11 y tt-model-manager; install.sh provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generación de texto autoregresiva mediante endpoint HTTP compatible con OpenAI.
- Soporte de tool calling: el propio quickstart incluye `tt-model check --tools`, lo que indica que el bundle expone y verifica function calling.
- Ejecución en una sola petición simultánea (`max_num_seqs = 1`): no hay batching concurrente en el servidor incluido.
- Capacidades multilingües: no disponibles en la información del bundle.
- Entrada de imagen y audio: el modelo base Sico-GUI-9B podría soportarlas, pero este bundle solo sirve texto y no enruta imagen ni audio por el endpoint HTTP.
- Modo de razonamiento tipo think: no disponible en la información proporcionada.

## Casos de uso

- Automatización de interfaces gráficas en entorno controlado: el modelo base está orientado a tareas de GUI y el bundle permite servirlo en local sobre Blackhole para prototipos de agentes que interpretan descripciones de pantalla y generan acciones, con la ventaja de ejecutarse en hardware propio sin GPU.
- Evaluación de hardware Tenstorrent en I+D: el paquete incluye perfiles de rendimiento medidos (p150, p300, p300x2) que permiten comparar latencia y eficiencia energética frente a GPU antes de decidir una compra o un despliegue.
- Servicio de texto interno de baja concurrencia: con `max_num_seqs = 1` y 4224 tokens de contexto, encaja en herramientas internas de un solo usuario (asistentes de documentación, resúmenes de ficheros, generación de snippets) donde no se necesita paralelismo.
- Integración en pipelines con function calling: el soporte de tools permite conectar el modelo a APIs internas para tareas como consultar un catálogo o lanzar acciones parametrizadas, siempre que el cliente respete el límite de una petición a la vez.
- Banco de pruebas de cuantización bfp8: investigadores pueden medir la degradación de calidad del formato bfp8-packed frente a los pesos originales usando las métricas de divergencia KL y precisión de respuesta publicadas en el repositorio de pesos.
- Prototipado de agentes multi-paso en local: aunque el servidor no hace batching, un orquestador externo puede encadenar llamadas secuenciales con tool calling para tareas de planificación sencilla, aprovechando la latencia de 101,7 ms de TTFT en la configuración p300x2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El bundle sí publica métricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512 y OSL 128, un usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 235,4 | 2.175,2 | 28,51 | 67,3 | 2,328 |
| p300 | 2 | 145,5 | 3.518,2 | 47,83 | 126,5 | 2,560 |
| p300x2 | 4 | 101,7 | 5.033,9 | 78,00 | 238,3 | 2,916 |

Entre paréntesis, la model card indica valores alternativos para d4096: 27,80 tok/s en p150, 47,45 tok/s en p300 y 76,94 tok/s en p300x2. Para divergencia KL y precisión de respuesta remite al repositorio Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix.

## Requisitos de hardware

- VRAM equivalente: no aplica; el bundle usa memoria de los chips Blackhole. Los pesos bfp8-packed ocupan 12,18 GB.
- Hardware mínimo: 1 chip Blackhole P150, Linux x86_64, TT-KMD >= 2.11 y tt-model-manager.
- Configuraciones soportadas: p150 (1 chip), p300 (2 chips) y p300x2 (4 chips, como en QuietBox 2 con 4x Blackhole p300c a 180 W TDP).
- GPU consumer: no aplica; este bundle no está pensado para GPU NVIDIA o AMD.
- Despliegue: `tt-model pull` y `tt-model serve` con servidor HTTP compatible con OpenAI en el puerto 20000; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: TTFT de 235,4 ms (p150) a 101,7 ms (p300x2); generación de 28,51 a 78,00 tok/s con ISL 512 y OSL 128; eficiencia de 2,328 a 2,916 J/tok.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade tiempo de arranque inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-tt-model | 9B (base) | 4224 (servidor del bundle) | Blackhole P150 / p300 / p300x2 | MIT (pesos), Apache-2.0 (scripts) | Hugging Face, 0 descargas |
| microsoft/Sico-GUI-9B | 9B | no disponible | GPU convencional | MIT | Hugging Face (modelo base) |
| Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix | 9B (base) | no disponible | Blackhole | no disponible | Hugging Face (repositorio de pesos) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a otros modelos de 9B (por ejemplo, de la familia Qwen3 en GPU), por lo que la comparativa se limita a parámetros, contexto, hardware y licencia.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas concurrentes sin un orquestador que serialice las llamadas.
- Contexto limitado a 4224 tokens en el endpoint HTTP del bundle, inferior al que podría soportar el modelo base.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base pueda soportarlas.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia inicial y uso de disco adicional.
- Dependencia fuerte de versiones concretas: ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0 y Linux x86_64; cambios de versión pueden romper el bundle.
- Sesgos conocidos y riesgo de alucinación: no documentados en la model card del bundle; deben evaluarse sobre el modelo base.
- Licencia MIT para los pesos y Apache-2.0 para scripts; el uso comercial está permitido, pero conviene revisar las condiciones del modelo base microsoft/Sico-GUI-9B.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Sico-GUI-9B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
