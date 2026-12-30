# Xylolabs/Qwen2.5-7B-Instruct-tt-model

## Resumen
Qwen2.5-7B-Instruct-tt-model es un paquete de despliegue portado a hardware Tenstorrent Blackhole del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por Xylolabs. No se trata de un reentrenamiento: reempaqueta los pesos del modelo base en formato bfp8-packed (9,12 GB) y los acompaña de scripts de instalación, manifiesto y servidor HTTP compatible con OpenAI para ejecutar la inferencia sobre una o varias tarjetas Blackhole mediante `tensix-runner`, `tensix-kernels`, `ttnn==0.83.0` y `tt-model-manager`.

El interés práctico reside en ofrecer un LLM instructivo de 7 000 millones de parámetros en aceleración no-GPU (ASIC de Tenstorrent), con métricas publicadas de throughput y consumo energético por token. Con una ventana de modelo limitada a 4 224 tokens y `max_num_seqs = 1`, está pensado para despliegues de baja concurrencia en placas Blackhole `P150`, `p300` o `p300x2` (QuietBox 2), no para servir cargas multi-usuario masivas.

El paquete está bajo licencia Apache-2.0 heredada del modelo base y declara explícitamente ser un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen2; ejecución vía `ttnn` en ASIC Tenstorrent Blackhole) |
| Parámetros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parámetros activos | no procede (no es MoE) |
| Longitud de contexto | 4 224 tokens en el servidor incluido (`max_model_len = 4224`); el modelo base admite más |
| Tipos de cuantificación | bfp8-packed (10 912 MB de pesos); también referenciado como bfp8 |
| Idiomas soportados | no disponible (no declarados en la model card ni en los tags) |
| Licencia | Apache-2.0 (scripts, manifiesto y pesos heredados de Qwen2.5-7B-Instruct) |
| Formato de pesos | `bfp8-packed/` cargado desde Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix (revisión `f4bb283349f7`) |
| Pipeline | text-generation |
| Servidor de inferencia | HTTP compatible con OpenAI (`max_num_seqs = 1`) |
| Hardware objetivo | Blackhole `P150` (1 chip), `p300` (2 chips), `p300x2` (4 chips) |
| Descargas / likes | 0 / 0 en la fecha de consulta |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen2.5-7B-Instruct (Alibaba), un transformer decoder-only de 7 000 millones de parámetros con dense attention estándar de Qwen2. La contribución propia de Xylolabs no es el entrenamiento, sino la adaptación de inferencia: reempaquetado de pesos en bfp8-packed (formato de bloque de punto flotante de Tensix), kernels y runner específicos para Blackhole (`tensix-runner`, `tensix-kernels`, commits fijados en `install.sh`) y una capa de servicio compatible con OpenAI sobre `ttnn==0.83.0`.

No hay información en la documentación disponible sobre número de tokens de entrenamiento, composición del dataset, o uso de RLHF/DPO para el modelo base; esos detalles corresponden a Qwen2.5-7B-Instruct y no se reproducen en esta ficha. La innovación destacable es el despliegue sobre silicio Tenstorrent con compilación previa de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que implica un coste de calentamiento en el primer arranque. Las métricas de calidad (KL divergence y answer-check) se remiten al repositorio del paquete de pesos.

## Capacidades
- Generación de texto instructivo en inglés (capacidad heredada del base; idiomas no declarados formalmente).
- Razonamiento general, código y matemáticas, dentro de los límites de un modelo instructivo de 7B.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`; el changelog indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming compatible con OpenAI, que conserva listas y oculta las cadenas de parada (mejora del 30-12-2026).
- Conversaciones multi-turno y seguimiento de instrucciones; sin modo de pensamiento declarado ni capacidades multimodales.
- Ejecución en ASIC Tenstorrent con latencia y vatios medidos por perfil (ver rendimiento).

## Casos de uso
- Asistente de texto local en una placa Blackhole `P150` de un solo chip: el paquete incluye quickstart (`tt-model pull`, `serve`, `check`) y un servidor OpenAI, adecuado para prototipos y pruebas de integración de código en un entorno sin GPU.
- Automatización de agentes de bajo volumen: el soporte de tool calling y streaming OpenAI permite usarlo como backend en copilotos o agentes de un solo usuario, porque el servidor limita `max_num_seqs = 1`.
- Despliegue en infraestructura con restricciones energéticas: con 68,0 W y 1,542 J/token en P150 (o 132,7 W / 2,019 J/token en p300), encaja en escenarios donde la eficiencia energética prima sobre el throughput.
- Validación de pipelines de inferencia sobre silicio Tenstorrent: útil para equipos que quieran comparar el rendimiento bfp8 frente a GPU en `pp` (3 901 tokens/s en P150, 7 534 en p300x2) y `tg` (44,58 / 62,56 / 86,60 tokens/s).
- Generación de texto offline con prompts de hasta 4 224 tokens, como resúmenes, clasificación o redacción guiada en un flujo batch de un solo usuario.
- Integración en CI de modelos: el catálogo (`tt-model-catalog`) y el manifiesto Apache-2.0 permiten fijar versiones de kernels y pesos, útil para reproducibilidad de experimentos.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.): "No se han publicado resultados de benchmarks en la información disponible." Solo ofrece métricas de rendimiento de inferencia, medidas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL 512, OSL 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | Prefill (tokens/s) | Decode (tokens/s) | Consumo (W) | J/token | d4096 (tg) |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 131,2 | 3 901,0 | 44,58 | 68,0 | 1,542 | 41,66 |
| p300 | 2 | 83,5 | 6 129,5 | 62,56 | 132,7 | 2,019 | 58,91 |
| p300x2 | 4 | 68,0 | 7 534,3 | 86,60 | 225,2 | 2,562 | 76,21 |

Las cifras de KL divergence y answer-check se encuentran en Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix, no en esta ficha.

## Requisitos de hardware
- No es un despliegue sobre GPU: requiere Linux x86_64, un chip Tenstorrent Blackhole `P150` (o `p300`/`p300x2` en QuietBox 2) y TT-KMD >= 2.11.
- Huella de pesos: 9,12 GB en bfp8-packed; no cabe en una GPU consumer por ser un formato específico de Tensix, no de CUDA.
- Dependencias: `tt-model-manager` (`tt-model`), `ttnn==0.83.0`, SFPI 7.96.0 (provisionado por `install.sh` si falta) y los repositorios `tensix-runner` y `tensix-kernels`.
- Despliegue: servidor HTTP compatible con OpenAI incluido; no se documentan opciones vLLM, llama.cpp ni Ollama pese a la etiqueta `vllm` del repositorio.
- Concurrencia: `max_num_seqs = 1`, lo que limita el throughput agregado a una petición a la vez.
- Latencia/throughput esperados según la tabla de rendimiento anterior; compilación inicial de kernels TT-NN en `.tt-cache` en el primer arranque por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto en servicio | Formato/hardware | Licencia | Rendimiento publicado |
|---|---:|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-tt-model | 7B | 4 224 | bfp8-packed sobre Blackhole | Apache-2.0 | tt/token y vatios en P150/p300/p300x2 |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | mayor, según config del modelo base | safetensors, CUDA | Apache-2.0 | no recogidos aquí |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7B | no disponible | bfp8-packed (revisión f4bb283349f7) | Apache-2.0 | KL divergence y answer-check |

La única alternativa comparable en el mismo silicio es el propio paquete de pesos Tenstorrent-Tensix; para comparar con despliegues sobre GPU sería necesario consultar las cifras de Qwen2.5-7B-Instruct, que no aparecen en la información disponible.

## Limitaciones y advertencias
- Ventana efectiva de 4 224 tokens en el servidor, menor que la del modelo base: prompts largos se truncarán o fallarán.
- `max_num_seqs = 1`: no apta para cargas concurrentes; el throughput total escala linealmente con la cola, no con el paralelismo.
- Primer arranque lento: compilación de kernels TT-NN por longitud de prompt; requiere precalentar.
- Dependencia estricta de versiones: `ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados, lo que hace frágil la reproducción fuera de ese stack.
- Idiomas no declarados: no se garantiza calidad multilingüe en esta conversión, aunque el base la ofrezca.
- Riesgo de alucinación y sesgos inherentes al modelo base Qwen2.5-7B-Instruct en decodificación bfp8, sin cuantías de degradación publicadas en esta card.
- Licencia: scripts y manifiesto Apache-2.0; pesos sujetos a la licencia de Qwen2.5-7B-Instruct (Apache-2.0). Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Blackhole, Tensix y Wormhole pertenecen a Tenstorrent.
- Madurez: 0 descargas y 0 likes en la fecha de consulta, con cambios recientes en el bundle (30-12-2026), lo que indica un paquete en evolución.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-tt-model
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos): https://github.com/XylolabsInc/tensix-bfp-gptq
