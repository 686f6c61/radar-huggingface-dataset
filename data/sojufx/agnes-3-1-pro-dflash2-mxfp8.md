# sojufx/Agnes-3.1-Pro-DFlash2-MXFP8

## Resumen
Agnes-3.1-Pro-DFlash2-MXFP8 es un modelo borrador (draft model) de decodificación especulativa para el modelo objetivo Agnes-3.1-Pro, publicado por el usuario sojufx en Hugging Face. No es un modelo generativo generalista: su función es proponer secuencias de tokens candidatas que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribución de salida del modelo verificado. Se deriva de incoai/Qwen3.8-Flash-Next-DFlash2 y está adaptado para ejecutarse en una única NVIDIA DGX Spark (GB10, arquitectura Blackwell sm_121a).

El modelo incorpora dos cambios respecto al upstream: la renumeración de capas (tap renumbering) para adaptarse a los 56 capas del objetivo Agnes-3.1-Pro, y la cuantización MXFP8 de los pares gate_proj/up_proj de las cinco MLP del borrador, lo que reduce el tamaño de ~1,2 GiB a ~969 MiB y acelera la latencia de la MLP del borrador en torno a 2,2× en GB10. Los pesos completos ocupan 609.209.600 parámetros y el repositorio 1,0 GB, distribuidos en safetensors bajo licencia Apache-2.0.

Su relevancia es operativa: permite desplegar Agnes-3.1-Pro con decodificación especulativa en hardware consumer de Blackwell (DGX Spark) con pérdida nula respecto a la salida del modelo objetivo, siempre que el entorno SGLang incluya los parches específicos (captura de hidden states stream-mean y loader de gate/up MXFP8).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mecanismo de decodificación especulativa (DFlash2, derivado de Qwen3.8-Flash-Next-DFlash2); borrador de 56 capas según config |
| Parámetros totales | 609.209.600 (metadatos Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8 UE8M0 bloque 32 en los pares gate_proj/up_proj de las 5 MLP; resto de pesos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un draft model para decodificación especulativa basado en DFlash2, adaptado del borrador incoai/Qwen3.8-Flash-Next-DFlash2 al objetivo Agnes-AI/Agnes-3.1-Pro. La adaptación principal es la renumeración de "taps" de hidden states: Agnes-3.1-Pro desenrolla las capas 20–23 tres veces (20–23, 24–27, 28–31), lo que da 56 capas totales frente a las 48 de Qwen3.8-Flash-Next. Por ello, config.json fija num_target_layers: 56 y desplaza +8 las capas superiores a 23, pasando los taps de [5, 15, 25, 35, 45] a [5, 15, 33, 43, 53].

La segunda modificación es técnica: los cinco pares gate_proj/up_proj de las MLP del borrador (forma [7680, 2560]) se cuantizan a MXFP8 UE8M0 con bloques de 32, lo que reduce su tamaño de 1,2 GiB a 969 MiB y reduce la latencia de la MLP del borrador aproximadamente 2,2× en GB10. El resto de pesos se mantiene en BF16. Dado que la decodificación especulativa verifica cada token propuesto contra el modelo objetivo, la cuantización del borrador es sin pérdida respecto a la distribución de salida del modelo objetivo. No se aportan datos sobre corpus de entrenamiento, número de tokens, RLHF/DPO ni procedimiento de ajuste.

## Capacidades
- Generación de tokens candidatos para decodificación especulativa verificada contra Agnes-3.1-Pro.
- Captura y uso de hidden states en los taps [5, 15, 33, 43, 53] del modelo objetivo.
- Ejecución optimizada para GPU Blackwell (sm_121a), concretamente NVIDIA DGX Spark GB10.
- Integración con SGLang mediante parches específicos (stream-mean hidden-state capture y loader MXFP8 para gate/up).
- Compatible con la librería transformers (safetensors) y con endpoints compatibles (tags endpoints_compatible, text-generation-inference).
- No dispone de capacidades generales propias de texto, visión, audio, tool calling ni razonamiento: su función es exclusivamente como borrador especulativo del objetivo.

## Casos de uso
- Despliegue acelerado de Agnes-3.1-Pro en una DGX Spark: se usa el borrador emparejado con el modelo objetivo en SGLang para reducir la latencia por token generado mediante verificación especulativa, aprovechando la cuantización MXFP8 del borrador para caber y ejecutar con la latencia objetivo en GB10.
- Servicio de inferencia local de baja latencia: en entornos de una sola GPU Blackwell sm_121a, la combinación borrador + objetivo permite servir respuestas con menor tiempo hasta el siguiente token, manteniendo la distribución de salida del objetivo sin cambios.
- Pipelines de evaluación reproducible: al ser la cuantización del borrador sin pérdida respecto al objetivo, sirve para experimentos comparando throughput con y sin decodificación especulativa sin introducir desviaciones de calidad.
- Desarrollo y validación de kernels MXFP8: el modelo actúa como banco de pruebas para el loader MXFP8 de gate/up y la captura stream-mean en SGLang, útil para ingenieros que ajustan el stack de inferencia en Blackwell.
- Integración en endpoints compatibles con TGI/transformers: para prototipos de servicio con la librería transformers donde se necesite un borrador emparejado con Agnes-3.1-Pro.
- Investigación sobre decodificación especulativa: permite estudiar el impacto de la renumeración de taps en modelos con capas desenrolladas (56 capas frente a 48) y la interacción con cuantización MXFP8 en el borrador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Únicamente se reporta una reducción del tamaño de las MLP del borrador de 1,2 GiB a 969 MiB y una mejora de latencia de la MLP del borrador de aproximadamente 2,2× en GB10, sin cifras de throughput, aceptancia de tokens ni tiempos extremo a extremo.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 1,0 GB; los pesos del borrador son 609.209.600 parámetros, con MXFP8 en gate/up (969 MiB) y BF16 en el resto. No se aportan cifras de VRAM total de inferencia.
- GPU recomendadas: NVIDIA DGX Spark GB10 (sm_121a, arquitectura Blackwell) es el objetivo declarado; se requiere soporte MXFP8/Blackwell para el loader incluido.
- GPU consumer: no disponible explícitamente; el diseño apunta a DGX Spark, no se documenta compatibilidad con otras GPU consumer.
- Opciones de despliegue: SGLang con los parches del repositorio github.com/sojufx/Agnes-3.1-Pro-NVFP4-DGX-Spark; compatible con transformers (safetensors) y tags de endpoints compatibles / text-generation-inference.
- Latencia y throughput: no disponible; solo se indica la mejora de ~2,2× en la MLP del borrador en GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sojufx/Agnes-3.1-Pro-DFlash2-MXFP8 | 609 M | no disponible | Apache-2.0 | Hugging Face | Borrador MXFP8 para DGX Spark; taps [5,15,33,43,53]; 56 capas |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | no disponible | no disponible | Hugging Face | Upstream; 48 capas; taps [5,15,25,35,45] |
| Agnes-AI/Agnes-3.1-Pro | no disponible | no disponible | no disponible | Hugging Face | Modelo objetivo; capas 20–23 desenrolladas (56 capas) |
| sojufx/Agnes-3.1-Pro-NVFP4 | no disponible | no disponible | no disponible | Hugging Face | Objetivo alternativo citado junto a Agnes-3.1-Pro |

## Limitaciones y advertencias
- No es un modelo generalista: no debe usarse para generación directa, razonamiento, código, matemáticas ni visión; solo como borrador de decodificación especulativa.
- Dependencia estricta del stack: requiere SGLang con el parche de captura stream-mean de hidden states y el loader MXFP8 de gate/up del repositorio del autor; sin ellos no funciona correctamente.
- Dependencia de hardware: orientado a NVIDIA DGX Spark GB10 (sm_121a); el uso de MXFP8 y los kernels puede no estar disponible en otras plataformas.
- Riesgo de incompatibilidad con el modelo objetivo: los taps [5, 15, 33, 43, 53] y num_target_layers: 56 están fijados para Agnes-3.1-Pro; usar otro objetivo puede degradar la aceptancia o fallar.
- Sin datos de idiomas: no se documentan idiomas soportados; la salida depende íntegramente del modelo objetivo.
- Sin benchmarks publicados: no hay evidencia numérica de aceptancia de tokens ni de aceleración extremo a extremo más allá de la mejora aislada de la MLP del borrador.
- Repositorio con 0 descargas y 0 likes; creado y actualizado el 2027-01-01, sin historial de validación comunitaria.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias del upstream incoai/Qwen3.8-Flash-Next-DFlash2 y del objetivo Agnes-AI/Agnes-3.1-Pro antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/sojufx/Agnes-3.1-Pro-DFlash2-MXFP8
- Repositorio de parches SGLang: https://github.com/sojufx/Agnes-3.1-Pro-NVFP4-DGX-Spark
- Modelo objetivo: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Objetivo alternativo NVFP4: https://huggingface.co/sojufx/Agnes-3.1-Pro-NVFP4
- Upstream del borrador: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
