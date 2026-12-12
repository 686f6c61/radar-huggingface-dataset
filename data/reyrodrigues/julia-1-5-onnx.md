# reyrodrigues/Julia-1.5-ONNX

## Resumen

Julia-1.5-ONNX es una exportación a formato ONNX del modelo SupersonicLabs/Julia-1.5, un clasificador de texto basado en la arquitectura ModernBERT. Lo publica el usuario reyrodrigues y está pensado para ejecución en navegador mediante ONNX Runtime con los backends WebGPU y WASM. El modelo mantiene el mismo contrato de entradas y salidas que la exportación previa Julia-1-ONNX, lo que facilita la sustitución directa en aplicaciones ya existentes.

El modelo original Julia-1.5 es un "decision model": no genera texto libre, sino que produce logits para tareas de clasificación de texto y clasificación zero-shot. La exportación emplea precisión mixta: el codificador y los embeddings de tokens (hasta 256k) van en float16, mientras que la cabeza de decisión, el scorer, el embedding de tipo y la temperatura (unos 2,5 millones de parámetros) se mantienen en float32 para preservar la calibración de los logits.

El paquete completo ocupa unos 319 MB, con el fichero de datos ONNX en 296,8 MB frente a los 576,8 MB de una exportación FP32 equivalente. Es relevante para desarrolladores que necesitan clasificación de texto en el cliente (navegador) sin depender de un servidor, con paridad verificada frente al runtime oficial en PyTorch FP32 (diferencia máxima de probabilidad inferior a 0,001).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de decisión |
| Parametros totales | no disponible (cabeza de decisión, scorer, embedding de tipo y temperatura: ~2,5 M en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación en precisión mixta FP16/FP32 (no se documentan otras cuantizaciones) |
| Idiomas soportados | en, pt, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data) y tokenizer WASM |
| Tamano del paquete | ~319 MB en total; model.onnx.data de 296,8 MB |
| Entradas | input_ids, attention_mask, marker_pos, marker_mask, qtype |
| Salida | logits |
| Libreria | onnx (ONNX Runtime WebGPU/WASM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un encoder transformer con atención bidireccional optimizada para eficiencia en secuencias largas. Sobre el encoder, el modelo incorpora una cabeza de decisión que recibe además señales auxiliares: posiciones de marcador (marker_pos, marker_mask) y un tipo de consulta (qtype), lo que sugiere un diseño específico para tareas de decisión y clasificación zero-shot con candidatos definidos en tiempo de inferencia. La exportación respeta exactamente el contrato de entradas y salidas del modelo base.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card de esta exportación no los detalla. La innovación técnica destacable de esta versión es la estrategia de precisión mixta: mantener en float32 la cabeza de decisión y los parámetros sensibles a la calibración de logits (unos 2,5 M de parámetros), tal como recomienda el runtime GPU oficial de Supersonic Labs, mientras el codificador y los embeddings van en float16. Esto reduce el tamaño del paquete a la mitad sin degradar las probabilidades de salida de forma apreciable.

## Capacidades

- Clasificación de texto: produce logits para etiquetas predefinidas.
- Clasificación zero-shot: el parámetro qtype permite formular consultas con candidatos no vistos durante el entrenamiento.
- Modo de decisión con marcadores: las entradas marker_pos y marker_mask permiten señalar posiciones relevantes dentro de la secuencia.
- Ejecución en navegador: compatible con ONNX Runtime WebGPU y WASM, con tokenizer en WebAssembly.
- Multilingüe: cubre inglés, portugués y otros idiomas (etiqueta multilingual).
- No soporta generación de texto libre, tool calling, agentes ni visión; es un modelo exclusivamente de clasificación y decisión.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Moderación de contenido en el cliente: clasificar comentarios o mensajes directamente en el navegador con WebGPU, sin enviar el texto a un servidor, lo que reduce latencia y preserva la privacidad.
- Enrutamiento de consultas en aplicaciones web: decidir a qué categoría o flujo pertenece una petición de usuario (soporte, ventas, incidencias) usando la cabeza de decisión con qtype.
- Clasificación zero-shot de documentos: etiquetar textos con categorías definidas en tiempo de ejecución sin reentrenar, útil para prototipos rápidos y paneles de análisis.
- Filtrado previo en pipelines de datos: descartar o etiquetar registros de forma local antes de procesarlos con modelos generativos más costosos en el servidor.
- Extensiones y aplicaciones de escritorio: integrar el modelo en un plugin de navegador o app Electron gracias al bundle de ~319 MB y al tokenizer WASM.
- Análisis de sentimiento o intención en portugués e inglés: aprovechar el soporte multilingüe para clasificar reseñas y mensajes en ambos idiomas con un único artefacto.
- Procesamiento offline en dispositivos: ejecución con el backend WASM cuando no hay GPU disponible, manteniendo la misma interfaz de entradas y salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El único dato de rendimiento documentado es la paridad numérica frente al runtime oficial en PyTorch FP32: diferencia máxima de probabilidad inferior a 0,001 en los casos de prueba choice, score y noul.

| Metrica | Valor |
|---|---|
| Paridad vs PyTorch FP32 (max diff de probabilidad) | < 0,001 (casos choice, score, noul) |
| Tamano del bundle | ~319 MB |
| Tamano de model.onnx.data | 296,8 MB (frente a 576,8 MB en FP32) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete de ~319 MB sugiere un consumo de memoria moderado, apto para GPUs de gama media y para el backend WASM en CPU.
- GPU recomendadas: no se especifican modelos concretos; el backend WebGPU funciona en GPUs integradas y dedicadas compatibles con navegadores modernos.
- Cabe en GPU de consumo: sí, por el tamaño reducido del artefacto, aunque no se publican requisitos mínimos exactos.
- Opciones de despliegue: ONNX Runtime con WebGPU o WASM en navegador; el fichero ONNX también puede ejecutarse con ONNX Runtime en servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia-1.5-ONNX | no disponible (cabeza de decisión ~2,5 M en FP32) | no disponible | Clasificación / decisión zero-shot | Apache-2.0 | ONNX, WebGPU/WASM |
| SupersonicLabs/Julia-1.5 | no disponible | no disponible | Clasificación / decisión zero-shot | Apache-2.0 | PyTorch (modelo base) |
| SupersonicLabs/Julia-1-ONNX | no disponible | no disponible | Clasificación / decisión zero-shot | Apache-2.0 | ONNX, WebGPU/WASM |

La comparación con clasificadores ModernBERT genéricos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas conversacionales; solo logits de clasificación.
- No se documentan sesgos conocidos, pero al ser un clasificador entrenado con datos no especificados, puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración incorrecta si se modifica la precisión de la cabeza de decisión.
- El soporte de idiomas se limita a los declarados (en, pt, multilingual); el rendimiento en otros idiomas no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base SupersonicLabs/Julia-1.5.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- La fecha de creación indicada (2026-12-12) es futura respecto a la información habitual; verificar la vigencia del artefacto antes de usarlo en producción.
- La ejecución en WebGPU depende de la compatibilidad del navegador y del dispositivo; el backend WASM puede tener latencias mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reyrodrigues/Julia-1.5-ONNX
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1.5
- Exportación previa con tokenizer WASM: https://huggingface.co/SupersonicLabs/Julia-1-ONNX
