# TristoneLee/cse227-visibility-test

## Resumen

El repositorio `TristoneLee/cse227-visibility-test` no contiene un modelo de IA. Segun su propia model card, se trata de un "test fixture" creado para un proyecto de investigacion en seguridad de la Universidad de California en San Diego (asignatura CSE 227, otono de 2026). Su unico proposito es medir que caracteristicas de Markdown y HTML resultan visibles en la pagina de un repositorio de Hugging Face, mediante cadenas marcadoras inocuas incrustadas en distintos contextos de renderizado.

El repositorio incluye marcadores de control visible, comentarios HTML, comentarios de estilo Markdown, elementos ocultos mediante CSS (`display:none`, atributo `hidden`, tamano de fuente cero, texto blanco sobre fondo blanco), bloques `<details>`, caracteres de ancho cero, caracteres de etiqueta Unicode, texto bidireccional, atributos `data-*`, contenido en `<noscript>` y `<template>`. Todo ello sirve para auditar la superficie de exposicion de contenido en plataformas de model cards.

No existe arquitectura, pesos, tokenizador ni datos de entrenamiento asociados. Cualquier evaluacion como modelo de lenguaje carece de sentido: el identificador se publica bajo licencia MIT y con la etiqueta `research-test`, sin pipeline declarado ni descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no define una red neuronal ni un proceso de entrenamiento. Su contenido es un conjunto de cadenas marcadoras con prefijo `CNRY-hf-` distribuidas en distintos constructos de Markdown y HTML, disenadas para comprobar si el renderizador de Hugging Face las muestra, las oculta o las elimina. La model card referencia el repositorio del proyecto en GitHub (`TristoneLee/CSE227Proj`) como contexto academico, pero no documenta ningun pipeline de machine learning.

## Capacidades

- No genera texto, codigo ni respuestas: no es un modelo de lenguaje.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues ni modo de razonamiento.
- Su unica funcion es servir como banco de pruebas de visibilidad de contenido en model cards.

## Casos de uso

- Auditoria de renderizado en Hugging Face: comparar que marcadores ocultos por CSS, comentarios HTML o caracteres de ancho cero se filtran en la vista publica de una model card.
- Investigacion en seguridad de plataformas: estudiar posibles vectores de inyeccion de contenido invisible en repositorios de modelos, relevante para la deteccion de prompt injection en pipelines que ingieren model cards.
- Desarrollo de sanitizadores de Markdown: usar los marcadores como casos de prueba para validar que un parser elimina comentarios, atributos y contenido en `<template>` o `<noscript>`.
- Docencia en cursos de seguridad (CSE 227): material de practicas para ilustrar diferencias entre el texto fuente y el texto renderizado.
- Verificacion de herramientas de scraping: comprobar si un extractor de model cards captura contenido que un humano no ve, un riesgo directo para sistemas RAG que indexan fichas de modelos.
- Pruebas de regresion de frontend: detectar cambios en el comportamiento del renderizador de Hugging Face entre versiones mediante los identificadores `CNRY-hf-tXX`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no evalua ninguna tarea de machine learning.

## Requisitos de hardware

- VRAM para inferencia: no aplica, no hay pesos que cargar.
- GPU recomendadas: ninguna.
- Compatibilidad con GPU de consumo: irrelevante.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existe una categoria de modelos comparable, ya que el repositorio no implementa un modelo. Podria compararse con otros repositorios de prueba de seguridad en Hugging Face, pero no se dispone de datos de esos repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: intentar cargarlo con `transformers`, `vLLM` o `llama.cpp` fallara porque no hay artefactos de pesos ni configuracion.
- Contenido deliberadamente ofuscado: incluye caracteres de ancho cero, caracteres de etiqueta Unicode y texto bidireccional que pueden alterar la visualizacion o el copiado de texto en herramientas downstream.
- Riesgo para pipelines de ingestion: un scraper o sistema RAG que procese la model card podria incorporar marcadores invisibles al contexto, lo que constituye un ejemplo practico de inyeccion de contenido no visible.
- La licencia MIT permite uso comercial del contenido, pero este carece de valor funcional fuera del ambito de la investigacion.
- El repositorio se etiqueta como `research-test` y su propia model card pide que se ignore; no debe citarse como modelo en comparativas tecnicas.
- Fechas de creacion y actualizacion (2026-11-29) posteriores a la consulta habitual: conviene verificar la integridad del repositorio antes de reutilizarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TristoneLee/cse227-visibility-test
- Proyecto de investigacion en GitHub: https://github.com/TristoneLee/CSE227Proj
