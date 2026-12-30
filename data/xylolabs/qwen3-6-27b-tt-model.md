# Xylolabs/Qwen3.6-27B-tt-model

## Resumen

Qwen3.6-27B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que empaqueta el modelo de lenguaje Qwen/Qwen3.6-27B de 27.000 millones de parametros para ejecutarse sobre hardware Tenstorrent Blackhole, concretamente en un chip P150 y en configuraciones multi-chip p300/p300x2. No es un modelo entrenado desde cero: es un modelo base Qwen afinado y cuantizado en formato bfp4 (block floating point de 4 bits) para aprovechar los nucleos Tensix del acelerador.

El bundle incluye scripts, manifiesto y servidor HTTP compatible con la API de OpenAI, apoyado en tensix-runner, tensix-kernels, tt-model-manager y ttnn 0.83.0. Su relevancia radica en que permite servir un modelo de 27B con pesos de 20,61 GB en un unico chip Blackhole P150, algo fuera del alcance de la mayoria de GPU de consumo, con un rendimiento medido de 21,10 tokens/s de generacion y 1.005,9 tokens/s de prefill en un chip, escalando hasta 49,29 tokens/s en configuracion de cuatro chips.

La ficha describe el paquete tal y como se publica en Hugging Face; los datos de arquitectura interna del modelo base no se detallan en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.6-27B; el bundle no describe el tipo de transformer) |
| Parametros totales | 27.000 millones (segun el identificador del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.224 tokens en el servidor incluido (max_model_len = 4224) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits, formato propietario de Xylolabs) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle y pesos del modelo base) |
| Formato de pesos | bfp4-packed en el repositorio de pesos Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix (20,61 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.6-27B en la informacion proporcionada (tipo de atencion, mecanismo MoE o denso, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). El bundle de Xylolabs no entrena el modelo: carga pesos pre-cuantizados en bfp4 desde el repositorio Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix (hash 18596526e890, 20,61 GB) y los ejecuta con tensix-runner y tensix-kernels sobre ttnn 0.83.0.

La innovacion tecnica destacable es el formato de cuantizacion bfp4-packed, disenado para los nucleos Tensix de Blackhole, junto con la compilacion de kernels TT-NN por longitud de prompt en la cache .tt-cache durante el primer arranque. El servidor es compatible con la API HTTP de OpenAI y expone un unico flujo de peticiones (max_num_seqs = 1), que es la principal restriccion de concurrencia del despliegue.

## Capacidades

- Generacion de texto en modo texto a texto (el bundle sirve unicamente el modelo de texto).
- Razonamiento con modo de pensamiento opcional: desactivado por defecto, se activa enviando `"chat_template_kwargs": {"enable_thinking": true}` en la peticion.
- Soporte de tool calling y function calling: se verifica con `tt-model check --tools`; el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de argumentos.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes existentes.
- Salida en streaming, con soporte de listas y ocultacion de cadenas de parada segun el changelog.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el paquete declara explicitamente "text in, text out".

## Casos de uso

- Servicio de generacion de texto en hardware Tenstorrent: el bundle permite exponer Qwen3.6-27B en un chip Blackhole P150 con un servidor OpenAI-compatible, util para entornos que ya dispongan de QuietBox 2 y quieran ejecutar un modelo de 27B sin GPU.
- Agentes de codigo y asistentes de programacion: gracias al soporte de tool calling y al modo de pensamiento activable, puede integrarse como backend en flujos de agentes que ejecuten llamadas a funciones y encadenen varios pasos.
- Procesamiento por lotes de documentos de hasta 4.224 tokens: el limite de contexto del servidor (max_num_len = 4224) lo hace adecuado para resumen, extraccion y clasificacion de textos de longitud moderada en un pipeline offline.
- Pruebas de concepto de despliegue en aceleradores Tensix: con el rendimiento medido (1.005,9 tokens/s de prefill y 21,10 tokens/s de generacion en un chip) permite evaluar el rendimiento real de Blackhole frente a alternativas GPU antes de comprometer infraestructura.
- Entornos de desarrollo local con QuietBox 2: al ejecutarse sobre 4 chips p300c con 180 W de TDP y ofrecer hasta 49,29 tokens/s, sirve para asistencia interactiva un usuario por peticion con bajo consumo electrico.
- Validacion de cuantizacion bfp4: el repositorio de pesos asociado publica datos de divergencia KL y precision de respuesta, lo que permite usar el bundle para comparar la perdida de calidad frente al modelo Qwen original en tareas concretas.
- Endpoints internos con concurrencia baja: dado que el servidor fija max_num_seqs = 1, encaja en escenarios de un solo usuario o peticiones serializadas, como demos, evaluaciones o herramientas internas.

## Benchmarks y rendimiento

El unico rendimiento publicado son las metricas del servidor en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL = 512, OSL = 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | Prefill (pp, tok/s) | Generacion (tg, tok/s) | Potencia (W) | Energia (J/tok) | Nota |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 509,0 | 1.005,9 | 21,10 | 78,0 | 3,561 | bfp4-packed, d4096: 20,71 tok/s |
| p300 | 2 | 438,8 | 1.166,7 | 31,32 | 143,0 | 4,314 | bfp4-packed, d4096: 30,68 tok/s |
| p300x2 | 4 | 237,5 | 2.155,6 | 49,29 | 264,0 | 5,019 | bfp4-packed, d4096: 48,28 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio de pesos Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix referencia datos de divergencia KL y precision de respuesta, pero no se detallan en la informacion proporcionada.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole P150 (perfil p150); opcionalmente configuraciones p300 (2 chips) o p300x2 (4 chips) para mayor rendimiento.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager y ttnn 0.83.0; el instalador provisiona SFPI 7.96.0 en el entorno virtual del bundle.
- Memoria: los pesos bfp4-packed ocupan 20,61 GB, por lo que se requiere un Blackhole con memoria suficiente para cargar el repositorio de pesos completo; el bundle no publica requisitos de VRAM de GPU convencional.
- GPU de consumo: no aplica; el paquete esta dirigido exclusivamente a aceleradores Tenstorrent Blackhole y no incluye pesos en formatos para CUDA.
- Consumo: 78 W con un chip p150, 143 W con dos chips p300 y 264 W con cuatro chips p300x2 en el escenario medido sobre QuietBox 2 (180 W TDP por unidad p300c).
- Opciones de despliegue: `tt-model pull Xylolabs/Qwen3.6-27B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3.6-27B-tt-model --port 20000`; el servidor es OpenAI-compatible y de una sola peticion simultanea.
- Latencia y throughput: TTFT de 509,0 ms (1 chip) a 237,5 ms (4 chips); generacion de 21,10 a 49,29 tokens/s; prefill de 1.005,9 a 2.155,6 tokens/s en el perfil ISL 512 / OSL 128.
- Arranque: el primer lanzamiento compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-tt-model (Xylolabs) | 27.000 millones | 4.224 tokens (servidor del bundle) | Blackhole P150 / p300 / p300x2 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| Qwen/Qwen3.6-27B | 27.000 millones | No disponible | GPU convencional (formato original) | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix | 27.000 millones | No disponible | Blackhole (repositorio de pesos bfp4-packed) | Apache-2.0 (hereda del base) | Hugging Face (repositorio de pesos) |

La comparativa se limita al mismo modelo en distintos empaquetados, porque la informacion proporcionada no incluye alternativas de otros autores. No hay datos de rendimiento de calidad para Qwen3.6-27B en ninguno de los repositorios citados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el bundle no documenta evaluaciones de sesgo y el modelo base Qwen puede heredar los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no se publican tasas de alucinacion; la cuantizacion bfp4 introduce perdida adicional de precision frente al modelo original, aunque el autor remite a datos de divergencia KL en el repositorio de pesos.
- Contexto limitado: el servidor fija max_model_len = 4224 tokens, muy por debajo de lo habitual en modelos de 27B; las tareas con prompts largos requeriran ajuste o no seran compatibles.
- Concurrencia: max_num_seqs = 1, por lo que no soporta peticiones paralelas reales y no es adecuado para servicios con trafico simultaneo.
- Idiomas: no disponibles; no se confirma cobertura multilingue en la informacion del paquete.
- Restricciones de hardware: exclusivo para Blackhole P150 y variantes; no hay pesos GGUF ni safetensors para GPU, lo que impide reutilizarlo fuera de Tenstorrent.
- Licencia: Apache-2.0 en scripts y manifiesto y en los pesos del modelo base, por lo que no hay restriccion conocida de uso comercial; conviene preservar LICENSE y NOTICE (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- Marcas y afiliacion: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Blackhole y Tensix son marcas de Tenstorrent.
- Primer arranque: la compilacion de kernels en .tt-cache por longitud de prompt ralentiza la primera ejecucion de cada longitud.
- Adopcion: el repositorio muestra 0 descargas y 0 likes, por lo que hay poca validacion externa del despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de pesos bfp4: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
