# Xylolabs/Qwen3-VL-2B-Instruct-tt-model

## Resumen

Qwen3-VL-2B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que empaqueta los pesos del modelo multimodal Qwen/Qwen3-VL-2B-Instruct en formato bfp8 para ejecutarse sobre un chip Tenstorrent Blackhole (arquitectura Tensix). No es un modelo entrenado desde cero, sino un export listo para servir del checkpoint base de Qwen, orientado a inferencia de chat de texto en hardware acelerador no-GPU.

El paquete resuelve un problema de integracion: permite levantar el modelo en un Blackhole mediante el gestor `tt-model-manager` y exponer un endpoint compatible con la API de chat de OpenAI en el puerto 20000, con un flujo de dos comandos (`tt-model pull` y `tt-model serve`). El runtime se apoya en `tensix-runner` y `tensix-kernels`, y el instalador fija TT-NN 0.83.0 y SFPI 7.96.0 sobre Linux x86-64.

Es relevante ahora porque demuestra la portabilidad de modelos Qwen3-VL a aceleradores Tenstorrent fuera del ecosistema NVIDIA, con cuantizacion bfp8 especifica de Tensix. Aunque el modelo base es vision-language, este checkpoint se publica con `pipeline_tag: text-generation` y la model card indica explicitamente que el endpoint acepta prompts de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | no disponible (la nomenclatura del base model indica 2B, sin confirmacion en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (formato Tensix Blackhole, export `bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | bfp8-packed (export especifico para Tenstorrent Blackhole; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. El checkpoint deriva de Qwen/Qwen3-VL-2B-Instruct, por lo que hereda la arquitectura del modelo base, pero la model card de este paquete no detalla capas, atencion, ni mecanismos de vision. Lo que si se documenta es el pipeline de conversion: los pesos provienen del export `bfp8-packed/` del repositorio Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix en el commit `0fde0af240a9`, y se ejecutan sobre un chip Blackhole con el stack TT-NN 0.83.0 y SFPI 7.96.0.

No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base en esta ficha. La innovacion relevante de este paquete es de despliegue: empaquetado bfp8 para Tensix, integracion con `tt-model-manager`, `tt-model-cache` y `tt-model-catalog`, y un launcher basado en `tensix-runner` y `tensix-kernels`.

## Capacidades

- Generacion de texto y chat mediante plantilla de chat del modelo base, expuesta en un endpoint compatible con OpenAI.
- El modelo base Qwen3-VL-2B-Instruct es vision-language, pero este checkpoint se publica como `text-generation` y la model card indica que el endpoint acepta prompts de texto; no se confirma soporte de imagen en este paquete.
- Razonamiento y matematicas basicas: la model card incluye un ejemplo de verificacion con la pregunta "What is 17 * 24?".
- Soporte de tool calling: el comando de verificacion usa la bandera `--no-tools`, lo que implica que el runtime contempla herramientas, aunque no se detalla el mecanismo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible para este checkpoint.

## Casos de uso

- Chat de texto autoalojado en hardware Tenstorrent: desplegar el modelo con `tt-model serve` en un Blackhole para servir conversaciones via API OpenAI, evitando dependencia de GPU NVIDIA en entornos con aceleradores Tensix.
- Pruebas de portabilidad de modelos Qwen3-VL a Blackhole: usar este paquete como referencia para validar el stack TT-NN 0.83.0 y SFPI 7.96.0 antes de portar modelos de mayor tamano.
- Integracion en pipelines internos de generacion de texto: el endpoint compatible con OpenAI permite sustituir clientes existentes sin reescribir codigo de aplicacion.
- Evaluacion de cuantizacion bfp8: comparar la calidad de salida del export bfp8-packed frente al checkpoint original en tareas de chat y aritmetica sencilla.
- Prototipado de asistentes conversacionales en entornos de laboratorio: el flujo de dos comandos (`pull` y `serve`) reduce el tiempo de puesta en marcha para experimentos.
- Verificacion automatizada de despliegues: el comando `tt-model check --no-tools` sirve como smoke test en scripts de CI para confirmar que el modelo responde correctamente tras la instalacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (tags `blackhole`, `p150`, `quietbox2`).
- Sistema operativo: Linux x86-64.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh` del gestor `tt-model-manager`.
- VRAM: no aplica en el sentido convencional; la inferencia se ejecuta sobre memoria del chip Blackhole, cuyo tamano no se detalla en la informacion proporcionada.
- GPU consumer: no aplica; este paquete no esta pensado para GPU NVIDIA o AMD.
- Despliegue: `tt-model pull Xylolabs/Qwen3-VL-2B-Instruct-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3-VL-2B-Instruct-tt-model --port 20000`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-tt-model | no disponible (base 2B) | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct | no disponible (2B por nomenclatura) | no disponible | GPU convencional | no disponible en esta ficha | Hugging Face (modelo base) |
| Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix | no disponible en esta ficha | Hugging Face (origen del export bfp8) |

La comparativa se limita a los tres artefactos relacionados citados en la informacion; no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El paquete esta ligado a hardware Tenstorrent Blackhole; no es portable a GPU ni a CPU sin reconversion.
- La model card indica que el endpoint acepta prompts de texto, por lo que las capacidades de vision del modelo base Qwen3-VL no estan confirmadas en este checkpoint.
- No se documentan idiomas soportados ni longitud de contexto; no asumir valores del modelo base sin verificacion.
- Riesgo de alucinacion inherente a modelos de 2B; no se han publicado evaluaciones de calidad para este export.
- La licencia Apache-2.0 cubre codigo del bundle y pesos, pero conviene revisar las condiciones del modelo base Qwen3-VL-2B-Instruct antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto reciente o poco validado por la comunidad.
- Dependencia de versiones concretas (TT-NN 0.83.0, SFPI 7.96.0) y de commits especificos de `tensix-runner` y `tensix-kernels`; cambios de version pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de origen del export bfp8: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix/tree/0fde0af240a9bf866843cec6c6e83bb202f5aa2f/bfp8-packed
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
