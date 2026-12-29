# Noor-Khan/noor-code-review-small-v1.0

## Resumen

Noor Code Review Small v1.0 es un modelo de clasificacion de texto basado en un encoder Transformer, entrenado desde cero por el usuario Noor-Khan para categorizar fragmentos de codigo en seis clases de revision: `clean`, `bug`, `style`, `perf`, `security` y `docs`. Con 17.088.774 parametros y un maximo de 384 tokens de entrada, el modelo esta disenado como una pieza ligera y reproducible dentro de pipelines de analisis estatico o pre-revision de codigo.

Su relevancia radica en la transparencia de su evaluacion: el autor publica metricas reales de un conjunto de test reservado (macro-F1 de 0.4649 y accuracy de 0.5679) y advierte explicitamente de que un modelo de 17M entrenado desde cero sobre unos 34.000 ejemplos sinteticos y publicos no compite con modelos de codigo preentrenados de gran escala. El valor practico esta en su tamano reducido, su licencia MIT y su facilidad de despliegue en entornos con recursos limitados.

No se trata de un modelo generativo ni de un asistente conversacional: es un clasificador de secuencia con vocabulario word-level de 16.384 tokens, orientado exclusivamente a ingles y sin capacidades de tool calling, razonamiento multi-paso ni generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 6 capas, hidden 384, 6 cabezas, FFN 1536 |
| Parametros totales | 17.088.774 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `vocab.json` y `metrics.json` |
| Tarea | text-classification (6 etiquetas) |
| Vocabulario | 16.384 tokens, tokenizer word-level code-aware |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer estandar de 6 capas con dimension oculta de 384, 6 cabezas de atencion y una capa feed-forward de 1536. Emplea un tokenizer word-level disenado para codigo con un vocabulario de 16.384 entradas y una longitud maxima de secuencia de 384 tokens. La cabeza de clasificacion produce una de seis etiquetas: `clean`, `bug`, `style`, `perf`, `security` y `docs`.

El entrenamiento se realizo desde cero (sin inicializacion desde un modelo preentrenado) sobre una combinacion de datasets publicos de revision de codigo y fragmentos etiquetados generados sinteticamente, con un total aproximado de 34.000 ejemplos. El split train/val/test es estratificado y deduplicado; el conjunto de test se reservo completamente y la seleccion del modelo se hizo mediante macro-F1 de validacion. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un clasificador supervisado.

## Capacidades

- Clasificacion de fragmentos de codigo en seis categorias de revision: `clean`, `bug`, `style`, `perf`, `security` y `docs`.
- Procesamiento de entradas de hasta 384 tokens, suficiente para funciones o fragmentos cortos, no para ficheros completos.
- Tokenizer word-level code-aware con vocabulario de 16.384 tokens.
- Salida de etiqueta unica por secuencia (clasificacion multiclase, no multietiqueta documentada).
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: solo ingles en comentarios e identificadores.
- Sin modo de razonamiento (thinking), vision ni audio.
- Sin generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Pre-filtrado en revisiones de pull requests: el modelo puede etiquetar fragmentos modificados y priorizar aquellos marcados como `security` o `bug` para revision humana, reduciendo el tiempo de triaje en equipos con alto volumen de cambios.
- Senal auxiliar en pipelines de CI/CD: integrar la clasificacion como un paso informativo que anota el diff con la categoria detectada, sin bloquear el merge, aprovechando su baja huella de recursos.
- Etiquetado automatico de datasets de codigo: usar el modelo para pre-anotar fragmentos en corpus internos antes de una revision manual, acelerando la construccion de conjuntos de entrenamiento para modelos mayores.
- Deteccion preliminar de problemas de documentacion: clasificar funciones sin comentarios o con comentarios pobres como `docs` para alimentar herramientas de cobertura documental.
- Analisis de deuda tecnica en repositorios legacy: ejecutar el clasificador sobre fragmentos historicos para obtener una distribucion aproximada de categorias de problemas y orientar refactorizaciones.
- Filtrado de ejemplos en investigacion: descartar o agrupar fragmentos por categoria en estudios sobre calidad de codigo, dado que el modelo es reproducible y de licencia permisiva.
- Prototipado educativo: servir como ejemplo didactico de entrenamiento desde cero de un encoder de codigo con evaluacion honesta y artefactos completos (`vocab.json`, `metrics.json`).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de test reservado):

| Metrica | Valor |
|---|---:|
| Test macro-F1 | 0.4649 |
| Test accuracy | 0.5679 |
| Validation macro-F1 | 0.4843 |
| Parametros | 17.088.774 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. El autor indica explicitamente que las cifras son medidas reales del entrenamiento en Kaggle y no estan infladas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17M parametros, aproximadamente 68 MB de pesos mas activaciones para secuencias de 384 tokens); el repositorio ocupa 0.1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe holgadamente en RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y es viable en CPU para cargas por lotes.
- Opciones de despliegue: PyTorch nativo, Hugging Face `transformers` (pipeline `text-classification`), y exportacion a ONNX si se necesita. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por fragmento en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo estructural, el modelo se situa en la categoria de clasificadores de codigo pequenos entrenados desde cero, frente a encoders preentrenados de mayor escala (por ejemplo, familias tipo CodeBERT o GraphCodeBERT) que suelen superar ampliamente el macro-F1 de 0.4649 en tareas de clasificacion de codigo, a costa de mayor tamano y de no ser entrenados especificamente para estas seis etiquetas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Noor Code Review Small v1.0 | 17,1M | 384 tokens | MIT | Hugging Face |
| Alternativas preentrenadas de codigo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que la porcion sintetica del dataset puede no reflejar la distribucion de codigo del mundo real.
- El tokenizer word-level mapea identificadores no vistos a `<unk>`, lo que degrada la clasificacion en codigo con nombres de variables o funciones poco frecuentes.
- Un macro-F1 de 0.4649 implica que se pierden aproximadamente la mitad de los casos de clases minoritarias; no debe usarse como unica puerta de merge en revision de codigo.
- Solo admite ingles en comentarios e identificadores; el codigo con comentarios en otros idiomas no esta soportado.
- Ventana de 384 tokens: no cubre ficheros completos ni funciones largas, solo fragmentos.
- Riesgo de sesgo derivado de la composicion del dataset sintetico y de los datasets publicos utilizados, no cuantificado en la informacion disponible.
- Riesgo de falsos negativos en categorias como `security`, especialmente relevante si se usa como filtro automatico.
- Licencia MIT: permite uso comercial y modificacion sin restricciones significativas, pero no hay garantias de idoneidad ni soporte del autor.
- No es un modelo generativo: no puede explicar sus decisiones ni generar sugerencias de revision, solo emitir una etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noor-Khan/noor-code-review-small-v1.0
- No se han encontrado en la busqueda web enlaces adicionales relevantes al modelo (los resultados devueltos corresponden a una cantante homonima y a un portal educativo, sin relacion con este modelo).
