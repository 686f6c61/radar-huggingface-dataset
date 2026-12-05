# tiny-random/inkling-2

## Resumen

tiny-random/inkling-2 es un modelo de prueba de inicialización aleatoria derivado de thinkingmachines/Inkling-2-Small, publicado por el usuario tiny-random. No se trata de un modelo entrenado ni funcional para tareas reales: su propósito es servir como entorno de depuración y validación de infraestructura de inferencia, en concreto del soporte de SGLang para la familia Inkling 2. La model card es explícita: "randomly initialized tiny model... for testing and debugging".

El modelo reproduce a escala reducida la estructura del modelo base: 12 capas de decodificador frente a 48, 96 expertos enrutados frente a 384, y anchuras ocultas de 128 frente a 4.608. Mantiene, sin embargo, elementos no reducidos como el vocabulario de 201.024 tokens, los 5 layers de MTP (multi-token prediction) y el ciclo de atención de 5 ventanas deslizantes más 1 atención global. Esta combinación permite probar rutas de código que dependen de esos valores concretos sin necesidad de cargar el checkpoint completo de 393 GB.

Con 103,65 millones de parámetros reales en safetensors y un repositorio de 0,3 GB, es relevante ahora porque permite verificar integraciones de SGLang (parsers de razonamiento y tool calling, backend de atención fa4, multimodalidad) en hardware modesto antes de escalar al modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (5 SWA + 1 global), visión integrada y MTP |
| Parametros totales | 103.651.852 (dato real de safetensors) |
| Parametros activos | no disponible (96 expertos enrutados, 8 por token) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa 2048 |
| Tipos de cuantizacion | Pesos en BF16, F32, F8_E4M3 (MXFP8) y U8 (NVFP4 empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de inicialización aleatoria, sin entrenamiento. La estructura replica la del modelo base Inkling-2-Small: 12 capas de decodificador agrupadas en bloques de atención residual de 6, con un ciclo de atención de 5 capas de ventana deslizante (SWA) y 1 capa de atención global, repetido dos veces completas. La dimensión oculta es 128 y la anchura de experto también 128; hay 96 expertos enrutados con 8 activos por token, distribuidos en 6 capas con precisión NVFP4 y 6 con MXFP8, preservando la mezcla de precisión del modelo fuente.

La atención usa 8 cabezas Q, 4 cabezas KV y dimensión de cabeza 128. El vocabulario es de 201.024 tokens con embeddings no atados. Incluye un componente de visión con anchura 32 y 4 capas (frente a 1.024 y 23 del original). Dispone de 5 capas de multi-token prediction (MTP) con block size 8 y rango Markov 8, y feature taps en las capas 5 y 12. No hay datos de entrenamiento, RLHF ni DPO: al ser un checkpoint aleatorio, no se ha aplicado ningún proceso de alineación.

## Capacidades

- No tiene capacidades funcionales reales: los pesos son aleatorios y la salida es ruido estadístico.
- Sirve para validar el pipeline image-text-to-text de SGLang (procesamiento de imagen y texto combinados).
- Permite probar el parser de razonamiento (`--reasoning-parser inkling`) y el parser de tool calling (`--tool-call-parser inkling2`) en SGLang.
- Valida la carga de pesos mixtos NVFP4/MXFP8 y el empaquetado de expertos.
- Prueba la ruta de multi-token prediction (MTP) con sus 5 capas y block size 8.
- Ejercita la atención híbrida SWA/global y el backend fa4.
- Soporte multilingüe: no disponible (sin entrenamiento).
- Modo thinking, visión y audio: solo a nivel estructural; sin comportamiento aprendido.

## Casos de uso

- Pruebas de integración de SGLang: cargar el modelo con `sglang serve` y verificar que el servidor arranca, procesa peticiones y responde con el pipeline image-text-to-text, sin consumir los 393 GB del modelo original.
- Validación de parsers de razonamiento y tool calling: comprobar que las etiquetas think y las llamadas a herramientas se parsean correctamente antes de desplegar Inkling-2-Small en producción.
- Depuración de configuraciones de tensor/pipeline parallelism: el ejemplo usa `--tp 2 --ep 2`; con 103 M de parámetros se puede iterar sobre topologías de reparto sin reservar clústeres grandes.
- Pruebas de CI/CD en pipelines de despliegue: incluir este checkpoint en tests automáticos que verifiquen que una nueva versión de SGLang sigue sirviendo modelos de la familia Inkling.
- Benchmarking de latencia de infraestructura: medir el coste fijo de arranque, warmup y decodificación de SGLang con cuda graphs (`bs` 16 en decode, 128/2048 en prefill) en GPU de consumo.
- Validación de cuantización mixta: comprobar que las rutas de carga de capas NVFP4 y MXFP8 funcionan y que los tensores U8 empaquetados se descomprimen correctamente.
- Pruebas de multimodalidad: verificar el flujo de entrada imagen-texto y el procesador de visión con las 4 capas reducidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un modelo de inicialización aleatoria, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) sería meaningless y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los pesos (171 MB en safetensors); el consumo real lo domina el runtime de SGLang y las cachés KV.
- GPU recomendadas: cualquier GPU con soporte de BF16 y del backend fa4; el ejemplo oficial usa tensor parallelism 2 y expert parallelism 2, por lo que se probó en al menos 2 GPU.
- Cabe en GPU de consumo: sí, en cualquier RTX con suficiente memoria para el runtime (orientativamente 8 GB o más para SGLang con cuda graphs).
- Opciones de despliegue: SGLang es la vía verificada (build concreto del commit f726172); llama.cpp, Ollama, vLLM y TGI no están documentados para esta arquitectura.
- Latencia y throughput: no disponibles; al ser un modelo diminuto, la latencia estará dominada por el overhead del servidor y no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/inkling-2 | 103,65 M | no disponible (ejemplo: 2048) | Pruebas de infraestructura SGLang | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Small | no disponible (checkpoint de 393,48 GB) | no disponible | Modelo multimodal MoE de producción | no disponible | Hugging Face |
| Checkpoints tiny-random de otras familias | variable | variable | Depuración de frameworks | variable | Hugging Face |

La comparación relevante es con su propio modelo base: Inkling-2-Small conserva la misma arquitectura (48 capas, 384 expertos, anchura 4.608) pero con pesos entrenados y un tamaño tres órdenes de magnitud mayor. Frente a otros checkpoints aleatorios de Hugging Face, la diferencia es que este replica con fidelidad los valores estructurales críticos (vocabulario, MTP, ciclo de atención) del modelo de destino.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto coherente ni responde a instrucciones; no debe usarse en producción ni en evaluación de calidad.
- La licencia no está declarada, lo que impide determinar condiciones de uso comercial; hay que consultar la del modelo base thinkingmachines/Inkling-2-Small.
- No hay información sobre idiomas soportados ni sobre sesgos, al no existir entrenamiento.
- El soporte depende de una build concreta de SGLang (commit f726172); otras versiones pueden no cargar la arquitectura.
- El ejemplo de servicio fija `--context-length 2048`; no se documenta la ventana máxima real de la arquitectura.
- El repositorio está generado automáticamente ("generated by GPT-6.1-Sol"), lo que añade un caveat sobre la fiabilidad de la documentación.
- No usar como sustituto del modelo base en pruebas de calidad, seguridad o alineación: los resultados no son extrapolables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiny-random/inkling-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- SGLang (repositorio): https://github.com/sgl-project/sglang
- Script de creación del modelo: https://huggingface.co/tiny-random/inkling-2/blob/main/.meta/create_model.py
- Log de estructura del modelo: https://huggingface.co/tiny-random/inkling-2/blob/main/.meta/model.log
- Entorno de generación: https://huggingface.co/tiny-random/inkling-2/blob/main/.meta/env.json
