# Xylolabs/Qwen3.8-27B-Mobilint-ARIES

## Resumen

Qwen3.8-27B-Mobilint-ARIES es una version cuantizada y empaquetada del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para ejecutarse en la NPU Mobilint ARIES (MLA100). El artefacto emplea el formato propietario `.mxqpack` con pesos de 4 y 6 bits y activaciones de 16 bits, y contiene unicamente la parte de texto del modelo base: no procesa imagenes ni otras modalidades. El repo pesa 18,6 GB y esta etiquetado como text-generation.

El modelo base es de tipo transformer con mecanismo de atencion lineal (la etiqueta `gdn` del repo apunta a Gated DeltaNet), disenado para generacion de texto con ventana de contexto larga. Esta build no es una ejecucion generica de GPU: esta pensada especificamente para el hardware NPU de Mobilint, con un runtime propio (`aries-rt`) y un driver abierto (`aries-open-driver`), y declara unas cifras de rendimiento concretas en la model card.

El interes practico es acotado y muy especifico: el modelo solo tiene sentido si se dispone de una NPU MLA100 o de un entorno compatible con `aries-rt` >= 0.4.1. En esas condiciones ofrece 3,60 tokens/s en decodificacion, 3,12 s hasta el primer token y un consumo de 24,8 W. Es un proyecto comunitario independiente, sin afiliacion con Mobilint, Inc., y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (etiqueta `gdn` en el repo; no se detalla mas) |
| Parametros totales | 27B (segun el identificador del modelo base Qwen3.8-27B; no se publica desglose) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el repo no la declara) |
| Tipos de cuantizacion | Pesos de 4 y 6 bits, activaciones de 16 bits (`w4w6a16o16`) en `.mxqpack` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES, MLA100); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su entrenamiento: solo indica que es una build cuantizada de Qwen/Qwen3.8-27B (revision `37561816e6`) para la NPU Mobilint ARIES (MLA100). La etiqueta `gdn` del repositorio sugiere un mecanismo de atencion lineal de tipo Gated DeltaNet, coherente con la familia Qwen3, pero el autor no proporciona especificaciones detalladas. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Lo unico propio de esta build es el proceso de cuantizacion y empaquetado: pesos en 4 y 6 bits con activaciones de 16 bits, empaquetados en `.mxqpack`, con un grupo global de cuantizacion (el nombre del fichero indica `global8`). La model card reporta la fidelidad frente al original FP32: una divergencia KL de 0,0209 en WikiText-2 y 0,0385 en conversacion, medidas sobre 256 tokens (menor es mejor). El repo conserva ademas los ficheros `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST`.

## Capacidades

- Generacion de texto autoregresiva para aplicaciones conversacionales y de instrucciones.
- Formato de chat tipo Qwen, con etiquetas de rol `<|im_start|>` y `<|im_end|>` y etiquetas think para el bloque de razonamiento.
- Razonamiento en modo thinking: la plantilla de prompt ejemplificada incluye un bloque de pensamiento antes de la respuesta.
- Cuantizacion optimizada para NPU: inferencia de baja potencia (24,8 W en decodificacion) en el acelerador MLA100.
- No incluye vision: la model card indica expresamente que solo contiene la parte de texto y que no procesa imagenes.
- No se documentan capacidades de tool calling, function calling, agentes o multimodalidad en la informacion disponible.

## Casos de uso

- Asistente conversacional sobre NPU dedicada: el modelo permite sostener conversaciones de texto en el acelerador MLA100 con un consumo de 24,8 W, adecuado para dispositivos o servidores con restricciones termicas y de potencia.
- Inferencia en el borde o entornos sin GPU: al ejecutarse en `aries-rt` con un driver abierto, encaja en despliegues donde no hay GPU y donde la eficiencia energetica importa mas que el throughput.
- Evaluacion de cuantizacion en produccion: las cifras de KL (0,0209 / 0,0385) permiten comparar la perdida de calidad frente al modelo FP32 antes de adoptar la build en una aplicacion real.
- Prototipado de agentes con modo thinking: la plantilla de chat con etiquetas think y roles estandar `<|im_start|>` facilita integrar el modelo en frameworks que esperan prompts estilo Qwen.
- Sustituicion de un modelo 27B en pipelines existentes: si el pipeline ya usa Qwen3.8-27B y el backend migra a NPU, esta build declara un tamanho de repo de 18,61 GB y un consumo de DRAM NPU de 14,81 GiB, lo que permite planificar el presupuesto de memoria.
- Validacion de un runtime propietario: sirve como ejemplo reproducible de empaquetado `.mxqpack` para quien quiera evaluar el flujo `hf download` mas `aries-rt pack-llm` antes de aplicar el mismo procedimiento a otros modelos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fichero | `qwen38_27b_w4w6a16o16_global8.mxqpack` |
| Tamano | 18,61 GB |
| DRAM NPU | 14,81 GiB |
| KL WikiText-2 | 0,0209 |
| KL chat | 0,0385 |
| Top-1 WikiText-2 | 93,0 % |
| Top-1 chat | 91,0 % |
| Decodificacion | 3,60 tok/s |
| Primer token | 3120 ms |
| Consumo | 24,8 W (solo decodificacion) |

Las metricas KL y Top-1 se miden contra el original en FP32 sobre 256 tokens (menor KL es mejor). Las cifras de velocidad corresponden a 128 tokens generados tras un prompt de 128 tokens. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100); no es una build para GPU generica.
- Memoria: 14,81 GiB de DRAM en la NPU para el fichero de 18,61 GB.
- Software: `aries-open-driver` (repositorio de GitHub) y `aries-rt` de `aries-open-runtime` version >= 0.4.1.
- GPU recomendada: no aplica; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: `aries-rt` (comando `pack-llm`), descarga via `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 3,60 tok/s en generacion y 3120 ms hasta el primer token, con 24,8 W de consumo en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Mobilint-ARIES | 27B | No disponible | `.mxqpack` (4/6 bits) | NPU MLA100 | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Safetensors FP32/BF16 | GPU/CPU estandar | No disponible |
| Otras builds de 27B cuantizadas a GGUF | 27B | No disponible | GGUF Q4/Q8 | GPU consumer y CPU | Segun autor |

Nota: no se dispone de datos comparativos de rendimiento del modelo base en la información proporcionada; las cifras KL y Top-1 de la tabla de benchmarks son relativas al original FP32, no una comparacion entre modelos distintos.

## Limitaciones y advertencias

- Dependencia de hardware propietario: sin una NPU Mobilint ARIES (MLA100) y `aries-rt` >= 0.4.1 el artefacto no es utilizable; no hay formatos alternativos en el repo.
- Modelo solo texto: no procesa imagenes ni tiene componentes multimodales.
- Fidelidad medida en ventanas pequenas: las cifras KL se calculan sobre 256 tokens, por lo que no cubren comportamientos de contexto largo.
- Rendimiento bajo en terminos absolutos: 3,60 tok/s y 3,12 s al primer token limitan usos interactivos de alta demanda.
- Sin resultados de benchmarks estandar publicados: no hay evidencia de calidad en tareas como codigo, matematicas o MMLU.
- Sesgos y alucinaciones: no se documentan analisis de sesgos ni tasas de alucinacion; al ser una cuantizacion de 4 y 6 bits, la fidelidad frente al modelo original es limitada (KL 0,0209 / 0,0385).
- Contexto e idiomas no declarados: el repositorio no publica longitud de contexto ni cobertura linguistica, lo que dificulta el dimensionamiento en produccion.
- Marcas y afiliacion: proyecto comunitario independiente, no afiliado a Mobilint, Inc.; Mobilint y ARIES son marcas de dicha empresa.
- Licencia: Apache 2.0 para el empaquetado y el modelo base (segun la model card), aunque la informacion sobre la licencia del modelo original en el repo base no se detalla.
- El repositorio no tiene descargas ni likes y fue publicado el 24 de diciembre de 2026, por lo que la validacion de la comunidad es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de apoyo (assets/imagenes): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de referencia en el repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE`
