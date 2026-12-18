# RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte

## Resumen

NexteraBERTv2-JaEn-tiny-kurte es un modelo encoder de clasificacion de texto en japones e ingles, desarrollado por el investigador independiente RikkaBotan, que consiste en un fine-tuning del encoder NexteraBERTv2-JaEn-tiny (52,1 millones de parametros) sobre la tarea KU RTE del benchmark JGLUE (Kyoto University Textual Entailment). El modelo resuelve la tarea de inferencia textual (determinar si una frase implica o no a otra) en pares de frases japonesas, devolviendo una clasificacion binaria.

Su relevancia practica radica en que es un encoder pequeno (0,2 GB en safetensors) entrenado especificamente para una tarea de NLP japonesa concreta, con licencia MIT y codigo de modelo incluido en el propio repositorio (`trust_remote_code=True`), lo que facilita su despliegue en entornos con recursos limitados. Ademas, el autor publica versiones cuantizadas en GGUF a traves de su propio runtime C++ (NexteraBERTv2.cpp), lo que permite inferencia en CPU.

El modelo se publico el 12 de diciembre de 2026 y se actualizo el 18 de diciembre de 2026, con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder transformer con mixer BGM2S) |
| Parametros totales | 52.058.257 (52,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | GGUF (repositorio separado NexteraBERTv2-JaEn-tiny-kurte-gguf); niveles concretos no disponibles |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERT v2, una arquitectura propia del autor basada en transformer con un componente denominado mixer BGM2S (se incluye `bgm_kernels.py` como kernel opcional de CPU para dicho mixer). El modelo base, NexteraBERTv2-JaEn-tiny, tiene 52,1 millones de parametros y fue preentrenado para tareas de comprension de lenguaje en japones e ingles.

El fine-tuning se realizo sobre KU RTE (JGLUE), la tarea de inferencia textual de la Universidad de Kioto, con 2.224 ejemplos de entrenamiento. La receta concreta fue: inicializacion desde el encoder preentrenado, learning rate 2e-5, 5 epocas, batch size 16, weight decay 0,01, optimizador AdamW con beta = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud maxima de 128 tokens y semilla 19. La seleccion de hiperparametros se hizo por mejor puntuacion media de validacion, conservando la ultima epoca. El autor indica que este repositorio contiene la misma configuracion entrenada una vez sobre todos los 2.224 ejemplos de entrenamiento, a diferencia de la tabla JGLUE del modelo base, que reporta 60,00 como media de exactitud de test de los cinco modelos de una validacion cruzada de 5 folds.

## Capacidades

- Clasificacion de pares de frases para inferencia textual (textual entailment) en japones, devolviendo una etiqueta binaria.
- Entrada de una o dos frases (el tokenizador admite `tok("first sentence", "second sentence")` o una sola frase).
- Modelo encoder de doble proposito: puede usarse como extractor de representaciones o como clasificador con cabeza de tarea.
- Soporte de los idiomas japones e ingles segun los metadatos del modelo.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (es un encoder de clasificacion, no un modelo generativo).

## Casos de uso

- Deteccion de implicacion textual en japones: dado un par de frases, el modelo devuelve si la segunda se sigue de la primera; util en sistemas de verificacion de afirmaciones o en pipelines de QA sobre documentos japoneses.
- Filtrado de pares de preguntas y respuestas: en un sistema de busqueda o FAQ, el modelo puede puntuar si una respuesta candidata implica la pregunta del usuario antes de mostrarla.
- Clasificacion de relaciones entre titulares y cuerpo de noticia: permite etiquetar si el titular esta respaldado por el texto en corpus periodisticos japoneses.
- Enrutamiento de consultas en atencion al cliente: el modelo puede clasificar si la segunda frase (respuesta del cliente) confirma o contradice la primera (pregunta del agente), con latencia baja al ser un encoder de 52 M de parametros.
- Preprocesado en pipelines de extraccion de informacion: como componente de un sistema mayor que necesite decidir si dos fragmentos de texto japones mantienen una relacion de implicacion antes de fusionarlos o descartarlos.
- Inferencia en CPU y entornos sin GPU: gracias a la version GGUF y al runtime C++ NexteraBERTv2.cpp del autor, el modelo puede ejecutarse en portatiles o servidores sin acelerador para tareas de clasificacion por lotes.
- Evaluacion comparativa de encoders japoneses: sirve como referencia reproducible (semilla 19, receta documentada en `finetune_info.json`) para comparar arquitecturas encoder en la tarea KU RTE.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (puntuaciones multiplicadas por 100):

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 63,31 |
| test | MCC | 31,14 |

El autor aclara que la tabla JGLUE del modelo base NexteraBERTv2-JaEn-tiny reporta 60,00 para KU RTE como media de exactitud de test de los cinco modelos de una validacion cruzada de 5 folds, mientras que este repositorio contiene un unico entrenamiento sobre todos los 2.224 ejemplos. No hay en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 52,1 M de parametros en safetensors (0,2 GB de repo), la inferencia en fp32 requiere aproximadamente 0,2-0,3 GB de VRAM; en fp16 o cuantizado GGUF, menos de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque no necesita ninguna de las de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (codigo incluido en el repo), y el runtime C++ NexteraBERTv2.cpp con archivos GGUF del repositorio NexteraBERTv2-JaEn-tiny-kurte-gguf. No se mencionan vLLM, TGI, Ollama ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de la misma categoria. Como referencia estructural, el propio autor mantiene el modelo base NexteraBERTv2-JaEn-tiny (52,1 M de parametros, misma arquitectura, sin fine-tuning en KU RTE) y su version cuantizada en GGUF (NexteraBERTv2-JaEn-tiny-kurte-gguf), pero no hay datos de terceros en la informacion proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-kurte | 52,1 M | 128 tokens | Clasificacion (KU RTE) | MIT |
| NexteraBERTv2-JaEn-tiny | 52,1 M | no disponible | Encoder base | MIT |
| NexteraBERTv2-JaEn-tiny-kurte-gguf | 52,1 M | 128 tokens | Clasificacion (KU RTE), GGUF | MIT |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre KU RTE (JGLUE), hereda las caracteristicas y posibles sesgos de ese corpus.
- Riesgo de alucinacion: al ser un encoder de clasificacion, no genera texto libre; el riesgo se limita a clasificaciones erroneas en pares de frases fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: la longitud maxima de entrenamiento es de 128 tokens, por lo que pares de frases mas largos deben truncarse; el modelo esta orientado a japones e ingles y no garantiza comportamiento en otros idiomas.
- Restricciones de licencia: el modelo es MIT, pero el autor advierte que los datos de evaluacion de inferencia textual de la Universidad de Kioto no declaran licencia, y la licencia del modelo no cambia los terminos de esos datos.
- Caveats para produccion: requiere `trust_remote_code=True` porque el codigo del modelo no esta integrado en `transformers`; la puntuacion de test (accuracy 63,31, MCC 31,14) es moderada y conviene validarla en el dominio concreto de aplicacion; el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Version GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte-gguf
- Repositorio C++ (GGUF y cuantizacion): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
