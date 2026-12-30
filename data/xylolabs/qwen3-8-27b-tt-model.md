# Xylolabs/Qwen3.8-27B-tt-model

## Resumen

Xylolabs/Qwen3.8-27B-tt-model es un bundle de despliegue (no un modelo nuevo) que permite ejecutar Qwen/Qwen3.8-27B sobre hardware Tenstorrent Blackhole, en concreto una única chip P150 con 32 GB de GDDR6. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts de instalación, servidor compatible con la API de OpenAI, kernels Tensix y pesos cuantizados en bfp4-packed procedentes de Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix (19,41 GB).

El problema que resuelve es la puesta en marcha de un LLM de 27B en aceleradores Tenstorrent sin tener que compilar ni ajustar el stack TT-NN manualmente: `tt-model pull` y `tt-model serve` provisionan el entorno (SFPI 7.96.0, ttnn 0.83.0), cargan los pesos y levantan un servidor HTTP en el puerto 20000. Es relevante porque ofrece una alternativa de inferencia fuera del ecosistema CUDA con métricas publicadas de rendimiento y consumo energético.

El modelo subyacente es un transformer de 27B parámetros del linaje Qwen3, servido en modo solo texto (texto de entrada, texto de salida), con modo de razonamiento desactivado por defecto y activable mediante `chat_template_kwargs`. La longitud de contexto por defecto en el servicio es de 4.224 tokens con `max_num_seqs: 1` (un solo usuario simultáneo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base Qwen/Qwen3.8-27B); inferencia sobre TT-NN 0.83.0 |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servicio (`max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp4-packed (formato block floating point de 4 bits empaquetado para Tensix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, 19,41 GB) en Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle no entrena ni modifica el modelo: ejecuta Qwen/Qwen3.8-27B, un transformer de 27B parámetros, sobre la pila de software de Tenstorrent. La pieza técnica diferencial es la cuantización bfp4-packed, un formato de bloque de punto flotante de 4 bits adaptado a los bloques de cómputo Tensix de Blackhole, que reduce los pesos a 19,41 GB para que quepan en una chip P150 de 32 GB GDDR6. La ejecución usa tensix-runner y tensix-kernels de Xylolabs con commits fijados en `install.sh`, sobre ttnn 0.83.0, y expone un servidor HTTP compatible con la API de OpenAI.

No se publican en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo base Qwen/Qwen3.8-27B y no se reproducen en esta ficha. Sí se documenta que el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que implica un coste de compilación inicial dependiente de las longitudes de entrada usadas. El modo de decodificación medido es decodificación simple sin MTP (multi-token prediction).

## Capacidades

- Generación de texto en modo texto a texto (el bundle sirve únicamente el modelo de texto; no hay visión ni audio).
- Modo de razonamiento ("thinking") desactivado por defecto; se activa por petición con `"chat_template_kwargs": {"enable_thinking": true}`.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`; en el changelog del 2026-12-30 se indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas con soporte de listas y ocultación de cadenas de parada (según el changelog).
- Servidor compatible con la API de OpenAI en el puerto 20000, lo que facilita integrarlo con clientes y frameworks existentes.
- Atención a un solo usuario simultáneo (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código local en un puesto de desarrollo: el modelo de 27B con tool calling puede resolver tareas de edición y consulta de repositorio en local sobre una Blackhole P150, sin GPU NVIDIA ni conexión a la nube, usando el servidor compatible con OpenAI para conectarlo a agentes de código.
- Automatización de agentes con un solo flujo activo: con `max_num_seqs: 1` y tool calling con tipos de argumentos preservados, encaja en pipelines de un agente que encadena llamadas a herramientas con prompts de hasta 4.224 tokens.
- Evaluación de infraestructura Tenstorrent: sirve como referencia reproducible para medir throughput, TTFT y consumo energético (J/tok) en Blackhole frente a alternativas CUDA en escenarios de batch 1.
- Prototipado de aplicaciones de texto con API OpenAI: al exponer un endpoint compatible, permite reutilizar clientes existentes (`openai` SDK, LangChain, etc.) cambiando solo la URL base y sin reescribir código.
- Generación de resúmenes y extracción de información sobre documentos cortos: con 4.224 tokens de contexto por defecto, es adecuado para correos, tickets, informes breves y tareas de extracción estructurada con salida en JSON mediante tool calling.
- Despliegue en entornos con restricciones de consumo: las mediciones indican 77,8 W con una chip, 142,9 W con dos y 231,6 W con cuatro, útil en laboratorios o centros con presupuesto térmico y eléctrico limitado.
- Servir como backend de pruebas para comparar cuantización bfp4-packed frente a precisiones mayores en la misma tarea, al ser un bundle reproducible con commits fijados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se publican métricas de rendimiento del servidor medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 508,1 | 1.007,7 | 21,26 | 77,8 | 3,550 | 1 chip bfp4-packed (d4096: 18,08) |
| p300 | 512 | 128 | 1 | 319,8 | 1.600,9 | 31,92 | 142,9 | 4,251 | 2 chips bfp4-packed (d4096: 31,42) |
| p300x2 | 512 | 128 | 1 | 229,5 | 2.231,0 | 51,56 | 231,6 | 4,781 | 4 chips bfp4-packed (d4096: 48,89) |

## Requisitos de hardware

- Hardware obligatorio: una o más chips Tenstorrent Blackhole; la configuración mínima documentada es una P150 con 32 GB de GDDR6. No se ejecuta en GPU NVIDIA, AMD ni CPU.
- Sistema operativo y controlador: Linux x86_64 y TT-KMD >= 2.11.
- Software: `tt-model` (tenstorrent/tt-model-manager) y ttnn 0.83.0; `install.sh` provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Pesos: 19,41 GB en bfp4-packed, descargados con `tt-model pull Xylolabs/Qwen3.8-27B-tt-model --with-weights` desde Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix.
- VRAM en GPU consumer: no aplica; el modelo no se sirve en GPUs convencionales con este bundle.
- Opciones de despliegue: servidor HTTP propio del bundle compatible con OpenAI (puerto 20000) y vLLM como etiqueta del repositorio; no se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 508,1 ms (1 chip), 319,8 ms (2 chips) y 229,5 ms (4 chips) con ISL 512; generación de 21,26, 31,92 y 51,56 tok/s respectivamente, con batch 1.
- Consumo: 77,8 W, 142,9 W y 231,6 W según configuración, medidos sobre TT-QuietBox 2 de 180 W TDP.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`; conviene precalentar o liberar memoria en disco.

## Comparativa con modelos similares

No hay comparativas publicadas frente a otros despliegues del mismo modelo en GPU. Como contexto de alternativas de la misma categoría (modelos de ~27B abiertos):

| Modelo | Parametros | Contexto | Licencia | Soporte hardware | Rendimiento en esta plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-tt-model (bundle) | 27B (base Qwen3.8-27B) | 4.224 tokens por defecto en servicio | Apache-2.0 | Blackhole (1+ chips) | 21,26 tok/s con 1 chip P150; 31,92 con 2 chips |
| Qwen/Qwen3.8-27B (original) | 27B | No disponible | Apache-2.0 | GPU CUDA (según el repo upstream) | No se ejecuta en el stack Tenstorrent sin este bundle |
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix | 27B | No disponible | Apache-2.0 | Blackhole | Pesos bfp4-packed de 19,41 GB; es el origen de este bundle |

No se dispone de cifras propias para alternativas de la misma tarea (por ejemplo, otros modelos de 27B en Blackhole) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune propio: es un bundle de ejecución sobre Qwen/Qwen3.8-27B; las capacidades reales dependen del modelo base y no se documentan en esta ficha.
- Solo texto: no hay visión, audio ni multimodalidad en este bundle.
- Concurrencia limitada a un usuario (`max_num_seqs: 1`); no es adecuado para servir múltiples peticiones simultáneas sin orquestar varias instancias.
- Contexto por defecto reducido a 4.224 tokens; no se documenta cómo ampliarlo ni si el modelo base soporta longitudes mayores en este stack.
- Modo "thinking" desactivado por defecto: en tareas que requieran razonamiento explícito hay que activarlo en cada petición, con impacto en latencia y consumo de tokens.
- Hardware muy específico: Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y ttnn 0.83.0; la compilación inicial de kernels por longitud de prompt alarga el primer arranque. Las revocaciones de commits fijados en `install.sh` pueden romper la reproducción si los repos cambian.
- Restricciones aplicables: el bundle y el servidor se distribuyen bajo Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos conservan la licencia Apache-2.0 de origen. Se debe mantener el aviso de copyright y de cambio.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible; cualquier despliegue en producción debe añadir verificación y filtros propios.
- Sesgos conocidos, cobertura de idiomas y calidad en español: no disponibles.
- Sin métricas de calidad publicadas: los únicos datos son de rendimiento y consumo.
- Marcas: proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. y este bundle no está afiliado, respaldado ni patrocinado por dicha empresa.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen3.8-27B-tt-model
- Pesos: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
