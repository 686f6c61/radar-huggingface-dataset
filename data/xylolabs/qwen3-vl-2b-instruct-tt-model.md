# Xylolabs/Qwen3-VL-2B-Instruct-tt-model

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-tt-model es un paquete de pesos cuantizados a bfp8 derivados de Qwen/Qwen3-VL-2B-Instruct, preparado por Xylolabs para su despliegue sobre una única chip Tenstorrent Blackhole. El objetivo del repositorio no es proponer un modelo nuevo, sino distribuir una exportación empaquetada del checkpoint oficial en un formato consumible por el stack TT-NN y por la herramienta tt-model-manager, de modo que se pueda servir un chat de texto en aceleradores Tenstorrent sin reconvertir los pesos.

Se trata, por tanto, de una variante de infraestructura más que de un ajuste de dominio: el modelo subyacente conserva la arquitectura multimodal de la familia Qwen3-VL en su versión de 2.000 millones de parámetros, pero este checkpoint concreto, según la model card, acepta únicamente prompts de texto a través del endpoint de chat compatible con OpenAI. El pipeline declarado en el repositorio es text-generation.

Su relevancia es acotada pero clara: permite evaluar Qwen3-VL-2B-Instruct sobre hardware Blackhole (P150, QuietBox 2) con una sola orden (`tt-model serve`) y con las versiones de TT-NN 0.83.0 y SFPI 7.96.0 fijadas por el instalador, lo que reduce la fricción para equipos que trabajan con aceleradores Tenstorrent. El repositorio es de una comunidad independiente, no afiliada a Tenstorrent Inc., y en el momento de la consulta no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3-VL (heredada del modelo base; no se detalla en la model card del bundle) |
| Parametros totales | 2B segun el nombre del modelo base; cifra exacta no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfp8 (formato Tensix packeado, exportacion `bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (tanto el codigo del bundle como los pesos) |
| Formato de pesos | Pesos empaquetados bfp8 para Tensix/Blackhole, gestionados por tt-model-manager (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; únicamente indica que los pesos proceden de la exportacion `bfp8-packed/` del repositorio Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix, en el commit `0fde0af240a9`. No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO u otras) de Qwen/Qwen3-VL-2B-Instruct.

La innovación técnica relevante de este repositorio es la propia cuantización y empaquetado: los tensores se exportan en bfp8, un formato de bloque de punto flotante nativo de los núcleos Tensix, y se sirven con `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`). El despliegue requiere Linux x86-64, una chip Blackhole y las versiones TT-NN 0.83.0 y SFPI 7.96.0. No se documentan técnicas como decodificación especulativa ni attention linear.

## Capacidades

- Generacion de texto conversacional: la model card indica que el endpoint acepta prompts de texto para este checkpoint y que debe usarse la plantilla de chat del modelo.
- Endpoint de chat compatible con OpenAI, expuesto por `tt-model serve` en el puerto indicado (20000 en el ejemplo).
- Verificacion rapida mediante `tt-model check --no-tools "What is 17 * 24?"`, lo que sugiere que la comprobacion se ejecuta sin herramientas externas.
- Razonamiento aritmetico basico y respuesta a preguntas, segun el ejemplo de prompt de la model card.
- Capacidades de vision y de tool calling: no documentadas para este checkpoint. La model card advierte explicitamente que el endpoint acepta prompts de texto, y la etiqueta `--no-tools` apunta a que el flujo de herramientas no esta habilitado en la comprobacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio figura como no disponible).

## Casos de uso

- Servicio de chat de texto sobre hardware Tenstorrent: el modelo se despliega con `tt-model pull --with-weights` y `tt-model serve`, lo que permite exponer un endpoint de chat compatible con OpenAI sobre una sola chip Blackhole sin escribir kernels propios.
- Punto de entrada para desarrolladores que portan aplicaciones a TT-NN: el bundle sirve como referencia funcional de extremo a extremo (descarga, servicio y comprobacion) para validar la cadena de herramientas tt-model-manager antes de migrar modelos mayores.
- Asistente conversacional de bajo coste en entornos QuietBox 2: al tratarse de un modelo de 2B en bfp8, cabe en un unico acelerador P150, lo que lo hace adecuado para prototipos de atención al usuario en los que el despliegue local y la ausencia de GPU convencionales son el criterio principal.
- Generacion de respuestas a preguntas y operaciones aritmeticas basicas en pipelines internos de prueba, tal como ilustra el ejemplo `What is 17 * 24?` de la model card.
- Base para experimentos de cuantizacion bfp8: el repositorio referencia la exportacion original del checkpoint convertido, de modo que se puede comparar el comportamiento del modelo servido en Blackhole frente a la variante sin empaquetar.
- Integracion en herramientas de catalogos de modelos Tenstorrent: las etiquetas `tt-model-cache`, `tt-model-catalog` y `tt-model-manager` indican que el paquete esta pensado para ser consumido por la gestión de modelos del ecosistema, lo que facilita su inclusión en entornos reproducibles de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput para esta exportacion en Blackhole.

## Requisitos de hardware

- Hardware objetivo: una chip Tenstorrent Blackhole. La model card menciona las etiquetas `p150` y `quietbox2` como plataformas de destino.
- Sistema operativo: Linux x86-64.
- Dependencias de software: TT-NN 0.83.0 y SFPI 7.96.0, instaladas por `install.sh`.
- VRAM: no disponible; el despliegue se realiza sobre memoria del acelerador Blackhole, no sobre GPU convencional, y la model card no publica el consumo de memoria del checkpoint bfp8.
- GPU recomendadas: no aplica; no se documenta soporte para CUDA, llama.cpp, vLLM, TGI ni Ollama.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`) junto con tensix-runner y tensix-kernels.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-tt-model | 2B (según modelo base) | no disponible | bfp8 empaquetado para Blackhole via tt-model-manager | Apache-2.0 | Publicado en HF, 0 descargas y 0 likes en la consulta |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible en la informacion proporcionada | Pesos originales del modelo base, para GPU/CPU convencionales | no disponible en esta ficha | Referenciado como base por este repositorio |
| Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix | 2B | no disponible | Exportacion `bfp8-packed/` de origen, en la rama `0fde0af240a9` | no disponible en la informacion proporcionada | Referenciado por la model card como fuente de los pesos |

El diferencial frente a los dos anteriores es el empaquetado y la cadena de servicio: este repositorio anade la integracion con tt-model-cache, tt-model-catalog y tt-model-manager. No se dispone de datos de rendimiento que permitan comparar la calidad de salida entre variantes.

## Limitaciones y advertencias

- Alcance de modalidad reducido: aunque el modelo base es multimodal (Qwen3-VL), la model card afirma explicitamente que el endpoint acepta prompts de texto para este checkpoint. No debe asumirse soporte de imagen.
- Tool calling no verificado: el ejemplo de comprobacion usa `--no-tools`, y no hay documentacion de function calling en este bundle.
- Restricciones de hardware: requiere Blackhole y Linux x86-64; no es ejecutable en GPU NVIDIA ni AMD con los formatos habituales (GGUF, safetensors) sin reconversion.
- Dependencias fijadas: el funcionamiento depende de commits concretos de tensix-runner y tensix-kernels y de las versiones TT-NN 0.83.0 y SFPI 7.96.0, lo que puede complicar la reproducibilidad a medio plazo.
- Ausencia de datos de calidad: no hay benchmarks publicados para esta exportacion, por lo que no se puede cuantificar la perdida de calidad introducida por la cuantizacion bfp8.
- Riesgo de alucinacion: no cuantificado; el modelo base es de 2B, tamano en el que habitualmente se acrecienta, pero no se aporta evidencia en la informacion disponible.
- Sesgos e idiomas: no disponible; el campo de idiomas del repositorio esta vacio y no se documenta cobertura linguistica.
- Licencia: Apache-2.0 tanto para el codigo del bundle como para los pesos, segun la model card, lo que permite uso comercial; conviene verificar los terminos del modelo base si se distribuye en produccion.
- Estado del proyecto: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-20 y actualizado el 2026-12-22; proyecto de comunidad independiente, no afiliado a Tenstorrent Inc., con las marcas Tenstorrent, Tensix, Blackhole y Wormhole registradas por dicha empresa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Exportacion de origen: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix/tree/0fde0af240a9bf866843cec6c6e83bb202f5aa2f/bfp8-packed
- Cadena de herramientas: https://github.com/tenstorrent/tt-model-manager
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Organizacion XylolabsInc: https://github.com/XylolabsInc
