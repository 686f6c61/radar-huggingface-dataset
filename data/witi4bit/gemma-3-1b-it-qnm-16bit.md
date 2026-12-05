# WiTi4Bit/gemma-3-1b-it-qnm-16bit

## Resumen

`WiTi4Bit/gemma-3-1b-it-qnm-16bit` es una conversión cuantizada del modelo `google/gemma-3-1b-it` de Google DeepMind, publicada por el usuario WiTi4Bit. No se trata de un modelo entrenado desde cero, sino de un artefacto de pesos que aplica un esquema de cuantización propietario denominado QNM (quantized nibble mapping): cada peso se cuantiza simétricamente a enteros de 16 bits y después se descompone en cuatro nibbles de 4 bits que se empaquetan en bytes `UINT8`.

El objetivo declarado es la inferencia en CPU mediante pipelines SIMD de producto escalar entero, preservando una fidelidad numérica que el autor equipara a la precisión de mantisa de FP16 (10 bits) o superior. El repositorio ocupa 3,3 GB y contiene 2.000.493.469 parámetros en formato safetensors, coherentes con el modelo base Gemma 3 de 1B.

La relevancia de esta ficha es acotada: se trata de una conversión experimental con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y dependiente de un runtime propio alojado en GitHub. Resulta útil como referencia de técnicas de empaquetado de pesos, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base `google/gemma-3-1b-it`; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 2.000.493.469 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT16 simetrico (per_row / per_tensor) descompuesto en 4x INT4 empaquetado en UINT8; el autor lo describe como equivalente a F16 con mantisa de 10 bits |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por el autor de la conversion. Es una transformacion de pesos del checkpoint `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 de Google DeepMind. Cualquier detalle sobre datos de entrenamiento, numero de tokens, composicion del dataset o etapas de RLHF/DPO corresponde al modelo base y no se incluye en la informacion proporcionada.

La innovacion tecnica reside en el pipeline de conversion en tres etapas: (1) cuantizacion simetrica de tensores en coma flotante (BF16, FP16, FP32) a enteros de 16 bits con signo en el rango [-32767, 32767], acompanados de un factor de escala `float32` por tensor o por fila; (2) descomposicion bit-slice de cada entero en cuatro nibbles de 4 bits con signo en rango [-8, 7]; (3) empaquetado de pares de nibbles en bytes `UINT8` mediante operaciones de mascara y desplazamiento. El autor afirma que el proceso es 100% bit-exact y reversible al INT16 original. La ejecucion requiere un runtime C/SIMD especifico publicado en GitHub, ya que los pesos no son compatibles con PyTorch estandar.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base `gemma-3-1b-it` (variante instruction-tuned).
- Razonamiento basico y respuesta a instrucciones propias de un modelo de 1B parametros.
- Inferencia en CPU con pipelines SIMD enteros, sin necesidad de GPU.
- Capacidades de codigo y matematicas: no disponibles de forma especifica en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en CPU sin GPU: el formato esta disenado para ejecutarse con el runtime C/SIMD del autor en equipos sin acelerador grafico, usando producto escalar entero en lugar de operaciones en coma flotante.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para estudiar empaquetado de nibbles y cuantizacion simetrica INT16 frente a esquemas INT4/INT8 convencionales.
- Prototipado de inferencia de bajo nivel: util para desarrolladores que quieran experimentar con kernels SIMD y comparar el rendimiento del producto escalar entero frente a implementaciones FP16.
- Educacion e investigacion: permite analizar la fidelidad numerica de una conversion bit-exact y su impacto en la calidad de las respuestas de un modelo de 1B parametros.
- Entornos con memoria limitada: el empaquetado de 2 nibbles por byte reduce el espacio de almacenamiento respecto a pesos en coma flotante de 16 bits, lo que puede interesar en dispositivos con restricciones de RAM.
- Pruebas de integracion con runtimes alternativos: util para validar la portabilidad de formatos de pesos personalizados frente a estandares como GGUF o safetensors nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario objetivo (inferencia en CPU); no disponible para despliegue en GPU.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecucion en CPU mediante el runtime C/SIMD del autor.
- Compatibilidad con GPU consumer: no disponible; no se documenta soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: exclusivamente el runtime `WiTi4Bit/runtime-gemma-3-1b-it-qnm-16bit` (C/SIMD). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario.
- Latencia y throughput estimados: no disponibles.
- Espacio en disco: 3,3 GB de repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WiTi4Bit/gemma-3-1b-it-qnm-16bit` | 2.000.493.469 | no disponible | safetensors (QNM INT16/4xINT4) | gemma | HF, runtime propio en GitHub |
| `google/gemma-3-1b-it` (modelo base) | ~1B (segun familia Gemma 3) | no disponible en esta ficha | safetensors (BF16/FP16) | gemma | HF, amplio soporte en frameworks |
| Cuantizaciones GGUF de Gemma 3 1B (Q4_K_M, Q8_0, etc.) | ~1B | heredado del base | GGUF | gemma | HF, soportadas por llama.cpp y Ollama |

La comparativa se limita al modelo base y a cuantizaciones GGUF genericas, ya que no se dispone de datos de rendimiento del artefacto QNM para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier sesgo, alucinacion o limitacion linguistica proviene del modelo base `google/gemma-3-1b-it` y no se documenta de forma especifica en esta conversion.
- Dependencia de un runtime propietario: los pesos no son cargables con PyTorch, transformers, llama.cpp ni vLLM; requieren el motor C/SIMD del autor, lo que limita la portabilidad y la integracion en pipelines existentes.
- Ausencia total de benchmarks: no hay evidencia publicada de que la cuantizacion preserve la calidad del modelo base en tareas reales, mas alla de la afirmacion del autor sobre fidelidad numerica.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use de Google, que imponen restricciones y obligaciones de atribucion; es necesario revisarlos antes de cualquier despliegue en produccion.
- Madurez y soporte: cero descargas y cero likes en el momento de la consulta, sin issues ni comunidad documentada; el proyecto debe considerarse experimental.
- Idiomas y contexto: no se especifican, por lo que no se puede garantizar cobertura multilingue ni una ventana de contexto concreta sin consultar el modelo base.
- Riesgo de alucinacion: inherente a un modelo de 1B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Fecha de creacion futura en los metadatos (2026-12-05): conviene verificar la integridad y procedencia del repositorio antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WiTi4Bit/gemma-3-1b-it-qnm-16bit
- Runtime C/SIMD del autor: https://github.com/WiTi4Bit/runtime-gemma-3-1b-it-qnm-16bit
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
