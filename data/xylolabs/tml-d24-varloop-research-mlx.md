# Xylolabs/TML-d24-varloop-research-MLX

## Resumen

TML-d24-varloop-research MLX es una conversión al formato MLX del modelo multimodal thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs. Está pensada para ejecutarse con la librería `mlx-lm` en hardware Apple Silicon, e incorpora la torre de visión del modelo original pero omite la cabeza de predicción multi-token. La arquitectura es de tipo MoE (mixture of experts) con capas en bucle, identificada en los metadatos como `inkling2_loop`: las capas 6 a 17 se ejecutan de forma iterada tres veces según la configuración incluida.

El modelo resuelve el problema de desplegar un modelo multimodal de gran contexto en equipos de sobremesa con memoria unificada. Con un peso total de 18,09 GB tras cuantización mixta (expertos en NVFP4 y MXFP8, atención, embeddings y cabeza LM en 8 bits), permite manejar ventanas de contexto que van desde 200K hasta 1.024K tokens según la memoria disponible. La licencia es Apache 2.0, sujeta además a la política de uso aceptable de Thinking Machines.

Es relevante ahora porque demuestra un pipeline de cuantización agresiva sobre una arquitectura experimental (capas en bucle, MoE, multimodal) manteniendo una fidelidad alta frente a la referencia BF16: 97,4 % de coincidencia top-1 en WikiText-2 y divergencia KL de 0,0033. El recuento de parámetros no está verificado y no debe inferirse de él el tamaño del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (`inkling2_loop`); capas 6 a 17 iteradas 3 veces; torre de visión incluida |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible (es MoE, pero no se publica el número de expertos activos) |
| Longitud de contexto | hasta 1.024K tokens (máximo del modelo); 200K con 36 GB, 469K con 48 GB, 826K con 64 GB, 1.024K con 96 GB o más |
| Tipos de cuantizacion | Expertos NVFP4 y MXFP8; atención, embeddings y cabeza LM en 8 bits (afín); 4-bit indicado en tags |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y una innovación estructural poco habitual: un bloque de capas en bucle. Según la model card, las capas 6 a 17 se ejecutan tres pasadas en cada inferencia, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. La arquitectura se etiqueta como `inkling2_loop` y no es reconocida por `mlx-lm` 0.32.2; se necesita el pull request 2086 (commit `0c4c99192230f1943dd468d297f0b8a64ae7b7c2`) para cargarla. El modelo original incluye una cabeza de predicción multi-token que esta conversión elimina, y conserva la torre de visión, por lo que procesa entradas de imagen y texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión a MLX mantiene los expertos sin cambios y aplica cuantización afín de 8 bits al resto de capas lineales; el resultado son 18,09 GB de pesos. La model card reporta la fidelidad de esta cuantización frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y held-out), con KL entre 0,0029 y 0,0196 y coincidencia top-1 entre 96,7 % y 97,5 %.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión está incluida en los pesos.
- Razonamiento de varios pasos, potenciado por las capas en bucle que reutilizan el mismo bloque tres veces.
- Contexto muy largo: hasta 1.024K tokens en configuraciones de memoria alta.
- Capacidad de mezcla de expertos (MoE) para activar solo una fracción de los parámetros por token (el número exacto no está disponible).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta modo de pensamiento explícito ni capacidades de audio.

## Casos de uso

- Análisis de documentos extensos en local: con 826K o 1.024K tokens de contexto en un Mac Studio de 64 GB o más, se puede cargar un corpus completo (informes, expedientes, libros) y hacer preguntas sobre él sin trocear.
- Asistente multimodal de escritorio: al conservar la torre de visión, permite describir capturas, diagramas o gráficos y mantener una conversación sobre ellos, todo en hardware Apple Silicon sin enviar datos a la nube.
- Investigación sobre arquitecturas en bucle: sirve como banco de pruebas reproducible para estudiar el efecto de las pasadas iteradas en las capas 6 a 17 sobre calidad y latencia.
- Prototipado de agentes con contexto largo: la ventana de hasta 1M tokens permite mantener historiales de conversación y trazas de herramientas muy extensos, aunque el soporte de tool calling no esté documentado.
- Evaluación de cuantización mixta: el modelo es un caso práctico de cómo NVFP4/MXFP8 en expertos y 8 bits en el resto preserva la fidelidad (KL de 0,0033 en WikiText-2), útil para validar pipelines de compresión.
- Despliegue privado en entornos con requisitos de soberanía del dato: al ejecutarse con `mlx-lm` en un equipo local y con licencia Apache 2.0, encaja en escenarios donde no se permite salida a servicios externos.
- Generación de resúmenes de documentación técnica con imágenes intercaladas, aprovechando la entrada combinada de texto e imagen.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,003331 | 97,436 % |
| Chat | 0,019627 | 96,696 % |
| Held-out | 0,002881 | 97,520 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 18,09 GB en el formato cuantizado publicado.
- Memoria unificada mínima recomendada: 36 GB para contexto de 200K.
- 48 GB: contexto de 469K; 64 GB: 826K; 96 GB o más: 1.024K (máximo del modelo).
- Hardware de referencia en la model card: Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB).
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta conversión, que es específica de MLX.
- Despliegue: `mlx-lm` con el pull request 2086; comandos `mlx_lm.generate` y `mlx_lm.chat`.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE multimodal con capas en bucle para MLX) ni datos de rendimiento en tareas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño o VRAM.
- Requiere una versión concreta de `mlx-lm` (PR 2086); la versión estable 0.32.2 no carga la arquitectura.
- Exclusivo de Apple Silicon: no hay pesos GGUF ni soporte para CUDA en esta conversión.
- Se ha eliminado la cabeza de predicción multi-token del modelo original, lo que puede afectar a usos que dependan de ella.
- Licencia Apache 2.0 con la política de uso aceptable de Thinking Machines como restricción adicional; conviene revisarla antes de uso comercial.
- Riesgo de alucinación y sesgos no evaluados en la información disponible; no hay datos de seguridad ni de evaluación de sesgos.
- Modelo etiquetado como "research": no hay garantías de robustez para producción.
- El contexto máximo real depende de la memoria disponible; superar el límite provoca fallos o degradación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio MLX: https://github.com/ml-explore/mlx
- Pull request de mlx-lm que añade la arquitectura: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
