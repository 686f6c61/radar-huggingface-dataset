# optimum-intel-internal-testing/tiny-random-qwen4-moe

## Resumen

tiny-random-qwen4-moe es un modelo de pesos aleatorios publicado por la organizacion optimum-intel-internal-testing, cuyo unico proposito es servir como banco de pruebas para la integracion de la arquitectura `Qwen4MoeForConditionalGeneration` (identificador `qwen4_moe`) en la libreria transformers y en el toolkit de optimizacion OpenVINO de Intel. No es un modelo entrenado ni utilizable en produccion: sus salidas carecen de significado y su interes es exclusivamente tecnico, como fixture de pruebas de conversion, exportacion y validacion de grafos.

El modelo reproduce a escala reducida los componentes arquitectonicos de la familia Qwen4 MoE: capas hibridas que alternan Gated DeltaNet con Qwen Sparse Attention, mezcla de expertos con 16 expertos y top-4 mas un experto compartido, hyper-connections de 4 flujos, una cabeza de prediccion multi-token y un codificador de vision de profundidad 2. Con 72.128.259 parametros totales y un tamano de repositorio de 0,3 GB, esta disenado para ejecutarse en CPU y en hardware modesto, de modo que los tests de CI sean rapidos y deterministas.

Su relevancia es la de cualquier artefacto de testing de una arquitectura nueva: permite a los desarrolladores de transformers y de OpenVINO verificar que el codigo de carga, el parseo de configuracion, el procesamiento de imagen y texto y la exportacion a otros formatos funcionan antes de que existan checkpoints reales de Qwen4. La licencia Apache 2.0 facilita su redistribucion dentro de pipelines de integracion continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet y Qwen Sparse Attention, MoE, codificador de vision (clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 72.128.259 |
| Parametros activos | no disponible (MoE con 16 expertos, top-4 y experto compartido; el numero de parametros activos por token no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; pensado para pruebas de exportacion, incluida OpenVINO) |
| Idiomas soportados | no disponible (tokenizer heredado de Qwen3.8-Flash-Next) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo consta de 8 capas organizadas en dos bloques de 4, cada uno compuesto por 3 capas Gated DeltaNet seguidas de 1 capa Qwen Sparse Attention. La atencion dispersa opera sobre bloques de 4 tokens con un presupuesto de 8 tokens, de forma que resulta efectivamente dispersa incluso en prompts cortos. La capa MoE emplea 16 expertos con enrutamiento top-4 y un experto compartido, e incorpora n-gram PLE en la capa 2. Ademas incluye hyper-connections de 4 flujos y una cabeza de Multi-Token Prediction de una capa (prefijo `mtp.*`) que transformers ignora durante la inferencia. El tamano oculto es de 128 y el codificador de vision tiene profundidad 2.

No ha habido entrenamiento: los pesos son aleatorios, generados con una inicializacion de mayor varianza que la estandar (desviacion tipica de 0,09 en las capas, 1 en los embeddings, 2 en `lm_head` y 1 en los routers MoE) para que los tokens greedy no dependan del ruido de redondeo. La ultima capa del fusionador de vision se escala 40 veces respecto al valor por defecto para alinear la magnitud de los embeddings de imagen y video con los de texto. El tokenizer, la plantilla de chat y los procesadores provienen de Qwen3.8-Flash-Next. Requiere transformers >= 5.26.

## Capacidades

- Generacion de texto con pesos aleatorios: la interfaz existe, pero las salidas no tienen significado.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) a traves del codificador de vision y del fusionador.
- Ejercicio del enrutamiento MoE top-4 con experto compartido y de la atencion dispersa por bloques.
- Soporte de plantilla de chat y procesadores conversacionales heredados de Qwen3.8-Flash-Next.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- No dispone de tool calling, capacidades de agente, modo thinking ni soporte multilingue funcional; cualquier comportamiento de ese tipo seria espurio.

## Casos de uso

- Pruebas de integracion en transformers: validar la carga del checkpoint, el parseo de `config.json` y la instanciacion de `Qwen4MoeForConditionalGeneration` antes de que existan pesos reales.
- CI de OpenVINO: convertir el modelo a formato OpenVINO y comprobar que la exportacion de las capas Gated DeltaNet, la atencion dispersa y el MoE no rompe el grafo.
- Validacion de exportacion a otros runtimes: servir como caso minimo para verificar scripts de conversion a ONNX u otros formatos con un coste de computo de 72 millones de parametros.
- Pruebas de regresion de tokenizer y procesadores: comprobar que la plantilla de chat y el procesamiento de imagen y texto de Qwen3.8-Flash-Next se comportan igual tras cambios en la libreria.
- Tests de formas y mascaras: verificar el manejo de la atencion por bloques de 4 tokens con presupuesto de 8 en prompts cortos y largos.
- Desarrollo de tooling de analisis: inspeccionar el grafo de un modelo hibrido con hyper-connections y cabeza MTP sin necesidad de GPU ni de descargas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de pesos aleatorios, cualquier metrica de calidad seria carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (72 millones de parametros, unos 289 MB de pesos) y alrededor de 150 MB en fp16; el repositorio ocupa 0,3 GB.
- GPU recomendadas: ninguna en particular; el modelo esta pensado para CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) lo ejecuta sin problema, pero no aporta ventaja.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (>= 5.26) como via principal; exportacion a OpenVINO para inferencia en CPU; tecnicamente convertible a GGUF u ONNX, aunque no se documenta soporte oficial.
- Latencia y throughput: no disponibles; al ser un modelo diminuto, la latencia estara dominada por el overhead del framework y no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random-qwen4-moe | 72,1 M | no disponible | Testing de arquitectura Qwen4 MoE en transformers y OpenVINO | Apache 2.0 | Hugging Face |
| Modelos tiny-random de otras familias (p. ej. tiny-random-LlamaForCausalLM) | variable, tipicamente decenas de millones | no disponible | Testing de arquitecturas transformer densas | generalmente Apache 2.0 | Hugging Face |
| Checkpoints Qwen reales (familia Qwen3) | desde menos de 1 B hasta cientos de miles de millones | decenas de miles de tokens | Uso productivo | Apache 2.0 en la mayoria de variantes | Hugging Face |

La comparacion relevante es con otros artefactos de testing, no con modelos entrenados: frente a los tiny-random densos, este cubre una arquitectura hibrida con MoE, atencion dispersa y vision, lo que lo hace mas exigente para los conversores. No se dispone de datos para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Los pesos son aleatorios: las salidas no tienen ningun significado y el modelo no debe usarse para ninguna tarea real.
- No ha recibido entrenamiento ni ajuste (RLHF, DPO u otros), por lo que no hay sesgos aprendidos, pero tampoco utilidad.
- No se documentan idiomas soportados; el tokenizer procede de Qwen3.8-Flash-Next, pero su comportamiento con este checkpoint no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo carece de valor productivo; redistribuirlo como modelo funcional seria enganoso.
- Requiere transformers >= 5.26; versiones anteriores no reconocen la arquitectura `qwen4_moe`.
- La cabeza MTP (`mtp.*`) es ignorada por transformers, de modo que no se ejercita en la inferencia estandar.
- La inicializacion no estandar (varianzas elevadas y fusionador de vision escalado 40x) esta pensada solo para estabilidad numerica de los tests y no refleja los pesos de un modelo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimum-intel-internal-testing/tiny-random-qwen4-moe
- Repositorio de transformers: https://github.com/huggingface/transformers
- OpenVINO: https://github.com/openvinotoolkit/openvino
- optimum-intel: https://github.com/huggingface/optimum-intel
