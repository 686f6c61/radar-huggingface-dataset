# Xylolabs/Qwen3-VL-2B-Instruct-tt-model

## Resumen
`Xylolabs/Qwen3-VL-2B-Instruct-tt-model` es un bundle de despliegue preparado por Xylolabs para servir el modelo de texto `Qwen/Qwen3-VL-2B-Instruct` sobre un chip Blackhole de Tenstorrent. No se trata de un modelo entrenado desde cero, sino de una exportacion de pesos en formato BFP8 empaquetado (`bfp8-packed/`) y del codigo de arranque necesario para ejecutarlo con `tt-model-manager` en Linux x86-64.

El modelo base, Qwen3-VL-2B-Instruct, es un modelo de 2.000 millones de parametros de la familia Qwen3-VL, orientado a generacion de texto e instrucciones. El empaquetado de Xylolabs esta optimizado para inferencia de chat de texto sobre un unico chip Blackhole, con cuantizacion BFP8 y un servidor compatible con el endpoint de chat estilo OpenAI. Por el momento, la model card indica que este checkpoint acepta avisos de texto.

Su relevancia es practica: permite probar modelos Qwen3-VL sobre aceleradores Tenstorrent sin pasar por CUDA ni por GPUs convencionales. Las descargas y los likes son 0 y la ficha no incluye resultados de benchmarks propios, por lo que la evaluacion debe apoyarse en el modelo base y en pruebas locales con `tt-model check`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-VL-2B-Instruct); exportacion BFP8 empaquetada para Tenstorrent Blackhole |
| Parametros totales | 2.000 millones (según el nombre y el modelo base; no se detalla en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 empaquetado (`bfp8-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Exportacion `bfp8-packed/` para el runtime de Tenstorrent (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
El checkpoint es una exportacion de los pesos del modelo base `Qwen/Qwen3-VL-2B-Instruct` en BFP8 empaquetado. El bundle incorpora el codigo de servicio de Xylolabs (`tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh`) que ejecuta la inferencia sobre un chip Blackhole usando TT-NN 0.83.0 y SFPI 7.96.0.

No se documentan en la informacion disponible datos de entrenamiento, numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de inferencia como decodificacion especulativa. El proceso de cuantizacion BFP8 se ha realizado mediante la herramienta `tensix-bfp-gptq` de Xylolabs, pero no se detallan calibracion ni perdida de calidad asociada.

## Capacidades
- Generacion de texto en modo chat mediante plantilla de chat del modelo y endpoint compatible con OpenAI.
- Razonamiento y respuesta a instrucciones (herencia de Qwen3-VL-2B-Instruct).
- Preguntas aritmeticas simples verificables con `tt-model check --no-tools` (por ejemplo, "What is 17 * 24?").
- Soporte de tool calling basico: la opcion `--no-tools` implica que el runtime puede pasar etiquetas de herramientas y el changelog indica que estas etiquetas se conservan en las respuestas.
- Capacidades multilingues: no disponibles en la ficha.
- Capacidades de vision: el modelo base es VL, pero la model card indica explicitamente que este checkpoint acepta avisos de texto; no se documenta soporte de imagen.

## Casos de uso
- Pruebas de modelos Qwen3-VL sin GPU CUDA: permite validar prompts y plantillas de chat sobre un Blackhole en lugar de una GPU NVIDIA, util si ya se dispone de hardware Tenstorrent en el banco de pruebas.
- Prototipos de asistentes conversacionales de baja latencia: un modelo de 2B en BFP8 sobre chip dedicado encaja en entornos de borde con presupuesto de memoria y consumo reducido.
- Integraciones con SDKs compatibles con OpenAI: al exponer un endpoint de chat, se puede conectar con clientes existentes (`curl`, librerias OpenAI, LangChain) cambiando solamente la URL base.
- Automatizacion de tareas de calculo sencillo: consultas aritmeticas y respuestas cortas en pipelines internos de verificacion de prompts.
- Evaluacion comparativa de cuantizacion BFP8: comparar las respuestas del bundle frente al modelo base original para medir deriva de calidad.
- Aprendizaje y docencia en inferencia heterogenea: ejemplo completo de flujo `pull`, `serve` y `check` con `tt-model-manager` en Linux x86-64.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Chip Tenstorrent Blackhole obligatorio (un unico chip sirve para este checkpoint).
- Entorno x86-64 Linux con `tt-model-manager` instalado; `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- Memoria del chip: no se documenta el uso de VRAM/DRAM del Blackhole; con 2B en BFP8 se estima una huella cercana a 2 GB de pesos, aunque no esta confirmado en la ficha.
- GPU NVIDIA o consumidor: no aplica; este bundle no esta pensado para CUDA.
- Despliegue: `tt-model pull` y `tt-model serve --port 20000`; el servidor usa `tensix-runner` y `tensix-kernels`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Estado en la informacion |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-tt-model | 2B | No disponible | Apache-2.0 | Blackhole (Tenstorrent) | Bundle BFP8 con 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible | Apache-2.0 | GPU convencional | Modelo base oficial |
| Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix | 2B | No disponible | Apache-2.0 | Tenstorrent | Exportacion fuente de los pesos |
| Otros modelos 2B de la familia Qwen | 2B | No disponible | Apache-2.0 | GPU convencional | No disponible |

## Limitaciones y advertencias
- Inferencia limitada a texto en este checkpoint, pese a que el modelo base sea multimodal.
- Sin benchmarks publicados para el bundle; no hay garantias de que la cuantizacion BFP8 mantenga la calidad del modelo original.
- Requiere hardware Tenstorrent Blackhole y Linux x86-64; no es desplegable sobre GPUs convencionales.
- No se documentan idiomas cubiertos, aunque el modelo base suele estar orientado al ingles y chino; la ficha no lo confirma.
- Riesgo de alucinacion propio de un modelo de 2B: no se recomienda para tareas de alta precision sin verificacion externa.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base original de Qwen.
- El changelog indica correcciones recientes de errores en peticiones; conviene volver a descargar el bundle para obtener los ultimos arreglos.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Exportacion fuente de pesos: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix/tree/0fde0af240a9bf866843cec6c6e83bb202f5aa2f/bfp8-packed
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Gestor de modelos: https://github.com/tenstorrent/tt-model-manager
