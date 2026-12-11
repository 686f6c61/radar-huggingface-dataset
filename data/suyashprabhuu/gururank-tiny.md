# Suyashprabhuu/gururank-tiny

## Resumen

GuruRank Tiny V1 es un modelo de reranking (cross-encoder) de tamano muy reducido, publicado por el desarrollador Suyashprabhuu para el proyecto educativo JEE Guru. Su funcion no es generar respuestas ni ensenar, sino reordenar las paginas de apuntes que devuelve una busqueda inicial en el contexto de la preparacion del examen de acceso a las escuelas de ingenieria de la India (JEE). Dado un par pregunta-pagina, el modelo asigna una puntuacion de relevancia que permite colocar arriba la pagina que mejor responde a la consulta del estudiante.

Tecnicamente es un fine-tune del cross-encoder `cross-encoder/ms-marco-TinyBERT-L2-v2`, un transformer BERT diminuto (familia TinyBERT-L2) distribuido en formato ONNX cuantizado a int8. El peso del modelo ocupa 4,49 MB y el tokenizador 0,71 MB, lo que permite ejecutarlo integramente en el navegador del estudiante mediante ONNX Runtime Web, sin necesidad de servidor para puntuar las paginas.

Su relevancia actual radica en el enfoque de despliegue: demuestra que un reranker util para un dominio vertical (fisica, quimica y matematicas de JEE) puede caber en un dispositivo de consumo y funcionar de forma local, con tiempos de reordenacion de unas 0,063 segundos para 20 candidatos en el equipo de pruebas del autor. La ventana de contexto efectiva es de 192 tokens por par, suficiente para fragmentos cortos de apuntes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT diminuto (TinyBERT-L2), cross-encoder para ranking de pares |
| Parametros totales | no disponible (modelo base TinyBERT-L2; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens por par pregunta-pagina (truncado en entrenamiento) |
| Tipos de cuantizacion | int8 (modelo publicado); el formato ONNX admite otras cuantizaciones no publicadas |
| Idiomas soportados | ingles (en) e hindi, incluido Hinglish (hindi escrito en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `cross-encoder/ms-marco-TinyBERT-L2-v2`. La entrada se codifica como par `[CLS] pregunta [SEP] pagina [SEP]` y la salida es una unica puntuacion de relevancia por par; las paginas se ordenan de mayor a menor puntuacion. El texto se trunca a 192 tokens. Tras el entrenamiento, el modelo se comprimio a int8 (4,49 MB) y, segun el autor, la compresion no produjo perdida medible en el conjunto de validacion.

El ajuste fino se realizo sobre 12.114 pares pregunta-pagina construidos a partir de material de estudio de JEE y preguntas de estilo PYQ (examenes de anos anteriores). Cada par contrapone una pagina correcta con una pagina incorrecta pero superficialmente similar, tomada de los errores de la propia busqueda inicial. El reparto fue de 11.314 pares de entrenamiento y 800 de validacion, con tres rondas de entrenamiento sobre los datos y seleccion de la mejor ronda segun la puntuacion de validacion. El entrenamiento se ejecuto en una GPU gratuita de Kaggle. En validacion, la pagina correcta puntuo por encima de la incorrecta el 76,8 % de las veces (frente al 72,1 % antes del ajuste fino); el autor advierte que esa cifra es algo optimista porque los pares de validacion comparten preguntas con los de entrenamiento. Los datos de entrenamiento no se redistribuyen en el repositorio.

## Capacidades

- Puntuacion de relevancia de pares pregunta-pagina (text-ranking): devuelve una puntuacion por par; mayor valor indica mejor correspondencia.
- Reranking de un pool de candidatos: pensado para reordenar los 20 resultados de una busqueda previa.
- Ejecucion en navegador mediante ONNX Runtime Web, con entradas `input_ids`, `attention_mask` y, si el runtime lo lista, `token_type_ids` (todas int64).
- Soporte de consultas en ingles, hindi y Hinglish.
- Especializacion en contenido de fisica, quimica y matematicas de nivel JEE.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de ranking.
- No realiza busqueda inicial; solo reordena resultados existentes.

## Casos de uso

- Busqueda de apuntes para estudiantes de JEE en el navegador: tras una busqueda hibrida inicial (palabras clave y semantica), GuruRank reordena los 20 candidatos y sube la pagina mas relevante; al ejecutarse en local, evita enviar consultas a un servidor.
- Aplicacion web educativa sin backend de inferencia: el modelo se descarga una vez (4,49 MB) y se cachea en el dispositivo, de modo que el coste de servir puntuaciones es cero para el operador.
- Mejora de motores de busqueda verticales de bajo coste: combinando la puntuacion del modelo con el orden de la busqueda inicial a peso 0,5, se obtiene una mejora medible en Hit@5 (de 49/118 a 57/118 en las pruebas del autor).
- Soporte multilingue para consultas Hinglish: estudiantes que escriben hindi con alfabeto latino obtienen reordenaciones adecuadas, ya que el modelo fue evaluado con 22 preguntas de ese tipo.
- Filtrado de fragmentos en asistentes de estudio: dado un conjunto de extractos recuperados, el modelo selecciona los mas pertinentes antes de pasarlos a un modelo generativo mayor, reduciendo el contexto enviado.
- Despliegue con degradacion elegante: si el dispositivo es debil o el modelo no carga, la aplicacion puede recurrir silenciosamente al orden de la busqueda inicial, garantizando que la busqueda nunca se rompa.
- Prototipado rapido de sistemas de recuperacion en entornos con recursos limitados: sirve como reranker de referencia en portatiles o moviles durante el desarrollo.

## Benchmarks y rendimiento

Prueba del autor sobre 118 preguntas nuevas no vistas en entrenamiento (42 directas, 32 reformuladas, 22 en Hinglish, 22 de formulas; fisica 56, quimica 49, matematicas 13). Hit@5 indica que la pagina correcta aparece entre los 5 primeros resultados.

| Sistema | Hit@5 | MRR@10 |
|---|---|---|
| Busqueda inicial sola (hibrida palabra clave + semantica) | 49/118 | 0,246 |
| GuruRank Tiny V1 sobre la busqueda inicial (pool de 20) | 57/118 | 0,341 |

Velocidad: aproximadamente 0,063 segundos por pregunta para reordenar 20 paginas en el equipo de pruebas del autor; el rendimiento en navegador de movil puede variar. En el conjunto de validacion, la pagina correcta supero a la incorrecta el 76,8 % de las veces tras el ajuste fino (72,1 % antes). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en int8; el modelo pesa 4,49 MB y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU y en navegador. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaria con holgura, pero es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles; el cuello de botella es el runtime ONNX, no la memoria.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en servidor, y conversiones a otros runtimes ONNX compatibles. No se distribuyen pesos en GGUF ni safetensors.
- Latencia y throughput: unos 0,063 s por pregunta para 20 paginas en el equipo de pruebas del autor; el throughput depende del hardware y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GuruRank Tiny V1 | TinyBERT-L2 (recuento no publicado) | 192 tokens | Apache-2.0 | ONNX int8 | Especializado en JEE, ejecutable en navegador |
| cross-encoder/ms-marco-TinyBERT-L2-v2 | TinyBERT-L2 | 512 tokens (tipico del base) | Apache-2.0 | safetensors/PyTorch | Modelo base generalista de reranking MS MARCO |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | MiniLM-L6 | 512 tokens | Apache-2.0 | safetensors/PyTorch | Mayor capacidad y calidad general, mas pesado |
| bge-reranker-base | BERT-base | 512 tokens | MIT | safetensors | Reranker multilingue de mayor tamano |

La comparacion de rendimiento con estos modelos no esta disponible en la informacion proporcionada; el autor solo publica la comparacion contra su propia busqueda inicial.

## Limitaciones y advertencias

- No es un chatbot ni un profesor: no responde preguntas ni genera texto.
- No realiza busqueda inicial; solo reordena paginas que otra busqueda ha encontrado. Para 44 de las 118 preguntas de prueba, la pagina correcta no estaba entre los 20 candidatos, y el reranker no puede recuperarla.
- La prueba de 118 preguntas es pequena; el autor la califica de prometedora, no de prueba definitiva. Matematicas conto solo con 13 preguntas, por lo que esa cifra es evidencia debil.
- La validacion interna (76,8 %) es optimista porque comparte preguntas con el entrenamiento.
- Ventana de contexto de 192 tokens: fragmentos mas largos se truncan y pueden perder informacion relevante.
- Cobertura limitada a ingles, hindi y Hinglish; no se documenta soporte de otras lenguas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos en la puntuacion de relevancia.
- No se documentan sesgos especificos; al estar entrenado con material de JEE, puede favorecer estilos de redaccion presentes en ese corpus.
- Licencia Apache-2.0: permite uso comercial, copia y modificacion, con obligacion de mantener la atribucion al modelo base y a JEE Guru / GuruRank Tiny V1.
- No se han publicado los datos de entrenamiento, lo que limita la auditoria del modelo.
- En produccion conviene implementar un fallback al orden de la busqueda inicial si el modelo no carga o el dispositivo es debil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suyashprabhuu/gururank-tiny
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-TinyBERT-L2-v2
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- TinyBERT (paper): https://arxiv.org/abs/1909.10351
- MS MARCO (dataset de referencia del base): https://microsoft.github.io/msmarco/
