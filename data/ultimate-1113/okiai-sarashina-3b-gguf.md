# ultimate-1113/OkiAI-Sarashina-3B-GGUF

## Resumen
OkiAI-Sarashina-3B-GGUF es la version cuantizada en formato GGUF del modelo ajustado OkiAI-Sarashina-3B, desarrollado por el usuario ultimate-1113. Se trata de un ajuste fino del modelo instructivo japones sbintuitions/sarashina2.2-3b-instruct-v0.1 (3.355.609.600 parametros) especializado en responder preguntas cortas de un solo turno sobre el contenido de la Wplace Okinotorishima Wiki, una wiki de caracter ficticio con articulos en japones. El objetivo es un modelo de preguntas y respuestas de tipo enciclopedia interna, sin busqueda externa ni colecciones adicionales de QA: las respuestas se apoyan unicamente en los pesos ajustados con el material de la wiki.

La relevancia de esta publicacion es limitada pero concreta: cubre el caso habitual de convertir un ajuste fino de dominio en un artefacto portable para llama.cpp, con versiones Q8_0 (aproximadamente 3,57 GB) y Q4_K_M (aproximadamente 2,07 GB) y sin necesidad de GPU. El modelo es monolingue en japones, tiene licencia MIT y no publica datos de contexto maximo de forma explicita; el ejemplo de la model card usa una ventana de 1024 tokens y genera hasta 96 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base: sbintuitions/sarashina2.2-3b-instruct-v0.1), 32 capas |
| Parametros totales | 3.355.609.600 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de la model card ejecuta llama-cli con `-c 1024` |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (el repositorio tambien enlaza versiones BF16, MLX 8bit y MLX 4bit del modelo base) |
| Idiomas soportados | japones (`ja`) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es sbintuitions/sarashina2.2-3b-instruct-v0.1, un transformer de arquitectura Llama con 3.355.609.600 parametros y 32 capas. Sobre el se aplico un ajuste supervisado de dominio: continuacion de texto sobre 469 articulos de la Wplace Okinotorishima Wiki (capturados el 27 de diciembre de 2026) fragmentados en 963 piezas, durante dos epocas, seguida de aprendizaje supervisado con pares de pregunta y respuesta durante 15 epocas. El ajuste se realizo con QLoRA de rango 32 y alpha 64, integrando las actualizaciones de 224 capas de proyeccion a lo largo de las 32 capas en los pesos fijos del modelo base.

El conjunto de datos de QA se genero con Codex GPT-6 combinando extraccion de tablas y registro de los articulos originales, con verificacion posterior de candidatos antiguos: de 18.132 pares cuya respuesta se comprueba que es un fragmento continuo del texto fuente, se usaron 17.413 en el entrenamiento. La model card indica explicitamente que no hubo revision humana completa del conjunto. La cuantizacion GGUF emplea un tokenizador de tipo Unigram (campo de vocabulario `t5` en el GGUF, valor que llama.cpp usa para identificar Unigram) con respaldo a nivel de byte; el autor advierte de posibles diferencias entre runtimes en el manejo de saltos de linea y kanjis poco frecuentes.

## Capacidades
- Generacion de texto y respuestas cortas de un solo turno (pregunta-respuesta) en japones sobre el contenido de la Wplace Okinotorishima Wiki.
- Respuestas factuales para nombres de estaciones, fechas de inauguracion, resultados de carreras y otros campos concretos, siempre que la pregunta incluya el nombre del objeto y el ano o contexto relevantes.
- Formato conversacional con delimitadores `<|user|>` y `<|assistant|>`, o bien plantilla de chat aplicada por el runtime.
- Funcionamiento en local, sin recuperacion externa ni busqueda en la wiki, una vez descargados los pesos y el tokenizador.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso
- Consulta interna de un diccionario de dominio: el modelo responde a preguntas aisladas sobre campos de la wiki (por ejemplo, fechas de apertura de lineas o resultados deportivos), siempre que la cuestion se pase individualmente y sin conversacion previa, tal como se describen los experimentos de la model card.
- Prototipos de asistente sobre ficcion y worldbuilding: sirve para comprobar como responde un modelo ajustado a datos ficticios con un presupuesto bajo de VRAM, gracias a las cuantizaciones Q8_0 (3,57 GB) y Q4_K_M (2,07 GB).
- Despliegue en CPU con llama.cpp: el ejemplo oficial ejecuta `llama-cli -ngl 0 -c 1024 -n 96` sin capa en GPU, util para entornos sin acelerador y para pruebas de integracion en CI.
- Evaluacion de cuantizacion: dispone de tablas comparativas entre Q8_0 y Q4_K_M sobre cuatro conjuntos de preguntas, lo que permite medir la perdida de exactitud por cuantizacion en un dominio cerrado.
- Base para laboratorios de ajuste de dominio: el procedimiento (QLoRA rango 32, alpha 64, 2 epocas de continuacion y 15 de SFT) sirve como plantilla reproducible para adaptar un 3B japones a una wiki interna.
- Test de robustez lingueistica en japones: el tokenizador Unigram con respaldo de bytes permite estudiar el comportamiento de llama.cpp frente a kanjis raros y saltos de linea.
- Integracion como endpoint compatible (la etiqueta `endpoints_compatible` aparece en metadatos del Hub), lo que facilita probar la version cuantizada en servidores de inferencia que carguen GGUF.

## Benchmarks y rendimiento
Los datos publicados miden coincidencia exacta (tras eliminar espacios exteriores) entre la respuesta del modelo y el texto extraido de la wiki, en un entorno llama.cpp b7099 con Unigram y respaldo de bytes para Windows:

| Formato | Preguntas coloquiales | Otra formulacion | Parafrasis fuera de entrenamiento | Valores actualizados |
|---|---:|---:|---:|---:|
| Q8_0 | 80 / 100 | 17 / 20 | 227 / 228 | 16 / 16 |
| Q4_K_M | 76 / 100 | 16 / 20 | 224 / 228 | 16 / 16 |

El autor anade una evaluacion aparte con preguntas fijadas de antemano y GGUF Q8_0 (longitud maxima de 96 tokens, frente a 256 en BF16): 51 de 60 aciertos en parafrasis de hechos aprendidos, 3 de 20 en articulos solo vistos en texto base, 11 de 25 respuestas correctas de «desconocido» en items sin determinar y 0 de 9 respuestas correctas cuando se pregunta si algo no puede confirmarse con la documentacion. El autor indica que parte de ese juicio automatico lo hizo Codex GPT-6. La model card advierte de que estos resultados no representan la exactitud sobre el conjunto de la wiki.

## Requisitos de hardware
- VRAM o memoria: Q4_K_M ocupa aproximadamente 2,07 GB en disco y Q8_0 aproximadamente 3,57 GB; el repositorio completo ocupa 5,6 GB. Cabe holgadamente en memoria de CPU.
- GPU: no se especifican GPU recomendadas; el ejemplo oficial usa `-ngl 0`, es decir, inferencia completamente en CPU. Cualquier GPU consumer con mas de 4 GB (por ejemplo, una RTX 3050 o superior) deberia poder acelerar el Q8_0 completo, aunque no hay cifras publicadas de latencia ni throughput.
- Opciones de despliegue: llama.cpp (version b7099 en las pruebas del autor), cualquier runtime que cargue GGUF compatible con arquitectura Llama y tokenizador Unigram; existen tambien variantes MLX 8bit y MLX 4bit para Apple Silicon en repositorios separados.
- Consumo de contexto en las pruebas: ventana de 1024 tokens y generacion de hasta 96 tokens por respuesta, con `--temp 0` y `--repeat-penalty 1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| ultimate-1113/OkiAI-Sarashina-3B-GGUF | 3.355.609.600 | no disponible (ejemplo con 1024) | japones | MIT | publico en el Hub, 0 descargas, 0 likes |
| ultimate-1113/OkiAI-Sarashina-3B (BF16) | 3.355.609.600 | no disponible | japones | MIT | publico en el Hub |
| sbintuitions/sarashina2.2-3b-instruct-v0.1 | 3B (modelo base) | no disponible en la informacion proporcionada | japones | no disponible en la informacion proporcionada | publico en el Hub |
| ultimate-1113/OkiAI-Sarashina-3B-MLX-8bit / MLX-4bit | 3.355.609.600 | no disponible | japones | MIT | publico en el Hub |

No se dispone en la informacion proporcionada de resultados de benchmarks comparativos frente a esos modelos alternativa mas alla de la tabla interna Q8_0 frente a Q4_K_M y la mencion a BF16 en la evaluacion fijada.

## Limitaciones y advertencias
- El contenido de la wiki es ficticio: la model card avisa de que el modelo puede afirmar valores que no estan en los articulos y de que distingue mal entre las descripciones de la wiki y la realidad; no es adecuado para consultar hechos o personas reales.
- Exactitud dependiente del formato de la pregunta: la tasa de acierto cae en preguntas parafraseadas o con variaciones de redaccion (17/20 y 227/228 en las pruebas, pero 3/20 en articulos solo vistos como texto), y apenas detecta informacion no confirmable (0/9).
- El diseno es de un solo turno: la model card indica que no se presupone continuidad conversacional; mezclar varios turnos o usar plantillas que anadan turnos previos puede degradar el resultado.
- No hay actualizacion automatica: los conocimientos provienen de una captura de la wiki del 27 de diciembre de 2026 y no reflejan cambios posteriores.
- Monolingue en japones: solo se declara el idioma `ja`; no hay datos de rendimiento en otros idiomas.
- Posible memorizacion: la model card indica que el modelo puede reproducir expresiones aprendidas del texto fuente.
- El ajuste no fue revisado manualmente en su totalidad: los pares de QA se generaron de forma automatica con verificacion de fragmentos literales; no se ha realizado inspeccion humana completa.
- Dependencia del runtime: puede haber diferencias entre versiones de llama.cpp en tokenizacion Unigram y en el tratamiento de kanjis raros.
- Licencia MIT con dos ficheros de licencia en el repositorio (LICENSE-Sarashina.txt para el base y LICENSE para el ajuste); conviene revisar ambos antes de uso comercial.

## Enlaces
- Modelo GGUF: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-GGUF
- Modelo base en BF16: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B
- Variante MLX 8bit: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-8bit
- Variante MLX 4bit: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-4bit
- Modelo original sbintuitions: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1
- Fuente de conocimiento (Wplace Okinotorishima Wiki): https://tech.wplaceoki.com/product/database/okidev/wiki/okinotorist/overview.md
- Licencias y sumas de comprobacion en el repositorio: `LICENSE`, `LICENSE-Sarashina.txt`, `SHA256SUMS`
