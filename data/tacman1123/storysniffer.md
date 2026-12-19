# tacman1123/storysniffer

## Resumen

StorySniffer 1.0.9 es un espejo comunitario en Hugging Face de los dos pipelines de scikit-learn entrenados que componen la versión 1.0.9 del proyecto StorySniffer de Ben Welsh. El modelo resuelve un problema muy concreto del ámbito periodístico y de la ingeniería de datos: predecir si una URL conduce a una noticia o a otra clase de página (suscripción, portada, categoría, etc.). Acepta como entrada la ruta de la URL y, opcionalmente, el texto del ancla o el titular.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un clasificador estadístico basado en vectorización de n-gramas de caracteres y naïve Bayes gaussiano, empaquetado en formato skops y también exportado a ONNX para su uso desde otros lenguajes como PHP. Su relevancia radica en que permite filtrar enlaces de forma local, reproducible y con muy pocos requisitos de cómputo, algo útil en raspado de medios, monitorización de fuentes y curación de colecciones documentales.

El entrenamiento se realizó con enlaces etiquetados procedentes mayoritariamente de portadas de medios en inglés. Según el cuaderno de entrenamiento del proyecto original, alcanza un 93 % de exactitud usando solo la ruta y un 94 % usando ruta y texto sobre una partición de test de 937 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: vectorizador de n-gramas de caracteres + clasificador naïve Bayes gaussiano |
| Parametros totales | no disponible (modelo estadístico, no red neuronal; el tamaño del repositorio es de 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular: ruta de URL y texto opcional) |
| Tipos de cuantizacion | no aplica (artefactos skops y grafos ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | skops (`path-only-model.skops`, `path-and-text-model.skops`) y ONNX (`path-only.onnx`, `path-and-text.onnx`) |

## Arquitectura y entrenamiento

Cada uno de los dos pipelines combina un vectorizador de n-gramas de caracteres con un clasificador naïve Bayes gaussiano entrenado con scikit-learn 1.7.2. El pipeline `path-only` utiliza únicamente la ruta de la URL; el pipeline `path-and-text` añade el titular o el texto del ancla previamente limpiado. La exportación a ONNX incluye el recuento de n-gramas de caracteres y la puntuación del naïve Bayes gaussiano, y emplea el operador `com.microsoft::Tokenizer` de la build CPU de ONNX Runtime.

Los datos de entrenamiento consisten en enlaces etiquetados extraídos mayoritariamente de portadas de medios en inglés. El cuaderno de entrenamiento reporta un 93 % de exactitud con la ruta y un 94 % con ruta y texto sobre una partición de test de 937 ejemplos. No se documenta en la información disponible el número total de tokens, la composición completa del dataset ni si hubo ajuste fino con RLHF o DPO, algo que no aplica a este tipo de clasificador. Como innovación práctica, el espejo incluye exportaciones ONNX verificadas: ambos grafos reprodujeron los recuentos de características y las etiquetas predichas en 2.891 ejemplos del proyecto original usando ONNX Runtime 1.32.0 en CPU, y el binding de PHP reprodujo las 2.891 etiquetas de cada grafo.

## Capacidades

- Clasificación binaria de URLs: devuelve 1 si la URL apunta probablemente a una noticia y 0 en caso contrario.
- Dos modos de inferencia: solo con la ruta de la URL o con ruta más titular/ancla.
- Procesamiento por lotes: los grafos ONNX aceptan un lote no vacío de cadenas UTF-8 normalizadas y devuelven una etiqueta entera por fila.
- Ejecución local en CPU con ONNX Runtime, sin necesidad de GPU.
- Integración desde Python mediante scikit-learn/skops y desde PHP mediante `ankane/onnxruntime`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni modo de pensamiento.
- Soporte multilingüe limitado al inglés; la idoneidad para otros idiomas requiere evaluación separada según el autor.

## Casos de uso

- Filtrado de enlaces en raspado de medios: antes de descargar una página, el modelo decide si la URL parece una noticia, lo que evita peticiones innecesarias a páginas de suscripción, portadas o categorías.
- Construcción de corpus periodísticos: al recolectar enlaces de portadas de medios, el clasificador separa noticias de navegación y publicidad, mejorando la calidad del corpus resultante.
- Monitorización de fuentes en tiempo real: un pipeline que recibe titulares y URLs de un feed puede etiquetar cada entrada con el modo `path-and-text` para priorizar alertas informativas.
- Curación de colecciones documentales y archivos históricos: el modelo sirve como primer filtro para identificar enlaces con apariencia de noticia, aunque el autor advierte que su idoneidad en colecciones históricas y bloques OCR requiere evaluación aparte.
- Integración en servicios PHP existentes: mediante el binding `ankane/onnxruntime` y el grafo ONNX, un backend PHP puede clasificar lotes de URLs localmente sin depender de Python.
- Enriquecimiento de datasets de investigación: investigadores que necesitan etiquetar grandes volúmenes de enlaces pueden ejecutar el modelo en CPU y reproducir la decisión completa aplicando los filtros de dominio, subdominio, ruta exacta y extensión del proyecto original.
- Detección de enlaces no informativos en boletines y newsletters: el modo `path-only` permite descartar enlaces de suscripción o portada antes de procesar el contenido.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Exactitud (solo ruta) | 93 % | Partición de test de 937 ejemplos del proyecto original |
| Exactitud (ruta y texto) | 94 % | Partición de test de 937 ejemplos del proyecto original |
| Equivalencia ONNX (recuentos y etiquetas) | 2.891 de 2.891 ejemplos | ONNX Runtime 1.32.0 en CPU |
| Equivalencia del binding PHP | 2.891 de 2.891 etiquetas por grafo | `ankane/onnxruntime` con ONNX Runtime nativo |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un clasificador tabular de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo con CPU, incluidos portátiles y contenedores de bajo consumo, dado que el repositorio ocupa 0,0 GB.
- Opciones de despliegue: ONNX Runtime (build CPU, con soporte del operador `com.microsoft::Tokenizer`), Python con scikit-learn 1.7.2 y skops, y PHP mediante `ankane/onnxruntime`. La compatibilidad con otros motores ONNX depende de que soporten dicho operador.
- Latencia y throughput estimados: no disponible en la información proporcionada; el procesamiento es por lotes y el coste dominante es el recuento de n-gramas de caracteres.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (clasificadores de URLs periodísticas basados en scikit-learn u ONNX) con los que establecer una comparativa cuantitativa. Como referencia cualitativa del propio ecosistema, el proyecto original StorySniffer de Ben Welsh es la implementación de referencia de la que este repositorio es un espejo byte a byte de los artefactos del wheel de Python; no se conocen alternativas públicas equivalentes en los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento procede mayoritariamente de portadas de medios en inglés, por lo que el rendimiento en otros idiomas, medios regionales o dominios no representados puede degradarse.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, con una exactitud reportada del 93-94 % sobre el conjunto de test del proyecto original.
- Limitaciones de contexto o idioma: solo inglés; la idoneidad para bloques OCR, colecciones históricas y otros idiomas necesita evaluación separada según el autor.
- Los pipelines por sí solos solo proporcionan la predicción estadística; para reproducir la decisión completa del proyecto original hay que aplicar los filtros de dominio, subdominio, ruta exacta y extensión, la limpieza `tidy_text`, la selección de modelo según haya texto o no, la normalización de mayúsculas y espacios, y las sobrescrituras por prefijo de ruta.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución a los titulares de derechos del proyecto original, acreditados en el archivo LICENSE del repositorio.
- Caveats para producción: el repositorio es un espejo comunitario con 0 descargas y 0 likes en el momento de la consulta; se recomienda fijar el commit SHA completo en el argumento `revision` de `snapshot_download` para garantizar reproducibilidad. La compatibilidad con motores ONNX distintos de ONNX Runtime CPU depende del soporte del operador `com.microsoft::Tokenizer`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tacman1123/storysniffer
- Proyecto original en GitHub: https://github.com/palewire/storysniffer
- Documentación upstream: https://palewi.re/docs/storysniffer/index.html
- Cuaderno de entrenamiento: https://github.com/palewire/storysniffer/blob/main/_notebooks/train.ipynb
- Publicación en PyPI (versión 1.0.9): https://pypi.org/project/storysniffer/1.0.9/
- Código de decisión original: https://github.com/palewire/storysniffer/blob/main/storysniffer/__init__.py
- Binding PHP de ONNX Runtime: https://github.com/ankane/onnxruntime-php
