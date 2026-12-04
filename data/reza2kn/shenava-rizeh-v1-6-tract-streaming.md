# Reza2kn/Shenava-Rizeh-v1.6-tract-streaming

## Resumen

Shenava Rizeh v1.6 tract streaming es una exportación específica del modelo de reconocimiento automático del habla (ASR) Shenava Rizeh v1.6, adaptada para el motor de inferencia tract, escrito íntegramente en Rust. El modelo base, desarrollado por Reza2kn, emplea una arquitectura de tipo zipformer con decodificador RNN-T (transducer), orientada a transcripción en streaming de audio en persa (farsi) con soporte limitado de inglés. Esta variante concreta resuelve el problema de ejecutar ASR en entornos Rust sin dependencias de Python ni de ONNX Runtime, manteniendo una paridad numérica exacta con la referencia en onnxruntime.

La relevancia de esta ficha radica en su contrato de streaming explícito y en las tres cuantizaciones publicadas (fp32, int8 e int4), que permiten desplegar el modelo desde servidores x86 hasta entornos embebidos o WebAssembly. Cada paso consume 320 ms de audio con 2,56 s de contexto izquierdo, lo que lo hace adecuado para transcripción casi en tiempo real. El repositorio ocupa 0,4 GB e incluye un harness de ejemplo en Rust (`harness/main.rs`) que sirve como referencia de integración funcional.

El modelo hereda la licencia GPL-3.0 de tinyasr, lo que condiciona su uso comercial. No se han publicado resultados de benchmarks en la información disponible, más allá de las métricas de latencia y de paridad de tokens frente a onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con decodificador RNN-T (transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2,56 s de contexto izquierdo por paso (ventana de 320 ms) |
| Tipos de cuantizacion | fp32 (228 MB), int8 MatMulInteger (60 MB), int4 MatMulNBits block 32 (69 MB) |
| Idiomas soportados | Persa (fa), ingles (en, bloque de ids 32-1055 enmascarable) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder.int4.onnx, encoder.int8.onnx); decoder y joiner en fp32 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura zipformer, un transformer convolucional con atención de múltiples escalas pensado para ASR eficiente, acoplado a un decodificador RNN-T (transducer). El encoder procesa características fbank de 80 dimensiones (ventana povey, `snip_edges=false`, rango 20-7600 Hz) y mantiene 92 cachés de estado que deben inicializarse a cero y realimentarse en cada paso. El decodificador y el joiner se mantienen en fp32 y son compartidos por las tres variantes de encoder, lo que reduce el peso total del despliegue.

El contrato de streaming es estricto: cada paso recibe una entrada de forma (1, 45, 80), avanza 32 frames (320 ms) y requiere añadir aproximadamente 0,8 s de silencio al final del habla. El joiner devuelve 2.080 logits, con blank en el índice 0 y un bloque de ids 32-1055 correspondiente al inglés que puede enmascararse para forzar la salida en persa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card solo referencia el modelo base Shenava Rizeh v1.6 y el proyecto tinyasr como origen de la licencia.

## Capacidades

- Reconocimiento automático del habla en streaming para persa (farsi) con soporte de inglés.
- Decodificación incremental con latencia de un paso de 320 ms y contexto izquierdo de 2,56 s.
- Tres niveles de cuantización con paridad de tokens verificada frente a onnxruntime en 4 clips de prueba.
- Enmascaramiento del bloque de ids inglés (32-1055) para restringir la salida al persa.
- Integración nativa con el motor tract (Rust puro), sin dependencias de Python ni de ONNX Runtime.
- Ejemplo funcional de referencia (`harness/main.rs`) y script de referencia en onnxruntime (`stream_ref.py`).
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real en aplicaciones Rust: el modelo puede integrarse directamente en un binario Rust mediante tract, consumiendo bloques de 320 ms y manteniendo las 92 cachés de estado, lo que elimina la necesidad de un runtime Python en producción.
- Subtitulado en directo de contenido en persa: con 2,56 s de contexto izquierdo y pasos de 320 ms, es adecuado para generar subtítulos con un retardo acotado en emisiones o reuniones.
- Despliegue en entornos embebidos o WebAssembly: la variante int4 (69 MB) permite ejecutar ASR en dispositivos con recursos limitados, como Raspberry Pi o navegadores, siempre que se respete la licencia GPL-3.0.
- Asistentes de voz para persa: el enmascaramiento del bloque inglés permite forzar la salida en farsi en pipelines de comandos de voz o dictado.
- Transcripción de reuniones y notas de voz: el modelo base incluye una variante de diarización (3,5 M de parámetros sobre este encoder) que permite identificar quién habla en cada momento.
- Integración en pipelines de CI/CD para validación de audio: el harness de Rust y el script de referencia en onnxruntime permiten comparar tokens entre implementaciones y detectar regresiones en el contrato de streaming.
- Investigación en ASR de bajo nivel: la paridad numérica entre tract y onnxruntime facilita reproducir experimentos y comparar motores de inferencia sin variaciones de precisión.

## Benchmarks y rendimiento

La model card proporciona métricas de latencia y de paridad de tokens, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER, etc.):

| Metrica | fp32 | int4 | int8 |
|---|---|---|---|
| Tamano del encoder | 228 MB | 69 MB | 60 MB |
| Latencia por chunk de 320 ms (v1.5, x86 monohilo) | ~24 ms | ~43 ms | ~190 ms |
| Paridad de tokens con onnxruntime (4 clips) | identica | identica | identica |

No se han publicado resultados de benchmarks de calidad (WER/CER) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder fp32 ocupa 228 MB, el int4 69 MB y el int8 60 MB; el decodificador y el joiner en fp32 añaden un consumo adicional no cuantificado en la model card.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU x86 y entornos Rust, y la model card solo reporta latencias en escritorio x86 monohilo.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el foco es tract en CPU y potencialmente WASM.
- Opciones de despliegue: tract (Rust puro, versión fijada en el commit `Reza2kn/tract 4259abe`), onnxruntime como referencia, y las variantes sherpa-onnx, CoreML, tinyasr y diarización publicadas como repositorios separados.
- Latencia y throughput: aproximadamente 24 ms (fp32), 43 ms (int4) y 190 ms (int8) por chunk de 320 ms en x86 monohilo; se recomienda fp32 o int4, ya que int8 es lento en tract por la cuantización dinámica de activaciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente referencia las otras exportaciones del mismo modelo base (sherpa-onnx, ONNX fp16, CoreML, tinyasr y diarización), por lo que no es posible establecer una comparativa con alternativas de la misma categoría sin datos adicionales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shenava Rizeh v1.6 tract streaming | no disponible | 2,56 s contexto izquierdo | GPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia GPL-3.0 heredada de tinyasr: cualquier uso comercial o distribución derivada debe cumplir las obligaciones copyleft de la GPL, lo que puede ser incompatible con productos propietarios.
- El modelo está especializado en persa con un bloque inglés enmascarable; no se documenta soporte para otros idiomas.
- El contrato de streaming es estricto: requiere alimentar exactamente (1, 45, 80) por paso, avanzar 32 frames, inicializar 92 cachés a cero, realimentar cada `new_*` y convertir `new_processed_lens` a i64; un error en cualquiera de estos puntos rompe la paridad con onnxruntime.
- Es necesario añadir aproximadamente 0,8 s de silencio al final del habla para obtener una transcripción completa.
- La cuantización int8 es lenta en tract (190 ms por chunk) debido a la cuantización dinámica de activaciones; se recomienda fp32 o int4.
- No se han publicado métricas de calidad (WER/CER) ni evaluación de sesgos o alucinaciones en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- El modelo depende de un commit concreto de tract (`Reza2kn/tract 4259abe`), lo que puede afectar a la reproducibilidad si el fork no se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-tract-streaming
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Variante sherpa-onnx: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx
- Variante ONNX fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16
- Variante CoreML fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16
- Variante CoreML iOS15 fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16
- Variante diarización: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization
- Motor tract: https://github.com/sonos/tract
