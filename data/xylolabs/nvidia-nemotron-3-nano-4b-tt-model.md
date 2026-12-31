# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-tt-model

## Resumen

NVIDIA-Nemotron-3-Nano-4B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (4.000 millones de parámetros, familia Nemotron 3 Nano de NVIDIA) sobre aceleradores Tenstorrent Blackhole, en concreto una chip P150, mediante una pila propia formada por tensix-runner, tensix-kernels y ttnn 0.83.0. No es un modelo entrenado desde cero: es una integración de inferencia optimizada con pesos cuantizados en formato bfp8-packed (4,99 GB) procedentes del repositorio hermano Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix.

El interés práctico reside en que expone el modelo a través de un servidor HTTP compatible con la API de OpenAI gestionado por tt-model-manager, de modo que un modelo de 4B parámetros con modo de razonamiento opcional puede servirse en hardware no-GPU (Tenstorrent Blackhole, TT-QuietBox 2) con un consumo medido de 52,8 W y 45,30 tokens/s de generación en batch 1. Está pensado para desarrolladores que evalúan alternativas de inferencia fuera del ecosistema CUDA y para prototipos de agentes con tool calling en entornos de bajo consumo.

La ficha refleja el estado del repositorio a 29 de diciembre de 2026, con 0 descargas y 1 like, y con documentación de rendimiento limitada a un único perfil medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base NVIDIA Nemotron 3 Nano; detalles internos de atención no disponibles en la información proporcionada) |
| Parametros totales | 4 mil millones (según el nombre del modelo base, NVIDIA-Nemotron-3-Nano-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor incluido (contexto máximo nativo del modelo base: no disponible) |
| Tipos de cuantizacion | bfp8-packed (formato block floating point de 8 bits empaquetado para Tensix); pesos BF16 solo como referencia en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Pesos: nvidia-nemotron-open-model-license. Scripts y servidor del bundle: Apache-2.0 |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 4,99 GB); el modelo base upstream se distribuye en BF16 (safetensors) |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento propio: es un bundle de ejecución que carga los pesos del modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (commit `dfaf35de3e30`) transformados a bfp8-packed y servidos por tensix-runner y tensix-kernels sobre ttnn 0.83.0. La arquitectura subyacente es la del Nemotron 3 Nano de NVIDIA, un transformer decoder-only de 4B parámetros; la información proporcionada no detalla número de capas, cabezas, dimensión oculta ni composición del dataset de entrenamiento (tokens, mezcla de datos, RLHF/DPO).

La innovación técnica del paquete es la ruta de ejecución en hardware Tensix: decodificación trazada simple (plain traced decode) con compilación de kernels TT-NN por longitud de prompt en la caché `.tt-cache`, cuantización bfp8 empaquetada para reducir el peso a 4,99 GB y un servidor HTTP compatible con OpenAI con soporte de tool calling. El modo de razonamiento está desactivado por defecto y se activa por petición con `"chat_template_kwargs": {"enable_thinking": true}` (etiquetas think internas del modelo base). El changelog del 30 de diciembre de 2026 indica correcciones en la conservación de tipos de argumentos en tool calls y en el manejo de streaming.

## Capacidades

- Generación de texto autoregresiva con ventana de 4.224 tokens en la configuración por defecto del servidor.
- Modo de razonamiento opcional (thinking) activable por petición mediante `enable_thinking`.
- Tool calling / function calling, con verificación incluida en el flujo de arranque (`tt-model check --tools`) y conservación de tipos de argumentos tras el changelog del 30 de diciembre de 2026.
- Soporte de streaming de respuestas, con listas preservadas y cadenas de parada ocultas según el changelog.
- Servidor HTTP compatible con la API de OpenAI, lo que permite sustituir clientes OpenAI existentes sin cambiar el código de aplicación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles (el pipeline es text-generation).

## Casos de uso

- Inferencia de bajo consumo en edge o laboratorio: el modelo se ejecuta en una única chip Blackhole P150 con 52,8 W medidos, lo que permite desplegar un LLM de 4B en entornos con restricciones térmicas o de potencia donde una GPU dedicada no es viable.
- Prototipado de agentes con tool calling: el servidor expone la API de OpenAI y valida las herramientas con `tt-model check --tools`, de modo que un agente multi-paso puede desarrollarse contra el endpoint local en el puerto 20000 sin depender de APIs en la nube.
- Evaluación de alternativas a CUDA: equipos que comparan Tenstorrent frente a GPU pueden medir TTFT (201,8 ms), generación (45,30 tokens/s) y eficiencia (1,130 J/token) con el mismo modelo y prompt de referencia.
- Asistentes de código en entornos aislados: con 4.224 tokens de contexto y tool calling, el modelo sirve para autocompletado, generación de fragmentos y llamadas a herramientas en flujos de desarrollo sin conexión externa.
- Generación de texto con razonamiento controlado: activando `enable_thinking` solo en las peticiones que lo requieren, se puede reservar el coste de cómputo del razonamiento para consultas complejas y mantener respuestas directas en el resto.
- Banco de pruebas de cuantización: al disponer de los pesos BF16 upstream y de la versión bfp8-packed en el repositorio hermano, es posible comparar precisión y rendimiento entre ambas representaciones en la misma plataforma.
- Servicio local de un solo usuario para demos: la configuración `max_num_seqs: 1` está optimizada para uso interactivo individual, adecuada para estaciones de trabajo TT-QuietBox 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es el perfil medido por el autor:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 201,8 | 2.536,8 | 45,30 | 52,8 | 1,130 | 1 chip bfp8-packed (d4096: 44,69) |

Medido en una chip Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada simple, ttnn 0.83.0, tensix-runner v0.4.0). Los datos de precisión se remiten al repositorio Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix, no incluidos aquí. No hay comparación con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria del acelerador Tenstorrent, con pesos bfp8-packed de 4,99 GB.
- Hardware obligatorio: una chip Tenstorrent Blackhole P150 (p300c), Linux x86_64, TT-KMD >= 2.11 y tt-model-manager.
- No cabe en GPU de consumo por diseño: el bundle está atado a la pila TT-NN y a los kernels Tensix; no se documenta ruta para RTX 4090, A100, H100 u otras GPU.
- Despliegue: tt-model-manager (`tt-model pull` con `--with-weights`, `tt-model serve --port 20000`, `tt-model stop`), con servidor HTTP compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- SFPI 7.96.0 se aprovisiona en el venv del bundle si es necesario mediante `install.sh`.
- Latencia y throughput: TTFT de 201,8 ms con ISL 512 y OSL 128, prefill de 2.536,8 tokens/s, generación de 45,30 tokens/s en batch 1 (44,69 tokens/s con d4096).
- Consumo: 52,8 W medidos y 1,130 J/token en el perfil p150.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia de arranque inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-tt-model (este) | 4B | 4.224 tokens (servidor) | 45,30 tok/s tg, 201,8 ms TTFT en Blackhole P150 | nvidia-nemotron-open-model-license + Apache-2.0 (bundle) | Hugging Face, 0 descargas, 1 like |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | no disponible | nvidia-nemotron-open-model-license | Hugging Face (upstream) |
| Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix | 4B | no disponible | datos de precisión en su card | nvidia-nemotron-open-model-license | Hugging Face (pesos bfp8) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de un modelo base de NVIDIA, hereda los sesgos de su entrenamiento, no detallado aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modo de razonamiento debe activarse explícitamente y su efecto sobre la precisión no está cuantificado.
- Contexto limitado a 4.224 tokens por defecto y servicio de un solo usuario (`max_num_seqs: 1`), lo que descarta cargas concurrentes.
- Idiomas soportados no disponibles; no se garantiza calidad fuera de los idiomas del modelo base.
- Licencia de pesos: nvidia-nemotron-open-model-license, con términos propios que deben revisarse antes de uso comercial; los scripts del bundle son Apache-2.0.
- Dependencia estricta de hardware y software: Linux x86_64, Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0 y versiones concretas de tensix-runner y tensix-kernels fijadas en `install.sh`.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio recién creado (28 de diciembre de 2026) con un único like y sin descargas: madurez y soporte limitados.
- Primera ejecución lenta por compilación de kernels TT-NN por longitud de prompt; el rendimiento puede variar con longitudes de secuencia distintas del perfil medido.

## Enlaces

- Hugging Face (este bundle): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-tt-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Pesos cuantizados Tenstorrent Tensix: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-4b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix bfp gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia del bundle: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix/blob/fa009df7d21e650a2df7414ff93b625edc5ab08a/LICENSE
