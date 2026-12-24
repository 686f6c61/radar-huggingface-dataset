# Xylolabs/MiniCPM5-1B-DEEPX

## Resumen

MiniCPM5-1B-DEEPX es una distribucion cuantizada del modelo openbmb/MiniCPM5-1B preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: son grafos DXNN de 6 y 8 bits (etiquetas w6 y w8) que reproducen el comportamiento del modelo base en hardware de borde, con el host encargandose de embeddings, normalizacion, atencion, muestreo y de los 8 mayores inputs de la proyeccion `down` en la capa 4 y en los grafos de prompt.

La relevancia practica esta en el reparto de trabajo: se publican 89 grafos de decodificacion y 96 grafos de prompt que leen 16 tokens por llamada, con una tabla RoPE que cubre 8.192 posiciones. Segun las mediciones del autor en una DX-M1 M.2 por PCIe 3.0 x4, el modelo alcanza 41,4 tokens/s en decodificacion y 396 ms hasta el primer token con un prompt de 128 tokens, ocupando 1,11 GiB de memoria en la NPU.

El modelo base es un transformer denso de aproximadamente 1B de parametros, del que esta distribucion hereda la licencia Apache 2.0. El repo pesa 3,7 GB y la descarga indicada es de 2,1 GB, de los cuales 0,8 GB corresponden al host (`pack/`). Es un proyecto comunitario independiente: no esta afiliado ni patrocinado por DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base openbmb/MiniCPM5-1B) empaquetado como grafos DXNN para NPU DX-M1; atencion y muestreo se ejecutan en el host |
| Parametros totales | aproximadamente 1B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones (tabla RoPE); los benchmarks se ejecutan con `--ctx 512` y `--ctx 1024` |
| Tipos de cuantizacion | 6 bits y 8 bits (W6 / W8) en grafos DXNN; embeddings y cabezal en el host |
| Idiomas soportados | no disponible en la ficha; la comprobacion de respuestas del benchmark incluye elementos en ingles y coreano (EN/KO) |
| Licencia | Apache 2.0, heredada de openbmb/MiniCPM5-1B |
| Formato de pesos | Grafos DXNN (`graphs/`, `prefill_s16/`) + paquete de host (`pack/`, con `tokenizer.json`); tamaño total del repo 3,7 GB, descarga 2,1 GB |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B es un transformer denso de aproximadamente 1.000 millones de parametros. Xylolabs lo convierte en 185 grafos DXNN (89 de decodificacion y 96 de prompt) que se ejecutan en la NPU DX-M1; los grafos de prompt leen 16 tokens por llamada. Para hacer viable el despliegue, el host ejecuta las embeddings, las operaciones de normalizacion, la atencion y el muestreo, y ademas selecciona los 8 mayores inputs de la proyeccion `down` de cada token tanto en la capa 4 como en los grafos de prompt. La tabla RoPE esta preparada para 8.192 posiciones.

No se ha publicado informacion sobre el entrenamiento del modelo base en esta ficha: ni numero de tokens, ni composicion del dataset, ni etapas de RLHF o DPO. Tampoco se describe el procedimiento de cuantizacion salvo la mencion a pesos W6 y W8. Los datos de calidad disponibles son de evaluacion frente a referencia: KL y top-1 frente a PyTorch FP32, con 4.088 filas de WikiText-2 y 301 filas de chat.

## Capacidades

- Generacion de texto autoregresiva con decodificacion codiciosa y muestreo en el host.
- Razonamiento de conversacion: los benchmarks incluyen una fuente de chat y una comprobacion de respuestas con 33 elementos en ingles y coreano.
- Modo de razonamiento extenso controlable: la comprobacion de respuestas se ejecuto con "thinking off", lo que implica que el modelo base soporta un modo de pensamiento ampliado.
- Ejecucion en hardware de borde: inferencia sobre NPU DX-M1 con 1,11 GiB de memoria y carga de 185 grafos en 0,8 s.
- Procesamiento por lotes de prompt: los grafos de prellenado consumen 16 tokens por llamada, lo que reduce el coste del first token.
- Tokenizacion local mediante `pack/tokenizer.json`, compatible con la libreria `tokenizers` (version menor que 1).
- Tool calling, vision, audio y capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes embebidos en equipos industriales: la ejecucion corre en una NPU DX-M1 de bajo consumo con 1,11 GiB de memoria, lo que permite desplegar generacion de texto en cajas de bordes sin GPU.
- Procesamiento de documentos cortos en local: con 8.192 posiciones de contexto y prellenado por grafos de 16 tokens, encaja en tareas de resumen y extraccion de campos sobre textos de pocas paginas.
- Clasificacion y etiquetado masivo en el borde: el modelo evalua 4.088 filas de WikiText-2 con KL de 0,0060 y top-1 del 94,9% usando grafos de prompt, un rendimiento adecuado para puntuar lotes pequeenos sin salida a la nube.
- Control de acceso y privacidad de datos: al ejecutarse integramente en hardware local (NPU mas host Linux), los prompts no salen del dispositivo, lo que sirve en entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones sobre runtime abierto: dx-open-runtime se compila con Cargo en Linux con dxm1-open, lo que permite extender el pipeline (embeddings, atencion, muestreo) desde el host.
- Inferencia de baja latencia en escritorio: 396 ms hasta el primer token con prompt de 128 tokens y 24,1 ms por token de decodificacion, suficiente para interfaces conversacionales con turnos cortos.
- Evaluacion de cuantizacion: el paquete sirve como referencia reproducible para comparar W6 y W8 frente a FP32 con metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

Entorno: DX-M1 M.2 por PCIe 3.0 x4, firmware 2.8.1, Ryzen 5 9600X, `dxm1-open 3.2.3`, `dx_open_llm` v0.5.0. Prompt de 128 tokens de WikiText-2 por los grafos de prompt y 128 tokens en decodificacion codiciosa, `--ctx 512`, mediana de 6 ejecuciones iniciadas entre 48 y 49 grados centigrados. KL y top-1 se comparan con PyTorch FP32.

| Metrica | Valor |
| --- | ---: |
| Decodificacion | 41,4 tok/s (24,1 ms/tok) |
| Primer token con prompt de 128 tokens | 396 ms |
| WikiText-2 KL / top-1, token a token (4.088 filas) | 0,0090 / 93,7% |
| WikiText-2 KL / top-1, grafos de prompt | 0,0060 / 94,9% |
| Chat KL / top-1, token a token (301 filas) | 0,0204 / 92,7% |
| Chat KL / top-1, grafos de prompt | 0,0146 / 91,0% |
| Comprobacion de respuestas, thinking off (33 elementos, EN/KO) | 22/33 (FP32: 20/33, uno perdido) |
| Memoria NPU | 1,11 GiB (185 grafos, 0,8 s de carga) |
| Descarga | 2,1 GB, de los que 0,8 GB son para el host (`pack/`) |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de conocimiento o razonamiento en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: la ejecucion en NPU requiere DEEPX DX-M1 (medido en formato M.2 por PCIe 3.0 x4, firmware 2.8.1). No hay ruta de ejecucion descrita para GPU o CPU sola, aunque el host ejecuta atencion, normalizacion y muestreo.
- Memoria: 1,11 GiB en la NPU para los 185 grafos; el host ademas carga `pack/` (0,8 GB de descarga).
- CPU de host: la medicion se hizo con un Ryzen 5 9600X y `--threads 6 --spin-us 2000`.
- Almacenamiento: descarga de 2,1 GB; repositorio total de 3,7 GB.
- Despliegue: runtime `dx-open-runtime` v0.5.0 (el binario `dx_open_llm` se compila con Cargo en Linux, `--release --locked`) junto con `dxm1-open`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Requisitos de software: Linux con dxm1-open, `dxm1-open 3.2.3`, y `pip install 'tokenizers<1'` para codificar prompts con Python.
- Latencia y rendimiento: 396 ms hasta el primer token (prompt de 128 tokens) y 24,1 ms/token en decodificacion; carga de grafos en 0,8 s.
- Temperatura de partida de las mediciones: 48 a 49 grados centigrados; no se publican datos de consumo energetico ni de rendimiento sostenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Datos de rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-DEEPX (Xylolabs) | ~1B | 8.192 posiciones | Grafos DXNN W6/W8 para NPU DX-M1 | Apache 2.0 | 41,4 tok/s, KL 0,0090 en WikiText-2 | Hugging Face, 0 descargas en la ficha |
| openbmb/MiniCPM5-1B (base) | ~1B | no disponible en la ficha | Pesos del modelo original | Apache 2.0 | no disponible en la ficha | Hugging Face |
| Otras distribuciones cuantizadas de 1B para borde (W6/W8) | 1-2B tipico | variable | GGUF / ONNX / NPU | variable | no disponible en la ficha | no disponible |

La comparacion con alternativas fuera del ecosistema DEEPX queda como no disponible: no hay datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware restringido: los grafos solo se ejecutan en NPU DX-M1 con el runtime dx-open-runtime; no hay pesos en safetensors ni GGUF para GPU o CPU.
- Integridad del paquete: `pack/`, `graphs/` y `prefill_s16/` deben descargarse en una carpeta vacia y funcionan solo juntos; los grafos de prompt leen exactamente 16 tokens por llamada.
- Dependencia del host: embeddings, normalizacion, atencion, muestreo y la seleccion de los 8 mayores inputs de `down` en la capa 4 se ejecutan fuera de la NPU, por lo que la latencia total incluye el coste de la CPU.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad; el modelo base es de 1B de parametros, con la perdida de calidad asociada.
- Deriva por cuantizacion: frente a FP32, el paquete pierde una respuesta de 33 en la comprobacion EN/KO (22/33 frente a 20/33) y obtiene KL de 0,0146 a 0,0204 en chat, por encima del 0,0060 de WikiText-2.
- Cobertura linguistica no documentada: la ficha no lista idiomas soportados; solo se evalúan elementos en ingles y coreano.
- Contexto efectivo: los benchmarks se ejecutaron con `--ctx 512` y `--ctx 1024`, no con las 8.192 posiciones maximas de la tabla RoPE, por lo que el comportamiento en contextos largos no esta medido.
- Licencia: Apache 2.0 permite uso comercial, pero se debe consultar `NOTICE` para atribuciones y marcas; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd. y el proyecto no esta afiliado a la empresa.
- Estado de adopcion: 0 descargas y 0 votos en el momento de la consulta; el runtime v0.5.0 se compila desde fuente, sin paquete binario descrito.
- Requiere herramientas concretas: `tokenizers<1` en Python y un toolchain Rust para construir el binario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX/blob/main/LICENSE
- Avisos: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX/blob/main/NOTICE
