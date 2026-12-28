# Noor-Khan/noor-code-review-tiny-v1.0

## Resumen

Noor Code Review Tiny v1.0 es un modelo de clasificacion de texto en ingles desarrollado por Noor Khan (firmado como Noorullah Zamindar) que, dado un fragmento corto de codigo Python, predice la categoria de revision mas relevante entre seis posibles: `clean`, `logic_bug`, `security`, `performance`, `error_handling` y `readability`. Es el primer modelo de una serie escalonada denominada Noor Code Review, con variantes planificadas de menor a mayor tamano (Tiny, Small, Medium, Large, Super Large y Master).

Se trata de un Transformer encoder de 2.598.150 parametros entrenado desde cero, sin pesos preentrenados y con un vocabulario construido exclusivamente a partir de su propio conjunto de entrenamiento. Con una ventana maxima de 160 tokens y una arquitectura compacta, su relevancia practica es limitada: funciona como banco de pruebas docente y como referencia de entrenamiento desde inicializacion aleatoria, no como revisor de codigo de produccion.

El modelo se publica bajo licencia MIT y con pesos en safetensors, lo que facilita su inspeccion y su reutilizacion. Su publicacion es muy reciente (28 de diciembre de 2026) y por ahora las marcas de popularidad en el Hub son nulas: cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (4 bloques de encoder pre-norm), pooling con token `<cls>` |
| Parametros totales | 2.598.150 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en safetensors en precision de entrenamiento) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Dimensiones arquitectonicas publicadas: `d_model` de 192, 6 cabezas de atencion, capa MLP de 768, posiciones aprendidas, dropout de 0,15, tokenizador regex con conciencia de codigo y vocabulario de 4.096 tokens.

## Arquitectura y entrenamiento

El modelo es un encoder Transformer estandar de cuatro bloques con normalizacion previa y representacion por el token `<cls>` para la clasificacion. La capa MLP tiene una expansion de 4x respecto a `d_model` (768 frente a 192), lo que da 6 cabezas de 32 dimensiones cada una. Las posiciones son embeddings aprendidos, no rotatorios. El tokenizador es un regex diseñado especificamente para codigo, con un vocabulario propio de 4.096 entradas construido a partir de la particion de entrenamiento; no hay solapamiento de vocabulario externo.

El entrenamiento se realizo con AdamW, tasa de aprendizaje 0,0006 con calentamiento y decaimiento coseno, tamano de lote 64, 18 epocas, label smoothing de 0,03 y semilla 42. El mejor checkpoint por macro-F1 de validacion fue la epoca 6; el proceso completo tardo 97 segundos en una Tesla T4. No se menciona RLHF, DPO ni fine-tuning supervisado posterior.

Los datos son sinteticos y originales, generados para el proyecto bajo CC0, sin codigo de terceros: 12.600 fragmentos de entrenamiento, 2.700 de validacion y 2.700 de test, equilibrados entre las seis clases. Los identificadores de validacion y test no aparecen en entrenamiento y no hay fragmentos repetidos entre particiones. El propio autor advierte que se trata de un banco de pruebas sintetico y no de un revisor de codigo de produccion.

## Capacidades

- Clasificacion de fragmentos cortos de codigo Python en una de seis categorias de revision: `clean`, `logic_bug`, `security`, `performance`, `error_handling`, `readability`.
- Salida de clase unica por entrada; no genera texto explicativo ni comentarios.
- Ventana de 160 tokens, adecuada solo para funciones o fragmentos breves.
- Soporte exclusivo de Python segun la documentacion; no se declara soporte para otros lenguajes.
- Sin tool calling, ni function calling, ni capacidad de agentes.
- Sin modo de razonamiento explicito ni etiquetas think.
- Sin capacidades multimodales (vision, audio) ni multilingues: solo ingles.
- Sin generacion autoregresiva: al ser un encoder de clasificacion, no produce completados.

## Casos de uso

- Etiquetado de fragmentos sinteticos en investigacion educativa: el modelo puede usarse para ilustrar un pipeline completo de clasificacion supervisada (tokenizacion regex, encoder pre-norm, pooling `<cls>`) sobre un corpus controlado y equilibrado.
- Filtrado previo en conjuntos de datos de ejercicios de programacion: sirve para asignar una etiqueta inicial a fragmentos cortos dentro de pipelines de anotacion que despues revisa un revisor humano.
- Pruebas de integracion de extremo a extremo en prototipos de MLOps: con 2,6 millones de parametros, el modelo cabe en cualquier entorno y permite validar infraestructura de inferencia (servidores de clasificacion, versionado de safetensors, verificación de hash) en segundos.
- Comparacion de tecnicas de entrenamiento desde cero: sirve como referencia reproducible (semilla 42, configuracion documentada, tiempo de entrenamiento de 97 s en T4) para medir el efecto de cambios en el tokenizador, el tamano del vocabulario o el label smoothing.
- Generacion de ejemplos docentes de sobreajuste o de resultados perfectos: las metricas de 1,0000 en validacion y test son utiles para discutir en clase como una tarea sintetica demasiado limpia no evidencia capacidad de generalizacion.
- Autoevaluacion de modelos sinteticos de clasificacion: puede actuar como línea base simple en estudios que compare opticas de clasificacion de codigo antes de pasar a modelos preentrenados de mayor tamano.

## Benchmarks y rendimiento

Datos publicados en la model card sobre un conjunto de test sintetico reservado, evaluado una unica vez tras guardar, verificar y comprobar la carga del checkpoint:

| Metrica | Valor |
|---|---|
| Precision en test | 1,0000 |
| Macro-F1 en test | 1,0000 |
| Precision / macro-F1 en validacion | 1,0000 / 1,0000 |
| Mejor epoca | 6 de 18 |
| Tiempo de entrenamiento | 97,0 s en Tesla T4 |

| Clase | Precision | Recall | F1 | Soporte en test |
|---|---:|---:|---:|---:|
| clean | 1,0000 | 1,0000 | 1,0000 | 450 |
| logic_bug | 1,0000 | 1,0000 | 1,0000 | 450 |
| security | 1,0000 | 1,0000 | 1,0000 | 450 |
| performance | 1,0000 | 1,0000 | 1,0000 | 450 |
| error_handling | 1,0000 | 1,0000 | 1,0000 | 450 |
| readability | 1,0000 | 1,0000 | 1,0000 | 450 |

No se han publicado comparaciones con otros modelos en la informacion disponible. Las metricas perfectas deben interpretarse con cautela: la propia model card las atribuye a la naturaleza sintetica y balanceada del conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision estandar; con 2,6 millones de parametros el modelo ocupa apenas decenas de megabytes en memoria.
- GPU recomendadas: no necesita GPU dedicada para uso puntual; la documentacion usa una Tesla T4 para entrenamiento. Cualquier GPU CUDA o incluso CPU moderna es suficiente para inferencia.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GPUs integradas) y en CPU.
- Opciones de despliegue: carga directa con PyTorch y `transformers` (pipeline de clasificacion de texto); no se documentan artefactos GGUF, ONNX ni despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la documentacion publicada; por el tamano y la ventana de 160 tokens, la latencia en GPU es del orden de milisegundos, sin cifras oficiales.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada. Los resultados de busqueda web devueltos no corresponden al modelo (aluden a una persona del ambito musical) y no contienen referencias a clasificadores de revision de codigo ni a otros miembros de la serie Noor Code Review.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Noor Code Review Tiny v1.0 | 2.598.150 | 160 tokens | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un revisor de codigo de produccion: el autor lo describe explicitamente como banco de pruebas sintetico de ensenanza.
- Evaluado solo sobre fragmentos sinteticos generados con plantillas propias; el rendimiento con codigo real, patrones no vistos o funciones mas largas de 160 tokens no esta documentado.
- Clasifica un unico problema por fragmento, mientras que el codigo real suele mezclar varios defectos a la vez.
- Depende del contexto del proyecto que no puede observar, por lo que las predicciones de categorias como `security` o `logic_bug` pueden ser incorrectas sin informacion adicional.
- No debe utilizarse como escaner de seguridad ni como unica revision antes de integrar codigo, segun la propia model card.
- Ventana de 160 tokens con tokenizador de vocabulario pequeno (4.096): espacio de representacion limitado para identificadores y constructos alejados del corpus.
- Solo ingles; no hay garantías para comentarios o cadenas en otros idiomas.
- Licencia MIT: permite uso comercial y modificaciones con la obligacion de conservar el aviso de copyright y la licencia.
- El conjunto de datos es CC0, sin alertas de derechos de terceros, lo que reduce el riesgo de contencion de datos.
- Riesgo de sobreinterpretacion de metricas: los valores 1,0000 en test y validacion se obtuvieron sobre un reparto sintetico equilibrado y no constituyen evidencia de generalizacion.
- Repositorio sin traccion (cero descargas y likes al publicarse): no existe comunidad que haya atestiguado su comportamiento fuera del entorno del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-code-review-tiny-v1.0
- Paper, blog, repositorio o demo oficiales: no disponibles en la informacion proporcionada.
- Los resultados de la busqueda web no guardan relacion con el modelo; no se enlazan por carecer de pertinencia.
