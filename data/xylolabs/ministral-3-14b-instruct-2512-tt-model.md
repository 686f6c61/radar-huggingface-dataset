# Xylolabs/Ministral-3-14B-Instruct-2512-tt-model

## Resumen

Ministral-3-14B-Instruct-2512-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Mistral Ministral-3-14B-Instruct-2512-BF16 sobre aceleradores Tenstorrent Blackhole (una o varias chips). No es un modelo entrenado desde cero: es un bundle de manifiestos, scripts y pesos cuantizados en bfp8 (formato de punto flotante en bloque de Tenstorrent) para la pila TT-NN, servido mediante tensix-runner con un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad de un modelo de 14B parámetros de la familia Mistral a hardware no convencional (Tenstorrent Blackhole P150, P300 y configuraciones multi-chip como QuietBox 2 con 4x p300c), evitando la dependencia de GPUs NVIDIA. Los pesos se cargan desde el repositorio hermano Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix en formato `text-bfp8-packed` con un peso total de 15,63 GB.

Es relevante porque demuestra una ruta práctica de inference serving de un LLM instructivo de 14B sobre silicio abierto de Tenstorrent, con métricas de TTFT, throughput y potencia publicadas para configuraciones de 1, 2 y 4 chips en un QuietBox 2. La licencia es Apache-2.0 tanto para los scripts como para los pesos heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Ministral-3-14B-Instruct-2512); el bundle esta adaptado a TT-NN/Blackhole |
| Parametros totales | 14B (segun nomenclatura del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4224 tokens en el servidor OpenAI del bundle (`max_model_len = 4224`); el modelo base puede soportar mas, pero no esta documentado aqui |
| Tipos de cuantizacion | bfp8 (text-bfp8-packed); pesos del bundle en BF16-packed segun tags |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bfp8 empaquetado (repositorio Tenstorrent-Tensix, carpeta `text-bfp8-packed/`, 15,63 GB); formato nativo de TT-NN, no safetensors estandar |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), P300 (2 chips), p300x2 (4 chips) |
| Pila de ejecucion | tensix-runner (TT-NN 0.83.0) + tt-model-manager |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |

## Arquitectura y entrenamiento

El modelo subyacente es mistralai/Ministral-3-14B-Instruct-2512-BF16, un transformer decoder-only de la familia Ministral de Mistral AI afinado para instrucciones (etiquetas de chat instruct). El bundle de Xylolabs no reentrena el modelo: proporciona los pesos convertidos a bfp8 (block floating point de 8 bits, formato nativo de los núcleos Tensix de Tenstorrent) y los scripts/manifiestos necesarios para cargarlos en TT-NN mediante tensix-runner.

La innovación técnica del paquete es la integración con la pila TT-Model de Tenstorrent: comandos `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model check --tools` que provisionan el entorno (SFPI 7.96.0 en el venv del bundle si hace falta), descargan los pesos desde el repositorio Tenstorrent-Tensix (revisión `c4564449c628`) y levantan un servidor OpenAI-compatible. La compilación de kernels TT-NN la primera vez tardó 6 minutos en 4 núcleos de un Ryzen 9 9950X; arranques posteriores, 57 segundos. No se documentan detalles del dataset de entrenamiento, RLHF o DPO del modelo base en esta información.

## Capacidades

- Generación de texto instructivo en estilo chat (pipeline `text-generation`).
- Soporte de tool calling, validado por el comando `tt-model check --tools` del bundle.
- Compatibilidad con la API HTTP de OpenAI, lo que permite integrarlo con clientes y frameworks estándar.
- Ejecución sobre Blackhole P150/P300 con distintas configuraciones de chips (1, 2 o 4), con escalado de throughput al añadir chips.
- Razonamiento de instrucciones heredado del modelo base Ministral-3-Instruct.
- Multilingüismo: no disponible en la información proporcionada (el modelo base puede tenerlo, pero no se documenta en este bundle).
- Visión, audio y modos "thinking": no disponibles en la información; el bundle se etiqueta como `text-generation`.
- Rendimiento energético monitorizado: el bundle publica potencia en watios y energía por token (J/tok).

## Casos de uso

- Inferencia local en hardware Tenstorrent Blackhole: permite desplegar un modelo instructivo de 14B en un QuietBox 2 o en una P150 sin GPUs NVIDIA, útil para laboratorios y entornos con requisitos de soberanía de hardware.
- Chatbot interno de baja concurrencia: con `max_num_seqs = 1` el servidor está pensado para un usuario simultáneo, así que encaja en asistentes personales o herramientas de un solo operador, no en servicios públicos concurrentes.
- Asistentes con tool calling: el bundle valida `tt-model check --tools`, por lo que se puede conectar a funciones locales (consulta de bases de datos, ejecución de comandos) mediante la API OpenAI-compatible.
- Evaluación de la pila TT-NN/TT-Model: como ejemplo de referencia para medir TTFT, throughput (pp/tg) y eficiencia energética de un LLM en Blackhole, útil para investigación sobre aceleradores abiertos.
- Prototipado de pipelines de generación con contexto medio (hasta 4224 tokens): casos de resumen de documentos cortos, clasificación con few-shot y redacción guiada.
- Benchmark de conversión bfp8: sirve como punto de partida para cuantizar otros modelos Mistral o similares a bfp8 con la herramienta tensix-bfp-gptq de Xylolabs.
- Demostraciones y pruebas de concepto en entornos de borde con presupuesto energético controlado (70,6 W en P150, 203,3 W en 4 chips).

## Benchmarks y rendimiento

Tabla de rendimiento publicada por el autor (medido en QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0, ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 161,3 | 3.173,3 | 20,77 | 70,6 | 3,420 | 1 chip, text-bfp8-packed (d4096: 19,78) |
| p300 | 512 | 128 | 1 | 130,3 | 3.929,3 | 25,03 | 120,2 | 4,826 | 2 chips, text-bfp8-packed (d4096: 23,65) |
| p300x2 | 512 | 128 | 1 | 121,6 | 4.211,8 | 28,72 | 203,3 | 7,123 | 4 chips, text-bfp8-packed (d4096: 26,89) |

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; el autor remite a su repositorio Tenstorrent-Tensix para divergencia KL y precisión de answer-check.

## Requisitos de hardware

- VRAM: no aplica (no es GPU); el bundle ocupa 15,63 GB de pesos `text-bfp8-packed`.
- Hardware: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o p300x2 (4 chips, p. ej. QuietBox 2 con 4x p300c).
- Consumo medido: 70,6 W en P150, 120,2 W en P300 y 203,3 W en configuración de 4 chips, a 180 W TDP por chip p300c.
- Sistema operativo: Linux x86_64 con TT-KMD >= 2.11 y tt-model-manager instalado.
- No cabe en GPU de consumo convencional: no está soportado por RTX, A100, H100, etc. (el bundle es específico de TT-NN).
- Despliegue: tensix-runner + tt-model-manager + ttnn 0.83.0; el servidor expone API HTTP compatible con OpenAI en el puerto configurado (p. ej. 20000).
- Concurrencia: `max_num_seqs = 1`, un solo request a la vez; `max_model_len = 4224`.
- Latencia de arranque: primera ejecución 6 minutos (compilación de kernels TT-NN) en 4 núcleos de Ryzen 9 9950X; arranques posteriores 57 segundos.
- Throughput: 20,77 tok/s (tg) en p150, 25,03 tok/s en p300 y 28,72 tok/s en p300x2, con TTFT de 121 a 161 ms en ISL 512.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia indirecta, el modelo base Ministral-3-14B-Instruct-2512-BF16 (Mistral AI) es el punto de partida; este bundle se diferencia en la pila de ejecución (Tenstorrent TT-NN vs. CUDA/ROCm) y en la cuantización bfp8, no en la arquitectura ni en los parámetros.

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-tt-model | 14B | 4224 tok (servidor) | Apache-2.0 | Tenstorrent Blackhole | HF (bundle) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible aquí | Apache-2.0 | GPU/CPU convencionales | HF (modelo base) |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix | 14B | no disponible | Apache-2.0 | Tenstorrent Blackhole | HF (pesos) |

## Limitaciones y advertencias

- Servidor de un solo request (`max_num_seqs = 1`): no apto para producción con concurrencia real.
- Contexto efectivo limitado a 4224 tokens por configuración del servidor, aunque el modelo base admita más.
- Cuantización bfp8: puede degradar la calidad respecto a BF16; el autor remite a KL divergence y answer-check para evaluar la pérdida, pero no se incluyen cifras aquí.
- Primera puesta en marcha lenta (6 minutos compilando kernels TT-NN); planifica el arranque en pipelines de despliegue.
- Requiere Linux x86_64, TT-KMD >= 2.11 y Blackhole; no funciona en GPUs convencionales ni en Windows/macOS.
- Proyecto de comunidad independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Idiomas soportados: no disponibles; conviene validar comportamiento multilingüe antes de usarlo fuera de inglés.
- Sin benchmarks de calidad publicados en la información disponible; las métricas son únicamente de rendimiento (TTFT, pp, tg, W, J/tok).
- Licencia Apache-2.0 en scripts y en pesos heredados del modelo base; revisar NOTICE y LICENSE del bundle antes de redistribuir.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: disponibilidad aún no contrastada por la comunidad.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-tt-model
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
