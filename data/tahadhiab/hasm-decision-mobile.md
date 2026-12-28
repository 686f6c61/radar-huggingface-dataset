# tahadhiab/hasm-decision-mobile

## Resumen

`tahadhiab/hasm-decision-mobile` (nombre interno en la model card: `hasm-decide-mobile`, versión v0.3, marcada como "Private Draft, Parity-Gated") es un paquete de inferencia móvil de aproximadamente 137 millones de parámetros construido para el proyecto Hasm_decide, un sistema de toma de decisiones en desarrollo por el usuario tahadhiab. El modelo no es un modelo generativo generalista, sino una pieza especializada de clasificación y decisión, derivada mediante LoRA del modelo de embeddings `silma-ai/silma-embedding-matryoshka-v0.1` y distribuida en formato ONNX.

Su relevancia técnica inmediata está en el proceso de control de calidad aplicado: el autor publica únicamente el binario ONNX FP32 tras superar una comprobación de paridad frente a PyTorch FP32 (0,8967 de accuracy, F1 macro de 0,8767, ECE de 0,0198 y tasa de inversión de predicciones de 0,0000 sobre 300 ejemplos), y rechaza explícitamente la cuantización dinámica a INT8 por fallar esa misma comprobación. La ventana de contexto, el pipeline y los parámetros exactos de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en `silma-ai/silma-embedding-matryoshka-v0.1` con adaptadores LoRA (r=16) en las proyecciones query, key y value |
| Parametros totales | Aproximadamente 137 M (paquete móvil); el desglose exacto no está disponible |
| Parametros activos | No aplica (el modelo no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP32 publicado; ONNX FP16 y INT8 estático calibrado en preparación (v0.3.1); ONNX INT8 dinámico probado y rechazado por el autor |
| Idiomas soportados | Árabe (ar) e inglés (en); el conjunto de evaluación de los datos indicados es árabe, con mención a variante yemení |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

El modelo parte de un encoder de embeddings tipo transformer, `silma-ai/silma-embedding-matryoshka-v0.1`, cuyas proyecciones de atención (query, key y value) se han adaptado con LoRA de rango 16. Según la model card, la configuración ganadora fue precisamente esa (`dev_composite=0,9723`), por delante de la alternativa de entrenar solo la cabeza de decisión (`dev_composite=0,8348`). No se documenta el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

La innovación destacada en la ficha del autor es metodológica, no arquitectónica: la exportación a ONNX se somete a una puerta de paridad ("parity gate") frente al modelo PyTorch original. En FP32 el resultado es PASS (pérdida máxima de probabilidad de 6e-6, tasa de inversión 0/300), mientras que la cuantización dinámica a INT8 se rechaza con unas métricas paupérrimas (tasa de inversión de 0,35, ECE de 0,2131, accuracy de 0,63) y no se publica. El siguiente paso anunciado es probar ONNX FP16 o INT8 estático con calibración.

## Capacidades

- Clasificación y toma de decisiones sobre texto, con salida probabilística calibrada (ECE de 0,0198 en FP32).
- Evaluación de fiabilidad de las respuestas mediante MPV y detección de falsos positivos (FAR de 0,0333).
- Procesamiento de árabe (incluida variante yemení) e inglés.
- Distribución como paquete autónomo de 137 M de parámetros en ONNX, orientado a ejecución en dispositivos móviles.
- Integración con el proyecto Hasm_decide mediante su API o flujo de trabajo propio.
- No se documentan capacidades de generación de texto abierta, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Enrutado de peticiones en una aplicación Hasm_decide: el modelo clasifica cada entrada y devuelve una decisión con probabilidad calibrada que la aplicación puede umbralizar de forma segura.
- Filtrado de contenido en árabe y yemení en entornos móviles: al ser un paquete ONNX de 137 M, puede ejecutarse on-device para decidir si un texto debe moderarse antes de salir del dispositivo.
- Sistemas de alerta con control de falsos positivos: el FAR documentado de 0,0333 permite configurar umbrales conservadores en un decisor de negocio.
- Aprovechamiento de la calibración (ECE bajo) para mostrar niveles de confianza al usuario final, por ejemplo en formularios de verificación automática byte a byte.
- Embeddings y decisiones combinados dentro del mismo pipeline: al derivar de un modelo de embeddings Matryoshka, la representación puede servir para recuperación y la cabeza adaptada para la decisión final.
- Prototipos de investigación sobre control de calidad de cuantización: la puerta de paridad y los umbrales publicados sirven como plantilla metodológica en otros proyectos.

## Benchmarks y rendimiento

El autor solo publica datos de evaluación de la propia decisión, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los números que aparecen en la model card se resumen a continuación:

| Evaluación | Accuracy | F1 macro | ECE | FAR | Tasa de inversión | Diferencia máxima de probabilidad |
|---|---|---|---|---|---|---|
| ONNX FP32 vs PyTorch FP32 (`hasm_eval_ar_v01.jsonl`, n=300) | 0,8967 | 0,8767 | 0,0198 | 0,0333 | 0,0000 (0/300) | 6e-6 |
| ONNX INT8 dinámico vs ONNX FP32 (rechazado) | 0,6300 | No disponible | 0,2131 | No disponible | 0,3500 | No disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Tamaño del paquete ONNX: aproximadamente 0,6 GB de repositorio (modelo de ~137 M de parámetros).
- En FP32, el modelo ocupa del orden de 0,5–0,6 GB de memoria; una versión FP16 lo reduciría a la mitad, aunque todavía no está publicada.
- Ejecuta sin problema en GPU de consumo, portátiles y teléfonos de gama media-alta con al menos 1 GB de RAM libre para el modelo.
- Despliegue con ONNX Runtime (CPU, GPU o aceleración móvil como NNAPI/Core ML); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo autoregresivo.
- Latencia y throughput: no disponibles; se espera un comportamiento de encoder, del orden de decenas de milisegundos por inferencia en CPU móvil, aunque no hay datos medidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| hasm-decision-mobile (este) | ~137 M | No disponible | Accuracy 0,8967, F1 0,8767 en `hasm_eval_ar_v01.jsonl` (n=300) | Apache 2.0 | ONNX FP32 | Público, 0 descargas |
| silma-embedding-matryoshka-v0.1 (modelo base) | No disponible | No disponible | No aplica (modelo de embeddings, sin cabeza de decisión adaptada) | No disponible | No disponible | Público |
| Alternativas de clasificación de texto árabe en ONNX | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Estado "Private Draft, Parity-Gated": el propio autor indica que es un borrador y que la versión estable aún no está cerrada.
- La evaluación se limita a 300 ejemplos en un único conjunto árabe (`hasm_eval_ar_v01.jsonl`); la generalización a otros dominios y dialectos no está demostrada.
- La cuantización INT8 dinámica degrada seriamente el modelo (accuracy de 0,63), por lo que no debe desplegarse sin reproducir la comprobación de paridad.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; al ser un decisor, los errores se traducen en falsos positivos o negativos, no en texto generado.
- No se documenta la ventana de contexto: el modelo no debe usarse para entradas largas sin verificación previa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `silma-ai/silma-embedding-matryoshka-v0.1` debe verificarse por si impone condiciones adicionales.
- Número de descargas 0 en el momento de la consulta: ecosistema y mantenimiento no validados por la comunidad.
- El repositorio ocupa 0,6 GB, lo que, para un modelo de 137 M, sugiere que puede incluir artefactos adicionales no detallados.

## Enlaces

- https://huggingface.co/tahadhiab/hasm-decision-mobile
- https://github.com/tahadeab-ai/Hasm_decide
