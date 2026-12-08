# ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice

## Resumen

qwen3-4b-instruct-2507-phi-lattice es una variante experimental del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario ununununununununununununununununununun en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto de cuantizacion y poda: las matrices de proyeccion lineal del modelo base se procesaron con una transformacion propia denominada phi-lattice, que introduce dispersidad estructural en los pesos para reducir el coste de almacenamiento e inferencia.

El modelo base, Qwen3-4B-Instruct-2507, es un transformer denso de 4.022 millones de parametros (4B) con licencia Apache 2.0, orientado a generacion de texto e instrucciones. Esta variante conserva la arquitectura y el tokenizador del original, pero modifica los pesos de las proyecciones lineales, lo que la hace incompatible con el checkpoint estandar sin aplicar el cargador especifico que proporciona el autor.

La relevancia de esta ficha es limitada y conviene advertirlo desde el principio: el repositorio v1 ha sido declarado obsoleto por el propio autor, que ha eliminado los pesos y redirige a una version v2 (qwen3-4b-instruct-2507-phi-lattice-v2). Los datos publicados de la v2 indican 19,63 dB de SQNR y un 12,53% de dispersidad exacta, frente a los aproximadamente 18,6 dB y 8% de dispersidad que se atribuian a esta v1. No hay informacion sobre el proceso de entrenamiento, el dataset ni evaluaciones de calidad downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507), con proyecciones lineales procesadas por phi-lattice |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Pesos empaquetados a 4 bits en la v2 (`qwen3_4b_phi_v2_packed_4bit.pt`); la v1 no especifica formato de cuantizacion mas alla del procesado phi-lattice |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | v1: pesos eliminados del repositorio (sin checkpoint); v2: `.pt` empaquetado a 4 bits mas `phi_loader.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso decoder-only con atencion completa, sin mezcla de expertos. Sobre esa base, el autor aplica un pase de procesado denominado phi-lattice exclusivamente a los pesos de las proyecciones lineales, con el objetivo de inducir dispersidad (pesos a cero) y reducir la huella del modelo. En la v1 se reporta aproximadamente un 8% de dispersidad y 18,6 dB de SQNR; en la v2, 12,53% de dispersidad exacta y 19,63 dB de SQNR.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o cualquier etapa de ajuste adicional. Tampoco se documenta el algoritmo exacto de phi-lattice, su criterio de seleccion de pesos a eliminar ni el impacto en la perplejidad o en tareas downstream. La model card se limita a describir el proceso como un pase de cuantizacion y poda sobre las proyecciones lineales y a remitir a la v2 como version medida y valida.

## Capacidades

- Generacion de texto e instrucciones: hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, aunque no se han publicado evaluaciones que confirmen que se preservan tras el procesado phi-lattice.
- Razonamiento y matematicas: el modelo base esta orientado a tareas de razonamiento; esta variante no documenta resultados propios.
- Generacion de codigo: capacidad esperada por herencia del base, sin verificacion publicada.
- Tool calling y function calling: no documentado en esta ficha; depende de si el procesado de pesos degrada el formato de plantilla del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el modelo base es multilingue, pero esta variante no especifica idiomas.
- Capacidades especiales: ninguna documentada (sin vision, audio ni modo thinking explicito en esta ficha).

## Casos de uso

- Investigacion sobre cuantizacion y poda: el modelo sirve como referencia para estudiar el efecto de la dispersion estructural en proyecciones lineales, comparando SQNR y dispersidad con el checkpoint original de Qwen3-4B.
- Experimentacion con cargadores personalizados: el repositorio v2 incluye `phi_loader.py`, lo que permite probar flujos de carga de pesos empaquetados a 4 bits en entornos de investigacion.
- Despliegue en entornos con memoria muy restringida: el empaquetado a 4 bits de la v2 reduce la huella frente a los pesos en bf16, aunque no hay mediciones de latencia ni throughput publicadas.
- Reproduccion de resultados de la model card: util para verificar los valores de SQNR y dispersidad reportados por el autor en un pipeline propio.
- Prototipado de asistentes conversacionales de bajo coste: si se confirma que la calidad se mantiene, podria usarse para generacion de texto en aplicaciones no criticas, siempre con validacion previa.
- Base para estudios de degradacion por poda: permite medir la perdida de calidad en tareas como MMLU o HumanEval comparando el modelo procesado con el original, algo que el autor no ha publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de fidelidad de reconstruccion de pesos: 18,6 dB de SQNR y aproximadamente 8% de dispersidad en la v1, y 19,63 dB de SQNR con 12,53% de dispersidad exacta en la v2. No hay datos de MMLU, HumanEval, GSM8K ni de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repo v1 ocupa 4,3 GB, pero al no contener checkpoint, ese tamano no refleja la VRAM de inferencia. La v2 empaquetada a 4 bits sugiere una huella en torno a 2-3 GB para los pesos, aunque no se confirma.
- GPU recomendadas: no documentadas. Por tamano (4B), el modelo base cabe en GPUs consumer de 8-16 GB en cuantizaciones de 4-8 bits; esta variante no aporta mediciones propias.
- Compatibilidad con GPU consumer: probable por tamano, no verificada.
- Opciones de despliegue: la libreria declarada es transformers; la v2 requiere `phi_loader.py` para cargar los pesos empaquetados. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-4b-instruct-2507-phi-lattice (v1) | 4,02B | No disponible | Apache 2.0 | Pesos eliminados del repo | Obsoleto, redirige a v2 |
| qwen3-4b-instruct-2507-phi-lattice-v2 | 4,02B (base) | No disponible | Apache 2.0 | Pesos `.pt` 4 bits + loader | 19,63 dB SQNR, 12,53% dispersidad |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | No disponible en esta ficha | Apache 2.0 | Checkpoint completo en HF | Modelo base de referencia |
| Otras variantes cuantizadas de Qwen3-4B (GPTQ, AWQ, GGUF) | 4,02B | Depende del base | Apache 2.0 | Amplia disponibilidad | Formatos estandar, sin loader propietario |

La comparativa con alternativas de la misma categoria es limitada porque no hay benchmarks de calidad publicados para esta variante. Frente a cuantizaciones estandar como GPTQ o AWQ, phi-lattice no ofrece todavia evidencia de que preserve mejor la calidad, y ademas exige un cargador propio, lo que reduce su interoperabilidad.

## Limitaciones y advertencias

- El repositorio v1 esta declarado obsoleto y sus pesos han sido eliminados; no es posible ejecutar el modelo tal como se describe en esta ficha.
- No hay evaluaciones de calidad downstream: se desconoce el impacto real de la dispersion estructural en tareas de razonamiento, codigo o matematicas.
- El proceso phi-lattice no esta documentado en detalle (criterio de poda, calibracion, impacto en capas concretas), lo que dificulta su reproducibilidad.
- Requiere un cargador personalizado (`phi_loader.py` en la v2), lo que rompe la compatibilidad con pipelines estandar de transformers, vLLM o llama.cpp.
- Riesgo de alucinacion: no cuantificado; se hereda el del modelo base, potencialmente agravado por la poda.
- Sesgos: no documentados; se desconocen los sesgos del base y como los modifica el procesado.
- Idiomas: no especificados, aunque el base es multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluaciones hace arriesgado desplegarlo en produccion sin validacion propia.
- El autor es un usuario no verificado y el modelo tiene 48 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio v1 (obsoleto): https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice
- Repositorio v2 recomendado: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
