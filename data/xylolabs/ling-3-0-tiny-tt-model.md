# Xylolabs/Ling-3.0-tiny-tt-model

## Resumen

Ling-3.0-tiny-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje inclusionAI/Ling-3.0-tiny sobre aceleradores Tenstorrent Blackhole P150 (un chip Blackhole), mediante el runtime tensix-runner y un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero, sino un bundle de inferencia con pesos cuantizados en formato bfp4 (bloque de punto flotante de 4 bits) que ocupa 15,80 GB y se sirve a traves de la herramienta tt-model de Tenstorrent.

El modelo base, Ling-3.0-tiny, pertenece a la familia Ling de inclusionAI y emplea una arquitectura hibrida identificada en las etiquetas como bailing_hybrid. El paquete esta pensado para desarrolladores que quieren evaluar modelos open source sobre hardware no-GPU (ASIC de Tenstorrent) con una interfaz estandar, y es relevante ahora porque demuestra la portabilidad de modelos transformer hacia aceleradores alternativos con cuantizacion agresiva a 4 bits.

La ficha se centra en lo que la informacion disponible documenta: el procedimiento de despliegue, los requisitos de hardware y las limitaciones del servidor. Los datos de arquitectura interna, entrenamiento y benchmarks del modelo base no estan incluidos en la model card de este repositorio y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida, etiquetada como bailing_hybrid (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos del modelo base); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp4 (directorio bfp4/ del repositorio de pesos, 15,80 GB) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, una variante pequena de la familia Ling de inclusionAI. La etiqueta bailing_hybrid sugiere una arquitectura transformer hibrida, pero la model card de este repositorio no detalla la composicion de capas, el mecanismo de atencion ni el numero de parametros. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El valor tecnico anadido de este repositorio es el pipeline de cuantizacion y compilacion: los pesos se convierten a bfp4 y se compilan kernels TT-NN para el chip Blackhole P150. El runtime tensix-runner expone el modelo mediante un servidor HTTP compatible con OpenAI. La primera ejecucion compila los kernels (aproximadamente 19 minutos en 4 nucleos de un Ryzen 9 9950X), y las posteriores reutilizan la cache .tt-cache con un arranque de unos 15 segundos.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas no documentados en la card).
- Servidor HTTP compatible con la API de OpenAI para integracion con clientes existentes.
- Soporte de tool calling verificado mediante el comando `tt-model check --tools`.
- Ejecucion en un unico chip Blackhole P150 con una sola peticion simultanea.
- Contexto maximo de 4096 tokens por peticion.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Evaluacion de hardware Tenstorrent: el bundle permite medir latencia y throughput de un LLM sobre Blackhole P150 sin escribir codigo de bajo nivel, usando `tt-model serve` y clientes OpenAI.
- Prototipado de asistentes conversacionales ligeros: con 4096 tokens de contexto y una peticion simultanea, es adecuado para demos internas de chat de un solo usuario.
- Pruebas de integracion de tool calling: el comando `tt-model check --tools` y la API compatible con OpenAI permiten validar flujos de function calling en pipelines de agentes sencillos.
- Banco de pruebas de cuantizacion bfp4: comparar la calidad de salida del modelo cuantizado a 4 bits frente al modelo base en tareas de generacion de texto.
- Despliegue en entornos sin GPU: sustituir una GPU NVIDIA por un chip Blackhole en laboratorios o entornos de investigacion con requisitos de consumo o suministro distintos.
- Validacion de portabilidad de modelos: comprobar si un modelo de la familia Ling se comporta de forma aceptable fuera de CUDA antes de comprometerse con una migracion de infraestructura.
- Generacion de texto por lotes pequenos en local: tareas de resumen o reescritura de documentos cortos (menos de 4096 tokens) en un servidor Linux x86_64 dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las mediciones de rendimiento y precision publicadas en el repositorio de pesos Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 (obligatorio; no hay soporte documentado para GPU).
- Memoria: los pesos bfp4 ocupan 15,80 GB; se necesita capacidad suficiente en el chip y en el host para cargarlos.
- Sistema operativo: Linux x86_64.
- Software: TT-KMD >= 2.11, ttnn == 0.83.0, tensix-runner (commit 9321318d563400d3d7c6b881439fbe96f6af324d) y tt-model (tt-model-manager de Tenstorrent).
- Compilacion: SFPI 7.96.0 se aprovisiona automaticamente en el venv del bundle mediante install.sh.
- Tiempo de arranque: aproximadamente 19 minutos la primera vez (18 de ellos compilando kernels TT-NN) en 4 nucleos de Ryzen 9 9950X; unos 15 segundos en arranques posteriores gracias a .tt-cache.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`. El servidor es compatible con OpenAI.
- Concurrencia: max_num_seqs = 1, es decir, una sola peticion en vuelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-tt-model | No disponible | 4096 | Blackhole P150 (Tenstorrent) | MIT (pesos) / Apache-2.0 (bundle) | Hugging Face, 0 descargas |
| inclusionAI/Ling-3.0-tiny | No disponible | No disponible | GPU convencional | MIT | Hugging Face (modelo base) |
| Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix | No disponible | No disponible | Blackhole P150 | No disponible | Hugging Face (repositorio de pesos) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El servidor HTTP solo admite una peticion simultanea (max_num_seqs = 1) y un contexto maximo de 4096 tokens; no es adecuado para cargas de produccion concurrentes.
- La primera ejecucion tarda aproximadamente 19 minutos por la compilacion de kernels TT-NN, con poca salida por consola durante el proceso.
- Dependencia estricta de hardware Tenstorrent Blackhole P150 y de versiones concretas de software (TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0); no hay soporte documentado para GPU.
- La cuantizacion bfp4 a 4 bits puede degradar la calidad respecto al modelo base; no se publican metricas de precision en la informacion disponible.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La licencia MIT de los pesos permite uso comercial, pero los scripts del bundle estan bajo Apache-2.0 y deben conservarse los avisos de licencia (LICENSE, NOTICE).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/9321318d563400d3d7c6b881439fbe96f6af324d
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
