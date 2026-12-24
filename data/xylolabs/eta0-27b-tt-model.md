# Xylolabs/ETA0-27B-tt-model

## Resumen

ETA0-27B-tt-model es un paquete de despliegue de Xylolabs que permite ejecutar el modelo base OpenMOSS-Team/ETA0-27B en hardware Tenstorrent Blackhole (chip P150) mediante un servidor HTTP compatible con la API de OpenAI. Incluye los scripts, el manifiesto y el flujo de instalación basados en `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, así como la referencia a los pesos cuantizados en formato bfp4 (`bfp4-packed/`, 18,41 GB) alojados en Xylolabs/ETA0-27B-Tenstorrent-Tensix.

El modelo base ETA0-27B tiene 27.000 millones de parámetros y se orienta a generación de texto. La integración busca cubrir la demanda de alternativas de inferencia fuera del ecosistema NVIDIA/AMD, aprovechando las unidades Tensix de Blackhole con cuantización BFP4 y un gestor propio de modelos (`tt-model-manager`).

Es relevante ahora porque publica métricas de rendimiento reproducibles sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP), incluyendo TTFT, throughput por usuario y consumo energético por token, datos pocas veces disponibles para aceleradores de Tenstorrent. La licencia Apache-2.0 tanto del bundle como de los pesos facilita su evaluación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de despliegue de OpenMOSS-Team/ETA0-27B; no se detalla en la informacion disponible) |
| Parametros totales | 27B (derivado del nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens en el servidor HTTP del bundle (`max_model_len = 4224`); la del modelo base no esta detallada |
| Tipos de cuantizacion | BFP4 (`bfp4-packed/`, 18,41 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts, manifiesto y pesos del modelo base) |
| Formato de pesos | bfp4-packed (pesos cuantizados para Tenstorrent); no disponible en safetensors/GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura del modelo base OpenMOSS-Team/ETA0-27B ni sobre su proceso de entrenamiento en la informacion proporcionada. Lo que si documenta esta ficha es la capa de despliegue: Xylolabs empaqueta una cuantizacion BFP4 (block floating point de 4 bits) compatible con las unidades Tensix de Tenstorrent, cargada a traves de `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`. El repositorio de pesos asociado, Xylolabs/ETA0-27B-Tenstorrent-Tensix (commit `2679433df1bb`), contiene los tensores empaquetados (`bfp4-packed/`) con un tamano total de 18,41 GB.

El flujo de ejecucion se gestiona mediante `tt-model-manager`, que descarga, arranca y para el servidor HTTP. En el primer lanzamiento se compilan kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, lo que supone un coste inicial de compilacion pero reduce la latencia posterior. No se documentan metodos de alineacion como RLHF o DPO, ni innovaciones como decodificacion especulativa, en la informacion disponible.

## Capacidades

- Generacion de texto mediante servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling: el README incluye la comprobacion `tt-model check --tools`.
- Despliegue en hardware Tenstorrent Blackhole (chips P150 y p300c en QuietBox 2), con configuraciones de 1, 2 y 4 chips.
- Ejecucion con pesos cuantizados en BFP4 y un consumo energetico medido por token (3,593 J/tok en una sola Blackhole P150).
- Modo texto unico en este bundle: las entradas de imagen y audio no se enrutan a traves del endpoint HTTP.
- Capacidades multilingues, de razonamiento o matematicas del modelo base: no detalladas en la informacion disponible.

## Casos de uso

- Evaluacion de aceleradores Tenstorrent en servidor: desplegar un modelo de 27B cuantizado a BFP4 sobre una o varias Blackhole P150 para medir TTFT, throughput y consumo energetico con las metricas publicadas (508,4 ms de TTFT y 21,13 tok/s en 1 chip; 235,5 ms y 48,73 tok/s en 4 chips).
- Inferencia energéticamente eficiente en entornos con limites de potencia: el perfil de 4 chips consume 261,0 W medidos frente a alternativas GPU; util para despliegues con TDP restringido o refrigeracion pasiva como QuietBox 2.
- Integracion con pipelines existentes basados en API OpenAI: sustituir un endpoint convencional por el servidor de `tt-model` sin cambiar el codigo cliente, gracias a la compatibilidad de la API.
- Asistentes internos con tool calling: el soporte de herramientas (`tt-model check --tools`) permite conectar el modelo a APIs externas en flujos de automatizacion sencillos con una unica peticion concurrente.
- Prototipado en I+D de cuantizacion de bajo bit: la combinacion de BFP4 con un modelo base de 27B sirve para estudiar la perdida de calidad frente a precision completa (el autor remite a los valores de divergencia KL publicados en el repo del modelo Tenstorrent).
- Pruebas de portabilidad de modelos: validar el comportamiento de un modelo Apache-2.0 existente en un stack distinto (ttnn) antes de invertir en fine-tuning o en la adaptacion de modelos propios.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 508,4 | 1.007,0 | 21,13 | 77,8 | 3,593 | 1 chip, bfp4-packed (d4096: 20,68) |
| p300 | 512 | 128 | 1 | 322,0 | 1.590,1 | 31,64 | 141,7 | 4,254 | 2 chips, bfp4-packed (d4096: 31,15) |
| p300x2 | 512 | 128 | 1 | 235,5 | 2.173,8 | 48,73 | 261,0 | 5,015 | 4 chips, bfp4-packed (d4096: 48,01) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite al repositorio Xylolabs/ETA0-27B-Tenstorrent-Tensix para las metricas de divergencia KL y exactitud de respuestas.

## Requisitos de hardware

- VRAM equivalente: los pesos BFP4 ocupan 18,41 GB; los requisitos de memoria del acelerador Blackhole dependen del numero de chips configurados (1, 2 o 4).
- GPU recomendadas: no aplica; el bundle esta pensado para Tenstorrent Blackhole P150 y p300c (QuietBox 2).
- Compatibilidad con GPU de consumo: no disponible (el bundle esta limitado aBlackhole).
- Requisitos de plataforma: Linux x86_64, chip Blackhole P150, TT-KMD >= 2.11, `tt-model-manager` y `ttnn==0.83.0`; `install.sh` instala SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Opciones de despliegue: `tt-model pull`, `tt-model serve` (servidor HTTP compatible con OpenAI, puerto 20000 por defecto), `tt-model check` y `tt-model stop`.
- Latencia y throughput medidos: TTFT 508,4 ms y 21,13 tok/s en 1 chip; 48,73 tok/s en 4 chips (ISL 512, OSL 128, 1 usuario), con el primer lanzamiento penalizado por la compilacion de kernels TT-NN en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-tt-model (Xylolabs) | 27B (base) | 4224 tokens en el servidor | Tenstorrent Blackhole | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| OpenMOSS-Team/ETA0-27B | 27B | no disponible | generico (GPU) | Apache-2.0 | Hugging Face |
| Xylolabs/ETA0-27B-Tenstorrent-Tensix | 27B | no disponible | Tenstorrent Blackhole | disponibilidad: Hugging Face | Hugging Face |

No se dispone en la informacion proporcionada de modelos comparables de otros proveedores en el mismo formato de despliegue (Tenstorrent Blackhole con cuantizacion BFP4), por lo que no se ofrece comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Servidor de peticion unica: `max_num_seqs = 1`, por lo que no sirve cargas concurrentes sin escalar horizontalmente.
- La ventana efectiva del servidor se limita a `max_model_len = 4224` tokens, muy inferior a contextos habituales en modelos de 27B.
- Solo texto: en este bundle no se enrutan entradas de imagen ni audio al endpoint HTTP.
- Primer lanzamiento costoso: compila kernels TT-NN por longitud de prompt en `.tt-cache`; la latencia inicial puede ser alta.
- Dependencias fijas: `ttnn==0.83.0`, SFPI 7.96.0, TT-KMD >= 2.11 y Linux x86_64; cualquier actualizacion fuera del pin puede romper el despliegue.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible; deben considerarse los del modelo base.
- Licencia: el bundle y los pesos son Apache-2.0, sin restricciones documentadas para uso comercial; revisar `NOTICE` para atribuciones.
- Marcas: proyecto de comunidad no afiliado a Tenstorrent Inc.
- Madurez: repositorio con 0 descargas y 0 likes publicados; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-tt-model
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
