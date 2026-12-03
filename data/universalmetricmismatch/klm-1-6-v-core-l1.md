# UniversalMetricMismatch/KLM-1.6-V-CORE-L1

## Resumen

KLM-1.6-V-CORE-L1 es una version cuantizada del modelo base MinimaLabs/KLM-1.6, publicada por el usuario UniversalMetricMismatch bajo el identificador UniversalMetricMismatch/KLM-1.6-V-CORE-L1. Se trata de un modelo de lenguaje de aproximadamente 53,9 millones de parametros (segun los pesos reales en safetensors), lo que lo situa en la categoria de modelos pequenos orientados a experimentacion y despliegue ligero. El autor lo presenta como un derivado "certificado" mediante su motor de cuantizacion V-CORE (l1)-Certified v5.0, que afirma estar formalmente verificado en Lean 4.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye pipeline declarado, licencia, idiomas ni datos de benchmarks. La model card describe un proceso de cuantizacion con supuesta verificacion formal (25-27 modulos Lean 4, "0 sorry"), compresion de 6,05x y un desglose de capas que indica 288 capas en INT4 y 0 capas en 1.58-bit, lo que contradice parcialmente las etiquetas del repositorio (que mencionan 1.58-bit y e8-lattice). Estas inconsistencias internas deben tenerse en cuenta.

Por su tamano (53,9 M de parametros) y su naturaleza de finetune cuantizado de un modelo base pequeno, este modelo no compite con LLMs de gran escala. Su interes es principalmente tecnico: ilustra un flujo de cuantizacion post-entrenamiento con supuestas garantias formales, y puede servir como banco de pruebas para herramientas de inferencia en C++/AVX2 o para estudiar tecnicas de compresion. No obstante, la ausencia de documentacion verificable y de resultados reproducibles limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de MinimaLabs/KLM-1.6); detalles no disponibles |
| Parametros totales | 53.883.398 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (288 capas segun la model card); etiquetas del repo mencionan 1.58-bit y 8-bit |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code; requiere libreria vcore-l1-certified) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MinimaLabs/KLM-1.6. Por el nombre y el tamano (53,9 M de parametros) se trata presumiblemente de un transformer decoder-only de escala reducida, pero no se confirma en la documentacion proporcionada. El modelo derivado es el resultado de aplicar el motor de cuantizacion V-CORE (l1)-Certified v5.0, que el autor describe como un sistema de cuantizacion post-entrenamiento basado en medianas l1, compensacion de curvatura entre capas y codigos esfericos hiperbolicos E8.

Segun la model card, el proceso incluye una "certificacion" en Lean 4 (mencionada como 25 modulos en un punto y 27 en otro, con "0 sorry"), una cota de deriva maxima de bloque de 0,0705, una verificacion de matrices de Freivalds marcada como PASSED con un hash SHA-256, y una ratio de compresion de 6,05x (de 377,7 MB a 62,4 MB). El desglose de capas indica 288 capas en INT4, 0 en 1.58-bit y 0 en E8 esferico, lo que no concuerda con las etiquetas del repositorio. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al ser un proceso de cuantizacion, no se espera reentrenamiento, pero no se confirma.

## Capacidades

- Generacion de texto autoregresiva: el ejemplo de la model card muestra generacion con `model.generate` y un cache dinamico (`VCoreDynamicCache`).
- Inferencia en modo integer-only: se documenta una ejecucion nativa en C++17/AVX2 con la bandera `--integer-only` y precision Q14.
- Soporte de cache con agrupacion configurable (`group_size=32`) y modo esferico.
- Razonamiento, codigo, matematicas, vision, audio, tool calling y agentes: no disponible (no se documentan).
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Experimentacion con cuantizacion post-entrenamiento: el modelo sirve para reproducir y auditar el flujo V-CORE descrito, comparando la salida cuantizada con el modelo base MinimaLabs/KLM-1.6 en tareas controladas.
- Pruebas de inferencia integer-only en C++: el binario `vcore-run` permite validar pipelines de inferencia sin dependencias de Python en entornos embebidos o de bajos recursos.
- Banco de pruebas de caches dinamicos: el uso de `VCoreDynamicCache` con modo esferico permite estudiar el comportamiento de la atencion con distintos tamanos de grupo.
- Docencia e investigacion sobre compresion: el modelo, por su tamano reducido (53,9 M de parametros) y su repo de 0,1 GB, es adecuado para demostrar tecnicas de cuantizacion en un portatil.
- Validacion de verificacion formal: util para quienes quieran examinar las afirmaciones de certificacion Lean 4 y la comprobacion de Freivalds, siempre que el codigo fuente este disponible.
- Prototipado de generacion de texto de baja latencia en CPU: con 53,9 M de parametros, la generacion es viable en CPU, aunque la calidad del modelo base no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 53,9 M de parametros, en FP16 ocupa aproximadamente 108 MB; en INT4, en torno a 27-30 MB. El repo completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: la model card documenta la libreria propia `vcore-l1-certified` con `VCoreModelForCausalLM` y un binario nativo C++17/AVX2 (`vcore-run`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KLM-1.6-V-CORE-L1 | 53,9 M | no disponible | no disponible | Cuantizado INT4, requiere libreria propia |
| MinimaLabs/KLM-1.6 (base) | no disponible | no disponible | no disponible | Modelo original sin cuantizar |
| Otros modelos pequenos (<100 M) | variable | variable | variable | No se dispone de comparativa directa en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Inconsistencias en la documentacion: la model card indica 0 capas en 1.58-bit y 0 en E8, mientras que las etiquetas del repositorio mencionan 1.58-bit y e8-lattice; tambien hay discrepancia entre 25 y 27 modulos Lean 4.
- Ausencia de licencia declarada: no se especifican condiciones de uso comercial; debe contactarse con el autor o el modelo base antes de cualquier uso en produccion.
- Sin benchmarks ni evaluacion de calidad: no hay evidencia publicada del rendimiento del modelo ni de la fidelidad respecto al base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones.
- Idiomas no declarados: no se puede garantizar soporte multilingue.
- Dependencia de codigo personalizado: requiere la libreria `vcore-l1-certified`, lo que limita la portabilidad y la integracion con ecosistemas estandar.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-03): dato anomalo que sugiere posibles errores en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/KLM-1.6-V-CORE-L1
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- Paper, blog, repositorio o demo del motor V-CORE: no disponible en la informacion proporcionada.
