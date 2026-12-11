# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-mini-reasoning realizada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitectura NPU de la familia tt-metal/ttnn). No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de pesos del modelo base de Microsoft (4.450.618.368 parametros) en formatos de bloque en coma flotante (block floating point) bfloat4_b y bfloat8_b, disenados para el motor de tiles de Tensix.

El interes de esta publicacion radica en que permite ejecutar un modelo de razonamiento de 4.4B parametros sobre hardware no-GPU de Tenstorrent, con un peso empaquetado de 3,444 GB (formato bfp4) o 4,689 GB (bfp4-packed con tiles de Tensix), frente a los aproximadamente 8-9 GB que ocuparia el modelo en bf16. La cuantizacion aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto en bf16, con una divergencia medida de KL media de 1,162884 respecto a bf16 sobre 16.192 posiciones de texto en ingles y coreano.

El modelo hereda las capacidades de razonamiento del Phi-4-mini-reasoning original (generacion de texto, razonamiento multi-paso, matematicas y codigo), pero su publico objetivo es muy concreto: desarrolladores que despliegan sobre hardware Tenstorrent y necesitan pesos ya empaquetados para el runtime tensix-runner o para el flujo ttnn. La licencia es MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de microsoft/Phi-4-mini-reasoning); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); variantes bfp4 y bfp4-packed |
| Idiomas soportados | en (ingles); el benchmark KL incluye tambien texto en coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp4-packed/), con metadatos quant4.json y pack_tensix.py para empaquetado en tiles Tensix |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-mini-reasoning, un transformer denso de 4,45B parametros especializado en razonamiento. Esta publicacion no entrena el modelo: parte de los pesos del modelo base y aplica una cuantizacion post-entrenamiento de tipo block floating point, con un esquema asimetrico por capas. Las proyecciones del MLP se almacenan en bfloat4_b, mientras que las proyecciones de atencion se mantienen en bfloat8_b para preservar mas precision en el mecanismo de atencion; el resto de tensores permanece en bf16.

El proceso de cuantizacion se documenta en el repositorio tensix-bfp-gptq de Xylolabs, que incluye scripts pack_tensix.py y verify_grid.py (Apache-2.0) para empaquetar las matrices en tiles de Tensix y verificar la equivalencia tensor a tensor. La validacion reportada compara los pesos empaquetados con los del grid folder y confirma identidad salvo el signo de cero (-0.0 se carga como +0.0). La calidad se mide con divergencia KL media frente a bf16 sobre 16.192 posiciones de WikiText-2 (ingles) y Wikipedia en coreano, con un valor de 1,162884 para ambas carpetas bfp4. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion de su dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas, con soporte de cadenas de razonamiento (el modelo base usa etiquetas think para el modo de pensamiento).
- Generacion de codigo, incluyendo explicaciones y refactorizaciones.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque el benchmark de cuantizacion incluye coreano.
- Inferencia sobre aceleradores Tenstorrent Tensix mediante ttnn y tensix-runner.
- Carga directa en transformers con dtype bfloat16 y device_map auto para el flujo estandar.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4-packed/ con tensix-runner para ejecutar el modelo sobre NPUs Tensix sin GPU, aprovechando el empaquetado en tiles y el menor footprint de memoria.
- Razonamiento asistido en entornos con recursos limitados: usar el modelo cuantizado para tareas de razonamiento multi-paso y matematicas donde el presupuesto de memoria impide cargar el modelo en bf16 completo.
- Prototipado de pipelines de razonamiento en transformers: cargar bfp4/ con AutoModelForCausalLM y dtype bfloat16 para validar respuestas antes de migrar al runtime Tensix.
- Generacion y revision de codigo en herramientas internas: el modelo puede producir fragmentos de codigo y explicaciones, integrable en editores o scripts de automatizacion.
- Educacion y tutoria tecnica: responder preguntas de matematicas y logica con cadenas de razonamiento, en ingles, para asistentes de estudio.
- Investigacion en cuantizacion: usar los pesos y scripts de verificacion como referencia para estudiar el impacto de bfloat4_b/bfloat8_b en la calidad del modelo, comparando la KL reportada.
- Evaluacion de hardware alternativo: medir latencia y throughput en Tensix frente a GPU para decidir el destino de despliegue de un modelo de 4,4B parametros.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye metricas de fidelidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | bfp4/ | bfp4-packed/ |
|---|---|---|
| Tamano empaquetado (GB) | 3,444 | 4,689 |
| KL media a BF16 | 1,162884 | 1,162884 |
| Posiciones evaluadas | 16.192 (WikiText-2 test + Wikipedia coreano) | 16.192 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo en bf16 ronda los 8-9 GB; la version bfp4 ocupa 3,444 GB empaquetada y la bfp4-packed 4,689 GB, mas overhead de runtime.
- GPU: no es el destino principal; puede cargarse en GPU consumer con al menos 10-12 GB de VRAM para el flujo transformers en bf16 (por ejemplo, RTX 4080/4090) o menos si se usa la variante cuantizada.
- Hardware objetivo: aceleradores Tenstorrent Tensix (NPU), mediante ttnn y tensix-runner 1cd8d64 o posterior.
- Cabe en GPU consumer: si, en tarjetas con 10 GB o mas para el flujo bf16; la variante cuantizada reduce el requisito.
- Opciones de despliegue: transformers (AutoModelForCausalLM), ttnn (tt-metal), tensix-runner, scripts pack_tensix.py y verify_grid.py. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del acelerador Tensix concreto y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tensix-BFP4-MLP (este) | 4,45B | no disponible | bfloat4_b/bfloat8_b para Tensix | MIT | Hugging Face, 210 descargas |
| microsoft/Phi-4-mini-reasoning | 4,45B | no disponible | bf16 original | MIT | Hugging Face (modelo base) |
| Phi-4-mini (variante estandar) | ~3,8B | no disponible | multiples | MIT | Hugging Face |

La comparativa se limita al ecosistema Phi-4-mini porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con alternativas de otros fabricantes. La diferencia clave frente al modelo base es el formato de pesos y el destino de hardware, no la capacidad del modelo.

## Limitaciones y advertencias

- Modelo cuantizado: la KL media de 1,162884 frente a bf16 implica una degradacion medible en la distribucion de salida; puede afectar a tareas de razonamiento sensibles a la precision.
- Idioma: la model card declara solo ingles; el uso en castellano no esta validado y puede degradar la calidad.
- Hardware especifico: el empaquetado en tiles de Tensix requiere tensix-runner 1cd8d64 o posterior; fuera de ese runtime, debe usarse la carpeta bfp4/ con transformers.
- Riesgo de alucinacion: inherente a los modelos de razonamiento de este tamano; no se documentan mitigaciones especificas.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada; conviene consultar la model card del modelo base antes de disenar prompts largos.
- Tool calling y agentes: no se documenta soporte explicito; no asumir su disponibilidad en produccion.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de cambios en NOTICE y citar el modelo base microsoft/Phi-4-mini-reasoning.
- Madurez: 210 descargas y 0 likes; ecosistema pequeno, con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
