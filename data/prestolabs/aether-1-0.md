# PrestoLabs/Aether-1.0

## Resumen

Aether 1.0 es una familia de modelos de lenguaje desarrollada por PrestoLabs, distribuida bajo licencia MIT y pensada para uso local en chat, programacion, redaccion y resolucion de problemas en varios pasos. La familia incluye dos variantes: una version MoE de 35B con aproximadamente 3B de parametros activos por token (35B-A3B), derivada de Qwen3.5-35B-A3B, y una version densa de 9B orientada a entornos con memoria limitada.

El modelo se publica en formato safetensors en BF16 para la variante 35B-A3B (21 shards, en total 119,7 GB de repositorio incluyendo todas las variantes) y en GGUF cuantizado (Q8_0 para el 35B-A3B y Q4_K_M para el 9B), lo que facilita el despliegue con llama.cpp y Ollama. Tambien se ofrece una compresion experimental de 0,5 bits que el propio autor desaconseja para uso real por su perdida de calidad.

La relevancia actual radica en su orientacion a inferencia local con un modelo mixto grande pero de activacion reducida, lo que permite un equilibrio entre capacidad y coste computacional. No obstante, la informacion publicada es escasa: no hay benchmarks, no se detallan los idiomas soportados ni los datos de entrenamiento, y los metadatos del Hub no indican pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) para 35B-A3B, basada en Qwen3.5-35B-A3B |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) en la variante 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (variante 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, GGUF Q8_0 (35B-A3B), GGUF Q4_K_M (9B) y una compresion experimental de 0,5 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16, 21 shards), GGUF (Q8_0 y Q4_K_M) |

## Arquitectura y entrenamiento

La variante principal, Aether 35B-A3B, emplea una arquitectura de mezcla de expertos (Mixture-of-Experts) que activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones por cada token generado. Este diseno reduce el coste de calculo por token respecto a un modelo denso equivalente, aunque en tiempo de ejecucion la memoria debe alojar todos los pesos. El modelo se construye sobre Qwen3.5-35B-A3B, segun indica el autor en la model card.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional especifica de este modelo frente a su base. La variante 9B aparece mencionada en la model card como alternativa densa, pero sin especificaciones de arquitectura detalladas.

## Capacidades

- Generacion de texto conversacional y no conversacional, orientada a chat y redaccion.
- Programacion: la model card ejemplifica la generacion de funciones Python con pruebas y manejo de casos limite.
- Seguimiento de instrucciones y resolucion de problemas en varios pasos, segun la descripcion del autor.
- Uso en local: distribuida en GGUF para llama.cpp y Ollama.
- Sin evidencia de soporte de tool calling o function calling en la informacion disponible.
- Sin evidencia de modo de razonamiento explicito, capacidades de vision o audio, ni etiquetas think en la model card.
- Multiidioma: no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede generar funciones y pruebas unitarias a partir de descripciones, y ejecutarse en estaciones de trabajo mediante GGUF con llama.cpp u Ollama, lo que permite mantener el codigo en local sin enviar datos a terceros.
- Chat de escritorio con contexto personal: el modelo se puede integrar en clientes de chat locales mediante la API compatible con endpoints indicada en los tags, para asistencia en redaccion y preguntas generales.
- Prototipado de aplicaciones conversacionales: gracias a la licencia MIT, el modelo puede incluirse en desarrollos comerciales y experimentos internos sin restricciones de uso.
- Generacion de documentacion tecnica: redaccion de explicaciones, guias y notas a partir de codigo o requisitos, con revision humana posterior dada la ausencia de garantias de exactitud.
- Educacion y ejercicios guiados: resolucion de problemas paso a paso en entornos con memoria limitada usando la variante 9B en Q4_K_M.
- Evaluacion e investigacion de MoE: la variante 35B-A3B permite estudiar el comportamiento de un MoE de activacion de 3B en tareas de razonamiento y generacion de codigo sobre hardware de gama alta.
- Automatizacion de tareas textuales por lotes: resumenes, reescritura y clasificacion ligera ejecutados localmente con cuantizacion Q4_K_M del 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Coming soon..." en la seccion de benchmarks y advierte de que las puntuaciones publicadas para el modelo base (Qwen3.5-35B-A3B) no establecen el rendimiento de Aether 1.0.

## Requisitos de hardware

- Variante 35B-A3B en BF16: aproximadamente 69 GB solo de pesos, a los que hay que sumar la cache de contexto y el overhead del runtime. Requiere GPUs como A100 80GB o H100 80GB, o varias GPUs.
- Variante 35B-A3B en GGUF Q8_0: el autor indica 36,9 GB de modelo mas overhead de runtime y cache. Encuadra en GPU con 48-80 GB de VRAM (A6000, A100, H100) y, con dificultades, en configuraciones de 48 GB; en consumer GPU de 24 GB (RTX 4090) no cabe completo y requeriria descarga de capas a RAM, con latencia muy superior.
- Variante 9B en GGUF Q4_K_M: el tamano no se especifica, pero por numero de parametros se estima en torno a 5-6 GB, por lo que cabria en GPUs consumer de 8-12 GB (RTX 3060, RTX 4070, RTX 4090) y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp y Ollama (distribucion GGUF y pagina oficial en Ollama), y runtime compatible con safetensors para la version BF16. La model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponible.
- La compresion experimental de 0,5 bits se describe como no fiable y no debe usarse en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aether 1.0 35B-A3B | 35B (MoE) | Aproximadamente 3B | No disponible | MIT | Safetensors BF16 y GGUF Q8_0 |
| Qwen3.5-35B-A3B (modelo base) | 35B (MoE) | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| Aether 1.0 9B | 9B (densa, segun model card) | No aplica | No disponible | MIT | GGUF Q4_K_M |

No hay datos de rendimiento comparado publicados que permitan ordenar estas opciones por calidad. La comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede producir respuestas incorrectas y codigo que falla en entradas no vistas; se recomienda verificar afirmaciones facturadas y ejecutar pruebas independientes.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa del rendimiento relativo frente a su base.
- Sesgos conocidos: no disponibles; al no documentarse la composicion de los datos de entrenamiento no se puede estimar su comportamiento en dominios sensibles.
- Idiomas soportados: no disponible, lo que impide garantizar calidad en castellano u otros idiomas distintos del ingles.
- Longitud de contexto: no disponible; no se puede planificar el uso en tareas que requieran ventanas extensas.
- La cuantizacion experimental de 0,5 bits no debe utilizarse: el autor indica que no se acerca al rendimiento del modelo original.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con la atribucion correspondiente y sin garantia.
- Para la variante 35B-A3B, el requisito de memoria de todos los pesos, aunque solo se activen 3B, limita su ejecucion en GPUs consumer.
- Los metadatos del Hub no especifican pipeline, y la model card lo etiqueta como text-generation; conviene verificar la integracion en produccion.
- La variante 35B BF16 esta dividida en 21 shards, por lo que hay que conservar todos los ficheros, indice, configuracion, tokenizer y plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/PrestoLabs/Aether-1.0
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Pagina de Ollama: https://ollama.com/PrestoLabs/Aether-1.0
