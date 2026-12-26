# SafaaYaseer/SafaaYaseer

## Resumen

La ficha corresponde al repositorio de perfil de Hugging Face `SafaaYaseer/SafaaYaseer`, no a un modelo de lenguaje publicable. Se trata de una model card de portafolio personal mantenida por Safaa Yaseer Anaam, estudiante de ultimo curso de Tecnologias de la Informacion en la University of Science and Technology, orientada a mostrar proyectos de procesamiento de lenguaje natural, aprendizaje profundo e inteligencia artificial sanitaria. El repositorio tiene un tamano de 0,0 GB y no contiene pesos, configuraciones de modelo ni ficheros de inferencia.

El contenido del repositorio enlaza cinco demos desplegadas en Hugging Face Spaces y varios repositorios de modelos y datasets asociados (analisis de sentimiento en arabe, prediccion de glucosa, alerta de hipoglucemia, riesgo de diabetes y patrones diarios de glucosa). Los metadatos de la model card declaran los idiomas ingles y arabe, etiquetas de NLP, transformers, atencion propia, sanidad, diabetes y analisis de sentimiento, y referencian tres datasets propios: `SafaaYaseer/rafeed-glucose-data`, `SafaaYaseer/arabic-reviews-clean` y `SafaaYaseer/pima-diabetes-clean`.

Es relevante ahora unicamente como indice de proyectos y como referencia para localizar los modelos y datasets concretos que el autor si publica por separado. No existe arquitectura, tamano de parametros ni contexto definidos para este repositorio: cualquier evaluacion tecnica debe hacerse sobre los repositorios enlazados, no sobre este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de perfil, sin pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles y arabe (declarados en metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene ficheros de pesos; tamano 0,0 GB) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura ni proceso de entrenamiento para este repositorio, porque no es un modelo: es una pagina de portafolio. La model card enumera las areas de trabajo del autor (NLP, aprendizaje profundo, IA sanitaria) y menciona tecnicas empleadas en sus proyectos, como transformers con atencion propia, redes LSTM para secuencias, CNN para imagenes, XGBoost para clasificacion tabular y tecnicas de recuperacion aumentada por generacion (RAG) para pregunta-respuesta sobre documentos. Ninguna de esas tecnicas corresponde a un entrenamiento cuya trazabilidad se documente aqui.

Los unicos datos numericos de entrenamiento que aparecen en la card son los de los proyectos enlazados: 378.825 lecturas de glucosa depuradas procedentes de 228 personas, 99.947 resenas preparadas para analisis de sentimiento, un modelo de prediccion de 60 KB y una evaluacion de 14.993 resenas de test para el analizador de sentimiento arabe. Los modelos concretos no se alojan en este repositorio.

## Capacidades

- El repositorio no ofrece capacidades de inferencia: no genera texto, no razona y no ejecuta codigo.
- Funciona como indice navegable de proyectos con demos en Hugging Face Spaces.
- Documenta un analizador de sentimiento en arabe con tres clases balanceadas (negativo, mixto, positivo) y visualizacion de atencion.
- Documenta prediccion de glucosa a 30 minutos vista con Transformer y LSTM.
- Documenta alerta de hipoglucemia con XGBoost (glucosa inferior a 70 mg/dL en 30 minutos).
- Documenta evaluacion de riesgo de diabetes a partir de seis mediciones.
- Documenta agrupacion de patrones diarios de glucosa en categorias estable, con picos o propensa a bajadas.
- Documenta una prueba de estres sobre el modelo de sentimiento arabe con errores tipograficos, diacriticos y hamza.

## Casos de uso

- Localizar demos funcionales de NLP en arabe: la model card enlaza directamente cada demo en Hugging Face Spaces, de modo que un evaluador puede probar el analizador de sentimiento sin clonar ni descargar nada.
- Descubrir datasets reutilizables: los enlaces a `arabic-reviews-clean`, `rafeed-glucose-data` y `pima-diabetes-clean` permiten a investigadores de series temporales sanitarias y de analisis de sentimiento arabe reutilizar datos ya depurados.
- Referencia para proyectos de IA sanitaria de bajo coste: los resultados publicados (RMSE de 11,6 y 11,5 mg/dL en 35 personas no vistas, AUC-ROC de 0,937 para hipoglucemia y 0,826 para riesgo de diabetes) sirven como linea base para comparar modelos propios.
- Evaluacion de robustez en NLP arabe: la demo de prueba de estres documenta que los diacriticos y la ortografia de la hamza no alteran el veredicto, mientras que una letra ausente cambia el 14,8 % de las clasificaciones en 3.000 resenas, dato util para fijar politicas de normalizacion de texto.
- Reclutamiento tecnico y revision de portafolio: un equipo que busque perfiles junior en NLP y sanidad puede inspeccionar el repositorio para verificar que los demos son ejecutables y que los resultados estan cuantificados.
- Punto de partida para despliegue en dispositivo: el proyecto de prediccion de glucosa se describe como un modelo de 60 KB que funciona sin conexion, lo que sirve de plantilla para inferencia en navegador o telefono.

## Benchmarks y rendimiento

Los unicos resultados corresponden a los proyectos enlazados desde la model card, no a este repositorio:

| Proyecto | Metrica | Resultado |
|---|---|---|
| Analisis de sentimiento arabe | Exactitud en 14.993 resenas de test (3 clases balanceadas) | 68,1 % |
| Prediccion de glucosa a 30 min (Transformer) | RMSE en 35 personas no vistas | 11,6 mg/dL |
| Prediccion de glucosa a 30 min (LSTM) | RMSE en 35 personas no vistas | 11,5 mg/dL |
| Prediccion de glucosa a 30 min (linea base simple) | RMSE en 35 personas no vistas | 13,6 mg/dL |
| Alerta de hipoglucemia (XGBoost) | ROC-AUC con validacion cruzada por persona en 228 personas | 0,937 |
| Riesgo de diabetes (Transformer pequeno) | ROC-AUC en test | 0,826 |
| Prueba de estres en arabe | Cambio de veredicto con una letra ausente (3.000 resenas) | 14,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- No aplica para este repositorio: no contiene pesos ni codigo de inferencia, por lo que no requiere VRAM ni GPU.
- Los modelos enlazados se ejecutan como demos alojadas en Hugging Face Spaces; para usarlos solo se necesita un navegador.
- Para los proyectos sanitarios, la model card indica que existe un modelo de 60 KB diseñado para funcionar sin conexion, lo que sugiere inferencia en CPU o en dispositivo movil, sin cifras de latencia ni throughput publicadas.
- Opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI) no disponibles, al no existir artefactos de modelo en este repositorio.

## Comparativa con modelos similares

| Aspecto | `SafaaYaseer/SafaaYaseer` | `SafaaYaseer/saf-arabic-nlp-project` | `SafaaYaseer/rafeed-on-device` |
|---|---|---|---|
| Tipo de repositorio | Model card de portafolio | Modelo de analisis de sentimiento arabe | Modelo de prediccion de glucosa |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Uso directo | Solo navegacion de enlaces | Inferencia en demo | Inferencia en demo |
| Datos propios | No | Dataset `arabic-reviews-clean` | Dataset `rafeed-glucose-data` |

No se dispone de informacion para comparar con alternativas externas de la misma categoria, ya que este repositorio no es un modelo.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos, tokenizer, configuracion ni pipeline declarado. Intentar cargarlo con `transformers` o cargarlo desde `llama.cpp` fallara.
- Licencia no disponible: la ausencia de licencia explicita impide asumir derechos de uso comercial sobre el repositorio y sobre los proyectos enlazados.
- Idiomas declarados en metadatos (ingles y arabe), pero el repositorio no ofrece funciones linguisticas que verificar.
- Riesgo de alucinacion no aplicable al modelo, pero si a la interpretacion de los enlaces: los resultados citados (68,1 % de exactitud, AUC-ROC 0,937, etc.) pertenecen a otros repositorios y no se han verificado desde esta ficha.
- El analisis de sentimiento reportado ronda el 68,1 % de exactitud, cifra moderada para tres clases; conviene no extrapolar ese rendimiento a textos fuera del dominio del dataset de resenas.
- Los modelos sanitarios, aunque reporten metricas razonables en personas no vistas, no se documentan como dispositivos medicos ni con validacion clinica; no deberian usarse como unico criterio en decisiones asistenciales.
- La prueba de estres documenta una fragilidad relevante del clasificador: una letra ausente cambia el 14,8 % de los veredictos, por lo que el rendimiento puede degradarse con textos sin correccion.

## Enlaces

- Repositorio: https://huggingface.co/SafaaYaseer/SafaaYaseer
- Demo analisis de sentimiento: https://huggingface.co/spaces/SafaaYaseer/Arabic-Sentiment-Analyzer
- Modelo analisis de sentimiento: https://huggingface.co/SafaaYaseer/saf-arabic-nlp-project
- Dataset resenas en arabe: https://huggingface.co/datasets/SafaaYaseer/arabic-reviews-clean
- Demo prediccion de glucosa: https://huggingface.co/spaces/SafaaYaseer/Rafeed-Glucose-Forecast
- Modelo prediccion de glucosa en dispositivo: https://huggingface.co/SafaaYaseer/rafeed-on-device
- Demo alerta de hipoglucemia: https://huggingface.co/spaces/SafaaYaseer/Rafeed-Hypo-Warning
- Modelo alerta de hipoglucemia: https://huggingface.co/SafaaYaseer/rafeed-hypo-warning
- Demo riesgo de diabetes: https://huggingface.co/spaces/SafaaYaseer/Diabetes-Risk-Check
- Modelo riesgo de diabetes: https://huggingface.co/SafaaYaseer/diabetes-risk-model
- Dataset Pima diabetes: https://huggingface.co/datasets/SafaaYaseer/pima-diabetes-clean
- Demo patrones diarios de glucosa: https://huggingface.co/spaces/SafaaYaseer/Rafeed-Glucotypes
- Modelo patrones diarios de glucosa: https://huggingface.co/SafaaYaseer/rafeed-glucotypes
- Dataset glucosa: https://huggingface.co/datasets/SafaaYaseer/rafeed-glucose-data
- Demo prueba de estres en arabe: https://huggingface.co/spaces/SafaaYaseer/Arabic-Model-Stress-Test
- Demo generador de cuestionarios en arabe (proyecto en equipo): https://huggingface.co/spaces/Arabic-Quiz-Team/Arabic-Quiz-Generator
