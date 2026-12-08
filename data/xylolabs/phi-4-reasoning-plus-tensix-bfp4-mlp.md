# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (NPUs) mediante el stack tt-metal/ttnn. El modelo base es un transformer denso de 14.659.507.200 parametros (~14,7 mil millones) especializado en razonamiento con modo de pensamiento explicito, desarrollado originalmente por Microsoft Research. Esta version no altera la arquitectura ni el entrenamiento: solo reempaqueta los pesos en formatos de coma flotante por bloques (block floating point) que el hardware Tensix procesa de forma nativa.

La innovacion principal reside en la estrategia de cuantizacion mixta: las capas MLP se almacenan en bfloat4_b, las capas de atencion en bfloat8_b y el resto de componentes permanece en bf16. El paquete resultante ocupa 11,03 GB, frente a los aproximadamente 29,3 GB del repositorio completo en safetensors, lo que reduce el peso en mas de un 60 % manteniendo una divergencia KL media de 0,0211821047483 respecto a la referencia BF16 sobre 14.528 posiciones de un conjunto de referencia en ingles y coreano.

El interes actual de esta ficha es doble: por un lado, documenta un caso practico de despliegue de un modelo de razonamiento de gama media en hardware no-GPU (NPU de Tenstorrent); por otro, sirve como referencia de como se preserva la fidelidad numerica cuando se baja a 4 bits en las matrices de proyeccion MLP, que son las de mayor peso computacional y de memoria en un transformer denso. La licencia MIT, heredada del modelo original, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), base Phi-4-reasoning-plus |
| Parametros totales | 14.659.507.200 (~14,7 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 mixta: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16 |
| Idiomas soportados | en (ingles; el conjunto de calibracion KL incluye tambien coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado Tensix BFP), index JSON, quant4.json |
| Tamano empaquetado | 11,03 GB (frente a 29,3 GB del repo completo) |
| Divergencia KL media a BF16 | 0,0211821047483 (14.528 posiciones, referencia EN/KO) |
| Hardware objetivo | Tenstorrent Tensix (tt-metal / ttnn) |
| Libreria | transformers (carga estandar), ttnn para despliegue en NPU |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo original microsoft/Phi-4-reasoning-plus: un transformer decoder-only denso de ~14,7 B parametros, entrenado por Microsoft con un pipeline que combina preentrenamiento sobre datos de alta calidad, ajuste supervisado y optimizacion por preferencias (RLHF/DPO), con enfasis en cadenas de razonamiento largas. El modelo genera un bloque de pensamiento antes de la respuesta final, lo que se refleja en la plantilla de chat y en la recomendacion de `max_new_tokens=4096` de la model card.

Esta version de Xylolabs no reentrena ni modifica el modelo: aplica una cuantizacion post-entrenamiento (PTQ) con un esquema de coma flotante por bloques compatible con Tensix. La decision de diseno clave es granular: las matrices `mlp.down_proj`, `mlp.up_proj` y `mlp.gate_proj` (las de mayor coste en MLP) se comprimen a bfloat4_b, mientras que las proyecciones de atencion se mantienen en bfloat8_b y las normas, embeddings y cabezas permanecen en bf16. El repositorio incluye utilidades `pack_tensix.py` y `verify_grid.py` (procedentes de tensix-bfp-gptq v0.1.0, bajo Apache 2.0) que permiten empaquetar matrices individuales y verificar el round-trip numerico contra PyTorch. El fichero `quant4.json` documenta el formato asignado a cada capa, y `model.safetensors.index.json` mapea cada tensor a su shard.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: el modelo emite un bloque de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento matematico y logico multi-paso, heredado del entrenamiento de Phi-4-reasoning-plus.
- Generacion de codigo y explicacion de codigo, incluyendo trazas de razonamiento sobre algoritmos.
- Respuesta a preguntas factuales y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de seguir instrucciones complejas y descomponer tareas en pasos.
- Soporte de muestreo configurable (temperature, top_k, top_p) y generacion larga (hasta 4096 tokens nuevos recomendados).
- Capacidades multilingues limitadas: la model card declara solo ingles; el conjunto de evaluacion KL incluye coreano como referencia cruzada, pero no se garantiza calidad en otros idiomas.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion proporcionada.

## Casos de uso

- Razonamiento asistido en entornos con NPU Tenstorrent: el modelo se carga en Tensix mediante ttnn, lo que permite ejecutar un modelo de 14,7 B en hardware no-GPU con un paquete de 11 GB, util para laboratorios que ya disponen de aceleradores Tenstorrent.
- Generacion de codigo con traza de razonamiento: el modo de pensamiento permite obtener explicaciones paso a paso junto al codigo, adecuado para revisiones de PR o documentacion tecnica automatizada.
- Tutoria y explicacion de problemas matematicos: el bloque de pensamiento hace visible el razonamiento intermedio, lo que resulta util en herramientas educativas que muestran el proceso, no solo el resultado.
- Prototipado de agentes de razonamiento en ingles: la plantilla de chat y la generacion larga permiten construir pipelines de cadena de pensamiento para tareas de planificacion.
- Evaluacion comparativa de cuantizacion: el repositorio incluye BENCHMARKS.md con la divergencia KL frente a BF16, lo que lo convierte en un banco de pruebas para estudiar el impacto de BFP4 en un modelo de razonamiento.
- Despliegue en infraestructura de bajo consumo: al reducir el peso a 11 GB y ejecutarse en NPU, encaja en escenarios donde el consumo energetico o la ausencia de GPU dedicada son restrictivos.
- Investigacion sobre formatos block floating point: util para quienes estudian la fidelidad numerica de bfloat4_b frente a bf16 en capas MLP de transformers densos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento proporcionado es la divergencia KL frente a BF16:

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 |
| Conjunto de referencia | 16 secuencias en ingles y coreano |
| Tamano empaquetado | 11,03 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo principal: NPU Tenstorrent Tensix, mediante tt-metal y ttnn (no GPU convencional).
- VRAM/RAM estimada en GPU: el paquete empaquetado ocupa 11,03 GB; al cargarse con `dtype="bfloat16"` y `device_map="auto"` en transformers, el consumo efectivo en GPU se aproxima al del modelo base en bf16 (~29 GB), por lo que no cabe en GPUs consumer de 24 GB sin cuantizacion adicional en el runtime de PyTorch.
- GPU recomendadas para la ruta transformers: A100 40/80 GB, H100, o GPUs de 48 GB o mas; en consumer, solo configuraciones con suficiente memoria tras de-cuantizar.
- Despliegue en Tensix: requiere `ttnn.open_device`, conversion a `ttnn.TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`; el repo incluye `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Opciones de despliegue: transformers (ruta de referencia), ttnn/tt-metal (ruta nativa Tensix). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tensix-BFP4-MLP (este) | 14,7 B | no disponible | BFP4 mixta (MLP bfloat4_b, atencion bfloat8_b) | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-reasoning-plus (base) | 14,7 B | no disponible | bf16 | MIT | GPU |
| Phi-4 (base no reasoning) | ~14,7 B | no disponible | bf16 y varias | MIT | GPU |
| Modelos de razonamiento de ~14 B en GPU (p. ej. Qwen de tamano similar) | ~14 B | no disponible | multiples | variable | GPU |

La comparativa se limita a la familia Phi-4 porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con alternativas. La diferencia clave frente al modelo base es el formato de pesos y el hardware objetivo, no la calidad del modelo en si.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,021 frente a BF16; en tareas de razonamiento largo, esa divergencia puede acumularse y degradar respuestas finales.
- El modelo solo declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado y puede producir respuestas de menor calidad.
- Riesgo de alucinacion inherente al modelo base, especialmente en modo de razonamiento largo con generacion de hasta 4096 tokens.
- La licencia MIT permite uso comercial, pero se recomienda revisar NOTICE y CODE_LICENSE para las utilidades empaquetadas (Apache 2.0) y citar el modelo original de Microsoft.
- El despliegue nativo requiere hardware Tenstorrent Tensix y el stack tt-metal/ttnn; no es un modelo pensado para GPU convencional con cuantizacion de 4 bits en runtime.
- La ruta de carga con transformers en bf16 puede superar la memoria de GPUs consumer, ya que el empaquetado BFP no se de-cuantiza automaticamente en PyTorch.
- No se documentan capacidades de tool calling, vision ni audio; asumir su presencia seria un error.
- El repositorio tiene pocas descargas (158) y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
