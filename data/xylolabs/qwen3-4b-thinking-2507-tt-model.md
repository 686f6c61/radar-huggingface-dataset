# Xylolabs/Qwen3-4B-Thinking-2507-tt-model

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-tt-model es un paquete de despliegue ("tt-model") que permite ejecutar el modelo Qwen/Qwen3-4B-Thinking-2507 sobre aceleradores Tenstorrent Blackhole, en concreto sobre una unica chip Blackhole P150 (32 GB de GDDR6). No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion empaquetada con scripts, servidor HTTP compatible con la API de OpenAI y pesos cuantizados en formato bfp8-packed (5,43 GB) alojados en un repositorio hermano (Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix).

El modelo base, Qwen3-4B-Thinking-2507, es un modelo de 4.000 millones de parametros de la familia Qwen3 en su variante "Thinking" de julio de 2025, orientado a razonamiento multi-paso con etiquetas think. Esta ficha se centra en la distribucion de Xylolabs, que anade un stack de inferencia (tensix-runner y tensix-kernels sobre ttnn 0.83.0) para ejecutar el modelo en hardware no-GPU, lo que resulta relevante para quienes evaluan alternativas de despliegue en silicio especializado fuera del ecosistema NVIDIA.

La relevancia actual radica en que demuestra inferencia LLM funcional en una sola chip Blackhole con metricas publicadas (TTFT de 119,9 ms con ISL 512, throughput de generacion de 78,79 tokens/s en un chip P150), abriendo la puerta a despliegues en hardware Tenstorrent con licencia Apache-2.0 y sin dependencia de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Thinking-2507, detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 4.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor tt-model (contexto nativo del base Qwen3-4B no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | bfp8-packed (block floating point 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos mantienen licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed (5,43 GB), cargados desde Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (revision 748cf92775bb) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B-Thinking-2507 pertenece a la familia Qwen3 de Alibaba, en su variante "Thinking" de la iteracion 2507 (julio de 2025). Es un transformer de 4.000 millones de parametros con modo de razonamiento explicito mediante etiquetas think. Los detalles concretos de arquitectura (numero de capas, dimensiones de atencion, cabezas, tipo de atencion) y del proceso de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada para esta ficha.

La aportacion especifica de esta distribucion es el stack de ejecucion: tensix-runner y tensix-kernels sobre ttnn 0.83.0, que compilan kernels TT-NN por longitud de prompt en una cache local (`.tt-cache`) en el primer arranque. Los pesos se sirven en formato bfp8-packed, una cuantizacion de bloque en 8 bits disenada para los nucleos Tensix de Blackhole. El servidor expone una API HTTP compatible con OpenAI y se gestiona mediante tt-model (tt-model-manager de Tenstorrent), con comandos de pull, serve, check (incluyendo `--tools` para validar tool calling) y stop.

## Capacidades

- Generacion de texto con modo de razonamiento explicito (etiquetas think) heredado del modelo base Qwen3-4B-Thinking-2507.
- Razonamiento multi-paso y cadenas de pensamiento, orientado a problemas de matematicas y logica segun la naturaleza del modelo base.
- Generacion de codigo (capacidad del modelo base Qwen3, no verificada de forma especifica en la informacion proporcionada para esta distribucion).
- Tool calling / function calling: el servidor incluye un comando de verificacion especifico (`tt-model check --tools`), lo que indica soporte de herramientas en el endpoint.
- Servidor HTTP compatible con OpenAI, lo que facilita la integracion con clientes y frameworks existentes.
- Ejecucion en hardware Tenstorrent Blackhole (una chip P150 o configuraciones multi-chip p300 / p300x2).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el pipeline es text-generation).

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un LLM de 4B en una chip Blackhole P150 (32 GB GDDR6) sin GPU NVIDIA, usando `tt-model serve` y el endpoint compatible con OpenAI. Apropiado para equipos que ya disponen de TT-QuietBox 2 o placas Blackhole y quieren validar cargas de trabajo de generacion de texto.
- Razonamiento asistido en local con ventana de 4.224 tokens: el modo Thinking del modelo base permite resolver problemas de logica, matematicas y analisis de texto en un entorno autocontenido, util para prototipos en entornos aislados o sin acceso a la nube.
- Integracion como backend OpenAI-compatible en aplicaciones existentes: al exponer la API de OpenAI, cualquier cliente (SDK de Python, LangChain, etc.) puede apuntar al servidor local y usar el modelo sin cambios de codigo, lo que simplifica pruebas de migracion desde backends en GPU.
- Agentes y tool calling en un solo chip: el comando `tt-model check --tools` valida el soporte de herramientas; el modelo puede integrarse en flujos de agente simple con invocacion de funciones, adecuado para automatizaciones de un solo usuario.
- Evaluacion comparativa de silicio alternativo: investigadores que comparan throughput energico (J/tok) de Blackhole frente a GPU consumer pueden usar las metricas publicadas (0,853 J/tok en P150) como referencia reproducible en un entorno de batch 1.
- Prototipado de pipelines de generacion con cuantizacion bfp8: el paquete permite medir el impacto de la cuantizacion bfp8-packed frente a pesos de mayor precision en tareas de razonamiento, con la cache de kernels TT-NN reduciendo el coste de recompilacion en prompts repetidos.

## Benchmarks y rendimiento

Metricas de inferencia publicadas en la model card (medidas en Blackhole p300c / TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 119,9 | 4.269,6 | 78,79 | 71,0 | 0,853 | 1 chip bfp8-packed (d4096: 69,69) |
| p300 | 512 | 128 | 1 | 77,9 | 6.576,3 | 123,18 | 134,1 | 0,998 | 2 chips bfp8-packed (d4096: 106,53) |
| p300x2 | 512 | 128 | 1 | 65,0 | 7.873,7 | 132,62 | 218,2 | 1,517 | 4 chips bfp8-packed (d4096: 114,67) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son exclusivamente de rendimiento de inferencia (TTFT, throughput de prefill y generacion, consumo y energia por token).

## Requisitos de hardware

- VRAM/VRAM equivalente: los pesos bfp8-packed ocupan 5,43 GB; la chip Blackhole P150 dispone de 32 GB de GDDR6, por lo que el modelo cabe con holgura.
- GPU/acelerador recomendado: Tenstorrent Blackhole P150 (1 chip) para el perfil p150; configuraciones p300 (2 chips) y p300x2 (4 chips) para mayor throughput.
- No cabe en GPU consumer NVIDIA: no aplica; el paquete esta disenado exclusivamente para hardware Tenstorrent Blackhole.
- Sistema operativo y requisitos: Linux x86_64, TT-KMD >= 2.11, tt-model (tt-model-manager), ttnn 0.83.0; `install.sh` aprovisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Opciones de despliegue: tt-model (`tt-model pull`, `tt-model serve --port 20000`), servidor HTTP compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada (aunque la etiqueta `vllm` aparece en los tags del repositorio).
- Latencia y throughput: TTFT de 119,9 ms (p150, ISL 512), 77,9 ms (p300) y 65,0 ms (p300x2); generacion de 78,79, 123,18 y 132,62 tok/s respectivamente; consumo de 71,0, 134,1 y 218,2 W; eficiencia de 0,853, 0,998 y 1,517 J/tok.
- Limitaciones de despliegue: servido para un solo usuario (`max_num_seqs: 1`); primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-tt-model | 4B (bfp8-packed) | 4.224 tokens (por defecto en servidor) | Apache-2.0 | Tenstorrent Blackhole (P150, p300, p300x2) | Distribucion de despliegue; 78,79 tok/s en 1 chip P150 |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | no disponible en la informacion proporcionada | Apache-2.0 | GPU (CUDA) tipicamente | Modelo base upstream; sin metricas de esta distribucion |
| Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix | 4B (bfp8-packed) | no disponible | Apache-2.0 | Tenstorrent Blackhole | Repositorio de pesos (5,43 GB) consumido por el paquete tt-model |

No se dispone de datos de benchmarks de calidad ni de modelos comparables adicionales en la informacion proporcionada para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Servido para un unico usuario (`max_num_seqs: 1`): no apto para cargas concurrentes de produccion sin modificaciones.
- Contexto por defecto de 4.224 tokens: insuficiente para tareas que requieran ventanas largas (documentos extensos, conversaciones muy largas).
- Primer arranque lento: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`; prompts con longitudes nuevas implican recompilacion.
- Dependencia de hardware especifico: requiere Linux x86_64, una chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU NVIDIA ni AMD.
- Licencia Apache-2.0: permite uso comercial, pero los scripts y el servidor son Copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos mantienen la licencia upstream Apache-2.0.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B-Thinking-2507; no se han publicado evaluaciones de calidad especificas para esta distribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura linguistica.
- Cuantizacion bfp8-packed: puede introducir perdida de precision frente a pesos en BF16/FP16; no se han publicado comparativas de calidad en la informacion disponible.
- Etiquetas think: el modo de razonamiento del modelo base puede generar cadenas de pensamiento extensas que consumen tokens de la ventana de 4.224 y aumentan la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de pesos: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
