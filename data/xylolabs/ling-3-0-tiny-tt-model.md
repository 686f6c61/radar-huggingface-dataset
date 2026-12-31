# Xylolabs/Ling-3.0-tiny-tt-model

## Resumen

Ling-3.0-tiny-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje inclusionAI/Ling-3.0-tiny sobre aceleradores Tenstorrent Blackhole P150 mediante la pila TT-NN y un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es un bundle de inferencia con scripts, manifiesto y pesos cuantizados en formato BFP4 (15,80 GB) procedentes del repositorio Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix (revision 0214b3bae78f).

El interés del proyecto radica en que demuestra la ejecución de un transformer híbrido (etiqueta bailing_hybrid) sobre silicio no-GPU, con cuantización de bloque en punto flotante de 4 bits (BFP4) y soporte de tool calling y modo de razonamiento opcional. Está orientado a desarrolladores que quieren servir inferencia local sobre hardware Tenstorrent con una interfaz estándar, sin necesidad de GPUs NVIDIA o AMD.

El bundle se sirve con `tt-model` (tenstorrent/tt-model-manager) y tensix-runner sobre ttnn 0.83.0. La licencia del modelo base es MIT; los scripts y el manifiesto del bundle son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (etiqueta bailing_hybrid); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (max_model_len = 4096 en el servidor) |
| Tipos de cuantizacion | BFP4 (block floating point de 4 bits); pesos en bfp4/, 15,80 GB |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo, LICENSE-MODEL); Apache-2.0 (scripts y manifiesto) |
| Formato de pesos | BFP4 empaquetado para TT-NN en el repo Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, cuya arquitectura se describe con la etiqueta `bailing_hybrid`, indicando un diseño híbrido dentro de la familia Ling. La model card del bundle no documenta el número de capas, dimensión oculta, número de cabezas ni mecanismos de atención (lineal o completa), por lo que esos datos no están disponibles.

Tampoco se dispone de información sobre datos de entrenamiento (número de tokens, composición del corpus, fases de RLHF o DPO). La capa diferencial de este repositorio es la cuantización BFP4 realizada por Xylolabs (repositorio tensix-bfp-gptq) y la compilación de kernels TT-NN para Blackhole P150. El modo de razonamiento se controla mediante `chat_template_kwargs.enable_thinking`, desactivado por defecto.

## Capacidades

- Generación de texto en un servidor HTTP compatible con la API de OpenAI (single-request, `max_num_seqs = 1`).
- Tool calling / function calling: el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Flujos en streaming con soporte de listas y ocultación de stop strings.
- Modo de pensamiento opcional activable por petición mediante `enable_thinking`.
- Verificación rápida de herramientas con `tt-model check --tools`.
- Gestión del ciclo de vida mediante `tt-model pull`, `serve` y `stop`.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: servir Ling-3.0-tiny en un Blackhole P150 con una interfaz OpenAI, útil para entornos donde no se quiere depender de CUDA y se dispone de aceleradores Tensix.
- Asistentes de código con agentes: el soporte de tool calling con tipos preservados permite integrar el modelo en agentes que invocan herramientas externas mediante un endpoint OpenAI-compatible.
- Automatización de flujos internos con razonamiento opcional: activando `enable_thinking` solo en peticiones complejas se evita el coste del modo de pensamiento en tareas rutinarias.
- Prototipado y evaluación de modelos sobre silicio alternativo: el bundle permite medir el rendimiento de un transformer híbrido cuantizado a BFP4 en Blackhole sin montar un stack propio.
- Chat multi-turno con contexto moderado: los 4096 tokens de ventana son suficientes para conversaciones acotadas, aunque limitan documentos largos.
- Servicio de un único usuario concurrente: `max_num_seqs = 1` lo hace adecuado para estaciones de trabajo o demos, no para tráfico concurrente alto.
- Integración en pipelines de CI/CD: el arranque tras la compilación inicial de kernels es de unos 15 segundos en 4 núcleos de Ryzen 9 9950X, lo que facilita pruebas repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix para informes de precisión y mediciones de rendimiento.

Datos de desempeño del bundle: la primera ejecución de `serve` compila los kernels TT-NN (sin salida de progreso detallada); las siguientes arrancan en aproximadamente 15 segundos con 4 núcleos de Ryzen 9 9950X. No se indican tokens por segundo ni latencia por token.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 obligatorio; no hay soporte documentado para GPU convencionales en este bundle.
- Plataforma: Linux x86_64 con TT-KMD >= 2.11.
- Software: ttnn 0.83.0, tensix-runner (commit 9941a1df), tt-model-manager, SFPI 7.96.0 (instalado por install.sh en el venv del bundle).
- Tamaño de pesos: 15,80 GB en BFP4.
- Cabe en GPU de consumo: no aplica; el bundle está dirigido a Tenstorrent Blackhole.
- Opciones de despliegue: `tt-model serve` con servidor HTTP OpenAI-compatible, puerto configurable (ejemplo con 20000), `max_num_seqs = 1`, `max_model_len = 4096`.
- Caché: los kernels compilados se almacenan en `.tt-cache` del bundle, reduciendo el tiempo de arranque posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-tt-model (Xylolabs) | no disponible | 4096 | Blackhole P150 | MIT (pesos), Apache-2.0 (scripts) | Hugging Face, descargas 0 |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | GPU convencional | MIT | Hugging Face |
| Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix | no disponible | no disponible | Blackhole P150 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no es apto para producción con concurrencia.
- Solo se ejecuta en Tenstorrent Blackhole P150 con Linux x86_64 y TT-KMD >= 2.11; no hay ruta documentada para GPU.
- La primera ejecución compila kernels y puede tardar sin mostrar progreso detallado.
- Licencia: pesos bajo MIT del modelo base; scripts y manifiesto Apache-2.0. Revisar LICENSE-MODEL y las condiciones del modelo base antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación; el bundle tiene 0 descargas y 0 likes en Hugging Face, con actualización reciente (2026-12-29), por lo que su madurez en producción no está contrastada.
- El modo de razonamiento está desactivado por defecto; si se activa, el consumo de tokens y el coste de contexto aumentan.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/9941a1df401628eb7399368373cc5fa127e7bc3c
- Repositorio de cuantización BFP4: https://github.com/XylolabsInc/tensix-bfp-gptq
