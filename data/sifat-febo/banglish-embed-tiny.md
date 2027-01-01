# sifat-febo/banglish-embed-tiny

## Resumen

Banglish Embed Tiny es un modelo de embeddings de frases desarrollado por Sifat Febo, disenado especificamente para recuperacion y similitud semantica entre texto en bengali (escritura bengali) y banglish (bengali romanizado). Con 2.849.792 parametros totales y un peso de aproximadamente 12 MB, el modelo resuelve el problema de la recuperacion entre scripts: permite buscar en un idioma y encontrar resultados en el otro, algo relevante en un contexto donde millones de hablantes de bengali escriben de forma romanizada en redes sociales, mensajeria y buscadores.

La relevancia del modelo reside en su eficiencia extrema: entrenado desde cero con un vocabulario propio de 16.000 palabras construido para ambos scripts, cabe en una pestana de navegador y se ejecuta en CPU. Ofrece un rendimiento cercano al de modelos cien veces mas grandes en tareas de emparejamiento entre scripts (0,990 en recuperacion bengali a banglish). La longitud de contexto es muy corta, en torno a 45 palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), entrenado desde cero |
| Parametros totales | 2.849.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Aproximadamente 45 palabras (truncado) |
| Tipos de cuantizacion | fp32 (ONNX); pesos safetensors en precision original |
| Idiomas soportados | bn (bengali), en (ingles); banglish (bengali romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder tipo BERT entrenada integramente desde cero, sin partir de ningun modelo base preentrenado. Su vocabulario propio de 16.000 palabras fue construido conjuntamente para escritura bengali y banglish, lo que reduce drasticamente el tamano del modelo al no arrastrar vocabulario multilingue innecesario. Esta decision implica que el tokenizer es propio y no es compatible con pipelines disenados alrededor de tokenizers multilingues estandar.

Los datos de entrenamiento proceden del dataset BanglaTLit (licencia MIT), compuesto por pares de frases en ambos scripts. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El modelo viene acompanado de una version ONNX verificada frase a frase contra el modelo PyTorch, con vectores identicos hasta seis decimales.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion.
- Recuperacion entre scripts: dada una frase en bengali, encuentra su equivalente en banglish y viceversa.
- Manejo de code-switching bengali-ingles.
- Ejecucion en navegador mediante transformers.js y ONNX Runtime (sin Python).
- Ejecucion en CPU de forma eficiente y en dispositivos de gama baja.
- Compatible con text-embeddings-inference y endpoints compatibles.
- Explicitamente no ofrece generacion de texto, razonamiento, codigo ni capacidades multilingues fuera de los idiomas declarados.

## Casos de uso

- Busqueda en redes sociales: indexar publicaciones en banglish y permitir consultas en escritura bengali (o viceversa), gracias a su capacidad de recuperacion entre scripts con un acierto del 0,990.
- Moderacion de contenido en plataformas regionales: detectar duplicados o reenvios de mensajes donde un usuario escribe en bengali y otro en romanizado.
- Sistemas de preguntas y respuestas sobre documentos: emparejar consultas del usuario en banglish con fragmentos de documentacion en bengali.
- Clasificacion y agrupacion de feedback de usuarios: generar embeddings de comentarios mixtos para clustering y deteccion de temas recurrentes.
- Despliegue en el navegador para herramientas de accesibilidad: gracias a su formato ONNX de 12 MB, se puede integrar en una web para buscar en un corpus local sin servidor ni conexion.
- Deduplicacion en bases de datos de baja latencia: el modelo cabe en memoria y puede ejecutarse en CPU para procesar miles de pares en entornos sin GPU.
- Motores de busqueda offline para aplicaciones moviles: el tamano reducido permite empotrar el modelo y los embeddings en el dispositivo.

## Benchmarks y rendimiento

| Modelo | Bengali a Banglish | Banglish a Bengali | Tamano |
|---|---|---|---|
| banglish-embed | 0,995 | 0,992 | 0,95 GB |
| banglish-embed-minilm-small | 0,988 | 0,986 | 0,47 GB |
| banglish-embed-tiny (este modelo) | 0,990 | 0,987 | 0,012 GB |

La metrica mide si la frase correcta queda primera entre 2.000 candidatas, contando los empates como error. Los tres modelos se evaluaron sobre los mismos 2.000 pares.

## Requisitos de hardware

- Inferencia en CPU: viable, con un footprint de memoria inferior a 100 MB en fp32.
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU moderna. En GPU es posible usar vLLM o TGI, pero no aportan ventaja significativa.
- Consumo de VRAM: menor de 0,1 GB, por lo que cabe en cualquier GPU consumer e incluso en dispositivos moviles.
- Despliegue: sentence-transformers, transformers.js (navegador), ONNX Runtime (Node, C#, moviles), text-embeddings-inference.
- Latencia y throughput: no disponible en la informacion proporcionada, aunque el tamano del modelo sugiere tiempos de inferencia muy bajos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (recuperacion entre scripts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banglish-embed | no disponible | no disponible | 0,995 / 0,992 | no disponible | Hugging Face |
| banglish-embed-minilm-small | no disponible | no disponible | 0,988 / 0,986 | no disponible | Hugging Face |
| banglish-embed-tiny | 2.849.792 | ~45 palabras | 0,990 / 0,987 | Apache 2.0 | Hugging Face |

Los tres modelos pertenecen al mismo autor y comparten metodologia de evaluacion. Banglish Embed Tiny ofrece un rendimiento muy cercano al modelo grande con un tamano aproximadamente 80 veces menor. No se dispone de informacion sobre otros modelos comparables de terceros en el material proporcionado.

## Limitaciones y advertencias

- Contexto muy limitado: aproximadamente 45 palabras, tras lo cual se trunca la entrada.
- Funcionalidad restringida a similitud semantica de frases; no genera texto ni razona.
- Tokenizer propio no compatible con pipelines basados en tokenizers multilingues estandar; puede requerir adaptaciones.
- Solo cubre bengali, banglish e ingles; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinacion no aplica, pero si riesgo de falsos positivos en similitud por el estilo de entrenamiento especifico.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento proceden de BanglaTLit (MIT); conviene verificar condiciones de atribucion.
- En produccion, no sustituye a un modelo de embeddings generalista si se necesita multilingue o contexto largo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/sifat-febo/banglish-embed-tiny)
- [banglish-embed](https://huggingface.co/sifat-febo/banglish-embed)
- [banglish-embed-minilm-small](https://huggingface.co/sifat-febo/banglish-embed-minilm-small)
- [Dataset BanglaTLit](https://huggingface.co/datasets/aplycaebous/BanglaTLit)
