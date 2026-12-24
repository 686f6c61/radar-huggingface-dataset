# Xylolabs/Qwen3-VL-2B-DEEPX

## Resumen

Qwen3-VL-2B-DEEPX es una compilacion del decodificador de texto de Qwen/Qwen3-VL-2B-Instruct para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo entrenado desde cero: es el modelo base cuantizado y convertido a grafos ejecutables con el runtime propietario `dxrt`/`dxnn`, de modo que las capas densas se ejecutan en la NPU y el host se encarga de embeddings, normas, atencion, las 8 entradas mayores de `down` en 13 capas y el muestreo.

El objetivo es llevar un modelo de vision-lenguaje de 2.000 millones de parametros a hardware de borde con acelerador NPU (DX-M1 en formato M.2), con un presupuesto de pesos medio de 5,49 bits por parametro y grafos en 4, 6 y 8 bits mas grafos de prompt en INT8. El repositorio ocupa 3,9 GB y el paquete de grafos para la NPU 2,43 GiB repartidos en 116 grafos de decodificacion y 112 de prompt.

Es relevante ahora porque demuestra que un VLM de tamano compacto puede ejecutarse de forma nativa en una NPU de borde con calidad cercana a BF16 (30/33 en la comprobacion de respuestas, identico a BF16), a 22,6 tok/s de decodificacion y con un TTFT de 617 ms sobre PCIe 3.0 x4. La torre de vision se distribuye por separado en Xylolabs/Qwen3-VL-2B-Vision-DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del decodificador de Qwen3-VL-2B-Instruct, compilado a grafos para NPU DEEPX DX-M1 (runtime `dxrt`) |
| Parametros totales | Aproximadamente 2.000 millones (modelo base Qwen3-VL-2B); el repositorio incluye solo el decodificador de texto |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en la documentacion del modelo; el ejemplo de uso emplea `--ctx 1024` |
| Tipos de cuantizacion | Grafos con pesos en 4, 6 y 8 bits (media de 5,49 bits por peso) y grafos de prompt en INT8; el host opera en BF16 para atencion y laminas auxiliares |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | Grafos DXNN/DXRT con paquete `pack/` (tokenizer.json, prefill.txt, outliers_wt.bf16) y directorio `graphs/`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de un transformer decoder de aproximadamente 2.000 millones de parametros derivado de Qwen3-VL-2B-Instruct, la variante vision-lenguaje de la familia Qwen3. El proceso aplicado por Xylolabs es de compilacion y cuantizacion, no de entrenamiento: las matrices de proyeccion y las capas feed-forward se convierten en grafos DXNN con pesos en 4, 6 y 8 bits (5,49 bits por peso de media), mientras que el host ejecuta en BF16 las operaciones que la NPU no cubre: embeddings, normalizacion, atencion completa, el calculo de las 8 entradas mayores de la proyeccion `down` por token en las 13 capas sin grafo feed-forward fusionado (fichero `pack/outliers_wt.bf16`) y el muestreo.

No hay informacion disponible sobre los datos de entrenamiento originales (numero de tokens, composicion del corpus, uso de RLHF o DPO), ya que el modelo base no detalla esos datos en la documentacion suministrada. La innovacion tecnica del artefacto es la estrategia de descarga al host de las activaciones atipicas ("outliers") para evitar perdida de calidad con pesos de baja precision, junto con la ejecucion de los grafos de prompt (112) y de decodificacion (116) en la NPU con el runtime `dx-open-runtime` v0.5.0/v0.7.0 y el driver `dxm1-open`.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con muestreo ejecutado en el host.
- Razonamiento multilingue y generacion de codigo en linea con las capacidades de Qwen3-VL-2B-Instruct (no se enumeran limites en la model card).
- Capacidades de vision via la torre publicada aparte (Xylolabs/Qwen3-VL-2B-Vision-DEEPX), aunque este repositorio solo contiene el decodificador de texto.
- Ejecucion en NPU DX-M1 con prefilling en INT8 (`--prefill`, `pack/prefill.txt`) y decodificacion con grafos de 4, 6 y 8 bits.
- Modo de procesado "fast" con `--spin-us` para reducir latencia de sincronizacion, y paralelismo en host con `--threads`.
- No se documentan capacidades de tool calling, function calling, agentes, salida estructurada, audio ni modo de razonamiento especifico en la informacion disponible para esta exportacion.

## Casos de uso

- Inferencia de borde en dispositivos DEEPX DX-M1 (M.2 PCIe): el modelo permite ejecutar un VLM de 2.000 millones de parametros en una NPU de bajo consumo con 22,6 tok/s, util para asistentes en dispositivos autonomos.
- Asistentes visuales en local para revision de imagenes y descripciones: combinando este decodificador con la torre de vision DEEPX se pueden procesar fotografias en el propio dispositivo sin enviar datos a la nube.
- Procesamiento de documentos en borde: transcripcion de formularios, lectura de etiquetas o extraccion de textos desde capturas, aprovechando el prefill INT8 y el TTFT de 617 ms.
- Prototipado de aplicaciones de IA en hardware DEEPX: punto de partida para validar el flujo `dxrt`/`dx-open-runtime` antes de escalar a modelos mas grandes.
- Automatizacion industrial con interfaz conversacional: asistencia a operarios en planta con respuestas cortas y baja latencia, sin dependencia de red.
- Demo y evaluacion de calidad de cuantizacion: util para investigadores que quieran medir el impacto real de la cuantizacion 4/6/8 bits sobre calidad (KL 0,0332 en WikiText-2) frente a BF16.
- Despliegue en estaciones de trabajo con Ryzen y una DX-M1 como coprocesador: inferencia desacoplada de la GPU para tareas de texto en segundo plano.

## Benchmarks y rendimiento

Los resultados publicados por el autor son sobre DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X y `dxm1-open 3.2.2`, con un prompt de 128 tokens de WikiText-2 y 128 tokens de salida greedy (media de 6 ejecuciones).

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | 22,6 tok/s (44,18 ms/token) |
| TTFT (`dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 617 ms |
| Memoria de grafos en NPU | 2,43 GiB (116 grafos de decodificacion, 112 de prompt) |
| WikiText-2 KL / top-1 | 0,0332 / 90,2% |
| Chat KL / top-1 | 0,0325 / 97,3% |
| Comprobacion de respuestas | 30/33 (BF16: 30/33; 0 perdidas, 1 casi empate) |

La comparativa con llama.cpp `Q4_K_M` y las cifras publicadas de DEEPX se remite al fichero BENCHMARKS.md del repositorio, no incluido en la informacion suministrada. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware imprescindible: NPU DEEPX DX-M1 (modulo M.2, interfaz PCIe 3.0 x4) con firmware 2.8.1 y `dx-open-runtime` v0.5.0 o superior (v0.7.0 recomendado para el TTFT medido).
- Memoria de dispositivo: 2,43 GiB de grafos cargados en la NPU (116 de decodificacion + 112 de prompt); el paquete completo en disco ocupa 3,9 GB.
- CPU host: el ejemplo usa `--threads 6`; el benchmark se ejecuto con un Ryzen 5 9600X, donde el host ejecuta atencion, normas y outliers.
- GPU tradicional: no aplica; el modelo esta compilado para DX-M1, no para CUDA ni ROCm. No hay soporte anunciado para llama.cpp, vLLM, TGI ni Ollama con estos pesos.
- Opciones de despliegue: `dx_open_vlm` de `dx-open-runtime` (Rust, compilado con `cargo build --release`), driver `dxm1-open`, y tokenizacion con la libreria `tokenizers<1` de Hugging Face.
- Latencia y throughput medidos: 44,18 ms/token y TTFT de 617 ms en la configuracion de referencia. No se proporcionan datos para otros tamanos de contexto ni para lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-VL-2B-DEEPX | ~2.000 M (solo decodificador de texto) | No disponible (ejemplo con `--ctx 1024`) | NPU DEEPX DX-M1 + host | Apache 2.0 | Grafos DXNN/DXRT |
| Qwen/Qwen3-VL-2B-Instruct | ~2.000 M | No disponible en la informacion | GPU convencional | Apache 2.0 | Safetensors |
| Xylolabs/Qwen3-VL-2B-Vision-DEEPX | Torre de vision de Qwen3-VL-2B | No aplica | NPU DEEPX DX-M1 | Apache 2.0 | Grafos DXNN/DXRT |

Comparativa con llama.cpp `Q4_K_M` y con las cifras publicadas por DEEPX pendiente de consultar en BENCHMARKS.md, no disponible en la informacion suministrada.

## Limitaciones y advertencias

- El repositorio contiene unicamente el decodificador de texto: sin la torre de vision (Qwen3-VL-2B-Vision-DEEPX) no hay capacidades multimodales.
- Dependencia de hardware y runtime propietarios: no funciona en GPU CUDA, ROCm ni Apple Silicon. Requiere driver `dxm1-open` y `dx-open-runtime`, que actualmente se compilan desde fuente en Linux.
- La cuantizacion a 5,49 bits por peso introduce perdida medible de calidad (KL de 0,0332 en WikiText-2), aunque el autor reporta 30/33 en la comprobacion de respuestas, igual que BF16.
- No se proporciona la longitud de contexto soportada oficialmente; el ejemplo usa 1024 tokens y el rendimiento a contextos mayores no esta documentado.
- No hay informacion sobre sesgos, alucinacion ni evaluaciones de seguridad especificas para esta cuantizacion.
- La licencia Apache 2.0 heredada permite uso comercial; no obstante, el proyecto se declara comunitario, sin afiliacion a DEEPX Co., Ltd., y las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el soporte de la comunidad es nulo y la madurez del paquete esta por validar.
- La instalacion requiere `pip install 'tokenizers<1'`, restriccion que puede entrar en conflicto con entornos que dependan de versiones 1.x.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct (revision 89644892e4d85e24eaac8bacfd4f463576704203)
- Torre de vision: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Repositorio de runtime: https://github.com/XylolabsInc/dx-open-runtime (tag v0.7.0)
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio auxiliar de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa de benchmarks: fichero BENCHMARKS.md del repositorio (no disponible en la informacion suministrada)
