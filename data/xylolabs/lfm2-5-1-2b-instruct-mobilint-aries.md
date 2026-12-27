# Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES

## Resumen

LFM2.5-1.2B-Instruct-Mobilint-ARIES es un paquete cuantizado y empaquetado del modelo LiquidAI/LFM2.5-1.2B-Instruct (commit `b9d816ab51`) para la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs bajo el identificador `Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES` y se distribuye en formato `.mxqpack`, un contenedor propietario generado con el compilador abierto `aries-open-compiler` y ejecutable con `aries-open-runtime` (`aries-rt` v0.2.1 o superior) sobre el nodo de dispositivo `/dev/aries0`.

El modelo base es un modelo de 1,2B parámetros de la familia LFM2.5, disenada por Liquid AI para despliegue en dispositivo (on-device). Combina capas convolucionales cortas (`shortconv`) con atención y ha sido entrenado con preentrenamiento extendido (28T tokens) y RL multi-etapa. El paquete de Xylolabs conserva la semantica del modelo original pero lo cuantiza a W8A16/O16 en una configuracion Global8 de 8 nucleos, con un tamano de repo de 1,46 GB y un uso de DRAM en la NPU de 1,10 GiB.

Es relevante ahora porque demuestra que un modelo de ~1,2B de alta calidad puede ejecutarse en hardware NPU de bajo consumo con una perdida de calidad medida muy reducida (KL de WikiText-2 de 0,0026, 97,27 % top-1 frente a FP32) y a 45,22 tok/s en la MLA100, lo que habilita despliegues de inferencia local en entornos con restricciones de memoria y potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida LFM2 (convolucional corta `shortconv` + atencion), base LiquidAI LFM2.5 |
| Parametros totales | 1,2B (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 / O16 (pesos 8 bits, activaciones 16 bits), empaquetado `.mxqpack` Global8 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (`lfm1.0`); uso comercial por entidades con >= 10 M USD de ingresos anuales requiere licencia aparte de Liquid AI, Inc. |
| Formato de pesos | `.mxqpack` (formato propietario Mobilint ARIES); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Instruct emplea una arquitectura hibrida de Liquid AI que combina capas de convolution corta (`shortconv`) con atencion, optimizada para inferencia de baja latencia en CPU, NPU y GPU de consumo. Segun la model card upstream, el preentrenamiento se extendio de 10T a 28T tokens y se aplico un esquema de reinforcement learning a gran escala en multiples etapas para la version Instruct.

El paquete publicado por Xylolabs no reentrena el modelo: parte del checkpoint BF16 original (`b9d816ab51`) y lo cuantiza a W8A16/O16 mediante el compilador `aries-open-compiler` (`aa00f0a`), empaquetandolo en `.mxqpack` con una configuracion Global8 (prefill por lotes en 8 nucleos, `M=64`) para la NPU Mobilint MLA100. La cuantizacion se valida comparando frente a FP32 de Hugging Face en 256 tokens de WikiText-2 y en prompts de chat EN+KO.

## Capacidades

- Generacion de texto autoregressiva en modo chat (con plantilla de chat aplicada por `aries-rt --chat`).
- Razonamiento general y respuesta a instrucciones en el modelo Instruct.
- Capacidad multilingue declarada en 8 idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Variantes del mismo modelo base incluyen Thinking (razonamiento), JP (japones), VL (vision-lenguaje) y Audio; esta publicacion concreta es la variante Instruct cuantizada.
- Ejecucion en NPU Movilint ARIES MLA100 mediante el stack abierto `aries-rt`, `aries-open-driver` y `aries-open-runtime`.
- No se han documentado en la informacion disponible capacidades de tool calling, function calling, agentes ni multi-step reasoning en este paquete cuantizado.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo responde en modo chat con la plantilla propia mediante `aries-rt --chat`, apto para empotrar en equipos con NPU y poca memoria (1,10 GiB de DRAM en NPU).
- Generacion de codigo en local: el ejemplo de la model card genera una funcion Python `is_prime(n)` en 128 tokens con prefill y decodificacion acotados (TTFT@128 de 105,3 ms en MLA100).
- Procesamiento multilingue de texto corto: cubre 8 idiomas (en, ar, zh, fr, de, ja, ko, es), adecuado para clasificacion, resumen o respuestas cortas en entornos con datos que no deben salir del dispositivo.
- Inferencia en el borde para IoT industrial o automocion: la NPU MLA100 con 8 nucleos en configuracion Global8 ofrece 45,22 tok/s con consumo bajo frente a GPU, encajando en escenarios de control industrial.
- Evaluacion y demostracion del stack ARIES: util para desarrolladores que desean probar `aries-open-compiler`/`aries-open-runtime` con un modelo Instruct conocido antes de portar modelos propios.
- Filtrado y anotacion de conjuntos pequenos en local: 1,2B en W8A16 permite procesar lotes de texto en una NPU sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados medidos en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 con prefill por lotes `M=64`) frente a FP32 de Hugging Face:

| Metrica | Valor |
|---|---|
| Precisión efectiva | W8A16 / O16 (pesos 8 bits, activaciones 16 bits) |
| Tamano del paquete | 1,46 GB |
| DRAM en NPU | 1,10 GiB |
| Calidad WikiText-2 (256 tokens) | KL 0,0026, 97,27 % top-1 frente a FP32 |
| Calidad chat EN+KO | KL 0,0035, 98,44 % top-1 frente a FP32 |
| Throughput MLA100 | 45,22 tok/s (`tg128`) |
| TTFT | 105,3 ms en 128 tokens |
| Referencia en el modelo base (upstream) | 239 tok/s en CPU AMD, 82 tok/s en NPU movil, < 1 GB de memoria |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para este paquete.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES MLA100 accesible en `/dev/aries0`.
- Uso de memoria del modelo en NPU: 1,10 GiB segun la model card; el checkpoint ocupa 1,46 GB en disco (tamano del repositorio 1,5 GB).
- Software: `aries-open-runtime` (`aries-rt` v0.2.1 o superior), `aries-open-driver` (`13c3856` o posterior) y `aries-open-compiler` (`aa00f0a`).
- Plataforma de referencia del benchmark: Ryzen 5 9600X, 64 GB DDR5, PCIe 4.0 x8, Ubuntu 26.04.1 LTS.
- No se documenta soporte para GPU/CPU generica en este paquete `.mxqpack`; para CPU/GPU se usaria el modelo base LiquidAI/LFM2.5-1.2B-Instruct (con soporte de llama.cpp, MLX y vLLM del modelo upstream).
- Latencia y throughput: 45,22 tok/s de decodificacion y 105,3 ms de TTFT en MLA100 con la configuracion Global8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Mobilint-ARIES | 1,2B | No disponible | 45,22 tok/s en MLA100, KL 0,0026 frente a FP32 | LFM Open License v1.0 | HF (impactos nuevos, 0 descargas) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | No disponible | 239 tok/s en CPU AMD, 82 tok/s en NPU movil (< 1 GB) | LFM Open License v1.0 | HF (modelo base, formato BF16) |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,2B | No disponible | No disponible | LFM Open License v1.0 | HF |
| LiquidAI/LFM2.5-1.2B-JP | 1,2B | No disponible | No disponible | LFM Open License v1.0 | HF |

Las alternativas mas cercanas son las propias variantes del modelo base; no se dispone de datos de modelos de terceros en la misma NPU para comparar.

## Limitaciones y advertencias

- El paquete solo funciona en NPU Mobilint ARIES MLA100; no es portable a GPU ni CPU sin recompilar o sin usar el modelo base.
- Requiere `aries-rt` v0.2.1 o superior: versiones anteriores no aplican la plantilla de chat en `--chat`.
- Licencia LFM Open License v1.0: el uso comercial por entidades con ingresos anuales >= 10 millones de USD exige una licencia aparte de Liquid AI, Inc.
- El proyecto es una iniciativa comunitaria independiente; no esta afiliado a Mobilint, Inc. y "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- Se trata de una cuantizacion W8A16/O16 con perdida medible (KL 0,0035 en chat): puede degradar respuestas en tareas sensibles; verificar en produccion.
- No se documentan evaluaciones de sesgo, alucinacion, seguridad ni comportamiento en contexto largo en el paquete proporcionado.
- La informacion de contexto, ventana de atencion o tolerancia a prompts largos no consta en la model card presentada; asumir la del modelo base LiquidAI/LFM2.5-1.2B-Instruct si se necesita.
- Cero descargas y cero likes al momento de la publicacion: ecosistema de uso limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de la NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de LFM2.5: https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai
- Documentacion Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground Liquid: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord Liquid AI: https://discord.com/invite/liquid-ai
