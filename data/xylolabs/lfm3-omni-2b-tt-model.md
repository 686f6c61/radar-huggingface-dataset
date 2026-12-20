# Xylolabs/LFM3-Omni-2B-tt-model

## Resumen

LFM3-Omni-2B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo LiquidAI/LFM3-Omni-2B (2.000 millones de parametros, familia LFM3 de Liquid AI) sobre aceleradores Tenstorrent Blackhole, concretamente la tarjeta P150. No se trata de un modelo entrenado desde cero, sino de un paquete de inferencia: manifiesto, scripts y pesos cuantizados en bfp8 (2,10 GB) que se cargan desde el repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix y se sirven mediante un servidor HTTP compatible con la API de OpenAI.

El interes practico reside en que saca a LFM3-Omni-2B del ecosistema GPU convencional y lo lleva a hardware Tenstorrent usando tensix-runner y tensix-kernels sobre ttnn 0.83.0. El modelo base es multimodal ("Omni") y de tipo híbrido, pero el bundle expone el pipeline como text-generation con soporte de tool calling verificado mediante `tt-model check --tools`.

Es relevante ahora porque demuestra que modelos de 2B con capacidades de agente y function calling pueden desplegarse en una sola chip Blackhole con un TTFT medido de 64,5 ms y 78,89 tokens/s de generacion, abriendo una alternativa de inferencia local fuera de CUDA para entornos de borde y estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LFM3-Omni-2B de Liquid AI, familia LFM3) |
| Parametros totales | 2B (segun el identificador del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, formato nativo Tensix) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (pesos); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp8 (directorio `bfp8/`, 2,10 GB), cargados via tt-model-manager |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip) |
| Runtime | ttnn 0.83.0, tensix-runner, tensix-kernels, servidor HTTP compatible OpenAI |
| Revision de pesos | `54eba3b24986` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base LiquidAI/LFM3-Omni-2B en la documentacion proporcionada; la model card de este repositorio solo describe el empaquetado de despliegue. Lo que si se documenta es la ruta de ejecucion: los pesos se cuantizan a bfp8 (block floating point de 8 bits, el formato de coma flotante por bloques que usan los nucleos Tensix) y se ejecutan con tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El bundle incluye un `install.sh` que aprovisiona SFPI 7.96.0 en el entorno virtual del paquete si es necesario, y un mecanismo de cache (`.tt-cache`) donde se compilan los kernels TT-NN por longitud de prompt en el primer arranque. La gestion del ciclo de vida (pull, serve, check, stop) se delega en tt-model-manager de Tenstorrent.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling, verificado explicitamente con `tt-model check --tools`.
- El modelo base es de la familia "Omni" de Liquid AI, lo que sugiere capacidades multimodales en origen, aunque este bundle expone unicamente el pipeline de text-generation.
- Ejecucion en una sola chip Blackhole P150 con cuantizacion bfp8.
- Gestion de prompts largos hasta 4.224 tokens.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente local con tool calling: el modelo puede invocar funciones externas (consultas a bases de datos, APIs internas) gracias al soporte verificado de function calling, ejecutandose en hardware Tenstorrent sin dependencia de CUDA.
- Prototipado de agentes en entornos de borde: con 4.224 tokens de contexto y un TTFT de 64,5 ms, es adecuado para flujos de agente de un solo paso o cadenas cortas donde la latencia de arranque importa.
- Servicio de generacion de texto en estaciones de trabajo con QuietBox 2: el bundle se midio sobre un QuietBox 2 (4x Blackhole p300c, 180 W TDP), por lo que encaja en despliegues de escritorio con presupuesto termico contenido.
- Evaluacion de hardware Tenstorrent: sirve como referencia reproducible para medir throughput (78,89 tokens/s) y comparar con otras configuraciones de chip o cuantizacion.
- Generacion de codigo asistida en pipelines internos: el modelo de 2B con tool calling puede integrarse en tareas de autocompletado o generacion de fragmentos acotados donde no se requiere un modelo de mayor tamano.
- Demostraciones y pruebas de concepto de inferencia no-CUDA: util para equipos que quieren validar la pila tt-model-manager y ttnn 0.83.0 antes de comprometerse con un despliegue mayor.
- Procesamiento de documentos cortos con contexto medio: hasta ~4.000 tokens de entrada permite resumir o extraer informacion de fragmentos de documento en una unica pasada.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 64,5 | 7.936,2 | 78,89 | 47,3 | 0,574 | 1 chip bfp8 (d4096: 77,50) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite al repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix para datos de divergencia KL y precision de answer-check.

## Requisitos de hardware

- Hardware objetivo: 1 chip Tenstorrent Blackhole P150.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager, SFPI 7.96.0 (aprovisionado por `install.sh`).
- Peso de los pesos: 2,10 GB en bfp8 (revision `54eba3b24986`).
- Consumo medido: 47,3 W en el perfil p150 con ISL 512 y OSL 128.
- No aplica VRAM de GPU: el modelo no se ejecuta en CUDA, sino en Blackhole.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible OpenAI en el puerto configurable (ejemplo: 20000).
- Latencia y throughput: TTFT 64,5 ms, prompt processing 7.936,2 tok/s, generacion 78,89 tok/s, 0,574 J/token (perfil p150, 1 usuario).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-tt-model | 2B | 4.224 | Blackhole P150 | lfm1.0 (pesos) / Apache-2.0 (bundle) | Hugging Face |
| LiquidAI/LFM3-Omni-2B | 2B | No disponible | GPU convencional | lfm1.0 | Hugging Face |
| Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix | 2B | No disponible | Tenstorrent | lfm1.0 | Hugging Face (repositorio de pesos) |

El bundle es esencialmente una capa de despliegue sobre LiquidAI/LFM3-Omni-2B; la comparativa relevante es frente al modelo base (misma licencia, mismo tamano) y frente al repositorio de pesos Tenstorrent, del que este paquete depende. No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de 2B de otros fabricantes.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente: `max_num_seqs = 1`, por lo que no es adecuado para cargas con multiples usuarios simultaneos.
- Contexto limitado a 4.224 tokens (`max_model_len = 4224`).
- Primer arranque lento: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia fuerte de versiones: TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y Linux x86_64; cualquier desviacion puede romper el despliegue.
- Licencia lfm1.0 en los pesos: es necesario revisar los terminos del fichero LICENSE antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica en la informacion proporcionada.
- El bundle expone solo text-generation; las capacidades multimodales del modelo base "Omni" no estan habilitadas en esta configuracion.
- Riesgo de alucinacion no cuantificado: no hay datos de answer-check publicados en este repositorio (se remite al repositorio de pesos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-tt-model
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
