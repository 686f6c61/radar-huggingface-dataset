# Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model es un paquete de despliegue ("tt-model") publicado por Xylolabs Inc. que permite ejecutar el modelo Qwen/Qwen2.5-7B-Instruct-1M sobre aceleradores Tenstorrent Blackhole, en concreto una chip P150, mediante los proyectos tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo entrenado desde cero: es un envoltorio de inferencia y unos pesos ya convertidos a un formato denominado bfp4-packed (4 bits empaquetados), que se cargan desde el repositorio Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix.

El modelo subyacente, Qwen2.5-7B-Instruct-1M, es un transformer denso de 7.600 millones de parámetros con una ventana de contexto extendida a 1 millón de tokens, ajustado para instrucciones y publicado por Alibaba Qwen bajo licencia Apache 2.0. La relevancia de esta variante radica en que traslada ese modelo a hardware no NVIDIA con un servidor HTTP compatible con la API de OpenAI, lo que facilita integrarlo en flujos existentes sin reescribir el cliente.

El repositorio tiene un uso muy incipiente (0 descargas y 0 likes en el momento de la consulta, creado el 21 de diciembre de 2026), por lo que debe considerarse una publicación experimental de comunidad, no un artefacto de producción maduro. La model card declara explícitamente que el proyecto no está afiliado ni respaldado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con pesos convertidos a bfp4-packed para Tenstorrent Blackhole |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; el servidor incluido limita `max_model_len` a 4224 |
| Tipos de cuantizacion | bfp4-packed (4 bits empaquetados, 6,27 GB de pesos); no se documentan otros formatos |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (scripts y manifiesto del bundle; pesos con la licencia del modelo base) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, revision `4f0679543b5e`); no se ofrece safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct-1M, un transformer decoder-only denso de 7.600 millones de parámetros con atención por mecanismo estándar y ventana de contexto extendida a 1 millón de tokens mediante ajuste específico de posición. Fue entrenado por Qwen con un pipeline de preentrenamiento sobre corpus multilingües y posteriormente ajustado con datos de instrucciones y preferencias; los detalles exactos de tokens, composición del dataset y métodos de alineación (RLHF/DPO) no se documentan en la información disponible de este repositorio.

El aporte técnico de esta publicación no está en el entrenamiento, sino en la conversión y el empaquetado para el stack Tensix de Tenstorrent. Los pesos se almacenan en formato bfp4-packed, un formato de bloque de coma flotante de 4 bits propio del ecosistema Tensix/ttnn, lo que reduce la huella a 6,27 GB. La inferencia se ejecuta con tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0, y el primer arranque compila kernels TT-NN por longitud de prompt en un directorio de caché `.tt-cache`. El servidor expuesto es compatible con la API HTTP de OpenAI.

## Capacidades

- Generación de texto conversacional e instruccional heredada de Qwen2.5-7B-Instruct-1M.
- Soporte de tool calling / function calling: la model card incluye un comando de verificación específico (`tt-model check --tools`).
- Razonamiento multi-turno y seguimiento de instrucciones dentro del límite efectivo de 4224 tokens configurado en el servidor.
- Capacidades de código, matemáticas y multilingüismo propias del modelo base (no se detallan en esta model card, por lo que deben verificarse en la del modelo original).
- Servidor HTTP con interfaz compatible con OpenAI, lo que permite usar clientes y SDK estándar.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think en este repositorio.

## Casos de uso

- Servicio de chat interno sobre hardware Tenstorrent: desplegar el modelo con `tt-model serve` en una chip Blackhole P150 y exponerlo en el puerto 20000 para aplicaciones internas que ya consumen la API de OpenAI, evitando reescribir clientes.
- Evaluación comparativa de plataformas de inferencia: medir tiempo hasta el primer token y tokens por segundo del stack Tensix frente a GPU usando el perfil de benchmark documentado (ISL 512, OSL 128) como referencia reproducible.
- Asistente de consulta sobre documentación extensa en modo unificado: aunque el servidor limita la longitud a 4224 tokens, el modelo base admite 1 millón, por lo que un ajuste del servidor o una integración distinta permitiría casos de contexto muy largo.
- Automatización con herramientas: usar el soporte de tool calling para que el modelo invoque funciones internas (consultas a bases de datos, APIs REST) en flujos de trabajo acotados a una única petición simultánea.
- Prototipado de I+D en aceleradores abiertos: investigadores que quieran experimentar con bfp4 y el compilador TT-NN sobre un modelo de referencia popular, sin depender de CUDA.
- Generación de textos y borradores en entornos de baja concurrencia: tareas batch livianas donde el límite de `max_num_seqs = 1` no supone un cuello de botella.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares. Sí publica mediciones de inferencia en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 118,8 | 4.309,2 | 59,07 | 75,9 | 1,273 | 1 chip, bfp4-packed (d4096: 54,72) |
| p300 | 512 | 128 | 1 | 72,2 | 7.088,0 | 77,72 | - | - | 2 chips, bfp4-packed (d4096: 70,91) |

Para métricas de calidad (divergencia KL y precisión de aciertos en respuestas) la model card remite al repositorio Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix; no se reproducen cifras en esta ficha porque no están incluidas en la información disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (1 chip); el perfil p300 usa 2 chips.
- Los pesos bfp4-packed ocupan 6,27 GB, por lo que la memoria del dispositivo debe soportar esa carga más el espacio de trabajo de activaciones y la caché de kernels.
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0, y SFPI 7.96.0 (el `install.sh` lo provisiona en el entorno virtual si falta).
- No cabe en GPU de consumo (RTX 4090, etc.) porque el backend es específico de Tenstorrent; no se ofrece ruta CUDA en este repositorio.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` / `tt-model check` / `tt-model stop` sobre un servidor HTTP compatible con OpenAI.
- Rendimiento observado: 59,07 tokens/s de generación y 4.309,2 tokens/s de prefill en p150 con ISL 512 y un usuario; 77,72 tok/s en configuración de 2 chips. TTFT de 118,8 ms (p150) y 72,2 ms (p300).
- El primer arranque es más lento porque compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model | 7,6 B (bfp4) | 1 M en base; 4224 en servidor | Tenstorrent Blackhole (ttnn) | Apache 2.0 | HF, 0 descargas; experimental |
| Qwen/Qwen2.5-7B-Instruct-1M | 7,6 B | 1 M | CUDA/safetensors genérico | Apache 2.0 | HF, ampliamente descargado |
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix | 7,6 B (bfp4-packed) | 1 M | Tenstorrent, pesos y métricas de calidad | Apache 2.0 | HF, repositorio de pesos asociado |

No se dispone de datos de rendimiento del modelo base ni de terceros en la información proporcionada para hacer una comparación numérica de calidad.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`), lo que impide servir tráfico concurrente.
- Límite efectivo de contexto de 4224 tokens en el servidor (`max_model_len = 4224`), muy por debajo del 1 M del modelo base; hay que modificarlo de forma explícita si se necesita contexto largo.
- El primer lanzamiento compila kernels TT-NN por longitud de prompt, con la penalización de latencia inicial correspondiente.
- Repositorio con 0 descargas y 0 likes y creado días antes de la consulta: no hay evidencia pública de uso en producción.
- Licencia Apache 2.0 para scripts y manifiesto; los pesos heredan la licencia del modelo Qwen base. Conviene revisar los términos de Qwen2.5 antes de un uso comercial.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación habitual en modelos de 7 B cuantizados a 4 bits; la model card no publica métricas de calidad en este repositorio, solo en el de pesos.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
