# Xylolabs/Qwen3-VL-4B-Instruct-DEEPX

## Resumen

Qwen3-VL-4B-Instruct-DEEPX es una version cuantizada y empaquetada del modelo vision-language Qwen3-VL-4B-Instruct de Qwen (Alibaba), preparada por Xylolabs para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. El paquete incluye 342 grafos DXNN de decodificacion y 324 grafos de prompt que comparten pesos y ocupan 2,78 GiB de DRAM de la NPU, ademas de un codificador visual de 105 grafos para entradas de 448x448 con tres cabezas de caracteristicas DeepStack.

El modelo resuelve el problema de llevar un VLM de 4.000 millones de parametros a hardware de borde sin GPU dedicada: el decodificador de texto usa cuantizacion mixta de 8, 6 y 4 bits y el codificador visual 8 bits, todo compilado a grafos DXNN. La relevancia ahora es que permite inferencia multimodal local sobre una NPU de bajo consumo con licencia Apache 2.0, aunque el soporte de herramientas y el ecosistema dependen del runtime propio de Xylolabs. El repo ocupa 12,4 GB y la informacion disponible no detalla la longitud de contexto nativa del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only vision-language (base Qwen3-VL-4B-Instruct) compilado a grafos DXNN |
| Parametros totales | 4.000 millones (denominacion del modelo base; no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de uso emplean `--ctx 512` y hasta 217 tokens de prompt con imagen |
| Tipos de cuantizacion | Decodificador de texto mixto 8/6/4 bits; codificador visual 8 bits; KV cache en FP32 en los benchmarks |
| Idiomas soportados | No disponible; el benchmark de respuestas usa 33 elementos en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN empaquetados (`pack/`, `graphs/`, `prefill_s16/`, `vision/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un modelo de vision-lenguaje de 4.000 millones de parametros que procesa imagenes y texto. Xylolabs no reentrena el modelo: lo cuantiza y lo compila a grafos DXNN para la NPU DEEPX DX-M1. La parte de texto se divide en 342 grafos de decodificacion y 324 grafos de prompt que comparten los mismos pesos (2,78 GiB en DRAM de la NPU), con cuantizacion mixta de 8, 6 y 4 bits segun la capa. El codificador visual se despliega como 105 grafos con resolucion de entrada fija de 448x448 y tres cabezas DeepStack que inyectan caracteristicas intermedias en el decoder.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de cuantizacion (calibracion, algoritmo). El material proporcionado no menciona RLHF, DPO ni otros ajustes; la etiqueta `Instruct` indica que el base ya estaba ajustado para instrucciones. La innovacion tecnica destacable es el particionado en centenares de grafos peque nos para encajar en 4 GB de NPU, con rutas separadas de prefill y decode y soporte de DeepStack para el flujo visual.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento y respuesta a instrucciones en formato conversacional (variante Instruct).
- Codigo y matematicas: capacidades heredadas del modelo base, no verificadas en los benchmarks publicados para este paquete.
- Tool calling y function calling: no se documenta en la informacion proporcionada.
- Uso en modo agente y razonamiento multi-paso: no se documenta.
- Capacidades multilingues: el benchmark de respuestas incluye ingles y coreano; no se publica la lista completa de idiomas.
- Modo thinking: no se documenta; la variante es Instruct, no Thinking.
- Vision por imagen con resolucion fija de 448x448 y fusion de caracteristicas en tres niveles (DeepStack).
- Inferencia en hardware de borde mediante runtime Rust (`dx_open_llm`) con soporte de `--prefill`.

## Casos de uso

- Inspeccion visual en dispositivos de borde: enviar una imagen de 448x448 a la NPU junto con una pregunta en texto para clasificar, describir o verificar contenido sin conexion a la nube; el codificador visual tarda 202 ms en NPU.
- Asistencia en linea de produccion: modelos de 4B caben en 2,78 GiB de NPU y permiten responder preguntas sobre fotogramas o imagenes de camara en un equipo industrial con consola Linux.
- Lectura de documentos y etiquetas: extraccion de texto y campos de formularios fotograf iados, con prompts cortos (hasta 217 tokens con imagen) que caben en el limite de 512 tokens usado en los ejemplos.
- Prototipado de agentes locales con imagen: integrar el runtime `dx_open_llm` en un servicio Linux que reciba imagenes, las codifique con `vision/` y llame al decoder con `--splice` y `--deepstack`.
- Evaluacion de cuantizacion para produccion: usar las metricas KL y top-1 frente a FP32 (0,0273/94,1 % en WikiText-2 y 0,0519/88,2 % en chat) para decidir si la perdida de precision es aceptable antes de desplegar.
- Procesamiento de imagenes en kioscos o terminales sin GPU: el paquete no requiere CUDA y se ejecuta sobre NPU DX-M1 con driver `dxm1-open`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificacion de texto (128 tokens de entrada, 128 de salida) | 11,45 tokens/s (87,31 ms por token) |
| Primer token, texto de 128 tokens | 1,64 s con `--prefill`; 10,16 s sin `--prefill` |
| Primer token, 217 tokens con una imagen (tras codificar) | 2,9 s con `--prefill`; 17,3 s sin `--prefill` |
| Memoria de NPU, todos los grafos de texto | 2,78 GiB |
| KL / top-1 en WikiText-2 frente a FP32 (4.088 filas) | 0,0273 / 94,1 % |
| KL / top-1 en chat frente a FP32 (272 filas) | 0,0519 / 88,2 % |
| Verificacion de respuestas (33 elementos, EN/KO) | 29/33 (BF16: 30/33) |
| Codificador visual (448x448, 105 grafos) | 202 ms NPU / 1,32 s wall; 400 MiB; coseno 0,967-0,984; DeepStack 0,975-0,998 |

Equipo de medida: DX-M1 M.2 (4 GB, PCIe 3.0 x4, firmware 2.8.1), Ryzen 5 9600X, `dxm1-open 3.2.2`, `dx_open_llm` v0.6.0, medianas de 2 a 4 ejecuciones desde 70 grados C o menos. No se comparan con MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 con 4 GB de DRAM: los grafos de texto usan 2,78 GiB y el codificador visual 400 MiB, por lo que encajan en el dispositivo.
- No requiere GPU; la ejecucion de referencia es un DX-M1 M.2 por PCIe 3.0 x4 con un Ryzen 5 9600X como host.
- Sistema operativo Linux con driver `dxm1-open` y runtime `dx_open_llm` v0.6.0 o superior (las versiones v0.1.2 a v0.5.0 pueden cargar los grafos de prompt y generar texto incorrecto).
- Dependencia Python: `tokenizers<1`; el runtime se compila con Cargo.
- Despliegue mediante el repositorio dx-open-runtime; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni transform ers.
- Latencia y rendimiento: 11,45 tokens/s en decodificacion y 1,64 s de primer token en texto con prefill; vision con 202 ms en NPU y 1,32 s de tiempo total.
- El repositorio ocupa 12,4 GB, que requiere espacio en disco equivalente en el host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-DEEPX | 4.000 millones | No disponible (ejemplos a 512) | NPU DEEPX DX-M1 (4 GB) | Apache 2.0 | Disponible en HF (12,4 GB) |
| Qwen/Qwen3-VL-4B-Instruct | 4.000 millones | No disponible | GPU estandar | Apache 2.0 | Base de este paquete |
| Alternativas de borde de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros VLM cuantizados para NPU o GPU de borde no se puede completar con los datos proporcionados.

## Limitaciones y advertencias

- El modelo es una cuantizacion mixta de 8/6/4 bits: frente a FP32 mantiene 94,1 % de top-1 en WikiText-2 y 88,2 % en chat, con KL de 0,0273 y 0,0519 respectivamente, por lo que hay deriva numerica respecto al modelo original.
- La prueba de respuestas obtiene 29/33 frente a 30/33 en BF16, lo que indica una perdida de precision adicional respecto a la variante en bfloat16.
- Las versiones del runtime anteriores a v0.6.0 (v0.1.2 a v0.5.0) pueden cargar los grafos de prompt y escribir texto incorrecto; hay que usar v0.6.0 o posterior y, en versiones antiguas, omitir los flags de prefill.
- La imagen se codifica a 448x448 fijos; imagenes de mayor resolucion deben redimensionarse, lo que puede perder detalle en documentos o texto pequeno.
- La longitud de contexto del modelo base no se indica en el material; los ejemplos usan 512 tokens, asi que no hay datos para contextos largos.
- No se documenta tool calling, agents, modo thinking ni lista completa de idiomas; el lenguaje de los benchmarks se limita a ingles y coreano.
- El proyecto es comunitario e independiente, sin afiliacion ni respaldo de DEEPX Co., Ltd.; puede no estar soportado por el fabricante.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar el NOTICE del proyecto y la licencia del modelo base.
- El repo tiene 12,4 GB y las dependencias del runtime son especificas (Rust, Cargo, driver `dxm1-open`), lo que limita la portabilidad fuera de Linux.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
