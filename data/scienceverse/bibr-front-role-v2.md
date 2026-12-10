# scienceverse/bibr-front-role-v2

## Resumen

bibr Front-Role Classifier v2.1 (Mega-Corpus) es un clasificador de regiones de la primera pagina de PDFs cientificos, desarrollado por el usuario scienceverse bajo el paraguas del proyecto `bibr`. No es un modelo de lenguaje generativo, sino un clasificador supervisado basado en Gradient Boosting Decision Trees (GBDT) combinado con representaciones TF-IDF, exportado en dos formatos: un bundle numpy-only (`bibr-gbm/1`, con ficheros `front_role.json` y `front_role.npz`) y un fichero `front_role.joblib` para uso directo con scikit-learn.

El problema que resuelve es la extraccion bibliografica estructurada: dada una region de la primera pagina de un articulo cientifico (un bloque de texto delimitado por coordenadas), el modelo predice su rol funcional (titulo, autores, afiliaciones, resumen, palabras clave, etc.). Esto es un paso previo habitual en pipelines de extraccion de metadatos, revision sistematica automatizada y enriquecimiento de repositorios documentales.

La version 2.1 se entrena sobre 2.053.099 regiones extraidas de 72.853 articulos con licencias permisivas, y mejora de forma sustancial a la version anterior, especialmente en dominios no vistos durante el entrenamiento (arXiv, 610 editoriales globales, editoriales de acceso abierto). El salto en `pubxml610_test` (+32,87 puntos de mF1) sugiere una mejora relevante en generalizacion a dominios no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GBDT (gradient boosting decision trees) sobre caracteristicas TF-IDF; exportado como bundle numpy-only `bibr-gbm/1` y como `joblib` |
| Parametros totales | no disponible (modelo de arboles, no neuronal; el numero de arboles y profundidad no se documenta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre regiones individuales de la primera pagina, no sobre secuencias largas) |
| Tipos de cuantizacion | no disponible (el formato `bibr-gbm/1` usa `.json` + `.npz`; no hay cuantizacion de pesos) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es mayoritariamente en ingles, pero la model card no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | `front_role.json` + `front_role.npz` (bundle `bibr-gbm/1`) y `front_role.joblib` |

## Arquitectura y entrenamiento

El modelo es un clasificador GBDT entrenado sobre caracteristicas TF-IDF derivadas de las regiones de texto de la primera pagina. No emplea transformers ni atencion; la inferencia es puramente tabular sobre representaciones dispersas. La exportacion en formato numpy-only (`bibr-gbm/1`) permite ejecutar el modelo sin dependencia de scikit-learn, con paridad bit a bit verificada sobre 2.048 filas frente al `joblib` original, lo que facilita su despliegue en entornos con restricciones de dependencias.

El conjunto de entrenamiento comprende 2.053.099 regiones extraidas de 72.853 articulos con licencias permisivas: PMC Open Access, arXiv, XML JATS abierto de 610 editoriales globales, eLife, Frontiers, Wiley, SAGE, MIT Press, Ubiquity, Oxford y Glasgow SPN. La model card declara cero solapamiento entre entrenamiento y las exclusiones de evaluacion, lo que refuerza la validez de las metricas reportadas. No se documentan detalles sobre hiperparametros, numero de arboles, profundidad maxima ni proceso de seleccion de caracteristicas.

## Capacidades

- Clasificacion de rol funcional de regiones de la primera pagina de PDFs cientificos (titulo, autores, afiliaciones, resumen, palabras clave, y otras clases no detalladas en la model card).
- Extraccion bibliografica estructurada a partir de bloques de texto delimitados espacialmente.
- Generalizacion a dominios editoriales no vistos durante el entrenamiento (610 editoriales globales, arXiv, editoriales de acceso abierto).
- Ejecucion sin dependencias de scikit-learn mediante el bundle numpy-only `bibr-gbm/1`.
- Verificacion de integridad mediante `bibr_training.bundle check` y `bibr_training.bundle scan`, con checksums en `checksums.json` (formato `release-checksums@1`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un clasificador discriminativo de un solo paso.

## Casos de uso

- Extraccion de metadatos en repositorios documentales: dado un PDF cientifico, segmentar la primera pagina en regiones y clasificar cada una para reconstruir titulo, autores, afiliaciones y resumen de forma automatica.
- Pipelines de revision sistematica: procesar lotes de articulos de PMC y arXiv para poblar bases de datos bibliograficas con campos estructurados, aprovechando la mejora en `arxiv_test` (87,89% de accuracy) frente a la version anterior.
- Enriquecimiento de agregadores multi-editorial: al generalizar a 610 editoriales no vistas (`pubxml610_test`, 87,81% de accuracy), es adecuado para agregadores que ingieren contenido de multiples fuentes JATS.
- Ingesta en repositorios institucionales: clasificar la primera pagina de preprints y articulos aceptados para indexar autores y afiliaciones antes de la revision manual.
- Preprocesado para pipelines de RAG cientifico: etiquetar regiones de la primera pagina para que etapas posteriores de extraccion y chunking se apliquen solo a las zonas relevantes (resumen, autores), reduciendo ruido.
- Despliegue en entornos con dependencias minimas: el bundle numpy-only permite integrar el clasificador en servicios donde instalar scikit-learn no es viable, con paridad bit a bit verificada frente al `joblib`.
- Control de calidad de maquetacion editorial: detectar regiones mal etiquetadas o anomalias en la primera pagina de articulos publicados antes de su publicacion final.

## Benchmarks y rendimiento

Resultados reportados en la model card (comparativa head-to-head frente a la version anterior):

| Split | v1 Acc / mF1 | v2.1 Acc / mF1 | Delta mF1 |
|---|---:|---:|---:|
| `pmc_test` | 90,61% / 0,8209 | 95,81% / 0,9054 | +8,45 pp |
| `pmc_test_journal` | 93,29% / 0,8524 | 96,52% / 0,9064 | +5,40 pp |
| `arxiv_test` | 55,53% / 0,6345 | 87,89% / 0,8606 | +22,61 pp |
| `pubxml610_test` (610 editoriales no vistas) | 66,98% / 0,5382 | 87,81% / 0,8669 | +32,87 pp |
| `gh_publishers_test` (eLife/Frontiers/etc.) | 65,77% / 0,6324 | 96,02% / 0,9055 | +27,31 pp |

No se han publicado resultados frente a clasificadores alternativos (por ejemplo, basados en transformers) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un GBDT sobre TF-IDF y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabida en hardware consumer: si, en cualquier CPU moderna; el tamano del repo es de 0,0 GB (por debajo del umbral de redondeo de Hugging Face).
- Opciones de despliegue: carga directa del bundle numpy-only (`front_role.json` + `front_role.npz`) o del `front_role.joblib` con scikit-learn; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con clasificadores alternativos de roles de region (por ejemplo, enfoques basados en LayoutLM, DocBank o clasificadores heuristicos), y no se dispone de informacion sobre modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado y de un solo proposito: no genera texto ni razona; cualquier uso fuera de la clasificacion de regiones de primera pagina de PDFs cientificos no esta soportado.
- Idiomas: la model card no declara los idiomas soportados; el corpus de entrenamiento es mayoritariamente en ingles, por lo que el rendimiento en articulos en otros idiomas es incierto.
- Dependencia del preprocesado: el modelo clasifica regiones ya segmentadas; la calidad depende del paso previo de deteccion y delimitacion de regiones, que no forma parte del modelo.
- Dominios no cubiertos: aunque generaliza a 610 editoriales no vistas, no hay datos sobre su comportamiento en maquetaciones atipicas (posters, actas, preprints con formatos no estandar).
- Riesgo de clasificacion erronea en regiones ambiguas: la accuracy reportada en `pmc_test` es del 95,81%, lo que implica aproximadamente un 4% de errores que deben gestionarse con validacion posterior en produccion.
- Licencia apache-2.0: permite uso comercial y modificacion, pero conviene revisar las licencias de las fuentes de entrenamiento (PMC OA, arXiv, JATS abierto) si se redistribuyen derivados.
- Ausencia de documentacion sobre sesgos: la model card no reporta analisis de sesgo por editorial, idioma o disciplina.
- Fecha de creacion del repositorio (2026-12-10) y ausencia de descargas y likes: no hay evidencia de adopcion ni de validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-front-role-v2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
