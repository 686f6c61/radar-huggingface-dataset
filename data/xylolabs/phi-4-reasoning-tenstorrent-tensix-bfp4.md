# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo microsoft/Phi-4-reasoning, adaptada por Xylolabs para ejecutarse sobre aceleradores Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una redistribucion de pesos optimizada para el hardware NPU de Tenstorrent, empleando formatos de coma flotante en bloque (block floating point) propietarios de la plataforma: bfloat4_b para las capas MLP y bfloat8_b para las capas de atencion, manteniendo el resto en bf16.

El modelo base, Phi-4-reasoning, es un transformer de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) desarrollado por Microsoft, orientado a tareas de razonamiento con generacion de bloques de pensamiento antes de la respuesta final. Esta version cuantizada conserva esa capacidad de razonamiento y reduce el peso empaquetado a unos 11 GB, lo que facilita su despliegue en hardware de inferencia dedicado.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de cuantizacion especifica para aceleradores no-GPU (en este caso, las NPU Tensix de Tenstorrent), un nicho creciente para despliegues de inferencia de bajo consumo. La licencia MIT del modelo base se mantiene, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: microsoft/Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); carpeta bfp4-packed con mismos valores en tiles Tensix |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp4-packed/) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 14,7 mil millones de parametros desarrollado por Microsoft, entrenado presumiblemente con datos de razonamiento de alta calidad y ajuste por preferencias (los detalles exactos de entrenamiento no se recogen en la informacion disponible). Esta version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ con formatos de bloque) sobre los pesos originales, preservando la arquitectura y el comportamiento del modelo base.

La innovacion tecnica principal es el uso de block floating point (BFP) adaptado a las unidades Tensix de Tenstorrent. Las capas MLP se cuantizan a bfloat4_b (4 bits por valor con exponente compartido por bloque) y las capas de atencion a bfloat8_b, mientras que el resto de componentes permanece en bf16. La divergencia respecto al modelo BF16 original se mide con KL divergence: 0,015808 sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). La carpeta bfp4-packed almacena los mismos valores en formato de tiles Tensix y requiere tensix-runner 1cd8d64 o posterior para cargarse.

## Capacidades

- Generacion de texto con razonamiento explicito: el modelo escribe un bloque de pensamiento (etiquetas think) antes de emitir la respuesta final.
- Razonamiento multi-paso y resolucion de problemas complejos, heredado del modelo base Phi-4-reasoning.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Phi-4-reasoning; no se detallan metricas en la informacion disponible).
- Soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo (aunque la evaluacion KL incluye texto coreano).
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion proporcionada.
- Inferencia optimizada para NPU Tensix de Tenstorrent mediante ttnn y tt-metal.

## Casos de uso

- Despliegue de razonamiento en hardware Tensix: el modelo esta disenado para ejecutarse sobre NPU de Tenstorrent, lo que permite inferencia de un modelo de 14,7B en aceleradores de bajo consumo energetico en lugar de GPU.
- Asistentes de razonamiento tecnico: gracias al bloque de pensamiento previo a la respuesta, es adecuado para tareas de analisis paso a paso en entornos de desarrollo.
- Procesamiento por lotes en ingles: generacion de texto y resumenes en pipelines offline donde el idioma principal sea el ingles.
- Prototipado de soluciones edge con Tenstorrent: el tamano empaquetado de 11 GB facilita la carga en dispositivos con memoria limitada frente al modelo BF16 completo.
- Educacion e investigacion sobre cuantizacion BFP: el repositorio incluye scripts (pack_tensix.py, verify_grid.py) para empaquetar y verificar pesos en formato Tensix, util para estudiar el impacto de la cuantizacion.
- Evaluacion comparativa de precision: la metrica KL publicada permite a investigadores medir la degradacion de calidad frente al modelo BF16 en tareas de texto en ingles y coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento publicado es la divergencia KL respecto a BF16:

| Metrica | Valor |
|---|---|
| KL medio a BF16 (bfp4/) | 0,015808 |
| Posiciones evaluadas | 14.528 (WikiText-2 test + Wikipedia coreano) |
| Tamano empaquetado (bfp4/) | 11,034 GB |
| Tamano empaquetado (bfp4-packed/) | 11,042 GB |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 11 GB para los pesos empaquetados en BFP4; el modelo completo en BF16 requeriria unos 29 GB (14,7B parametros x 2 bytes).
- Hardware objetivo: NPU Tensix de Tenstorrent (via ttnn, tt-metal y tt-forge), no GPU convencional.
- Cabe en GPU de consumo: si, con cuantizacion adicional a 4 bits (por ejemplo, GGUF Q4) cabria en GPUs de 12-16 GB como RTX 4070/4080; en BF16 requeriria GPUs de 24 GB o mas (RTX 4090, A100 40GB).
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; transformers con device_map="auto" para carga en GPU/CPU; llama.cpp u Ollama requeririan conversion adicional a GGUF (no incluida en el repo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4 | 14,7B | no disponible | MIT | Tensix (Tenstorrent) | Cuantizado BFP4, 11 GB |
| microsoft/Phi-4-reasoning | 14,7B | no disponible | MIT | GPU/CPU | Modelo base en BF16, ~29 GB |
| Phi-4 (Microsoft) | 14,7B | no disponible | MIT | GPU/CPU | Predecesor sin modo razonamiento explicito |
| Modelos de razonamiento de ~14B (generico) | ~14B | variable | variable | GPU | Alternativas como Qwen o DeepSeek-R1-Distill; datos no disponibles en esta ficha |

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para hardware Tensix de Tenstorrent; su uso en GPU requiere conversion o carga en BF16, lo que anula la ventaja de tamano.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,015808) respecto al modelo BF16; puede degradar tareas sensibles a la precision numerica.
- Idioma: la metadata declara solo ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de razonamiento largo.
- El bloque de pensamiento previo a la respuesta incrementa el consumo de tokens y la latencia.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web, es probable que herede sesgos del corpus original.
- Licencia MIT: permite uso comercial, pero se recomienda revisar NOTICE y CODE_LICENSE (Apache-2.0 para los scripts) para cumplir con las atribuciones.
- El repo tiene 0 likes y 160 descargas, lo que sugiere poca validacion comunitaria; conviene verificar los pesos antes de usos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
