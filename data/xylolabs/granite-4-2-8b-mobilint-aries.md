# Xylolabs/granite-4.2-8b-Mobilint-ARIES

## Resumen

`Granite-4.2-8b-Mobilint-ARIES` es un paquete cuantizado y empaquetado en formato `.mxqpack` del modelo base `ibm-granite/granite-4.2-8b` de IBM, publicado por Xylolabs Inc. El checkpoint permite ejecutar el modelo sobre la NPU Mobilint ARIES (MLA100) mediante el runtime `mblt-open-runtime` (`aries-rt`) y el driver `aries-open-driver`, ofreciendo una alternativa de despliegue especializado para aceleración en placas NPU de bajo consumo (25,04 W medidos).

El modelo base es un transformer denso decoder-only de 8B parámetros con contexto nativo de 128K —ampliable a 512K—, capacidad de razonamiento integrado con etiquetas think y soporte para generación de código, tool calling y flujos agénticos. El paquete cuantizado usa precisión W8A16 (esquema Global8), ocupa 9,28 GB en disco y 7,86 GiB de DRAM en la NPU, y mantiene una fidelidad cercana al modelo FP32 original (KL de 0,0077 sobre WikiText-2 y 0,0048 en prompts de chat, con 98,83 % de coincidencia top-1).

La publicación es relevante para quienes necesitan desplegar modelos de 8B en hardware NPU dedicado fuera del ecosistema CUDA, con despliegue offline y métricas publicadas de latencia y consumo. Es un proyecto comunitario independiente (no afiliado a Mobilint, Inc.) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Dense Transformer (`GraniteForCausalLM`), con modo de razonamiento |
| Parametros totales | 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K nativo; extension a 512K |
| Tipos de cuantizacion | W8A16 (esquema Global8); empaquetado en `.mxqpack` |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propio de la NPU Mobilint ARIES MLA100); modelo base en bfloat16 |

Otros datos del paquete: tamano del repo 9,3 GB; archivo principal `granite42_8b_w8a16o16_global8.mxqpack` de 9,28 GB; DRAM requerida en NPU 7,86 GiB; libreria `mobilint`; modelo base `ibm-granite/granite-4.2-8b` (revision `a7042144125ce5ae64f89610e8289647fc000b9a`); requiere `aries-rt` v0.2.1 o superior y `aries-open-driver` 1.15.0 sobre `/dev/aries0`; compilado con `mblt-open-compiler` (build de desarrollo previo a v0.1.1).

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only de la clase `GraniteForCausalLM`, construido sobre `Granite-4.1-8B-Base`. Incorpora razonamiento nativo mediante etiquetas think que permite generar una cadena de pensamiento antes de la respuesta final, lo que mejora el rendimiento en matematicas, programacion y tareas de varios pasos segun la documentacion del autor original.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base. La informacion si detalla el proceso de cuantizacion y empaquetado: W8A16 con esquema Global8, cuantizacion de pesos a 8 bits con activaciones en 16 bits y compilacion especifica para la NPU MLA100 (prefill batcheado de 8 nucleos con `M=64`). Las evaluaciones de fidelidad se realizaron comparando frente al modelo FP32 de Hugging Face sobre WikiText-2 (256 tokens) y prompts de chat en ingles y coreano.

## Capacidades

- Generacion de texto en modo conversacional y completado, con plantilla de chat aplicada por el runtime (`--chat`).
- Razonamiento integrado mediante cadena de pensamiento (etiquetas think), activable segun la plantilla del modelo base.
- Generacion de codigo y resolucion de problemas matematicos, segun el model card original.
- Tool calling y function calling.
- Flujos agénticos y razonamiento multi-paso.
- Capacidad multilingue en los doce idiomas listados; evaluado en prompts de chat en ingles y coreano para el paquete cuantizado.
- Ejecucion local sobre NPU ARIES (MLA100) con baja potencia (25,04 W medidos) y consumo estimado de 3,599 J/token.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- **Asistentes conversacionales en local sobre NPU**: el modelo aplica su plantilla de chat mediante `aries-rt --chat` y mantiene una fidelidad de KL 0,0048 frente a FP32, lo que permite desplegar dialogos multi-turno sin GPU CUDA.
- **Generacion de codigo en entornos aislados**: con tool calling y 8B de parametros, encaja en puestos de desarrollo con NPU dedicada donde no se quiere depender de la nube, por ejemplo generacion de funciones o tests desde la linea de comandos.
- **Procesamiento de documentos largos**: los 128K de contexto nativo (512K con extension) permiten resumir o responder preguntas sobre documentacion extensa en una sola ventana, con la salvedad de que el rendimiento del paquete cuantizado se ha medido en ventanas de 128-256 tokens.
- **Automatizacion de flujos agénticos con llamadas a herramientas**: la combinacion de razonamiento con etiquetas think y function calling permite construir agentes que planifican y ejecutan pasos sobre APIs internas.
- **Despliegue en infraestructura con restriccion termica o energetica**: 25,04 W en la NPU y 3,599 J/token medidos lo hacen adecuado para estaciones compactas o entornos de borde donde el presupuesto de potencia es critico.
- **Aplicaciones multilingues enterprise**: soporte en doce idiomas, incluidos espanol, aleman, frances, japones, arabe y coreano, con licencia Apache 2.0 sin restricciones de uso comercial.
- **Prototipado reproducible de cuantizacion**: el paquete incluye metricas de fidelidad (KL top-1 y top-1 accuracy) y hashes SHA-256 en `BENCHMARKS.md` y `MANIFEST`, util para validar pipelines de cuantizacion sobre la NPU.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad y de ejecucion en la NPU MLA100 (PCIe 4.0 x8, firmware 1.2.8, CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 con prefill batcheado de 8 nucleos M=64):

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del archivo | 9,28 GB |
| DRAM en NPU | 7,86 GiB |
| WikiText-2 KL (256 tokens) | 0,0077 |
| WikiText-2 top-1 | 97,66 % |
| Chat EN+KO KL | 0,0048 |
| Chat EN+KO top-1 | 98,83 % |
| Throughput (`tg128`) | 6,96 tok/s |
| TTFT a 128 tokens | 911,7 ms |
| Consumo | 25,04 W |
| Energia por token | 3,599 J/tok |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **Hardware de ejecucion**: NPU Mobilint ARIES MLA100 accesible como `/dev/aries0`; DRAM requerida en la NPU: 7,86 GiB; software `aries-rt` v0.2.1 o superior y `aries-open-driver` 1.15.0.
- **Conexion**: PCIe 4.0 x8 segun la plataforma medida.
- **GPU consumer**: no aplica; el `.mxqpack` es un formato propietario de la NPU ARIES y no esta pensado para GPUs convencionales (RTX 4090, A100, H100). Para GPU habria que usar el checkpoint original `ibm-granite/granite-4.2-8b` en bfloat16.
- **Opciones de despliegue**: el paquete esta disenado para `aries-rt` (`pack-llm`), con `mblt-open-compiler` para la compilacion previa. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 6,96 tok/s en `tg128` y 911,7 ms de TTFT a 128 tokens en la plataforma de referencia.
- **Almacenamiento**: descarga del repo de 9,3 GB mediante `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-8b-Mobilint-ARIES | 8B | 128K (512K con extension) | W8A16 (`.mxqpack`) | Apache 2.0 | Solo NPU Mobilint ARIES MLA100 |
| IBM Granite-4.2-8B | 8B | 128K (512K con extension) | bfloat16 | Apache 2.0 | Hugging Face, cualquier hardware compatible (GPU, CPU) |
| Granite-4.1-8B-Base | 8B | no disponible | bfloat16 | Apache 2.0 | Hugging Face; modelo base sin modo razonamiento |

El paquete de Xylolabs se distingue de su modelo base unicamente por la cuantizacion W8A16 y el formato binario especifico de la NPU: misma arquitectura, mismos idiomas y misma licencia, pero con ejecucion restringida al hardware MLA100. Frente a variantes GGUF o NVFP4 del mismo checkpoint, no hay datos comparativos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Dependencia de hardware propietario**: el formato `.mxqpack` solo es utilizable con la NPU Mobilint ARIES MLA100 y el stack `aries-rt`/`aries-open-driver`; no hay versiones para GPU, CPU u otras NPU.
- **Requisito de version del runtime**: con `aries-rt` anterior a v0.2.1, `--chat` no aplica la plantilla de chat del modelo, lo que degrada la calidad de las respuestas conversacionales.
- **Build de desarrollo del compilador**: el archivo se genero con una build previa a `mblt-open-compiler` v0.1.1, lo que puede implicar compatibilidad limitada con versiones futuras.
- **Perdida de precision por cuantizacion**: aunque la fidelidad medida es alta (KL 0,0048 en chat), existe degradacion respecto a FP32, especialmente en tareas sensibles a la precision numerica.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje de 8B; no se documentan mecanismos de verificacion integrados.
- **Idiomas**: los doce idiomas listados estan "tested", pero el autor advierte que otros idiomas pueden funcionar sin haber sido validados; la evaluacion del paquete cuantizado solo cubre ingles y coreano.
- **Benchmarks limitados**: las metricas de fidelidad se midieron sobre ventanas cortas (256 tokens), por lo que no hay evidencia publicada del comportamiento del cuantizado en contextos largos de 128K.
- **Proyecto comunitario**: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- **Licencia**: Apache 2.0, con uso comercial permitido; el archivo `NOTICE` contiene atribuciones adicionales que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Mobilint-ARIES
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mobilint-aries/
- Runtime y driver (`mblt-open-suite`): https://github.com/XylolabsInc/mblt-open-suite
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarking: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio y blog de Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2 y https://github.com/ibm-granite/granite-4.2-language-models
- Coleccion Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
