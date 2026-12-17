# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 es una cuantizacion en bloque de punto flotante (block floating point, BFP) de Qwen/Qwen2.5-7B-Instruct-1M, empaquetada en tiles nativos de Tensix para su ejecucion en aceleradores NPU de Tenstorrent (Blackhole y Wormhole). El modelo base es un transformer denso de 7.000 millones de parametros con ventana de contexto de un millon de tokens, ajustado para instrucciones y orientado a generacion de texto en ingles. La cuantizacion la realiza el proyecto comunitario Xylolabs mediante tensix-bfp-gptq, y los pesos se cargan con tensix-runner.

El repositorio ofrece dos variantes: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; 6,269 GB empaquetados) y BFP8 (atencion y MLP en bfloat8_b, resto en bf16; 9,121 GB empaquetados). La ficha se centra en la variante BFP4, que reduce el peso del modelo a menos de la mitad del repositorio completo (13,2 GB) con una divergencia media de KL frente a BF16 de 0,03451 sobre 16.184 posiciones de texto en ingles y coreano.

Su relevancia radica en que permite desplegar un modelo de 7B con contexto de 1M en hardware Tenstorrent sin GPU, usando formatos de bloque propios del silicio Tensix. Es un proyecto independiente, no afiliado ni respaldado por Tenstorrent Inc., y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en tiles Tensix |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | BFP4: MLP bfloat4_b, atencion bfloat8_b, resto bf16; BFP8: atencion y MLP bfloat8_b, resto bf16 |
| Idiomas soportados | Ingles (etiqueta del repo); evaluacion KL incluye coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json), no safetensors estandar; desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de 7B parametros desarrollado por Alibaba Qwen, con atencion de contexto extendido hasta 1M tokens y ajuste de instrucciones. La model card del repositorio no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, por lo que esos datos se consideran no disponibles en la informacion proporcionada.

La innovacion de esta ficha es la cuantizacion en block floating point orientada a Tensix: los pesos de las capas MLP se almacenan en bfloat4_b y los de atencion en bfloat8_b (en la variante BFP4), mientras el resto permanece en bf16. Los pesos se empaquetan como tiles nativos de Tensix y se cargan con tensix-runner (commit e4361257 o superior) o se desempaquetan a BF16 con tensix-bfp-gptq. La fidelidad frente al modelo en BF16 se mide con divergencia KL media sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano: 0,03451 para BFP4 y 0,00154 para BFP8.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1M tokens.
- Razonamiento y comprension de instrucciones (modelo Instruct del base).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen2.5).
- Soporte de tool calling y function calling (heredado de Qwen2.5-Instruct).
- Razonamiento multi-paso y uso en agentes (heredado del modelo base).
- Capacidades multilingues limitadas: la etiqueta del repo indica solo ingles, aunque la evaluacion KL incluye coreano.
- Ejecucion en NPU Tenstorrent Tensix (Blackhole, Wormhole) mediante tensix-runner.
- No se mencionan capacidades de vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent sin GPU: desplegar el modelo en NPUs Blackhole o Wormhole usando la variante BFP4 (6,269 GB), reduciendo el espacio de memoria frente a BF16 y aprovechando los formatos nativos del silicio Tensix.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar libros completos, contratos extensos o bases de codigo en una sola pasada sin chunking, aunque la cuantizacion BFP4 introduce una divergencia KL de 0,03451 que conviene validar en tareas sensibles.
- Asistentes de codigo en entornos con NPU: el modelo hereda tool calling y generacion de codigo de Qwen2.5-Instruct, por lo que puede integrarse en pipelines de edicion asistida ejecutados sobre aceleradores Tenstorrent.
- Prototipado de agentes multi-paso: el soporte de function calling y razonamiento multi-paso del modelo base permite construir agentes que encadenan herramientas, con la advertencia de validar la precision tras la cuantizacion.
- Evaluacion comparativa de cuantizacion: el repositorio incluye BENCHMARKS.md con la divergencia KL frente a BF16, util para investigadores que comparan BFP4 y BFP8 en tareas de generacion en ingles y coreano.
- Despliegue de bajo consumo en edge con NPU: la variante BFP4 reduce el peso a 6,269 GB, adecuada para entornos donde el presupuesto de memoria es limitado y se dispone de hardware Tensix.
- Investigacion en formatos de bloque: el pipeline tensix-bfp-gptq permite desempaquetar a BF16 y estudiar el impacto de bfloat4_b y bfloat8_b en la calidad del modelo.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,269 | 9,121 |
| Divergencia KL media frente a BF16 | 0,03451 | 0,00154 |
| Posiciones evaluadas | 16.184 (WikiText-2 test, Wikipedia coreano) | 16.184 (WikiText-2 test, Wikipedia coreano) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio remite a BENCHMARKS.md para comparativas adicionales, no incluidas en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria estimada: la variante BFP4 ocupa 6,269 GB empaquetada; la BFP8, 9,121 GB. El repositorio completo pesa 13,2 GB. No se dispone de estimaciones de memoria de ejecucion (activaciones, KV cache) en la informacion proporcionada.
- GPU recomendadas: no aplica; el modelo esta disenado para NPUs Tenstorrent Tensix (Blackhole, Wormhole), no para GPU NVIDIA o AMD.
- Compatibilidad con GPU consumer: no disponible; los pesos estan en tiles Tensix y requieren tensix-runner o desempaquetado previo a BF16.
- Opciones de despliegue: tensix-runner (commit e4361257 o superior) para ejecucion directa; tensix-bfp-gptq para desempaquetar a BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs BFP4 (esta ficha) | 7B | 1M | Tiles Tensix BFP4/BFP8 | Apache 2.0 | NPU Tenstorrent Tensix |
| Xylolabs BFP8 | 7B | 1M | Tiles Tensix BFP8 | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-7B-Instruct (sin 1M) | 7B | 128K (segun version) | safetensors | Apache 2.0 | GPU/CPU |

La comparativa con alternativas fuera del ecosistema Tenstorrent (por ejemplo, cuantizaciones GPTQ o AWQ en GPU) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03451 frente a BF16, mayor que la de BFP8 (0,00154); en tareas sensibles conviene usar BFP8 o validar la salida.
- El modelo esta etiquetado solo en ingles; el soporte multilingue no esta garantizado aunque la evaluacion KL incluya coreano.
- Los pesos estan en formato propietario de tiles Tensix y requieren tensix-runner (commit e4361257 o superior) o desempaquetado a BF16; no son cargables directamente con transformers estandar pese a la etiqueta de libreria.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios se detallan en NOTICE. Uso comercial permitido bajo los terminos de Apache 2.0.
- Riesgo de alucinacion inherente a modelos de 7B y a la cuantizacion; no se han publicado evaluaciones de seguridad o sesgos en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
