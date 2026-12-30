# Xylolabs/Qwen3.5-9B-tt-model

## Resumen

Qwen3.5-9B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3.5-9B sobre un único chip Tenstorrent Blackhole P150 mediante el stack de software de la propia comunidad (tensix-runner, tensix-kernels y ttnn 0.83.0), exponiendo un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero, sino de un paquete de inferencia y pesos cuantizados en formato bfp8 (bloque de punto flotante de 8 bits empaquetado) preparado específicamente para el hardware Tensix de Tenstorrent.

El objetivo es ofrecer una alternativa de inferencia local sobre aceleradores Blackhole sin depender de GPUs NVIDIA, con un consumo y un rendimiento documentados por perfil de hardware (p150, p300 y p300x2). Los pesos cuantizados ocupan 12,83 GB y proceden del repositorio Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix. El modelo base tiene unos 9.000 millones de parámetros, licencia Apache-2.0 y capacidades de generación de texto y tool calling con modo de razonamiento (thinking) desactivado por defecto.

La relevancia de esta ficha reside en que documenta un caso de portabilidad de un LLM de 9B a un acelerador de arquitectura propia, con métricas concretas de TTFT, throughput y consumo energético, y con instrucciones reproducibles de instalación en Linux x86_64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-9B; bundle de despliegue sobre Tenstorrent Blackhole (ttnn 0.83.0, tensix-runner y tensix-kernels) |
| Parametros totales | ~9.000 millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor de inferencia |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed, 12,83 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp8-packed (directorio bfp8-packed/, repo de pesos Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix, commit b9e46e40916e) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parámetros desarrollado por Qwen (Alibaba). La ficha no proporciona detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben consultarse en la ficha del modelo base. Xylolabs no ha entrenado un modelo nuevo: ha generado una versión cuantizada en bfp8 y ha empaquetado el runtime necesario para ejecutarla en hardware Tenstorrent.

La innovación técnica del bundle reside en el stack de inferencia: ttnn 0.83.0 como capa de operadores, tensix-runner y tensix-kernels (con commits fijados en install.sh) como ejecutores sobre el chip Blackhole P150, y un servidor HTTP compatible con OpenAI que gestiona chat, tool calling y streaming. El servidor funciona en modo single-user (max_num_seqs: 1) y compila kernels TT-NN por longitud de prompt en el directorio .tt-cache, lo que implica un coste de compilación en el primer arranque. El modo de razonamiento está desactivado por defecto y se activa por petición mediante chat_template_kwargs con enable_thinking a true. El bundle también instala SFPI 7.96.0 en el entorno virtual si es necesario.

## Capacidades

- Generación de texto en modo servidor compatible con la API de OpenAI (texto entra, texto sale).
- Tool calling / function calling: el bundle incluye `tt-model check --tools` y el changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Modo de razonamiento (thinking) opcional mediante `chat_template_kwargs` con `enable_thinking: true`; desactivado por defecto.
- Streaming de respuestas con soporte de listas en las emisiones y ocultación de cadenas de parada, según el changelog.
- Ejecución local sobre un chip Tenstorrent Blackhole (32 GB de GDDR6) sin GPU NVIDIA.
- Gestión de modelos mediante tt-model-manager (comandos pull, serve, check y stop).
- Capacidades multilingües: no disponible en la información proporcionada; dependen del modelo base Qwen3.5-9B.

## Casos de uso

- Servidor de inferencia local compatible con OpenAI: el bundle expone un endpoint HTTP en el puerto indicado (por ejemplo, 20000) que puede consumirse desde clientes estándar de OpenAI, lo que permite integrarlo en aplicaciones existentes sin adaptador propio.
- Agentes de código en entornos con hardware Tenstorrent: la model card propone dar al agente de código el prompt de arranque del repositorio para que ejecute `tt-model pull` y `tt-model serve`; encaja en estaciones de trabajo con una QuietBox 2 o un P150 en lugar de GPU NVIDIA.
- Asistentes conversacionales de un solo usuario con ventana de 4.224 tokens: adecuado para sesiones interactivas donde la concurrencia no es requisito, dado el modo `max_num_seqs: 1`.
- Automatización con tool calling: el soporte de function calling y la conservación de tipos de argumentos permiten conectar el modelo a APIs internas, bases de datos o scripts mediante llamadas estructuradas.
- Evaluación de cuantización bfp8 en producción: el bundle sirve para medir la degradación de calidad y el rendimiento energético del formato bfp8 frente a alternativas en GPU, con métricas de J/tok y vatios por perfil.
- Prototipado de razonamiento explícito: activando `enable_thinking` por petición, el modelo puede usarse en tareas que requieren cadena de razonamiento, como resolución de problemas matemáticos o planificación multi-paso.
- Benchmarking de hardware Blackhole: los perfiles p150, p300 y p300x2 publicados permiten comparar TTFT y throughput entre configuraciones de 1, 2 y 4 chips.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se publican métricas de rendimiento del servidor de inferencia por perfil de hardware:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 188,8 | 2.711,9 | 41,37 | 74,7 | 1,625 | 1 chip, bfp8-packed (d4096: 41,63) |
| p300 | 512 | 128 | 1 | 136,4 | 3.752,7 | 67,48 | 137,2 | 1,910 | 2 chips, bfp8-packed (d4096: 66,46) |
| p300x2 | 512 | 128 | 1 | 100,0 | 5.119,8 | 102,09 | 249,5 | 2,289 | 4 chips, bfp8-packed (d4096: 100,25) |

Las mediciones se realizaron sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz).

## Requisitos de hardware

- VRAM/almacenamiento de pesos: 12,83 GB en bfp8-packed; el chip Blackhole P150 dispone de 32 GB de GDDR6.
- GPU/acelerador recomendado: un chip Tenstorrent Blackhole P150; configuraciones documentadas de 1 chip (p150), 2 chips (p300) y 4 chips (p300x2), por ejemplo en una TT-QuietBox 2.
- Compatibilidad con GPU de consumo: no aplica; el bundle está orientado a aceleradores Tenstorrent, no a GPUs NVIDIA o AMD.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (instalado automáticamente por install.sh si falta).
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`), servidor HTTP compatible con OpenAI sobre ttnn 0.83.0, tensix-runner y tensix-kernels. Los tags mencionan vllm como parte del ecosistema, pero el procedimiento documentado en la model card es tt-model.
- Latencia y throughput: TTFT de 100 a 188,8 ms y generación de 41,37 a 102,09 tok/s según perfil, con consumo de 1,625 a 2,289 J/token en las condiciones medidas (ISL 512, OSL 128, batch 1).
- Nota de arranque: el primer lanzamiento compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-9B-tt-model | ~9B | 4.224 tokens | TTFT 100-188,8 ms; tg 41,37-102,09 tok/s en Blackhole | Apache-2.0 | Hugging Face (bundle de despliegue) |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix | ~9B | no disponible | no disponible | Apache-2.0 (upstream) | Hugging Face (pesos bfp8-packed) |
| Qwen/Qwen3.5-9B | ~9B | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos ni de alternativas de otros fabricantes con el mismo formato de cuantización bfp8 sobre Blackhole en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; los sesgos del modelo base Qwen3.5-9B deben evaluarse en su ficha correspondiente.
- Riesgo de alucinación: no se proporcionan evaluaciones de fidelidad ni tasas de alucinación; al ser un modelo generativo de 9B, cabe esperar alucinaciones en tareas factuales y de razonamiento complejo.
- Idiomas: la información disponible no enumera los idiomas soportados; la cobertura depende del modelo base.
- Contexto limitado: el servidor está configurado con 4.224 tokens por defecto, inferior a lo habitual en modelos de esta familia; debe verificarse si es ampliable.
- Concurrencia: el modo de servicio es single-user (`max_num_seqs: 1`), lo que limita el despliegue en producción con múltiples usuarios simultáneos.
- Licencia: Apache-2.0 permite uso comercial, pero los scripts se atribuyen a Jiyong Youn (hletrd) y Xylolabs Inc., y los pesos conservan la licencia upstream; conviene revisar los términos exactos antes de redistribuir.
- Dependencias frágiles: requiere Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados en install.sh; cambios en ttnn o en los kernels pueden romper la reproducción.
- Compilación inicial: el primer arranque compila kernels TT-NN por longitud de prompt, con impacto en el tiempo de puesta en marcha.
- Marcas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Cambios recientes: el changelog del 30 de diciembre de 2026 corrige el manejo de tipos de argumentos en tool calls, listas en streaming, ocultación de cadenas de parada y la detección de puertos ocupados; se recomienda volver a descargar el bundle si se usó una versión anterior.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen3.5-9B-tt-model
- Pesos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
