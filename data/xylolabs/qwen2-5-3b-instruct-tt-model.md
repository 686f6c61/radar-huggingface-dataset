# Xylolabs/Qwen2.5-3B-Instruct-tt-model

## Resumen

Qwen2.5-3B-Instruct-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar Qwen/Qwen2.5-3B-Instruct sobre hardware Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una distribucion lista para servir que combina scripts, manifiesto y pesos cuantizados en formato bfp8 para la aceleradora Blackhole P150. El modelo resultante se expone mediante un servidor HTTP compatible con la API de OpenAI, gestionado a traves de la herramienta tt-model-manager.

El objetivo principal es facilitar la ejecucion de un modelo instructivo de 3.000 millones de parametros sobre un chip Blackhole, evitando que el desarrollador tenga que configurar manualmente el entorno TT-NN, los kernels Tensix y las dependencias de compilacion. El bundle fija versiones concretas de ttnn, tensix-runner y tensix-kernels, de modo que el despliegue sea reproducible sobre Linux x86_64. La relevancia actual radica en que permite validar y medir inferencias de un modelo Qwen2.5 en hardware no convencional frente a alternativas habituales en GPU.

La arquitectura subyacente es la propia de Qwen2.5-3B-Instruct: un transformer decoder-only con aproximadamente 3.000 millones de parametros, modificado en su formato de pesos para adaptarse a la aceleracion Tensix. El contexto de servicio del bundle esta limitado a 4.224 tokens en la configuracion del servidor OpenAI, y la licencia de los pesos es Qwen Research License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base; cifra exacta no disponible en la ficha) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens configurados en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8-packed (formato Tenstorrent); pesos en 4,20 GB |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Qwen Research License (non-commercial); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8-packed sobre ttnn (weights cargados desde el repositorio Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-3B-Instruct es un transformer decoder-only con mecanismo de atencion causal y entrenamiento instructivo basado en alineamiento post-entrenamiento. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso especifico de RLHF o DPO, por lo que esos datos se marcan como no disponibles. Lo que si documenta el bundle es la adaptacion de los pesos al formato bfp8-packed de Tenstorrent, con un tamano total de 4,20 GB y soporte de ejecucion sobre ttnn == 0.83.0.

La innovacion tecnica del proyecto no reside en el modelo, sino en la capa de despliegue: tensix-runner y tensix-kernels compilados con commits fijados, compilacion de kernels TT-NN por longitud de prompt en `.tt-cache` durante el primer arranque, y un servidor HTTP OpenAI-compatible con `max_num_seqs = 1`, es decir, procesamiento de una unica secuencia simultanea. El bundle incorpora tambien soporte de tool calling verificado con `tt-model check --tools`.

## Capacidades

- Generacion de texto en modo instructivo, heredada de Qwen2.5-3B-Instruct.
- Tool calling y function calling, con verificacion integrada en el bundle.
- Servicio HTTP compatible con la API de OpenAI, con streaming y gestion de stop strings.
- Ejecucion de razonamiento multi-turno limitada por la ventana de 4.224 tokens configurada.
- Conservacion de tipos de argumentos en las llamadas a herramientas segun el changelog del 30 de diciembre de 2026.
- Capacidades multilingues del modelo base no documentadas en la informacion disponible.

## Casos de uso

- Evaluacion de hardware Blackhole: ejecutar un modelo instructivo conocido como referencia para medir TTFT, throughput y consumo energetico frente a GPU equivalentes, usando las cifras del propio bundle como linea base.
- Prototipado de asistentes locales: desplegar un servidor OpenAI-compatible con un unico proceso y consumirlo desde clientes que ya hablan el protocolo OpenAI, sin cambios de integracion.
- Validacion de tool calling en hardware Tenstorrent: comprobar con `tt-model check --tools` que el modelo invoca herramientas y conserva los tipos de argumentos antes de integrarlo en un agente.
- Pruebas de investigacion reproductibles: el bundle fija commits de tensix-runner, tensix-kernels y ttnn 0.83.0, lo que permite repetir experimentos de calidad y divergencia KL sobre el mismo entorno.
- Servicio de demostracion en entornos de laboratorio: con una sola secuencia concurrente y un contexto de 4.224 tokens, es adecuado para demos interactivas de baja concurrencia.
- Benchmarking de cuantizacion bfp8: comparar la precision del modelo en bfp8-packed frente a versiones en punto flotante del mismo Qwen2.5-3B-Instruct mediante las metricas de divergencia KL y acierto de respuestas referenciadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El bundle si publica metricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 81,7 | 6.267,9 | 76,33 | 63,7 | 0,822 |
| p300 (2 chips) | 512 | 128 | 1 | 67,5 | 7.584,1 | 93,60 | 107,0 | 1,097 |
| p300x2 (4 chips) | 512 | 128 | 1 | 50,9 | 10.065,0 | 108,04 | 195,1 | 1,752 |

En los tres perfiles se incluye una medicion adicional etiquetada `d4096` (67,93, 78,29 y 92,82 respectivamente) que no se describe en la tabla original; la model card apunta al repositorio de pesos para datos de divergencia KL y exactitud.

## Requisitos de hardware

- Acelerador requerido: Blackhole P150, un chip por servidor; los perfiles p300 y p300x2 usan dos y cuatro chips respectivamente.
- Memoria de pesos: 4,20 GB en bfp8-packed.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11 y herramienta tt-model de tt-model-manager.
- Compilador: SFPI 7.96.0, provisionado por `install.sh` en el entorno virtual del bundle si es necesario.
- Opciones de despliegue: tt-model (`pull`, `serve`, `check`, `stop`) y, a nivel de libreria, tensix-runner y tensix-kernels con ttnn 0.83.0.
- Concurrencia: `max_num_seqs = 1`; no soporta atencion continua ni multiples peticiones simultaneas.
- Latencia y throughput: segun tabla de benchmarks; TTFT de 81,7 ms y 76,33 tok/s en el perfil de un chip con ISL 512 y OSL 128.
- No es un despliegue para GPU consumer: depende del driver TT-KMD y de los kernels Tensix, por lo que no se ejecuta en CUDA, llama.cpp ni Ollama sin recompilacion del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-tt-model | 3B | 4.224 configurados | Blackhole P150 / p300 / p300x2 | Qwen Research (non-commercial) + Apache-2.0 scripts | HF, tt-model |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en la informacion | GPU convencional (CUDA) | Qwen Research | HF |
| Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix | No disponible | No disponible | Tensix / ttnn | Qwen Research | HF |

La comparativa de rendimiento con modelos de terceros no esta disponible; el bundle solo publica metricas contra si mismo en distintos perfiles de chip.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos heredan la Qwen Research License, que prohibe el uso comercial segun la propia model card. Cualquier despliegue productivo comercial requiere autorizacion adicional.
- Concurrencia unitaria: `max_num_seqs = 1` impide atender varios usuarios a la vez; el throughput por usuario no se escala.
- Contexto reducido: el servidor fija `max_model_len = 4224`, por debajo de la ventana habitual del modelo base, lo que limita conversaciones largas y documentos extensos.
- Arranque lento: los kernels TT-NN se compilan por longitud de prompt en `.tt-cache` en el primer lanzamiento, lo que introduce latencia inicial y ocupa espacio en disco.
- Dependencia de versiones fijas: ttnn 0.83.0, TT-KMD >= 2.11 y SFPI 7.96.0; actualizaciones pueden romper la compatibilidad del bundle.
- Riesgo de alucinacion y sesgos no evaluados: no se han publicado metricas de calidad, sesgo o prompt robustness en la informacion disponible.
- Idiomas no documentados: la ficha no declara los idiomas soportados.
- Proyecto comunitario: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus propietarios.
- Descargas y adopcion nulas en el momento de la consulta (0 descargas, 0 likes), sin senal de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de pesos: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia del modelo: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-tt-model/blob/main/LICENSE-MODEL
