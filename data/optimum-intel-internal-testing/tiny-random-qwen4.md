# optimum-intel-internal-testing/tiny-random-qwen4

## Resumen

`tiny-random-qwen4` es un modelo de prueba publicado por la organizacion `optimum-intel-internal-testing`, un espacio de trabajo interno del equipo de Optimum-Intel (Intel) dedicado a validar la integracion de arquitecturas nuevas de Transformers con OpenVINO. No es un modelo destinado a produccion ni a uso real: sus pesos son aleatorios y sus salidas carecen de significado. Su interes es exclusivamente tecnico: sirve como banco de pruebas reproducible para verificar que la arquitectura `Qwen4ForConditionalGeneration` (etiqueta `qwen4`) se exporta y se ejecuta correctamente en el stack de transformers e Intel.

El modelo reproduce a escala minima la arquitectura multimodal de la familia Qwen4: combina capas de atencion hibrida (Gated DeltaNet y Qwen Sparse Attention), hiperconexiones de 4 flujos, una cabeza de prediccion multi-token y un codificador de vision de profundidad 2. Con 65.442.936 parametros totales y un repositorio de 0,3 GB, esta pensado para ejecutarse en CPU en segundos, lo que lo hace util en pipelines de CI.

Es relevante ahora porque documenta, en forma de artefacto ejecutable, decisiones de diseno de la arquitectura Qwen4 (atencion dispersa con presupuesto de tokens, DeltaNet con compuertas, MTP) que aun no estan ampliamente cubiertas por herramientas de inferencia. Requiere transformers >= 5.26 y su tokenizador, plantilla de chat y procesadores provienen de Qwen3.8-Flash-Next.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal `Qwen4ForConditionalGeneration` (Gated DeltaNet + Qwen Sparse Attention + MLP denso + codificador de vision) |
| Parametros totales | 65.442.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; pensado para exportacion a OpenVINO) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 8 (2 bloques de 3 Gated DeltaNet + 1 Qwen Sparse Attention) |
| Dimension oculta | 128 |
| Atencion dispersa | bloques de 4 tokens, presupuesto de 8 tokens |
| Hiperconexiones | 4 flujos |
| Cabeza MTP | 1 capa (`mtp.*`, ignorada por transformers) |
| Codificador de vision | profundidad 2 |
| Tokenizador | el de Qwen3.8-Flash-Next |
| Requisito de libreria | transformers >= 5.26 |

## Arquitectura y entrenamiento

No hay entrenamiento: los pesos son inicializaciones aleatorias con varianza ampliada de forma deliberada (desviacion tipica de 0,09 en las capas, 1 en los embeddings y 2 en `lm_head`) para que la decodificacion greedy no dependa del ruido de redondeo. La ultima capa del fusionador de vision se escala 40 veces respecto al valor por defecto para alinear la magnitud de los embeddings de imagen y video con los de texto. El objetivo es que los tests de integracion detecten diferencias numericas reales y no artefactos de precision.

La arquitectura es un hibrido entre atencion lineal con estado recurrente (Gated DeltaNet, tres capas por cada capa de atencion completa) y atencion dispersa por bloques (Qwen Sparse Attention, con bloques de 4 tokens y un presupuesto de 8 tokens, de modo que ya resulta dispersa en prompts cortos). El MLP es denso, sin capas PLE, y se anaden hiperconexiones de 4 flujos para mejorar el flujo de gradiente y de informacion entre capas. Incluye una cabeza de prediccion multi-token de una capa que transformers ignora en la ejecucion estandar. El pipeline declarado es `image-text-to-text`, con codificador de vision de profundidad 2 para procesar imagenes y video.

## Capacidades

- Generacion de texto a nivel de arquitectura, pero con salidas sin sentido: los pesos son aleatorios.
- Procesamiento de imagen y video de entrada mediante el codificador de vision y el fusionador multimodal.
- Soporte de conversacion multi-turno a traves de la plantilla de chat heredada de Qwen3.8-Flash-Next.
- Atencion dispersa efectiva desde prompts cortos, util para probar rutas de codigo de atencion por bloques.
- Cabeza de prediccion multi-token presente en los pesos (no ejecutada por transformers).
- No dispone de capacidades reales de razonamiento, codigo, matematicas, tool calling ni agentes: cualquier evaluacion funcional carece de validez.

## Casos de uso

- Test de integracion en CI para Optimum-Intel: verificar que la exportacion de `Qwen4ForConditionalGeneration` a OpenVINO produce grafos validos y resultados deterministas en cada release de transformers.
- Validacion de paridad numerica: comparar la salida de transformers con la del runtime de OpenVINO usando pesos fijos y comprobar que las diferencias se mantienen por debajo de umbrales definidos.
- Pruebas de la atencion dispersa: ejercitar la ruta de Qwen Sparse Attention con bloques de 4 tokens y presupuesto de 8 para detectar regresiones en kernels y enmascaramiento.
- Pruebas del pipeline multimodal: comprobar que el codificador de vision de profundidad 2 y el fusionador escalado reciben y emiten tensores con la forma y magnitud esperadas.
- Pruebas de la plantilla de chat y del tokenizador de Qwen3.8-Flash-Next dentro de flujos conversacionales simulados, sin evaluar la calidad del texto.
- Benchmark de arranque y latencia en CPU: al tener 65 millones de parametros y 0,3 GB, permite medir tiempos de carga y de inferencia del stack sin consumir recursos de GPU.
- Pruebas de compatibilidad de la cabeza MTP: verificar que transformers la ignora correctamente y que su presencia en el checkpoint no rompe la carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) seria meaningless y no debe reportarse.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (65,4 millones de parametros, unos 262 MB de pesos) y en torno a 130 MB en fp16; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: ninguna en particular; el modelo esta disenado para ejecutarse en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) lo ejecuta sin problema, pero no aporta ventaja.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers >= 5.26 para la carga directa; exportacion a OpenVINO para el caso de uso principal de Optimum-Intel; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta arquitectura.
- Latencia y throughput: no disponibles de forma oficial; por tamano, la inferencia en CPU deberia completarse en decenas de milisegundos por paso, adecuada para tests automatizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random-qwen4 | 65,4 M | no disponible | Test de arquitectura Qwen4 en Optimum-Intel | Apache 2.0 | Hugging Face |
| Modelos `tiny-random-*` de otras familias (p. ej. tiny-random-Llama, tiny-random-Qwen) | decenas de millones | no disponible | Test de integracion de arquitecturas en transformers | normalmente Apache 2.0 o MIT | Hugging Face |
| Qwen3.8-Flash-Next (origen del tokenizador y la plantilla) | no disponible | no disponible | Modelo real de produccion | no disponible en la informacion | no disponible |

La comparacion relevante es con otros modelos `tiny-random` de proposito identico: no compiten en calidad, sino en cubrir una arquitectura concreta dentro de las suites de prueba. Frente a ellos, `tiny-random-qwen4` es el unico que ejercita la combinacion Gated DeltaNet + Qwen Sparse Attention + vision de la familia Qwen4.

## Limitaciones y advertencias

- Pesos aleatorios: las salidas no tienen significado; el modelo no debe usarse para generar contenido, responder preguntas ni alimentar aplicaciones.
- No es un modelo de Qwen ni esta publicado por Alibaba; el prefijo `qwen4` describe la arquitectura, no la autoria.
- No se han publicado datos de sesgos, alucinacion ni calidad multilingue porque no procede evaluarlos en un artefacto de prueba.
- Requiere transformers >= 5.26; versiones anteriores no podran cargar la arquitectura.
- La cabeza MTP (`mtp.*`) se ignora en transformers, por lo que su comportamiento no queda cubierto por los tests estandar.
- La licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero al no existir capacidad funcional el uso comercial real carece de sentido.
- No se documenta soporte en runtimes de inferencia de produccion (vLLM, TGI, llama.cpp, Ollama); no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimum-intel-internal-testing/tiny-random-qwen4
- Organizacion Optimum-Intel en Hugging Face: https://huggingface.co/optimum-intel-internal-testing
- Repositorio de Optimum-Intel: https://github.com/huggingface/optimum-intel
- Documentacion de transformers: https://huggingface.co/docs/transformers
- OpenVINO: https://github.com/openvinotoolkit/openvino
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
