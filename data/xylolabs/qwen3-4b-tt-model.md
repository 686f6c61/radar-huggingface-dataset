# Xylolabs/Qwen3-4B-tt-model

## Resumen

Qwen3-4B-tt-model es un paquete de despliegue listo para usar que adapta el modelo Qwen3-4B de Alibaba Qwen a hardware de acelerador Tenstorrent Blackhole. Lo publica Xylolabs, un proyecto comunitario independiente al margen de Tenstorrent Inc., y combina un checkpoint cuantizado en formato bfp8 (bloque de coma flotante de 8 bits) con el runtime tt-model-manager para ejecutar inferencia de texto directamente en la P150 y en el QuietBox2.

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parametros de la familia Qwen3, con ventana de contexto y modos de razonamiento propios de esa generacion. La aportacion de este repositorio no es un reentrenamiento de pesos, sino una ruta de despliegue especifica para chip Tenstorrent; la ficha sirve para evaluar tanto la capacidad del modelo base como la viabilidad del bundle en un entorno de produccion concreto.

Es relevante ahora porque demuestra un patron de publicacion que combina cuantizacion especifica para aceleradores alternativos a GPU (bfp8), catalogos de modelos y servidores con API compatible con OpenAI (`/v1/chat/completions`). Hoy el repositorio no registra descargas ni valoraciones, y la informacion publica se limita a la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfp8 (bloque de coma flotante de 8 bits), empaquetado en `bfp8-packed/` |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | checkpoint bfp8-packed especifico para Tenstorrent, gestionado por tt-model-manager |

## Arquitectura y entrenamiento

El bundle reutiliza el checkpoint `bfp8-packed/` del repositorio Xylolabs/Qwen3-4B-Tenstorrent-Tensix, en el commit `021c5b8b3578`, y lo sirve mediante tensix-runner y tensix-kernels, cuyos commits quedan fijados en `install.sh`. La instalacion prepara TT-NN 0.83.0 y SFPI 7.96.0 sobre x86-64 Linux con un chip Blackhole. No hay informacion publicada sobre el proceso de entrenamiento de Qwen3-4B en esta ficha, pero se trata de un transformer denso con las innovaciones propias de la familia Qwen3, incluidas las etiquetas think para el modo de razonamiento.

La cuantizacion bfp8 es la innovacion tecnica distintiva del repositorio: reduce los pesos a un formato de bloque de coma flotante de 8 bits pensado para la arquitectura Tensix, con el objetivo de encajar el modelo en la memoria del chip. El servidor procesa una generacion cada vez y reutiliza una cache de kernels en disco entre lanzamientos, lo que reduce el coste de arranque en despliegues repetidos.

## Capacidades

- Generacion de texto autoregresiva mediante el pipeline `text-generation`.
- Razonamiento y resolucion de problemas matematicos sencillos, verificable con el comando de ejemplo `tt-model check --no-tools "What is 17 * 24?"`.
- API de chat compatible con OpenAI en `/v1/chat/completions`, con soporte de mensajes de sistema y de usuario.
- Modo de razonamiento heredado de Qwen3, con etiquetas think en el modelo base.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad en la informacion disponible.
- El servidor atiende una generacion simultanea, sin batching concurrente documentado.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un modelo de 4.000 millones de parametros en un Blackhole P150 sin GPU, usando tt-model pull y tt-model serve como flujo de arranque en dos comandos.
- Prototipado de aplicaciones de chat: el endpoint `/v1/chat/completions` permite conectar clientes existentes compatibles con OpenAI sin cambiar el codigo de aplicacion.
- Evaluacion comparativa de aceleradores: el bundle sirve como carga de referencia para medir latencia y throughput de un chip Blackhole frente a cuantizaciones GGUF en GPU.
- Investigacion sobre cuantizacion bfp8: el checkpoint `bfp8-packed/` y su cadena de kernels permiten estudiar la perdida de calidad de un formato de coma flotante por bloques frente a int8 o fp16.
- Entornos con requisito de soberania de hardware: organizaciones que necesitan ejecutar modelos en silicio no NVIDIA y evitar dependencias de CUDA pueden usar esta ruta con licencia Apache-2.0.
- Demostraciones offline y pruebas de integracion: la cache de kernels en disco y el servidor local hacen viable un laboratorio aislado de red para validar pipelines de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole, con soporte explicito para P150 y QuietBox2 en las etiquetas del repositorio.
- Sistema operativo: x86-64 Linux.
- Software: TT-NN 0.83.0, SFPI 7.96.0 y tt-model-manager, instalados por `install.sh`.
- VRAM de GPU: no aplica; la memoria relevante es la del chip Blackhole, cuyo dato no se especifica en la informacion disponible.
- No se documenta una variante para GPU consumer (RTX 4090 u otras); el bundle esta atado al acelerador Tenstorrent.
- Opciones de despliegue: `tt-model serve Xylolabs/Qwen3-4B-tt-model --port 20000`, con un servidor de una sola generacion concurrente y cache de kernels persistente en disco.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Hardware objetivo | Licencia | Estado en la informacion |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-tt-model | 4.000 millones | bfp8-packed | Tenstorrent Blackhole | Apache-2.0 | 0 descargas, informacion minima |
| Qwen/Qwen3-4B | 4.000 millones | safetensors (modelo base) | GPU / CPU | Apache-2.0 | Modelo base declarado en la model card |
| Xylolabs/Qwen3-4B-Tenstorrent-Tensix | no disponible | bfp8-packed | Tenstorrent | no disponible | Origen del checkpoint `bfp8-packed/` |

La comparativa con alternativas de cuantizacion GGUF (familia llama.cpp) no esta disponible, ya que no hay datos de rendimiento publicados para ninguna de las variantes.

## Limitaciones y advertencias

- El repositorio no registra descargas ni valoraciones; no hay evidencia publica de uso en produccion.
- La model card advierte de que es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- El despliegue esta limitado a x86-64 Linux con chip Blackhole y a versiones muy concretas de TT-NN y SFPI, lo que restringe la portabilidad.
- El servidor procesa una generacion cada vez; no se documenta batching concurrente, lo que limita el throughput en escenarios multiusuario.
- No se publican datos de idiomas soportados, contexto efectivo, sesgos ni tasas de alucinacion en esta informacion.
- La licencia Apache-2.0 permite uso comercial, pero cualquier redistribucion debe conservar el aviso de licencia y las marcas de Tenstorrent siguen siendo propiedad de su titular.
- La cuantizacion bfp8 puede degradar la calidad frente a la precision completa; no se aportan mediciones que cuantifiquen esa perdida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint `bfp8-packed/`: https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix/tree/021c5b8b357854f29c16801de88cc08b7dcb3f25/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos graficos referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
