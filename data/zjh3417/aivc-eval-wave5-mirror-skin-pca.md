# zjh3417/aivc-eval-wave5-mirror-skin-pca

## Resumen

`zjh3417/aivc-eval-wave5-mirror-skin-pca` no es un modelo de lenguaje, sino un repositorio de artefactos de evaluación del proyecto AIVC-Eval. Contiene componentes numéricos (matrices PCA, medias de características y el estado de un clasificador) derivados de datos de expresión celular del cohorte "Skin", utilizados como parte de una receta de evaluación reproducible. El autor del repositorio es el usuario `zjh3417`, mientras que los datos upstream proceden de los conjuntos CellFM publicados por Yuansong Zeng (2025).

El contenido del repositorio son ficheros `.npy` y `.pt` que representan una representación PCA ajustada al proyecto (no expresión original ni coordenadas por célula), junto con estadísticos PCA y un clasificador de tarea identificado por separado. Por tanto, no debe tratarse como un modelo generativo: no hay pesos de transformer, tokenizador ni pipeline de inferencia asociado.

Su relevancia es acotada al ámbito de la evaluación de modelos en biología computacional (single-cell), donde estos artefactos permiten reproducir una receta concreta de AIVC-Eval. No hay información sobre arquitectura de red neuronal más allá del clasificador incluido, ni sobre parámetros, contexto o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de artefactos de evaluación; incluye `classifier_state.pt` sin arquitectura documentada) |
| Parametros totales | No disponible (el clasificador ocupa 14 928 bytes en disco; recuento de parámetros no publicado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other; componentes mixtos: CC-BY-4.0 (upstream y artefactos derivados) y CC-BY-NC-4.0 (contribución del proyecto, uso académico) |
| Formato de pesos | `.npy` (NumPy) y `.pt` (PyTorch state dict) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de modelo generativo. Los artefactos incluyen `components.npy` (12 343 728 bytes, presumiblemente componentes PCA), `mean.npy` (247 000 bytes, media de características), `frozen_pca50.npy` (6 182 928 bytes, representación PCA con 50 componentes congelada) y `classifier_state.pt` (14 928 bytes, estado de un clasificador de tarea). No se especifica el número de muestras, dimensionalidad de entrada ni el procedimiento de ajuste más allá de que la PCA fue "ajustada al proyecto" (project-fitted) sobre datos CellFM.

Los datos upstream proceden de los conjuntos CellFM de Yuansong Zeng (2025, Zenodo 15138665), publicados bajo CC BY 4.0. El proyecto AIVC-Eval añade la PCA ajustada, los estadísticos y el clasificador, liberados para uso académico bajo CC-BY-NC-4.0. No hay información sobre número de tokens, composición del dataset, RLHF/DPO ni innovaciones técnicas de entrenamiento, ya que no es un modelo entrenado con esos paradigmas.

## Capacidades

- Almacenamiento de componentes PCA ajustados sobre datos de expresión celular del cohorte Skin.
- Provisión de medias de características para normalización previa a la proyección.
- Representación PCA congelada de 50 componentes (`frozen_pca50.npy`) para uso en pipelines de evaluación.
- Clasificador de tarea preentrenado (estado serializado) para evaluación downstream.
- Reproducibilidad de la receta AIVC-Eval mediante revisión y SHA-256 documentados por fichero.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Reproducción de benchmarks AIVC-Eval: usar los SHA-256 y rutas listadas para verificar la integridad de los artefactos antes de ejecutar la receta de evaluación del cohorte Skin.
- Evaluación de modelos de single-cell: proyectar representaciones de expresión celular sobre la PCA congelada de 50 componentes para comparar con la línea base del proyecto.
- Clasificación de tareas downstream: cargar `classifier_state.pt` en el pipeline correspondiente para evaluar el rendimiento del clasificador sobre representaciones PCA.
- Normalización de características: aplicar `mean.npy` como paso previo a la proyección PCA en pipelines de preprocesado.
- Auditoría de licencias: revisar la separación entre materiales upstream (CC-BY-4.0) y contribución del proyecto (CC-BY-NC-4.0) antes de reutilizar los artefactos en publicaciones.
- Verificación de integridad en CI: integrar la comprobación de hashes SHA-256 en pipelines de integración continua para garantizar que los artefactos no han sido alterados.
- Docencia e investigación académica: emplear los artefactos en entornos académicos (licencia NC) para prácticas de análisis de datos single-cell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo de lenguaje; los artefactos son ficheros NumPy/PyTorch que se cargan en memoria RAM (el mayor, `components.npy`, ocupa ~12 MB).
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch puede cargar `classifier_state.pt`, aunque el clasificador es de tamaño reducido (~15 KB).
- Cabe en cualquier GPU consumer e incluso en CPU; no requiere aceleración específica.
- Opciones de despliegue: carga directa con NumPy (`numpy.load`) y PyTorch (`torch.load`); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del pipeline de evaluación que consuma los artefactos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros repositorios comparables de artefactos de evaluación AIVC-Eval ni modelos de la misma categoría con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni generativo: no debe esperarse generación de texto, razonamiento ni capacidades conversacionales.
- La licencia es mixta: los materiales upstream son CC-BY-4.0, pero la contribución del proyecto (PCA ajustada, estadísticos y clasificador) es CC-BY-NC-4.0, lo que restringe el uso comercial de esos artefactos.
- El uso está limitado a fines académicos según la model card; es necesario conservar los avisos de atribución originales.
- No se documenta la arquitectura del clasificador ni el procedimiento de ajuste de la PCA, lo que dificulta la auditoría técnica.
- No hay información sobre sesgos, alucinación ni cobertura idiomática porque no aplica a este tipo de artefactos.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria visible.
- El tamaño del repo es 0.0 GB según Hugging Face, aunque los ficheros listados suman ~19 MB; posible inconsistencia en el recuento de la plataforma.
- No se especifica la dimensionalidad de entrada de `components.npy` ni el número de clases del clasificador, lo que limita la reutilización directa sin consultar la receta AIVC-Eval.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave5-mirror-skin-pca
- Fuente upstream CellFM (Zenodo): https://zenodo.org/records/15138665
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
