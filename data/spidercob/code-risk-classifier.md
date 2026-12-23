# spidercob/code-risk-classifier

## Resumen

Code Risk Classifier es un modelo de clasificación de texto desarrollado por Spidercob, una plataforma DLP (Data Loss Prevention), y publicado en Hugging Face bajo el identificador `spidercob/code-risk-classifier`. Se trata de un fine-tuning con SetFit sobre el encoder `sentence-transformers/all-MiniLM-L6-v2` (arquitectura BERT, 22,7 millones de parámetros), entrenado para clasificar fragmentos de código en cuatro categorías de riesgo: `REAL_SECRET`, `VULNERABLE_LOGIC`, `TEST_MOCK` y `SAFE_CODE`.

El problema que resuelve es concreto: reducir los falsos positivos en escáneres de secretos y de cadena de suministro. En lugar de intentar ser un SAST autónomo, el modelo actúa como clasificador downstream que filtra hallazgos ya detectados por patrones, distinguiendo credenciales reales de fixtures de test o ejemplos de configuración. Es relevante para equipos de seguridad que integran análisis estático en CI/CD y necesitan priorizar alertas sin ahogarse en ruido.

Con 70 descargas y sin likes en el momento de la consulta, es un modelo de nicho, de autor individual, orientado a un caso de uso muy específico dentro de un producto comercial. Su valor está en la tarea acotada que resuelve, no en capacidades generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base: `sentence-transformers/all-MiniLM-L6-v2`), fine-tuning con SetFit |
| Parametros totales | 22.713.216 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base MiniLM soporta hasta 512 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card); el codigo fuente puede contener identificadores en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `sentence-transformers`, framework SetFit) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder BERT de 22,7 millones de parámetros optimizado para generar embeddings de frases. Sobre esa base se aplica SetFit, un metodo de fine-tuning few-shot que entrena un clasificador de cabecera sobre los embeddings del encoder con muy pocas muestras por clase. El resultado es un pipeline de clasificacion de texto de cuatro clases, no un modelo generativo.

Los datos de entrenamiento provienen de fuentes heterogeneas orientadas a seguridad: WebGoat (aplicacion web Java vulnerable), DVWA (Damn Vulnerable Web Application), el corpus de deteccion de secretos de truffleHog, librerias de fixtures como factory_boy, faker y pytest, y ejemplos de codigo seguro de Django y FastAPI. No se declara el numero de tokens de entrenamiento ni si hubo tecnicas de RLHF o DPO, algo esperable en un modelo de clasificacion. La innovacion tecnica destacable es el uso de SetFit para conseguir un clasificador ligero y desplegable con muy pocos ejemplos etiquetados, y la convencion de entrada con prefijo (`"Analyze this <issue_type>: <snippet>"`), que el autor indica como necesaria para obtener resultados fiables.

## Capacidades

- Clasificacion de fragmentos de codigo en cuatro categorias de riesgo: `REAL_SECRET`, `VULNERABLE_LOGIC`, `TEST_MOCK` y `SAFE_CODE`.
- Deteccion de credenciales hardcodeadas, claves de API y tokens reales frente a placeholders de test.
- Identificacion de patrones asociados a CVEs conocidas o practicas inseguras (por ejemplo, concatenacion de SQL con entrada de usuario).
- Distincion entre codigo benigno y fixtures o mocks de pruebas.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling: es un clasificador de texto puro.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido.
- Soporte multilingue limitado: la model card declara ingles y advierte que el entrenamiento se concentra en Python, JavaScript y Java.

## Casos de uso

- Filtrado de alertas en escaneres de secretos: el modelo se integra como paso posterior a truffleHog o gitleaks para clasificar cada hallazgo como `REAL_SECRET` o `TEST_MOCK`, reduciendo la fatiga de alertas en repositorios con muchos fixtures de prueba.
- Triaje de hallazgos SAST en pipelines de CI/CD: tras un analisis estatico basado en patrones, el clasificador etiqueta cada coincidencia como `VULNERABLE_LOGIC` o `SAFE_CODE`, permitiendo que solo las vulnerabilidades reales bloqueen el merge.
- Revision de pull requests en plataformas de codigo: un bot puede invocar el modelo sobre las lineas anadidas y comentar unicamente las que clasifiquen como riesgo, evitando comentarios sobre datos de ejemplo.
- Auditoria de configuraciones de ejemplo: en ficheros `.env.example`, `docker-compose.yml` o scripts de demostracion, el modelo distingue claves de relleno de credenciales que se han filtrado por error.
- Priorizacion en plataformas DLP de cadena de suministro: el modelo se usa dentro del escaner de Spidercob para ordenar hallazgos por criticidad antes de notificar al equipo de seguridad.
- Generacion de datasets etiquetados para entrenar otros clasificadores: al clasificar grandes volumenes de fragmentos, el modelo puede preetiquetar candidatos que luego se revisan manualmente.
- Monitorizacion de codigo en repositorios de terceros: al analizar dependencias o forks, el modelo ayuda a detectar patrones inseguros introducidos en parches no oficiales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-classification | Spidercob code-risk held-out test split (`spidercob/code-risk-test`) | Accuracy | 0,9906 (99,06 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato es la accuracy en el split de test propio del autor, que no es comparable directamente con benchmarks publicos de clasificacion de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,7 millones de parametros; en fp32 ocupa aproximadamente 90 MB de pesos, y en fp16 unos 45 MB. Con overhead de runtime, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100, H100 ni GPUs de datacenter. Funciona en CPU con latencia aceptable para clasificacion por lotes.
- Cabe en GPU consumer: si, en cualquier RTX (incluso series 20xx o inferiores) y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la libreria nativa es `sentence-transformers` con `SetFitModel.from_pretrained`. Tambien puede exportarse a ONNX o servirse con FastAPI o TorchServe. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del encoder, se espera latencia de milisegundos por fragmento en GPU y decenas de milisegundos en CPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spidercob/code-risk-classifier | 22,7 M | No disponible | Clasificacion de riesgo en codigo (4 clases) | Apache 2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 512 tokens (segun documentacion del modelo base) | Embeddings de frases | Apache 2.0 | Hugging Face |
| CodeBERT (microsoft/codebert-base) | 125 M | 512 tokens | Representaciones de codigo, clasificacion | MIT | Hugging Face |
| GraphCodeBERT | 125 M | 512 tokens | Representaciones de codigo con estructura de grafo | Apache 2.0 | Hugging Face |

La comparativa es aproximada: no existen muchos clasificadores publicos especializados en distinguir secretos reales de fixtures de test. Frente a CodeBERT o GraphCodeBERT, este modelo es mucho mas pequeno (22,7 M frente a 125 M) y esta especializado en una tarea de cuatro clases, no en representaciones generales de codigo. Frente a su modelo base MiniLM, anade una cabecera de clasificacion supervisada con SetFit. No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Optimizado para fragmentos cortos de codigo (de una linea a unas pocas lineas de contexto); su rendimiento degrada con entradas largas.
- Entrenado principalmente con Python, JavaScript y Java; el soporte para otros lenguajes es limitado segun la propia model card.
- No es una herramienta SAST autonoma: esta disenado como clasificador downstream para hallazgos ya detectados por patrones. Usarlo como unico mecanismo de deteccion produciria falsos negativos.
- Requiere el prefijo `"Analyze this <issue_type>: <snippet>"` en la entrada; sin el, el autor advierte que los resultados no son fiables.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede haber errores de clasificacion en casos ambiguos (por ejemplo, claves de ejemplo que parecen reales).
- Sesgos conocidos: no se documentan sesgos especificos, pero el dataset de entrenamiento (WebGoat, DVWA, truffleHog, fixtures) condiciona el dominio; codigo fuera de ese dominio puede clasificarse mal.
- La accuracy del 99,06 % es en el split de test del propio autor y no ha sido verificada de forma independiente; puede no generalizar a otros repositorios.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales relevantes.
- En produccion, conviene combinarlo con reglas deterministas y revision humana para los hallazgos clasificados como `REAL_SECRET` o `VULNERABLE_LOGIC`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spidercob/code-risk-classifier
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Framework SetFit: https://github.com/huggingface/setfit
- Plataforma Spidercob: https://spidercob.com
- Dataset declarado en el model-index: `spidercob/code-risk-test` (no se ha encontrado URL publica en la informacion proporcionada)
