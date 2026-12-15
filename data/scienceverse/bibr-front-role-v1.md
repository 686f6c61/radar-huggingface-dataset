# scienceverse/bibr-front-role-v1

## Resumen

`bibr-front-role-v1` es un clasificador de gradient boosting (scikit-learn) desarrollado por scienceverse que asigna una etiqueta de rol a cada region de texto extraida por OCR de la primera pagina de un articulo cientifico: `title`, `byline`, `affiliation`, `abstract`, `keywords`, `doi_line`, `masthead`, `heading`, `ref_header`, `body` u `other`. No es un modelo de lenguaje: es un componente auxiliar del pipeline de extraccion de metadatos [bibr](https://github.com/scienceverse/bibr), donde actua como evidencia complementaria a heuristicas lexicas de front-matter, nunca como decision unica.

Su interes reside en que utiliza geometria relativa a la pagina, tamano de fuente relativo y forma del texto independiente del alfabeto, lo que le permite reconocer firmas (bylines) en alfabetos que la heuristica basada en forma de nombres en ingles no puede leer. El modelo se entrena con etiquetas derivadas de JATS de editorial proyectadas sobre regiones OCR en cache, lo que proporciona ground truth literal en lugar de juicios generados por un LLM.

Con 328.781 filas de entrenamiento y evaluacion sobre 19.252 regiones retenidas, alcanza una accuracy de 0,955 y un macro F1 de 0,893. En el pipeline bibr completo mejora la resolucion de titulos del 0,849 al 0,901 y la de bylines del 0,260 al 0,698, reduciendo la tasa de abstenccion del 0,104 al 0,047 sobre 192 articulos anotados manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted classifier (scikit-learn) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular por region) |
| Tipos de cuantizacion | No disponible (artefacto joblib/pickle) |
| Idiomas soportados | No disponible (usa forma de texto independiente del alfabeto) |
| Licencia | Apache-2.0 |
| Formato de pesos | joblib (pickle) |

## Arquitectura y entrenamiento

Se trata de un clasificador de gradient boosting implementado con scikit-learn y serializado como `front_role.joblib`. Las variables de entrada son de tres tipos: geometria relativa a la pagina (posicion y dimensiones de cada region), tamano de fuente relativo y forma del texto independiente del alfabeto (por ejemplo, patrones de mayusculas y digitos que no dependen del idioma). El modelo devuelve una de once clases de rol para cada region OCR.

El entrenamiento se realizo con 328.781 filas obtenidas proyectando metadatos JATS de editorial sobre regiones OCR en cache. Esto garantiza que las etiquetas son ground truth literal del editor y no opiniones generadas por un modelo. No se documenta en la informacion disponible el numero de estimadores, profundidad, hiperparametros ni proceso de validacion, ni si hubo ajuste fino o calibracion posterior.

## Capacidades

- Clasificacion multiclase de regiones de texto OCR en once roles de front-matter y cuerpo (`title`, `byline`, `affiliation`, `abstract`, `keywords`, `doi_line`, `masthead`, `heading`, `ref_header`, `body`, `other`).
- Reconocimiento de firmas y afiliaciones basado en geometria y forma de texto, independiente del alfabeto y del idioma.
- Integracion como evidencia auxiliar en el pipeline bibr, combinada con heuristicas lexicas.
- Salida por region, apta para agregacion posterior a nivel de articulo (por ejemplo, seleccion de la region `title` con mayor puntuacion).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Extraccion de metadatos de front-matter en pipelines de indexacion cientifica: el modelo etiqueta cada region OCR de la primera pagina y permite seleccionar titulo, byline, afiliacion, abstract y DOI de forma estructurada antes de poblar un repositorio o base de datos bibliografica.
- Procesamiento de articulos en alfabetos no latinos: al usar forma de texto independiente del alfabeto y geometria relativa, reconoce bylines que las heuristicas basadas en nombres en ingles no detectan, lo que mejora la cobertura en corpus multilingues.
- Normalizacion de PDFs historicos o con maquetacion heterogenea: la combinacion de geometria relativa y tamano de fuente relativo permite identificar cabeceras, titulos y firmas aunque el diseno de pagina varie entre editoriales.
- Enriquecimiento de repositorios de preprints: el modelo puede ejecutarse sobre regiones OCR en cache para anadir campos estructurados (abstract, keywords, DOI) a registros que solo disponen de texto plano.
- Control de calidad en pipelines de digitalizacion: las regiones clasificadas como `other`, `masthead` o `heading` permiten filtrar ruido de cabecera y pies antes de alimentar etapas posteriores de extraccion.
- Deteccion de cabeceras de referencias (`ref_header`) en documentos donde la seccion de bibliografia no esta marcada explicitamente, facilitando el troceado posterior del listado de referencias.
- Evaluacion comparativa de heuristicas: al ser un componente ligero y determinista, sirve como linea base frente a heuristicas lexicas o modelos generativos en tareas de resolucion de front-matter.

## Benchmarks y rendimiento

Evaluacion sobre split de test retenido con 19.252 regiones: accuracy 0,955 y macro F1 0,893.

| Rol | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| title | 1,000 | 0,964 | 0,981 | 110 |
| doi_line | 0,994 | 0,981 | 0,987 | 876 |
| byline | 0,922 | 0,801 | 0,858 | 267 |
| affiliation | 0,891 | 0,946 | 0,918 | 241 |
| abstract | 0,963 | 0,706 | 0,815 | 296 |
| keywords | 0,934 | 0,486 | 0,640 | 146 |
| ref_header | 0,833 | 0,798 | 0,815 | 94 |
| heading | 0,982 | 0,989 | 0,985 | 2121 |
| masthead | 0,927 | 0,871 | 0,898 | 1285 |
| body | 0,955 | 0,973 | 0,964 | 5321 |
| other | 0,951 | 0,969 | 0,960 | 8495 |

A nivel de articulo (106 articulos de test), la region `title` con mayor puntuacion es una region de titulo verdadera en el 100% de los casos, y las regiones predichas como `byline` cubren la byline verdadera en el 96%.

Efecto en el pipeline bibr, evaluado sobre 192 articulos con anotacion gold y contenido de pagina identico:

| Configuracion | title | byline | abstained |
|---|---|---|---|
| Solo heuristicas | 0,849 | 0,260 | 0,104 |
| Con este modelo | 0,901 | 0,698 | 0,047 |

El modelo corrige 10 titulos y 84 bylines sin romper ninguno en el conjunto evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; es un modelo tabular de scikit-learn que se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: si, en CPU, sin requisitos de memoria significativos mas alla del propio artefacto joblib.
- Opciones de despliegue: carga directa con scikit-learn/joblib dentro del pipeline bibr; no esta pensado para servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de clasificacion de roles de region en articulos cientificos con los que establecer una comparativa cuantitativa. Como referencia cualitativa, la alternativa documentada en la propia model card es el uso de heuristicas lexicas solas en bibr: frente a ellas, el modelo mejora la resolucion de titulos (0,849 a 0,901) y, especialmente, de bylines (0,260 a 0,698), y reduce la abstenccion (0,104 a 0,047) sobre 192 articulos anotados.

| Alternativa | title | byline | abstained | Licencia |
|---|---|---|---|---|
| Heuristicas lexicas de bibr | 0,849 | 0,260 | 0,104 | Apache-2.0 (proyecto bibr) |
| bibr + este modelo | 0,901 | 0,698 | 0,047 | Apache-2.0 |

## Limitaciones y advertencias

- `front_role.joblib` es un pickle: aunque bibr lo carga mediante un loader con gadgets restringidos, solo debe apuntarse `ML_FRONT_ROLE_MODEL_ID` a checkpoints de confianza, ya que la deserializacion de pickle puede ejecutar codigo arbitrario.
- El modelo esta disenado como evidencia complementaria, no como decision autonoma; usarlo aislado puede degradar la resolucion de front-matter respecto a la combinacion con heuristicas.
- El recall de `keywords` es bajo (0,486) y el de `abstract` (0,706) y `byline` (0,801) tambien son mejorables, por lo que estas categorias requieren validacion o reglas adicionales.
- Depende de la calidad del OCR y de la proyeccion de etiquetas JATS; maquetaciones muy alejadas de las de los datos de entrenamiento pueden reducir la precision.
- No se documentan sesgos por idioma o editorial en la informacion disponible; el uso de forma de texto independiente del alfabeto sugiere menor dependencia del idioma, pero no hay evaluacion publicada al respecto.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales documentadas.
- No se especifican versiones de scikit-learn ni compatibilidad garantizada con versiones futuras del entorno de ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-front-role-v1
- Repositorio bibr: https://github.com/scienceverse/bibr
