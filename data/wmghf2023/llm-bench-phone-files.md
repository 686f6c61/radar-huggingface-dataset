# wmghf2023/llm-bench-phone-files

## Resumen

El repositorio `wmghf2023/llm-bench-phone-files` no es un modelo de lenguaje en sentido estricto, sino un paquete de artefactos para ejecutar un benchmark de inferencia en dispositivo (on-device) sobre un telefono Android. Contiene una aplicacion de benchmark (`llm_bench.apk`, arm64), una carpeta `llm_bench/` con los binarios y pesos organizados por runtime (`mnn`, `gguf`, `onnx`), y los pesos del modelo Qwen3.5-4B convertidos a tres formatos distintos: MNN, GGUF Q4_1 (llama.cpp) y ONNX Runtime q4.

El modelo subyacente es Qwen3.5-4B, con aproximadamente 4.205.751.296 parametros segun los datos de safetensors del repositorio, y licencia Apache-2.0 segun la model card. El proposito del paquete es medir el rendimiento (latencia, throughput, consumo) de distintos runtimes de inferencia en hardware movil, no servir como modelo de proposito general para produccion.

Es relevante para desarrolladores que quieran evaluar la viabilidad de ejecutar LLMs de ~4B en telefonos Android con cuantizacion de 4 bits, comparando MNN, llama.cpp y ONNX Runtime. El repositorio tiene 0 descargas y 0 likes, y la model card lo marca explicitamente como "private", lo que sugiere que es un artefacto de trabajo personal mas que un recurso comunitario consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B como modelo base) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: GGUF Q4_1, ONNX Runtime q4, MNN (formato 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (segun la model card, para los pesos de Qwen3.5-4B); la licencia del repositorio en si no consta |
| Formato de pesos | safetensors, GGUF (Q4_1), ONNX (q4), MNN |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer de la familia Qwen con aproximadamente 4.200 millones de parametros. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card solo indica que los pesos estan bajo licencia Apache-2.0 y que han sido convertidos por tres herramientas distintas.

La innovacion tecnica del repositorio no esta en el modelo sino en el empaquetado: exporta el mismo modelo a tres formatos de runtime movil (MNN, llama.cpp GGUF Q4_1 y ONNX Runtime q4) para permitir comparaciones directas de rendimiento en un telefono Android. El tag `imatrix` sugiere que alguna de las cuantizaciones GGUF pudo generarse con matrices de importancia, aunque no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` esta presente en el repositorio).
- Inferencia on-device en Android mediante tres runtimes alternativos: MNN, llama.cpp y ONNX Runtime.
- Ejecucion con cuantizacion de 4 bits, orientada a reducir huella de memoria en movil.
- Benchmark de latencia, throughput y consumo en hardware movil a traves de la app `llm_bench.apk`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Evaluacion de runtimes moviles: comparar MNN, llama.cpp y ONNX Runtime ejecutando el mismo modelo Qwen3.5-4B en 4 bits sobre un telefono Android, midiendo latencia por token y throughput.
- Seleccion de stack de inferencia para apps Android: usar los artefactos para decidir que runtime ofrece mejor relacion rendimiento/memoria antes de integrar un LLM en una aplicacion de produccion.
- Pruebas de cuantizacion en dispositivo: validar la calidad de salida de las exportaciones Q4_1 y q4 frente al modelo original en escenarios conversacionales basicos.
- Prototipado de asistentes offline: desplegar un LLM de ~4B en un telefono sin conexion para tareas de generacion de texto simples, aprovechando que el modelo cabe en 4 bits.
- Investigacion de benchmarking movil: usar la app y los pesos como base reproducible para publicar comparativas de hardware (SoC, RAM, GPU integrada) en inferencia LLM.
- Formacion y demos: mostrar en talleres como se empaqueta un modelo en multiples formatos moviles y como se ejecuta desde una APK en un dispositivo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: un modelo de ~4.200 millones de parametros en 4 bits ocupa aproximadamente 2,1-2,5 GB de pesos, mas overhead de runtime; se recomienda un telefono con al menos 6-8 GB de RAM para margen operativo.
- GPU recomendadas: no aplica GPU de escritorio; el objetivo es hardware movil Android arm64 con aceleracion por CPU, GPU integrada o NPU segun el runtime (MNN y ONNX Runtime pueden usar aceleradores del SoC).
- Cabe en consumer GPU: si, en GPU de escritorio con 6-8 GB de VRAM para las variantes 4-bit, aunque el paquete esta pensado para movil.
- Opciones de despliegue: MNN, llama.cpp (GGUF Q4_1), ONNX Runtime (q4); la app `llm_bench.apk` es el punto de entrada documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| llm-bench-phone-files (Qwen3.5-4B empaquetado) | ~4,2B | no disponible | Apache-2.0 (modelo base) | Benchmark on-device multi-runtime |
| Qwen3.5-4B original | ~4,2B | no disponible | Apache-2.0 | Modelo base de proposito general |
| Otros paquetes de benchmark movil | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos artefactos y alternativas, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- El repositorio es un paquete de benchmark, no un modelo listo para produccion; su uso previsto es medir rendimiento en Android.
- La model card lo etiqueta como "private", lo que puede implicar que no este pensado para redistribucion ni soporte.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base en esta ficha.
- La licencia del repositorio en si no consta; solo se indica Apache-2.0 para los pesos de Qwen3.5-4B, lo que conviene verificar antes de uso comercial.
- No hay informacion sobre longitud de contexto, idiomas soportados ni calidad de las cuantizaciones 4-bit frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion comunitaria.
- La fecha de creacion indicada (2026-12-05) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes o un artefacto de prueba.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wmghf2023/llm-bench-phone-files
- Modelo base Qwen3.5-4B: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
