# Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

gpt-oss-20b-Tensix-BFP4-Experts es una cuantizacion del modelo open-weight `openai/gpt-oss-20b` realizada por Xylolabs, optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por OpenAI, con 20.914.757.184 parametros totales y aproximadamente 3.600 millones de parametros activos por token, disenado para razonamiento, tareas agenticas y generacion de codigo.

La contribucion de esta version no es el modelo en si, sino el formato de pesos: emplea block floating point (BFP) con precision `bfloat4_b` para los expertos enrutados y `bfloat8_b` para atencion y cabeza LM, manteniendo el resto en bf16. Esto reduce el peso empaquetado a 13,218 GB (frente a los 22,773 GB de la variante BFP8), lo que permite ejecutar el modelo en hardware de inferencia de bajo consumo energetico como las tarjetas Tensix.

Es relevante ahora porque demuestra que los modelos MoE de ~20B pueden comprimirse agresivamente a 4 bits por bloque sin degradar de forma catastrofica la fidelidad respecto a bf16 (KL medio de 0,0636 sobre 8.188 posiciones), y porque abre la puerta a desplegar modelos de razonamiento en aceleradores alternativos a GPU, un nicho en crecimiento para inferencia en el borde y centros de datos de bajo TDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | ~3,6 B (segun model card upstream) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en expertos enrutados, `bfloat8_b` en atencion y LM head), BFP8 (`bfloat8_b` en atencion, expertos y LM head); resto en bf16 |
| Idiomas soportados | no disponible (el calculo de KL uso texto en ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors, con carpetas separadas `bfp4/` y `bfp8/`; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en TTNN |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos: 20,9 B de parametros totales de los cuales solo ~3,6 B se activan por token, lo que reduce el coste computacional de inferencia manteniendo capacidad representacional. El modelo base `openai/gpt-oss-20b` fue entrenado por OpenAI y publicado bajo licencia Apache 2.0; emplea el formato de respuesta "harmony" de OpenAI, y la model card advierte que debe usarse exclusivamente con ese formato o el modelo no funcionara correctamente.

La innovacion tecnica de esta ficha es el esquema de cuantizacion block floating point (BFP) implementado por Xylolabs mediante su herramienta `tensix-bfp-gptq`. El BFP agrupa valores en bloques que comparten un exponente, lo que permite representar mantisas de 4 u 8 bits con un exponente compartido por bloque. En la variante BFP4, los expertos enrutados usan mantisa de 4 bits (`bfloat4_b`) mientras que atencion y LM head conservan 8 bits (`bfloat8_b`), reservando bf16 para el resto de tensores. El repositorio incluye scripts de empaquetado y verificacion que permiten validar la ida y vuelta de los pesos empaquetados contra los originales en PyTorch, y la model card documenta la fidelidad mediante divergencia KL frente a bf16 sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano).

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base `gpt-oss-20b`.
- Razonamiento multi-paso y tareas agenticas, segun la model card upstream de OpenAI.
- Generacion de codigo y matematicas (capacidades declaradas del modelo base).
- Soporte del formato de respuesta "harmony" de OpenAI, obligatorio para el funcionamiento correcto.
- Capacidades multilingues: la evaluacion de fidelidad cubre ingles y coreano, pero no se documenta la lista completa de idiomas soportados.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante TTNN y `tt-metal`, con empaquetado nativo de matrices en `bfloat4_b`/`bfloat8_b`.
- Compatibilidad con `transformers` (`AutoModelForCausalLM`) para inferencia en GPU/CPU ademas del despliegue en Tensix.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo esta empaquetado para cargarse directamente en NPU Wormhole o Blackhole mediante TTNN, lo que permite desplegar un MoE de 20B en hardware de bajo consumo energetico sin GPU NVIDIA.
- Razonamiento local con latencia reducida: gracias a sus ~3,6 B de parametros activos por token, es adecuado para asistentes interactivos donde el coste por token importa mas que la calidad maxima absoluta.
- Generacion de codigo en pipelines de desarrollo: el modelo base soporta generacion de codigo y puede integrarse en flujos de autocompletado o revision, con la ventaja de que la variante BFP4 ocupa solo 13,2 GB empaquetados.
- Investigacion en cuantizacion: el repositorio incluye `pack_tensix.py` y `verify_grid.py`, utiles para estudiar el impacto de BFP4 frente a BFP8 en la fidelidad del modelo (KL de 0,0636 frente a 0,0488).
- Despliegue en el borde o entornos con restricciones de memoria: la variante BFP4 permite cargar el modelo en dispositivos con ~14 GB de memoria disponible, algo inviable con los pesos bf16 originales.
- Evaluacion comparativa de hardware alternativo: sirve como banco de pruebas para medir throughput y latencia de un MoE cuantizado en Tensix frente a GPU, dado que el modelo base es identico al de OpenAI.
- Prototipado de agentes con tool calling: el formato harmony del modelo base esta disenado para interacciones estructuradas con herramientas, y la cuantizacion preserva esa interfaz.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad de cuantizacion (divergencia KL frente a bf16) pero no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Variante | Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Expertos `bfloat4_b`; atencion y LM head `bfloat8_b`; resto bf16 | 13,218 | 0,0636 |
| Xylolabs BFP8 | Atencion, expertos y LM head `bfloat8_b`; resto bf16 | 22,773 | 0,0488 |

El calculo de KL cubre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~13,2 GB para la variante BFP4 empaquetada y ~22,8 GB para BFP8; en inferencia con `transformers` en bf16 se necesita espacio adicional para activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor; el modelo base `gpt-oss-20b` esta pensado para GPUs de consumo y profesionales (una RTX 4090 con 24 GB puede alojar la variante BFP4 con holgura).
- Cabe en GPU de consumo: si, la variante BFP4 (~13,2 GB) entra en tarjetas de 16 GB o mas; la variante BFP8 (~22,8 GB) requiere 24 GB o mas.
- Aceleradores objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante `ttnn` y `tt-metal`.
- Opciones de despliegue: `transformers` (con `device_map="auto"`), TTNN para Tensix, y scripts de empaquetado/verificacion incluidos en el repo. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-Tensix-BFP4-Experts (esta ficha) | 20,9 B | ~3,6 B | no disponible | Apache 2.0 | Hugging Face, formato Tensix BFP |
| openai/gpt-oss-20b (base) | 20,9 B | ~3,6 B | no disponible | Apache 2.0 | Hugging Face, bf16 original |
| openai/gpt-oss-120b | 117 B | 5,1 B | no disponible | Apache 2.0 | Hugging Face, pensado para GPU de 80 GB |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos cuantizados comparables. La diferencia clave entre esta ficha y el modelo base es el formato de pesos y el hardware objetivo (Tensix frente a GPU), no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a bf16 (KL medio de 0,0636), superior a la de BFP8 (0,0488); en tareas sensibles a la precision puede degradar la calidad.
- El modelo solo funciona correctamente con el formato de respuesta "harmony" de OpenAI; usarlo con otras plantillas de chat puede producir salidas incorrectas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad especificas para esta variante cuantizada; hereda los del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 incluye la USAGE_POLICY del modelo base; es responsabilidad del usuario revisar sus restricciones antes de uso comercial.
- El soporte de despliegue esta orientado a Tensix y `transformers`; no hay evidencia de compatibilidad con vLLM, llama.cpp u otros motores populares.
- La lista de idiomas soportados no esta documentada; la evaluacion de fidelidad solo cubre ingles y coreano.
- El repositorio pesa 81,4 GB porque contiene ambas variantes (BFP4 y BFP8) y los tensores no cuantizados en bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base mayor: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Model card upstream (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI sobre gpt-oss: https://openai.com/index/introducing-gpt-oss/
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Formato harmony: https://github.com/openai/harmony
- Guias de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Demo: https://gpt-oss.com
