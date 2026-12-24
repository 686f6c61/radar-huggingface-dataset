# Xylolabs/Spark-X2.6-4B-tt-model

## Resumen

Spark-X2.6-4B-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo base XHToken/Spark-X2.6-4B (4.000 millones de parametros) sobre hardware Tenstorrent Blackhole, en concreto una unica chip P150. No se trata de un modelo nuevo, sino de una distribucion lista para produccion que incluye manifiesto, scripts de instalacion y pesos cuantizados en bfp8 (8,91 GB), servida mediante un servidor HTTP compatible con la API de OpenAI.

El paquete combina tensix-runner y tensix-kernels sobre ttnn 0.83.0 y se integra con tt-model-manager para descargar, arrancar y verificar el modelo con comandos simples. Por su naturaleza, esta ficha se centra en el artefacto de despliegue: el modelo subyacente es un transformer de 4B para generacion de texto, pero la informacion publicada no detalla su arquitectura interna ni los datos de entrenamiento.

Su relevancia es acotada pero concreta: ofrece una via reproducible para ejecutar un LLM de 4B sobre aceleradores Tenstorrent con cuantizacion bfp8 nativa, con metricas de rendimiento publicadas (TTFT de 125 ms, 47 tokens/s con un usuario) y una ventana maxima de 4.224 tokens. El proyecto es comunitario y no esta afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de arquitectura no disponible; modelo base XHToken/Spark-X2.6-4B) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens (limite configurado en el servidor: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0; pesos sujetos a la licencia del modelo base: Apache-2.0) |
| Formato de pesos | Pesos bfp8 cargados desde el repositorio complementario (8,91 GB); safetensors/GGUF no confirmado en la informacion disponible |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B es un modelo de generacion de texto de 4B parametros. La model card del paquete de despliegue no documenta la arquitectura interna (tipo de atencion, capas, dimensiones), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se publican detalles sobre innovaciones tecnicas del modelo base.

Lo que si esta documentado es la infraestructura de ejecucion: los pesos se compilan y ejecutan mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, con cuantizacion bfp8 (formato de coma flotante de 8 bits nativo de Tenstorrent) y una compilacion inicial de kernels TT-NN que tarda aproximadamente 7 minutos, seguida de arranques posteriores de unos 48 segundos. La ejecucion se realiza en una chip Blackhole P150, medida en un QuietBox 2 con 4 chips Blackhole p300c a 180 W de TDP.

## Capacidades

- Generacion de texto en modo unico (servidor OpenAI-compatible con `max_num_seqs = 1`).
- Soporte de herramientas (tool calling): la model card incluye el comando de verificacion `tt-model check --tools`.
- Razonamiento y codigo: no hay informacion publicada que documente capacidades especificas; dependen del modelo base XHToken/Spark-X2.6-4B.
- Multilingue: no disponible.
- Modo thinking, vision y audio: no disponibles.
- Despliegue mediante API HTTP compatible con OpenAI en el puerto 20000.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: el paquete permite ejecutar un modelo de 4B en una chip Blackhole P150 mediante `tt-model serve`, idoneo para entornos con hardware Tenstorrent y requisitos de soberania o control del stack.
- Prototipado de aplicaciones con API OpenAI: al exponer un servidor HTTP compatible, se puede conectar un cliente estandar (SDKs de OpenAI) y cambiar el endpoint al modelo local sin modificar el codigo de aplicacion.
- Asistentes conversacionales de un solo usuario: con `max_num_seqs = 1` y 4.224 tokens de contexto, es adecuado para herramientas personales, scripts de escritorio o asistentes CLI donde hay una peticion activa a la vez.
- Soporte de funciones y agentes sencillos: la verificacion `--tools` indica soporte de tool calling, suficiente para cadenas de una o varias llamadas en tareas de automatizacion de bajo volumen.
- Evaluacion comparativa frente a GPU: las metricas de TTFT (125 ms) y throughput (47,06 tokens/s) permiten medir la viabilidad de Blackhole frente a aceleradores convencionales en tareas de inferencia interactiva.
- Entorno de investigacion y docencia: la reproducibilidad del paquete (commits fijados en `install.sh`, `ttnn==0.83.0`) facilita experimentos educativos o de investigacion sobre cuantizacion bfp8 y ejecucion sobre tenstorrent.
- Servicio de generacion de texto por lotes con un solo usuario: adecuado para pipelines internos de resumen o clasificacion de baja concurrencia donde el coste energetico (63,2 W medidos) sea relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prompt processing | Generacion (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 125,0 | 4.096,6 tok/s | 47,06 | 63,2 | 1,307 | 1 chip bfp8 (d4096: 45,09) |

El autor remite a Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix para datos de divergencia KL y exactitud en comprobaciones de respuesta.

## Requisitos de hardware

- Hardware: una chip Tenstorrent Blackhole P150; Linux x86_64; TT-KMD >= 2.11; tt-model-manager; SFPI 7.96.0 (se provisiona si es necesario en el venv del bundle).
- Pesos: 8,91 GB en bfp8; descarga mediante `tt-model pull ... --with-weights`.
- VRAM: no disponible en el sentido de VRAM convencional; el modelo se ejecuta sobre la memoria de la chip Blackhole.
- GPU: no aplica; el paquete esta orientado a Tenstorrent Blackhole, no a GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible (no se documenta ejecucion sobre GPU en esta informacion).
- Opciones de despliegue: tt-model-manager (`tt-model serve`), servidor HTTP compatible con OpenAI en el puerto 20000, ttnn 0.83.0, tensix-runner y tensix-kernels. vLLM aparece como etiqueta del modelo, pero no se documenta su uso en la card.
- Concurrencia: una sola peticion simultanea (`max_num_seqs = 1`); contexto maximo de 4.224 tokens.
- Arranque: primera ejecucion ~7 minutos (compila kernels TT-NN) en 4 nucleos de Ryzen 9 9950X; siguientes ~48 segundos.
- Consumo: 63,2 W medidos en el perfil p150.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de calidad para situarlo frente a alternativas de 4B como Qwen, Llama o Gemma; la comparacion solo cabria en terminos de hardware y despliegue, no de rendimiento del modelo.

## Limitaciones y advertencias

- Servidor monousuario: `max_num_seqs = 1` impide atender peticiones concurrentes.
- Ventana de contexto corta: `max_model_len = 4224` limita tareas que requieran contextos largos.
- Primera puesta en marcha lenta: la compilacion de kernels TT-NN requiere unos 7 minutos; el arranque en frio no es inmediato.
- Dependencias estrictas: TT-KMD >= 2.11, Linux x86_64, ttnn 0.83.0 y commits fijados en `install.sh`; actualizar componentes puede romper la compatibilidad.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos del modelo base ni tasas de alucinacion; deben evaluarse antes de produccion.
- Idiomas: no disponibles; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Licencia: scripts y manifiesto Apache-2.0; los pesos siguen la licencia de XHToken/Spark-X2.6-4B (Apache-2.0). Debe verificarse la licencia y las condiciones de uso comercial del modelo base.
- Soporte: proyecto comunitario independiente; no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Ausencia de benchmarks de calidad: no se publican MMLU, HumanEval ni GSM8K, lo que impide validar su rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
