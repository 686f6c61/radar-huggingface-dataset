# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs, orientada específicamente a la ejecución sobre NPUs Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de pesos cuantizados en formatos de bloque de coma flotante (BFP4 y BFP8) que aprovechan los formatos nativos bfloat4_b y bfloat8_b del hardware Tensix mediante la pila tt-metal/ttnn. El modelo conserva la licencia Apache 2.0 del modelo base y está pensado para despliegues en aceleradores Tenstorrent, no en GPU convencionales.

El modelo base Qwen3.5-9B-Base es un transformer multimodal (pipeline image-text-to-text) de aproximadamente 9.650 millones de parámetros, preentrenado pero no ajustado por instrucciones. Esta cuantización mantiene esa naturaleza: es un modelo de continuación de texto que conserva la plantilla de chat del tokenizer, pero no ha recibido alineación con RLHF ni DPO. Su relevancia actual radica en que permite ejecutar un modelo de casi 10.000 millones de parámetros en hardware Tensix con un tamaño empaquetado de entre 8 y 13 GB según el formato, lo que reduce drásticamente los requisitos de memoria frente a los pesos en BF16.

La publicación incluye cuatro carpetas: BFP4 y BFP8, cada una en versión descomprimida y empaquetada como tiles Tensix. La carpeta BFP4 pesa 7,965 GB empaquetada y presenta una divergencia media de KL de 0,02453 frente a BF16; la BFP8 pesa 11,422 GB con una KL media de 0,00064. Estas métricas permiten evaluar el compromiso entre compresión y fidelidad numérica antes de desplegar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con componentes DeltaNet; arquitectura exacta del base no detallada en la informacion proporcionada |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); atención, MLP y DeltaNet en BFP4 o BFP8 según carpeta; DeltaNet a/b en bfloat8_b en la variante BFP4; resto en bf16/float32 |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas descomprimidas) y tiles Tensix empaquetados (carpetas `-packed`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura transformer con componentes DeltaNet, según se desprende de la descripción de las capas cuantizadas (atención, MLP y DeltaNet). La cuantización de Xylolabs aplica formatos de bloque de coma flotante propios del hardware Tensix: en la variante BFP4, las matrices de atención, MLP y DeltaNet se almacenan en bfloat4_b, mientras que los parámetros a/b de DeltaNet se mantienen en bfloat8_b para preservar estabilidad numérica; el resto de tensores permanece en bf16 o float32. En la variante BFP8, atención, DeltaNet y MLP se guardan directamente en bfloat8_b.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO; la model card indica explícitamente que se trata del modelo preentrenado, sin ajuste por instrucciones. La innovación técnica principal de esta publicación no reside en el entrenamiento, sino en el procedimiento de cuantización y empaquetado: las carpetas `-packed` almacenan los mismos pesos que las descomprimidas pero como bytes de tiles Tensix, cargables con tensix-runner (commit 1cd8d64 o posterior). La verificación tensor a tensor confirma que los valores empaquetados son idénticos a los de la carpeta en rejilla salvo por el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión de la carpeta original son aplicables a la empaquetada.

## Capacidades

- Generación de texto y continuación de secuencias: el modelo es de tipo base, por lo que su función principal es predecir el siguiente token, no seguir instrucciones.
- Procesamiento multimodal image-text-to-text, según el pipeline declarado en Hugging Face.
- Componentes DeltaNet integrados en la arquitectura, orientados a modelar dependencias de secuencia de forma eficiente.
- Soporte de cuantización BFP4 y BFP8 con precisión controlada y métricas KL publicadas frente a BF16.
- Compatibilidad con la pila Tenstorrent: tt-metal, ttnn, tt-forge y tensix-runner.
- Capacidad de ejecución en GPU/CPU mediante Transformers cargando las carpetas descomprimidas en bfloat16.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües no detalladas; la evaluación de fidelidad cubre inglés y coreano.

## Casos de uso

- Despliegue en NPUs Tenstorrent Wormhole y Blackhole: el modelo está cuantizado específicamente para los formatos nativos bfloat4_b y bfloat8_b de Tensix, lo que permite ejecutar un modelo de 9.650 millones de parámetros en aceleradores Tenstorrent con un footprint de 8 a 13 GB según la carpeta elegida.
- Investigación en cuantización de bloque: las métricas KL publicadas (0,02453 para BFP4 y 0,00064 para BFP8 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano) permiten estudiar el impacto de la precisión reducida en la fidelidad de la distribución de salida.
- Fine-tuning sobre modelo base: al ser un modelo preentrenado y no instruido, es adecuado como punto de partida para ajuste supervisado o experimentos de in-context learning, tal como indica la model card del modelo base.
- Evaluación de hardware Tensix en pipelines de CI: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar matrices y verificar la ida y vuelta de valores contra el dispositivo, útil para validar despliegues antes de producción.
- Generación de texto en entornos con memoria limitada: la carpeta BFP4 empaquetada ocupa 9,377 GB, lo que facilita su carga en dispositivos con DRAM restringida frente a los pesos en BF16.
- Comparación de formatos de cuantización: disponer de BFP4 y BFP8 en el mismo repositorio permite medir el compromiso entre tamaño, latencia y divergencia KL en un mismo hardware y conjunto de evaluación.
- Experimentación multimodal: el pipeline image-text-to-text del modelo base permite explorar tareas de descripción de imágenes o razonamiento visual, siempre que se valide la fidelidad de la cuantización en esas modalidades.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 7,965 | 11,422 |
| Tamano empaquetado como tiles (GB) | 9,377 | 12,833 |
| KL media frente a BF16 | 0,02453 | 0,00064 |
| Cobertura de la evaluacion KL | 8.188 posiciones de WikiText-2 test y Wikipedia en coreano | 8.188 posiciones de WikiText-2 test y Wikipedia en coreano |
| Limite de referencia | 1,5 veces la KL de Q4_K_M | 1,5 veces la KL de Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparación completa con rivales, pero los valores concretos de esas comparaciones no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: entre 7,965 GB (BFP4 empaquetado) y 12,833 GB (BFP8 empaquetado como tiles); la carpeta BFP4 descomprimida ocupa 9,377 GB y la BFP8 descomprimida 11,422 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal, ttnn y tt-forge.
- GPU convencionales: las carpetas descomprimidas pueden cargarse con Transformers en bfloat16 con `device_map="auto"`, lo que requiere aproximadamente 19-20 GB de memoria para los pesos en BF16, además de overhead; cabe en GPUs de 24 GB como la RTX 4090 o la A10G, y con holgura en A100 y H100.
- Opciones de despliegue: Transformers para las carpetas descomprimidas; tensix-runner (commit 1cd8d64 o posterior) para las carpetas empaquetadas como tiles; la model card del modelo base menciona compatibilidad con vLLM y SGLang para los artefactos originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 (este) | 9.653.104.368 | no disponible | Apache 2.0 | BFP4/BFP8 para Tensix; safetensors | Cuantizacion especifica para NPUs Tenstorrent |
| Qwen/Qwen3.5-9B-Base | 9.653.104.368 (aproximado) | no disponible | Apache 2.0 | BF16 safetensors; GPU/CPU | Modelo base original, sin cuantizar |
| Cuantizaciones GGUF Q4_K_M del mismo base | no disponible | no disponible | Apache 2.0 | GGUF; llama.cpp | Referencia de KL usada en la model card (1,5 veces su valor como límite) |
| Otras cuantizaciones BFP para Tensix | no disponible | no disponible | no disponible | BFP4/BFP8 | No se detallan alternativas concretas en la informacion disponible |

## Limitaciones y advertencias

- El modelo es base y no está ajustado por instrucciones: no debe esperarse que siga instrucciones ni mantenga diálogos coherentes sin fine-tuning previo.
- Riesgo de alucinación inherente a un modelo de lenguaje preentrenado; la cuantización BFP4 añade una divergencia media de KL de 0,02453 frente a BF16, lo que puede amplificar errores en generaciones largas.
- La evaluación de fidelidad KL se limita a 8.188 posiciones de inglés y coreano; no hay garantías sobre otros idiomas ni sobre dominios especializados.
- La cuantización está diseñada para hardware Tensix; ejecutarla en GPU requiere usar las carpetas descomprimidas en bfloat16, lo que anula la ventaja de compresión.
- El signo del cero no se preserva en las carpetas empaquetadas (-0.0 se carga como +0.0); aunque la model card indica que los valores son idénticos salvo este detalle, conviene verificarlo en pipelines sensibles a la representación numérica.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en NOTICE y la atribución correspondiente.
- No se documentan sesgos específicos, límites de contexto ni restricciones de idioma más allá de lo indicado; estos datos deben consultarse en la model card del modelo base.
- El repositorio tiene 178 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md (referenciado en la model card, no incluido en la información proporcionada): https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
