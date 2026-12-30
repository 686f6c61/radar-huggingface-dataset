# Xylolabs/GLM-4.7-Flash-tt-model

## Resumen

GLM-4.7-Flash-tt-model es un paquete de despliegue publicado por Xylolabs que adapta el modelo base zai-org/GLM-4.7-Flash para ejecutarse sobre un chip Tenstorrent Blackhole. No se trata de un modelo nuevo: es un artefacto de inferencia que empaqueta los pesos en un formato BFP4 (bloques de punto flotante de 4 bits) y los organiza para el hardware Tensix, de modo que el modelo cabe en un único chip Blackhole en lugar de requerir GPUs.

El modelo base es un transformer de arquitectura MoE (mixture of experts), según las etiquetas del repositorio. El paquete añade el backend de servicio tt-model-manager, que levanta un endpoint compatible con la API de chat completions de OpenAI una vez finalizado el calentamiento del dispositivo. La relevancia actual está en la ejecución local sobre aceleradores alternativos a GPU con cuantización agresiva de 4 bits.

La ficha se centra en lo que el repositorio documenta: el modelo base (tamaño de expertos, número de parámetros, contexto) no se detalla en la información disponible, por lo que esos datos figuran como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según etiquetas del repo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bloques de coma flotante de 4 bits); pesos empaquetados en `bfp4-packed/` |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos; Apache-2.0 para el código del bundle |
| Formato de pesos | Checkpoint empaquetado BFP4 para el stack TT-NN/SFPI (no GGUF ni safetensors estándar) |

| Parametro adicional | Valor |
|---|---|
| Modelo base | zai-org/GLM-4.7-Flash |
| Hardware objetivo | 1 chip Tenstorrent Blackhole |
| Stack de ejecución | tt-model-manager + tensix-runner + tensix-kernels |
| Versiones fijadas | TT-NN 0.83.0, SFPI 7.96.0 |
| Endpoint | `/v1/chat/completions` (texto), `/health` |
| Modo de razonamiento | Desactivado por defecto; se activa con `chat_template_kwargs.enable_thinking = true` |

## Arquitectura y entrenamiento

El paquete no incluye información sobre el entrenamiento del modelo base: no se publican número de tokens, composición del dataset ni si hubo RLHF o DPO. Por las etiquetas del repositorio (`glm4`, `moe`) se sabe que hereda la arquitectura GLM-4 de mezcla de expertos de zai-org, pero no hay detalles de capas, dimensión de expertos ni distribución de activación.

Lo específico de este repositorio es la vía de despliegue: los pesos se cuantizan a BFP4 y se empaquetan en `bfp4-packed/` dentro de Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix. Al arrancar, el servidor "empaqueta los pesos de los expertos y ejecuta un warmup del dispositivo", según la model card; hasta que `/health` no devuelve 200 no se deben enviar peticiones. El lanzador emplea tensix-runner y tensix-kernels con commits fijados en `install.sh`. El modo de pensamiento (etiquetas think) es opcional y se controla mediante el parámetro de plantilla de chat.

## Capacidades

- Generación de texto y conversación multiturno mediante un endpoint compatible con chat completions.
- Modo de razonamiento opcional: activable con `enable_thinking: true`; desactivado por defecto.
- Tool calling / function calling: la última entrada del changelog (2026-12-30) indica que las llamadas a herramientas conservan los tipos de argumento.
- Streaming: los flujos mantienen listas y ocultan las cadenas de parada.
- Ejecución local en un único acelerador Blackhole, sin GPU.
- No se documentan capacidades de visión, audio ni otros idiomas distintos del inglés en la información disponible.

## Casos de uso

- Asistente de código local en estación de trabajo: servir el endpoint de chat y conectarlo a un agente de programación que envía prompts de edición de código; la ventaja es no depender de GPU ni de servicios en la nube.
- Atención al cliente con tool calling: el modelo puede invocar funciones al recibir herramientas definidas en la petición, y el changelog confirma que los tipos de los argumentos se preservan.
- Chat de propósito general con razonamiento bajo demanda: mantener el modo rápido por defecto y activar `enable_thinking` solo en consultas que requieran pasos intermedios.
- Integración en pipelines de CI: llamar al endpoint desde scripts con `tt-model check --no-tools` para pruebas de humo del despliegue tras cada actualización del bundle.
- Evaluación de hardware alternativo a GPU: útil para equipos que quieren medir latencia y throughput de un MoE en el chip Blackhole antes de comprometer infraestructura.
- Despliegue aislado en entornos sin acceso a la nube: al ofrecer `/v1/chat/completions` local, permite mantener los datos dentro de la red de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip Tenstorrent Blackhole; la card indica que el modelo "corre en un chip Blackhole".
- Entorno x86-64 Linux; `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- No se documenta VRAM ni número de tarjetas; no es una ejecución sobre GPU.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`); la card menciona p150, quietbox2 y thin como etiquetas del catálogo, sin especificar sus requisitos.
- Latencia y throughput: no disponibles; el arranque incluye empaquetado de expertos y warmup del dispositivo, por lo que el primer tiempo de espera es mayor que la latencia en estado estacionario.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-tt-model | Paquete BFP4 de un MoE para Blackhole | no disponible | MIT (pesos), Apache-2.0 (código) | Objetivo: un chip Tenstorrent |
| Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix | Checkpoint igual pero referenciado como origen de `bfp4-packed/` | no disponible | no disponible | Mismo autor y misma vía; distinto artefacto |
| zai-org/GLM-4.7-Flash | Modelo base original | no disponible | no disponible | Fuente de los pesos y del entrenamiento |

No se dispone de datos de rendimiento comparables para incluir en la tabla.

## Limitaciones y advertencias

- No hay información sobre sesgos ni sobre riesgo de alucinación más allá de los habituales en modelos de texto de esta categoría.
- La longitud de contexto del modelo base no está documentada en el repositorio; no debe asumirse un valor elevado al diseñar aplicaciones.
- Los idiomas soportados no están listados; la card y las herramientas están en inglés.
- El changelog del 2026-12-30 pide volver a descargar el bundle para obtener las correcciones de tool calls y streaming; el artefacto cambia con frecuencia y conviene fijar la revisión.
- Requiere un chip Blackhole y Linux x86-64; no es desplegable en una GPU convencional ni en Mac.
- El paquete está marcado como proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El servidor informa de un puerto ocupado antes de cargar los pesos, pero conviene comprobar `/health` antes de enviar tráfico productivo.
- El modo de pensamiento (etiquetas think) está desactivado por defecto; si se activa, debe contarse con el coste de tokens adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Checkpoint de origen: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/tree/f0291d6bd1c6a5ef094dc0cc34059d6b6bccf778/bfp4-packed
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
