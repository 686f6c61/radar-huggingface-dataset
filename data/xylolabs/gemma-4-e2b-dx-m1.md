# Xylolabs/Gemma-4-E2B-DX-M1

## Resumen

Gemma-4-E2B-DX-M1 es un paquete cuantizado en INT8 del modelo multimodal google/gemma-4-E2B-it, preparado por Xylolabs para ejecutarse sobre las NPU DEEPX DX-M1 mediante el runtime propietario dx-open-runtime (formato DXNN v9). El modelo original combina un decodificador de texto y codificadores de vision y audio; en este paquete, el decodificador de texto y los codificadores ubicados en `vision/`, `vision-shared/` y `audio/` se ejecutan en la NPU.

El paquete ocupa 10,9 GB en el repositorio y esta pensado para inferencia en el borde (edge) sobre aceleradores DX-M1 M.2 de bajo consumo. Es relevante porque permite desplegar un modelo multimodal de la familia Gemma 4 con capacidad de procesamiento de imagen, texto y audio sobre hardware NPU dedicado, sin GPU de gran formato, con un rendimiento medido de 14,40 tokens/s en decodificacion y 424,7 ms hasta el primer token.

El proyecto es una iniciativa comunitaria independiente, no afiliada a DEEPX Co., Ltd. La licencia declarada es Apache 2.0, heredada de google/gemma-4-E2B-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal (decodificador de texto + codificadores de vision y audio); paquete compilado como grafo DXNN v9 para NPU DX-M1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `--ctx 320`) |
| Tipos de cuantizacion | INT8 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | Grafos DXNN v9 (lib `dxrt`) y pack con `tokenizer.json`; no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete es una cuantizacion a INT8 del modelo base google/gemma-4-E2B-it, compilada en formato DXNN v9 para la NPU DEEPX DX-M1 y ejecutada mediante dx-open-runtime. La ejecucion se reparte entre el decodificador de texto y tres grupos de grafos precompilados: `vision/` (114 grafos, entrada 448x448), `vision-shared/` (66 grafos) y `audio/` (123 grafos). El pipeline declarado es image-text-to-text, con soporte adicional de audio mediante el token de empalme 258881 (vision usa `vision-shared/` y el token 258880).

No se dispone de datos sobre el entrenamiento del modelo base: composicion del dataset, numero de tokens, uso de RLHF o DPO, ni detalles arquitectonicos internos (tipo de atencion, mezcla de expertos, etc.). Las innovaciones documentadas corresponden al proceso de compilacion y despliegue: grafo de decodificacion de texto fusionado desde el 27 de diciembre de 2026 (paso de 78,40 a 69,46 ms por token) y un codificador de vision mas rapido en `vision-shared/` desde el 24 de diciembre de 2026.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Procesamiento de audio como modalidad de entrada, con codificador propio en `audio/`.
- Generacion autoregresiva con decodificacion greedy (modo usado en los benchmarks).
- Ejecucion integra del decodificador y los codificadores sobre NPU DX-M1, sin depender de GPU.
- No hay informacion disponible sobre tool calling, function calling, modo agente, razonamiento multi-paso, matematica o generacion de codigo en la documentacion proporcionada.

## Casos de uso

- Inferencia multimodal en el borde: el paquete ejecuta texto, imagen y audio sobre una NPU DX-M1 M.2, lo que permite asistentes con vision en dispositivos o equipos industriales sin GPU.
- Reconocimiento visual de documentos o etiquetas: el codificador `vision/` procesa imagenes de 448x448 con 251 ms en NPU (2,87 s de tiempo total) y coseno 0,997-0,998 frente a la referencia, adecuado para lectura de etiquetas, formularios o pantallas en linea.
- Asistentes de voz con transcripcion y respuesta: el codificador `audio/` consume 42-125 ms en NPU, lo que permite pipelines de audio en tiempo real combinados con el decodificador de texto.
- Preguntas y respuestas sobre imagenes y audio en entornos aislados: al no requerir GPU y residir en 2,69 GiB de memoria residente de la DX-M1 con S16, encaja en despliegues con restricciones de espacio y consumo.
- Prototipado e investigacion sobre NPU dedicada: el repositorio incluye un script de instalacion de dx-open-runtime v0.7.4 y un flujo de ejemplo reproducible con descarga desde Hugging Face.
- Evaluacion de calidad de cuantizacion: los datos de simulado KL frente a FP32 (0,03384 en WikiText-2 y 0,02126 en chat) permiten decidir si la perdida de precision es aceptable frente a la linea base BF16 (ambas obtienen 30/33 en la prueba de 33 respuestas greedy).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 con S16 | 2,69 GiB |
| Tiempo hasta el primer token | 424,7 ms (antes 428,6 ms) |
| Velocidad de decodificacion | 14,40 tok/s (69,46 ms/tok), antes 12,76 tok/s (78,40 ms/tok) |
| Simulador KL frente a FP32, WikiText-2 / chat | 0,03384 / 0,02126 (antes 0,07891 / 0,03921) |
| KL WikiText-2 / top-1 frente a FP32 (4.088 filas, tarjeta anterior) | 0,07926 / 89,41 % |
| KL chat / top-1 frente a FP32 (270 filas, tarjeta anterior) | 0,03073 / 93,33 % |
| Prueba de 33 respuestas greedy | 30/33 (BF16: 30/33) |
| `vision/` (448x448, 114 grafos, runtime v0.5.0) | 251 ms NPU / 2,87 s wall (cos 0,997-0,998) |
| `vision-shared/` (66 grafos, runtime v0.6.0) | 185 ms NPU / 1,59 s wall (cos 0,997-0,998) |
| `audio/` (123 grafos) | 42-125 ms NPU / 164-474 ms wall (cos 0,977-0,992) |

Medido el 26 de diciembre de 2026 en una DX-M1 M.2 con una version de dx-open-runtime ligeramente anterior a v0.7.2. Medianas de dos ejecuciones por pack, 128 tokens de entrada y 128 tokens greedy de salida. DEEPX declara 15,40 tok/s en PC. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (la version M.2 es la usada en los benchmarks), con 2,69 GiB de memoria residente medidos con S16.
- Software: Ubuntu 26.04 x86-64 con dxm1-open, instrucciones AVX2/FMA, curl, dx-open-runtime v0.7.4 y uv.
- No se indican GPU recomendadas ni VRAM: el paquete no se ejecuta con vLLM, llama.cpp, Ollama ni TGI, sino con el runtime propietario dx-open-runtime (`dx_open_vlm`).
- La descarga ocupa 10,9 GB en disco.
- Rendimiento medido: 424,7 ms hasta el primer token y 14,40 tok/s en decodificacion, con 6 hilos de CPU (`--threads 6`) y ventana de 320 tokens en el ejemplo de la model card.
- Latencia de codificadores: vision 251 ms en NPU (2,87 s wall), vision-shared 185 ms (1,59 s wall), audio 42-125 ms (164-474 ms wall).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-DX-M1 | no disponible | no disponible | Apache 2.0 | DXNN v9 INT8 (dxrt) | Hugging Face, ejecucion solo en DX-M1 |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Apache 2.0 | pesos originales del modelo | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros fabricantes de NPU ni de variantes de la familia Gemma 4 cuantizadas para otras plataformas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ejecuta con el runtime dx-open-runtime sobre NPU DX-M1; no hay pesos en BF16/FP16 ni GGUF que permitan ejecutar el modelo en GPU o CPU con herramientas estandar.
- Los benchmarks no son enteramente actuales: se midieron con una build de dx-open-runtime ligeramente anterior a v0.7.2 y la model card recomienda volver a descargar en una carpeta vacia si la copia local es anterior al 2026-12-27.
- La cuantizacion a INT8 introduce desviacion frente a FP32: KL de 0,03384 en WikiText-2 y 0,02126 en chat, con top-1 de 89,41 % y 93,33 % respectivamente en medidas de la tarjeta anterior.
- La prueba de 33 respuestas greedy obtiene 30/33, lo que indica fallos de exactitud puntuales frente a la referencia BF16 (tambien 30/33).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la validacion comunitaria es escasa.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- La model card enlaza `license_link` a la licencia de Gemma 4 de Google mientras declara Apache 2.0; conviene revisar los terminos de uso del modelo base antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especificos de esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Gemma-4-E2B-DX-M1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-deepx/
- Repositorio dx-open-runtime (v0.7.4): https://github.com/XylolabsInc/dx-open-runtime
- Referencia del runtime (seccion Gemma 4 vision): https://github.com/XylolabsInc/dx-open-runtime/blob/v0.7.4/docs/runtime-reference.md#gemma-4-vision
- Script de instalacion: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
- Licencia Gemma 4 referenciada: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
