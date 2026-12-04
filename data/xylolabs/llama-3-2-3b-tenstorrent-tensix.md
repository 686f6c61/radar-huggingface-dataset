# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una distribucion cuantizada del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs, especificamente empaquetada para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo mantiene la arquitectura y los pesos del transformer denso original de Meta, pero transforma las capas de atencion y MLP a formatos de coma flotante en bloque (block floating point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b.

El problema que resuelve es la falta de pesos nativos en formatos que el silicio Tensix procesa de forma eficiente. En lugar de ejecutar un modelo bf16 generico sobre la NPU, esta version ofrece dos carpetas (bfp4 y bfp8) con pesos ya empaquetados y herramientas de verificacion (pack_tensix.py, verify_grid.py) extraidas del repositorio tensix-bfp-gptq v0.1.0. El resultado es un modelo de 3B parametros con huella reducida (2,374 GB en bfp4 y 3,783 GB en bfp8, frente a 6,42 GB en bf16) y una degradacion controlada medida en divergencia KL respecto a bf16.

Es relevante para desarrolladores que trabajan con hardware Tenstorrent y necesitan desplegar generacion de texto en NPUs de bajo consumo, asi como para quienes investigan tecnicas de cuantizacion BFP. El modelo es base (no instruct), no incluye plantilla de chat y esta pensado para continuacion de texto, no para conversacion directa sin ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), pesos cuantizados a block floating point (BFP) para Tensix |
| Parametros totales | 3B (heredados de Llama-3.2-3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (bfp4) y bfloat8_b (bfp8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados para Tensix; carpetas bfp4/ y bfp8/ |
| Tamano empaquetado | bfp4: 2,374 GB; bfp8: 3,783 GB; bf16 original: 6,42 GB; Q4_K_M llama.cpp: 2,019 GB |
| Divergencia KL media vs BF16 | bfp4: 0,0440; bfp8: 0,0009; Q4_K_M: 0,0327 |
| Modelo base | meta-llama/Llama-3.2-3B |
| Tamano del repositorio | 12,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer denso decoder-only con atencion multi-cabeza agrupada (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta sobre un corpus multilingue con tecnicas de alineacion supervisada y RLHF. Esta distribucion no reentrena ni modifica la arquitectura: parte de los pesos oficiales y aplica cuantizacion post-entrenamiento.

La innovacion tecnica reside en el esquema de cuantizacion BFP: en lugar de escalas por canal o por grupo, se agrupan bloques de valores y se comparte un exponente comun, lo que encaja con las unidades de computo Tensix. Las capas de atencion y MLP se convierten a bfloat4_b o bfloat8_b, mientras que el resto de tensores permanece en bf16. El autor reporta la divergencia KL frente a la referencia bf16, lo que permite cuantificar la perdida de fidelidad de cada formato. El empaquetado y la verificacion se realizan con las herramientas del repositorio tensix-bfp-gptq v0.1.0 (licencia Apache 2.0), que incluyen scripts para empaquetar los pesos en la rejilla Tensix y verificar el round-trip de los valores empaquetados.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados de Llama 3.2 3B.
- Generacion de codigo basica, limitada por el tamano de 3B parametros.
- Capacidades multilingues: principalmente ingles y coreano segun los metadatos del modelo.
- Ejecucion sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) con pesos preempaquetados.
- Verificacion de integridad de pesos empaquetados mediante verify_grid.py.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Despliegue en NPUs Tenstorrent: cargar la carpeta bfp4 o bfp8 en un acelerador Wormhole o Blackhole para generacion de texto con bajo consumo energetico, aprovechando que los pesos ya estan en el formato nativo del silicio.
- Prototipado de cuantizacion BFP: usar las dos carpetas y la metrica de divergencia KL para estudiar el compromiso entre tamano y fidelidad en un modelo de 3B.
- Continuacion de texto en ingles: emplear el modelo como base para tareas de autocompletado o generacion de parrafos donde no se requiera formato conversacional.
- Generacion asistida en coreano: aprovechar el soporte declarado de coreano para tareas de continuacion de texto en ese idioma, con validacion previa de calidad por la cuantizacion.
- Investigacion en hardware alternativo: comparar el rendimiento de bfp4 frente a Q4_K_M (llama.cpp) en terminos de KL (0,0440 frente a 0,0327) para decidir el formato segun el objetivo de fidelidad.
- Pipeline de verificacion: integrar pack_tensix.py y verify_grid.py en un flujo de CI para comprobar que los pesos empaquetados se reconstruyen correctamente antes de desplegarlos en produccion.
- Base para fine-tuning ligero: partir de los pesos bfp8 (KL 0,0009, casi identico a bf16) como punto de partida para ajustes posteriores en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la divergencia KL media frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 | 2,374 | 0,0440 |
| bfp8 | 3,783 | 0,0009 |
| bf16 (original) | 6,42 | 0 |
| Q4_K_M (llama.cpp) | 2,019 | 0,0327 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano empaquetado es de 2,374 GB (bfp4) y 3,783 GB (bfp8), mas overhead de ejecucion.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- GPU consumer: no es el objetivo del modelo; puede cargarse en GPUs con suficiente memoria usando transformers y dtype bfloat16, pero pierde la ventaja del empaquetado Tensix.
- Despliegue: transformers (AutoModelForCausalLM) para pruebas; en Tensix mediante pack_tensix.py y verify_grid.py del repositorio tensix-bfp-gptq v0.1.0.
- vLLM, llama.cpp, Ollama y TGI: no se documenta soporte en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix (bfp4) | 3B | no disponible | BFP4 Tensix | Llama 3.2 | Hugging Face, 119 descargas |
| Llama-3.2-3B (original) | 3B | no disponible | bf16 safetensors | Llama 3.2 | Hugging Face (Meta) |
| Q4_K_M de Llama-3.2-3B (llama.cpp) | 3B | no disponible | GGUF Q4_K_M | Llama 3.2 | Ecosistema llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de 3B para contraste. El dato diferencial es la KL: bfp4 (0,0440) es menos fiel que Q4_K_M (0,0327) pero ocupa mas espacio empaquetado (2,374 GB frente a 2,019 GB), mientras que bfp8 (0,0009) es practicamente indistinguible de bf16 a cambio de mayor tamano.

## Limitaciones y advertencias

- Es un modelo base: no incluye plantilla de chat ni alineacion conversacional; usarlo directamente como asistente producira continuaciones de texto, no respuestas.
- La cuantizacion bfp4 introduce una divergencia KL de 0,0440 frente a bf16, superior a la de Q4_K_M (0,0327); puede degradar tareas sensibles a la fidelidad.
- El soporte de idiomas declarado es limitado (en, ko); el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 3B parametros y a la cuantizacion.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y una Acceptable Use Policy que deben revisarse antes de desplegar en produccion.
- El modelo esta optimizado para hardware Tenstorrent; fuera de esa plataforma pierde su principal ventaja y requiere conversion o carga en bf16.
- Las herramientas pack_tensix.py y verify_grid.py tienen licencia Apache 2.0, distinta de la del modelo.
- No se documentan garantias de latencia ni throughput para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/LICENSE
