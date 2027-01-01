# SylvainSouche/langid-32-b2

## Resumen

`langid-32-b2` es un modelo de identificacion de idioma multilingue (language identification) publicado por el usuario SylvainSouche en Hugging Face. Su proposito es clasificar textos en uno de 32 idiomas, con soporte explicito para etiquetado multi-etiqueta, lo que permite detectar textos que contienen varios idiomas o que son ambiguos. El modelo se distribuye en formato ONNX y esta etiquetado bajo la libreria `langid32`.

El modelo cubre 32 idiomas: arabe, bulgaro, catalan, checo, danes, aleman, griego, ingles, espanol, estonio, fines, frances, irlandes, croata, hungaro, islandes, italiano, japones, coreano, lituano, leton, maltes, noruego bokmal, neerlandes, noruego nynorsk, polaco, portugues, rumano, ruso, eslovaco, esloveno, sueco, turco y chino. Su relevancia practica radica en que es un componente ligero de preprocesado para pipelines NLP, enrutado de peticiones por idioma, filtrado de datasets y moderacion de contenido.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos. El repositorio ocupa 0.0 GB segun la ficha, lo que sugiere un modelo de muy reducido tamano, coherente con una tarea de clasificacion ligera. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador ONNX; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | 32: ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, ja, ko, lt, lv, mt, nb, nl, nn, pl, pt, ro, ru, sk, sl, sv, tr, zh |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la ficha de Hugging Face solo indica el tag `onnx`, la libreria `langid32` y la tarea `language-identification` con clasificacion multi-etiqueta. No se publican el numero de capas, dimensiones ocultas, tipo de tokenizador ni el numero de parametros.

Tampoco se documentan en la informacion proporcionada los datos de entrenamiento: se referencia el dataset `SylvainSouche/langid-32`, pero no se especifican el volumen de tokens, la composicion del corpus ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en un clasificador de idioma). Toda esta informacion figura como no disponible.

## Capacidades

- Identificacion de idioma en textos para 32 idiomas europeos y asiaticos (ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, ja, ko, lt, lv, mt, nb, nl, nn, pl, pt, ro, ru, sk, sl, sv, tr, zh).
- Clasificacion multi-etiqueta: el modelo puede devolver mas de un idioma probable para un mismo texto, util en fragmentos mixtos o ambiguos.
- Integracion mediante ONNX Runtime, lo que permite ejecucion en CPU y en dispositivos con recursos limitados.
- Tarea de pipeline `text-classification` en Hugging Face.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutado de peticiones por idioma en una API multilingue: antes de invocar un modelo generativo o un traductor, `langid-32-b2` permite clasificar la entrada y dirigirla al pipeline especifico de idioma.
- Filtrado y limpieza de datasets web: en la construccion de corpus de entrenamiento, el modelo sirve para etiquetar o descartar documentos que no pertenecen al idioma objetivo, con la ventaja de su formato ONNX para procesar volumenes grandes en CPU.
- Moderacion y analisis de contenido: deteccion de idioma en comentarios o mensajes de usuario para aplicar politicas de contenido o enrutar a revisores humanos con el idioma adecuado.
- Atencion al cliente: preclasificacion de tickets o chats entrantes para asignarlos a agentes o plantillas en el idioma correcto, incluyendo casos de mensajes mixtos gracias al modo multi-etiqueta.
- Localizacion y control de calidad: verificacion automatica de que las traducciones o cadenas de interfaz corresponden al idioma esperado antes de publicarlas.
- Analisis de redes sociales y monitorizacion de marca: segmentacion de menciones y opiniones por idioma para agregar metricas por region o mercado.
- Clasificacion previa en pipelines de OCR o transcripcion: asignar idioma a documentos recuperados de archivos para seleccionar el modelo de OCR o ASR apropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el formato ONNX sugiere un modelo muy pequeno apto para CPU.
- GPU recomendadas: no disponible; no se requiere GPU para un clasificador de este tipo.
- Compatibilidad con GPU de consumo: previsiblemente si en cualquier GPU (incluso integradas), dado el formato ONNX, aunque no hay datos publicados de latencia.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integracion via la libreria `langid32` y pipeline `text-classification` de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SylvainSouche/langid-32-b2 | no disponible | no disponible | 32 | MIT | Gated, ONNX |
| fastText lid.176 | no disponible en esta ficha | n/a | 176 | MIT | Publico |
| GlotLID | no disponible en esta ficha | n/a | 200+ | MIT | Publico |

La comparativa se limita a caracteristicas generales: el modelo de SylvainSouche cubre 32 idiomas, frente a los 176 de fastText lid.176 y los mas de 200 de GlotLID, aunque no hay datos publicados de precision para ninguno de ellos en la informacion disponible, por lo que no es posible comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la integracion en CI/CD o entornos automatizados.
- Documentacion escasa: no se publican arquitectura, numero de parametros, datos de entrenamiento, longitud maxima de entrada ni metricas de precision.
- Sesgos: al entrenar presumiblemente con un corpus no documentado (dataset `langid-32`), el rendimiento puede degradarse en variedades dialectales, textos muy cortos o dominios no representados.
- Riesgo de error en entradas cortas o mixtas: los clasificadores de idioma suelen ser poco fiables con una o dos palabras; el modo multi-etiqueta mitiga pero no elimina este problema.
- Limitaciones de idioma: solo 32 idiomas; cualquier entrada fuera de ese conjunto puede clasificarse erroneamente en la clase mas cercana.
- Licencia MIT: permisiva para uso comercial, pero al no haber documentacion sobre datos de entrenamiento no puede descartarse que el corpus fuente tenga restricciones adicionales.
- No apto para generacion: es un clasificador, no debe usarse para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SylvainSouche/langid-32-b2
- Dataset referenciado: https://huggingface.co/datasets/SylvainSouche/langid-32
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
