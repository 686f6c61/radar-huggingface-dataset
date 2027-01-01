# Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model

## Resumen

Nemotron-3-Nano-30B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo NVIDIA Nemotron-3-Nano-30B-A3B (arquitectura MoE híbrida con capas Mamba2, 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token) sobre hardware Tenstorrent Blackhole, en concreto una única tarjeta P150 o configuraciones multi-chip como el TT-QuietBox 2 (p300c). No es un modelo entrenado desde cero: es un artefacto de cuantización y empaquetado (formato bfp4-packed) derivado del checkpoint BF16 oficial de NVIDIA, publicado el 13 de diciembre de 2026 y actualizado el 29 de diciembre de 2026.

El interés de esta publicación es que demuestra inferencia de un modelo MoE grande sobre aceleradores de silicio no-GPU, con un servidor HTTP compatible con OpenAI y soporte de tool calling. En una sola P150 se miden 598,8 ms de time-to-first-token (ISL 512, OSL 128) y 130,42 tokens/s de generación con 70,5 W de consumo; con 4 chips en tensor-parallel (p300x2) se alcanzan 160,79 tokens/s a 205,8 W. Esto lo convierte en una alternativa evaluable para despliegue de bajo consumo alejado de NVIDIA.

El modelo resuelve tareas de generación de texto, razonamiento y uso de herramientas, con un modo de razonamiento (etiquetas think) desactivable. Su principal restricción práctica es que el bundle limita por defecto la ventana a 4.224 tokens y opera en modo mono-usuario, serializando peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con capas Mamba2 (modelo base NVIDIA Nemotron-3-Nano-30B-A3B) |
| Parametros totales | ~30.000 millones (30B) |
| Parametros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (`--max-seq` ajustable; el modelo base puede soportar más, dato exacto no disponible en la información proporcionada) |
| Tipos de cuantizacion | bfp4-packed (bfp4); pesos cargados desde `bfp4-packed/` del repo Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (pesos); scripts y servidor del bundle bajo Apache-2.0 |
| Formato de pesos | bfp4-packed para stack TT-NN (no GGUF ni safetensors estándar en este repo; el checkpoint BF16 de referencia es `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`) |

## Arquitectura y entrenamiento

El modelo subyacente es Nemotron-3-Nano-30B-A3B de NVIDIA, una arquitectura mixta que combina capas Mamba2 (modelos de espacio de estados) con capas de mezcla de expertos (MoE). De los ~30B parámetros totales, solo ~3B se activan por token, lo que reduce el coste computacional por paso manteniendo la capacidad del modelo completo. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

El aporte de este repositorio es de infraestructura, no de entrenamiento. Xylolabs cuantiza los pesos en bfp4-packed y los ejecuta con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0` (commits fijados en `install.sh`), repartiendo el modelo entre chips Tensix. El servidor expone una API compatible con OpenAI y usa decodificación greedy por defecto en dispositivo. La primera ejecución reempaqueta los expertos y compila los kernels TT-NN; en una segunda ejecución el arranque medido fue de 54 segundos en 4 núcleos de un Ryzen 9 9950X. El modo de razonamiento (etiquetas think) está desactivado por defecto y se activa con `"chat_template_kwargs": {"enable_thinking": true}`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento opcional mediante etiquetas think.
- Soporte de tool calling / function calling: el paquete incluye verificación con `tt-model check --tools`, y el changelog del 30 de diciembre de 2026 corrige llamadas a herramientas y streaming.
- Servidor compatible con OpenAI (endpoint HTTP) sobre `ttnn==0.83.0`.
- Flujos de agente: la model card documenta un prompt de arranque para que un agente de código ejecute el modelo vía `tt-model`.
- Estreaming de respuestas.
- Capacidades multilingües: no disponible (los idiomas del modelo base no se listan en la información proporcionada).
- Vision o audio: no disponibles.

## Casos de uso

- Asistentes de código locales sobre hardware Tenstorrent: el modelo soporta tool calling y streaming, y el bundle se integra con `tt-model-manager`, lo que permite levantar un endpoint OpenAI-compatible en una P150 para autocompletado y edición de código en entornos sin GPU NVIDIA.
- Atención al cliente automatizada en despliegues de bajo consumo: con 70,5 W por chip y 130 tokens/s en un único P150, es viable atender flujos conversacionales mono-usuario (o colas serializadas) en oficinas o sedes con restricciones térmicas.
- Procesamiento por lotes en el borde del centro de datos: los 205,8 W y 160 tokens/s de la configuración p300x2 permiten generar resúmenes y clasificación de documentos de hasta 4.224 tokens por petición con consumo energético muy contenido.
- Agentes automatizados con herramientas: activando `enable_thinking` el modelo encadena razonamiento y llamadas a funciones, útil para orchestraciones de tareas administrativas o consultas a APIs internas.
- Evaluación e investigación sobre silicio no-GPU: sirve como banco de pruebas reproducido y medido (TTFT, pp, tg, J/token) para comparar chips Tenstorrent frente a GPU en cargas MoE con cuantización bfp4.
- Prototipado con agentes de código: el propio flujo documentado en la model card permite que un agente de programación descargue y levante el servicio con un único prompt, útil para equipos que quieran incorporar inferencia local a su pipeline de CI/CD.
- Servicio de generación de texto interno con límite de contexto: peticiones de redacción, sentido de referencias o explicación de fragmentos de hasta ~4.000 tokens, con consumo de hardware verificable por telemetría a 4 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento en dispositivo:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip, bfp4-packed) | 512 | 128 | 1 | 598,8 | 855,1 | 130,42 | 70,5 | 0,503 |
| p300x2 (4 chips, TP4, bfp4-packed) | 512 | 128 | 1 | 486,3 | 1.053,0 | 160,79 | 205,8 | 1,150 |

Mediciones realizadas sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz). Con secuencia de 4.096 tokens en p150, el rendimiento de generación baja a 127,75 tok/s; en p300x2 a 157,06 tok/s.

## Requisitos de hardware

- VRAM/DRAM: el bundle se ejecuta sobre 32 GB GDDR6 en Blackhole P150 / p300c; el modelo bfp4-packed debe caber en esa memoria, y `--max-seq` ajusta el contexto dentro de ese límite.
- GPUs/silicio: no usa GPU. Requiere Blackhole P150 (1 chip) o configuraciones multi-chip (p300x2, TT-QuietBox 2, 4 chips en TP4). No hay soporte documentado para Wormhole ni para GPU NVIDIA/AMD en este repo.
- Entorno: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle), `ttnn==0.83.0`.
- Despliegue: `tt-model-manager` (`tt-model pull/serve/check/stop`), con servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000). No se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Concurrencia: `max_num_seqs: 1`; las peticiones HTTP concurrentes se serializan.
- Rendimiento observado: 598,8 ms de TTFT y 130,42 tok/s en P150; 486,3 ms y 160,79 tok/s en p300x2 (ISL 512, OSL 128, batch 1).
- Arranque: la primera ejecución reempaqueta expertos y compila kernels; la segunda tardó 54 s en 4 núcleos de Ryzen 9 9950X.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B-tt-model (este) | ~30B (MoE) | ~3B | 4.224 por defecto (ajustable) | nvidia-nemotron-open-model-license | Blackhole P150 / p300x2 | 130,4 tok/s (P150), 160,8 tok/s (p300x2); J/tok 0,503 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (MoE) | ~3B | no disponible | nvidia-nemotron-open-model-license | GPU NVIDIA (upstream) | no disponible en la información proporcionada |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix | ~30B (MoE) | ~3B | no disponible | nvidia-nemotron-open-model-license | Tenstorrent | pesos bfp4-packed; sin benchmark propio publicado |
| Alternativas generales de 30B MoE (p. ej. Qwen-MoE, Mixtral) | no disponible | no disponible | no disponible | no disponible | GPU | no disponible |

Solo se dispone de datos concretos para los artefactos derivados del mismo checkpoint NVIDIA; la comparación cuantitativa con otras familias MoE no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.224 tokens por defecto; ampliarla depende del presupuesto de 32 GB GDDR6 y puede degradar el rendimiento o no caber.
- Modo mono-usuario: `max_num_seqs: 1`, con peticiones concurrentes serializadas; no apto para alta concurrencia sin réplicas.
- Decodificación greedy por defecto, sin MTP en las mediciones; la calidad puede diferir de configuraciones de muestreo más ricas.
- Cuantización bfp4: no hay datos publicados de degradación de calidad frente al checkpoint BF16; conviene validar en la tarea objetivo.
- Licencia de pesos `nvidia-nemotron-open-model-license`: no es Apache-2.0 ni MIT; revisar restricciones de uso comercial antes de producción. Los scripts y el servidor del bundle sí son Apache-2.0.
- Riesgo de alucinación y sesgos propios del modelo base: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información disponible.
- Idiomas soportados no documentados; el soporte multilingüe no se puede garantizar.
- Compatibilidad estricta: requiere Linux x86_64, TT-KMD >= 2.11, Blackhole y `ttnn==0.83.0`; el changelog del 30 de diciembre de 2026 indica que hay que volver a descargar el bundle para obtener las correcciones de tool calls y streaming.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- Primera ejecución costosa (reempaquetado de expertos y compilación de kernels TT-NN).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nemotron-3-nano-30b-a3b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Pesos Tenstorrent Tensix (bfp4-packed): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia del modelo: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model/blob/main/LICENSE-MODEL
- Repositorio tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
