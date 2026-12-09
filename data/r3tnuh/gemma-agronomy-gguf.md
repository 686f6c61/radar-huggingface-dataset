# r3tnuh/gemma-agronomy-gguf

## Resumen

`r3tnuh/gemma-agronomy-gguf` es una distribucion en formato GGUF de un modelo de la familia Gemma, publicada por el usuario r3tnuh y orientada a tareas de agronomia. El repositorio contiene pesos cuantizados listos para inferencia local con motores compatibles con GGUF, lo que permite ejecutar el modelo en hardware de consumo sin necesidad de GPU de datacenter.

El dato objetivo mas relevante es el recuento de parametros en safetensors: 1.777.088.000, es decir, aproximadamente 1,78 mil millones de parametros. Esto lo situa en la gama de modelos pequenos, adecuados para despliegue en portatiles y equipos de gama media, con un tamano de repositorio de 2,7 GB que sugiere cuantizaciones de 4 a 8 bits.

La model card publicada es practicamente vacia: solo declara la licencia MIT. No hay informacion sobre el dataset de ajuste, el proceso de entrenamiento, los idiomas soportados ni evaluaciones. Por tanto, esta ficha se limita a lo verificable y marca explicitamente como no disponible todo lo que el autor no documenta. Su interes actual es acotado: sirve como ejemplo de fine-tuning de dominio (agronomia) sobre una base Gemma pequena, distribuido en GGUF para uso offline en entornos con conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma, presumiblemente transformer decoder-only; no confirmado por el autor) |
| Parametros totales | 1.777.088.000 (aprox. 1,78 B, dato de safetensors) |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo es GGUF; las variantes concretas no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna mas alla de la pertenencia a la familia Gemma, lo que implica por convencion un transformer decoder-only con atencion multi-cabeza y normalizacion RMSNorm, aunque el autor no lo confirma. Tampoco se documenta el numero de capas, la dimension oculta, el numero de cabezas ni la ventana de contexto efectiva.

Respecto al entrenamiento, la model card no incluye ningun detalle: ni volumen de tokens, ni composicion del dataset agronomico, ni si hubo ajuste supervisado, RLHF o DPO. Se desconoce si el ajuste se hizo sobre Gemma 2B, Gemma 3 1B u otra variante, y no se indica la receta de cuantizacion aplicada (Q4_K_M, Q5_K_M, Q8_0 u otras). Cualquier afirmacion sobre innovaciones tecnicas seria especulativa y no se sostiene con la informacion disponible.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica que el modelo esta preparado para dialogos de tipo chat, presumiblemente con una plantilla de turnos heredada de Gemma.
- Especializacion de dominio: el nombre del repositorio sugiere ajuste sobre contenido agronomico, aunque no se documenta el alcance ni la calidad de esa especializacion.
- Inferencia local: al estar en GGUF, es compatible con motores de inferencia en CPU y GPU de consumo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Consulta agronomica offline en campo: el modelo puede desplegarse en un portatil o mini-PC sin conexion y responder preguntas sobre cultivos, plagas o fertilizacion, aprovechando su tamano reducido (1,78 B) y su formato GGUF para funcionar en entornos rurales con conectividad limitada.
- Asistente de chat integrado en una aplicacion agricola: con el tag `conversational`, puede servir como backend de un chatbot de soporte para tecnicos agricolas, siempre que se valide la calidad de las respuestas antes de produccion.
- Prototipado rapido de fine-tunings de dominio: sirve como referencia para equipos que quieran evaluar el rendimiento de una base Gemma pequena ajustada a un nicho vertical antes de invertir en un modelo mayor.
- Generacion de borradores de documentacion tecnica: puede redactar fichas de producto, resumenes de practicas de cultivo o notas de campo, con revision humana obligatoria por el riesgo de alucinacion.
- Despliegue en hardware modesto para demos: al caber en GPU de consumo y en CPU, es util para demostraciones en ferias, talleres o entornos educativos sin infraestructura cloud.
- Base para evaluacion comparativa de cuantizaciones: permite medir la perdida de calidad entre distintos niveles de cuantizacion GGUF sobre una tarea de dominio concreta, como paso previo a elegir el formato de despliegue definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 1,78 B de parametros, una cuantizacion de 4 bits ocupa en torno a 1,0-1,2 GB de pesos; a 8 bits, unos 1,9-2,1 GB. Hay que sumar el overhead de la ventana de contexto (KV cache), que depende de la longitud de contexto no documentada.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para cuantizaciones de 4-8 bits; una RTX 3060 de 12 GB o superior permite contexto amplio y mayor throughput.
- GPU de consumo: si, cabe en practicamente todas las GPU de consumo modernas (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060 8 GB, RTX 4090 24 GB).
- CPU: viable en inferencia por CPU con llama.cpp, con rendimiento aceptable en procesadores de 8 nucleos o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere esta ultima via). vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que no son la opcion preferente.
- Latencia y throughput: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| r3tnuh/gemma-agronomy-gguf | 1,78 B | no disponible | MIT | GGUF | Fine-tuning de dominio sin documentar |
| Gemma 2 2B (Google) | 2,6 B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Base oficial, ampliamente evaluada |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa pequena con contexto largo y benchmarks publicados |
| Llama 3.2 1B Instruct | 1,24 B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Contexto muy amplio y ecosistema maduro |

La comparacion es aproximada: no se dispone de evaluaciones del modelo de r3tnuh, por lo que no puede afirmarse que iguale o supere a las alternativas en ninguna tarea. La ventaja principal frente a las bases oficiales es la licencia MIT, mas permisiva que las licencias de Gemma y Llama, y la especializacion declarada en agronomia; la desventaja es la ausencia total de documentacion y de garantias de calidad.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, evaluaciones ni limitaciones declaradas por el autor, lo que impide auditar sesgos o calidad.
- Riesgo de alucinacion elevado en dominio especializado: un modelo de 1,78 B ajustado sin documentacion puede generar recomendaciones agronomicas incorrectas (dosis de fertilizantes, tratamientos fitosanitarios) con apariencia de verosimilitud; no debe usarse como fuente de decision sin validacion por un experto.
- Sesgos desconocidos: al no documentarse el dataset, no puede evaluarse el sesgo geografico, cultural o linguistico.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingusimo de la base Gemma o si se ha degradado hacia un unico idioma.
- Contexto desconocido: no se especifica la ventana de contexto, lo que complica el dimensionamiento de memoria y el diseno de aplicaciones multi-turno largas.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni asume responsabilidad; conviene verificar que la base Gemma subyacente no imponga restricciones adicionales heredadas.
- Repositorio con muy poca traccion (387 descargas, 0 likes) y sin mantenimiento documentado: no hay historial de issues ni versionado claro.
- Fechas de creacion y actualizacion inusuales (2026): conviene verificar la procedencia del repositorio antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/r3tnuh/gemma-agronomy-gguf
- Modelo base Gemma (Google): no disponible en la informacion proporcionada
- Paper o blog de entrenamiento: no disponible
- Repositorio de codigo o demo: no disponible
