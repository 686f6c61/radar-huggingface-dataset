# olaverse/YellowMIST-Mend-1.1

## Resumen

YellowMIST-Mend-1.1 es un modelo de correccion ortografica y de acentos de pequeno tamano, desarrollado por Olaverse, disenado para funcionar en el dispositivo (on-device). No es un modelo generativo de proposito general, sino un clasificador de tokens (token-classification) especializado en tres tareas concretas: restaurar diacriticos y marcas de tono ausentes, corregir erratas tipograficas y detectar errores de palabras reales (real-word errors). La version 1.1 cubre 307 idiomas, repartidos en tres modelos independientes de aproximadamente 37 millones de parametros cada uno (8 capas, anchura 512), entrenados desde cero como transformers de caracteres.

La relevancia de esta version radica en tres mejoras tecnicas: el modelo recibe como entrada la marca que el usuario tecleo en cada caracter, de modo que respeta las marcas puestas a proposito y solo restaura las omitidas; incorpora un indicador de frecuencia de palabra basado en listas lexicas por idioma, que permite corregir erratas cercanas a palabras comunes sin tocar palabras reales poco frecuentes; y se entrena con muchas frases limpias que deben devolverse sin cambios, lo que reduce las falsas correcciones. Las confidencias por idioma se ajustaron sobre texto web reservado y FLORES dev, con el objetivo de no romper mas de 0,4 palabras correctas por cada 1.000.

Se distribuye en formato ONNX (con variantes int8 y fp32), se ejecuta con ONNX Runtime sobre CPU y se integra mediante la libreria `yellowmist` (Python, JavaScript y Rust). La licencia es Apache 2.0 y el repositorio ocupa 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres (encoder), 8 capas, anchura 512 |
| Parametros totales | Aproximadamente 37 M por modelo (tres modelos: AFRICA, SCRIPTS, LATIN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (recomendada on-device) y fp32 |
| Idiomas soportados | 307 idiomas (38 en AFRICA, 95 en SCRIPTS, 174 en LATIN) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `encoder.onnx`, `cand.onnx`) y checkpoint PyTorch (`mend.pt`) |

## Arquitectura y entrenamiento

Cada uno de los tres modelos es un transformer de caracteres de unas 37 M de parametros, con 8 capas y anchura 512, entrenado desde cero. El encoder recibe cuatro entradas: `ids` (identificadores de caracter), `lang` (idioma), `tm` (marca tecleada por caracter) y `lx` (cubo de frecuencia de la lista de palabras por caracter). Ademas, un segundo modulo (`cand.onnx`) codifica palabras candidatas de la lista lexica para puntuarlas contra la consulta del encoder, lo que permite decidir entre varias correcciones posibles.

El entrenamiento de la version 1.1 introduce tres cambios respecto a 1.0: la senal de marca tecleada para respetar acentos puestos deliberadamente, la senal de frecuencia lexica para distinguir erratas de palabras reales raras, y una mezcla abundante de frases limpias que deben permanecer intactas. Las confidencias por idioma se calibraron sobre texto web reservado y FLORES dev, nunca sobre las frases del benchmark, con el objetivo de no romper mas de 0,4 palabras correctas por cada 1.000. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Restauracion de diacriticos y marcas de tono ausentes en idiomas que las usan.
- Respeto de las marcas tecleadas a proposito: solo restaura las omitidas.
- Correccion de erratas tipograficas y errores de palabras reales.
- Clasificacion por token con posicion y tipo de correccion (`ym.check`), pensada para editores.
- Sugerencia de correccion con modo de uso (`auto`, `suggest`, `off`) para que la aplicacion decida como aplicarla.
- Ajuste de agresividad mediante el parametro `eagerness` (0-1); 0,5 mantiene los ajustes calibrados por idioma.
- Cobertura multilingue de 307 idiomas en escrituras latina, arabe, cirilica, devanagari, griega, hebrea, etiopica y otras.
- Ejecucion on-device sobre CPU con ONNX Runtime, sin necesidad de GPU.
- No es un modelo generativo: no produce texto libre, no hace razonamiento ni tool calling.

## Casos de uso

- Correccion en tiempo real en editores de texto y campos de formulario: el modo `auto` (156 idiomas) permite corregir mientras se escribe, y `ym.check` devuelve cada correccion con su posicion y tipo para subrayar o aplicar cambios de forma granular.
- Teclados moviles y aplicaciones de mensajeria: el modelo int8 corre sobre CPU en el dispositivo, sin enviar texto a la nube, lo que reduce latencia y preserva la privacidad en conversaciones multi-turno.
- Restauracion de marcas de tono en idiomas con diacriticos (por ejemplo, vietnamita, yoruba o lenguas africanas con tonos): la senal `tm` evita duplicar marcas ya tecleadas y completa solo las ausentes.
- Normalizacion de texto introducido por usuarios en formularios y bases de datos: el indicador de frecuencia lexica (`lx`) permite corregir erratas cercanas a palabras comunes sin alterar nombres propios o terminos tecnicos poco frecuentes.
- Procesamiento de texto OCR o transcripcion de voz: las frases con erratas y marcas perdidas se pueden limpiar antes de indexarlas o analizarlas, con el modo `suggest` para revision humana.
- Integracion en pipelines de busqueda y recuperacion: normalizar consultas de usuario antes de la busqueda mejora la coincidencia con documentos, y el ajuste `eagerness` permite priorizar cobertura o precision segun el caso.
- Soporte multilingue en productos con cobertura amplia: la libreria descarga solo la carpeta del idioma necesario la primera vez y permite forzar Mend 1.0 por idioma con `ym.prefer(lang, region, "mend")`.

## Benchmarks y rendimiento

La model card menciona YellowMIST-Bench (fix track) como benchmark de evaluacion con frases reservadas que contienen marcas ausentes, erratas y errores de palabras reales, pero no se han publicado resultados numericos de benchmarks en la informacion disponible. Tampoco se han publicado tablas comparativas con MMLU, HumanEval, GSM8K ni metricas equivalentes, que no aplican a un modelo de clasificacion de tokens de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Cabe en consumer GPU: si, aunque el despliegue previsto es en CPU; el modelo int8 de 37 M de parametros es muy ligero.
- Opciones de despliegue: ONNX Runtime (via la libreria `yellowmist` en Python, JavaScript o Rust). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de clasificacion de tokens.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, la propia familia incluye YellowMIST-Mend-1.0, que se mantiene para 54 de los 307 idiomas donde 1.1 rompe mas palabras correctas; la seleccion por idioma se hace automaticamente en la libreria `yellowmist`.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| YellowMIST-Mend-1.1 | ~37 M por modelo (3 modelos) | No disponible | 307 | Apache 2.0 | ONNX, PyTorch |
| YellowMIST-Mend-1.0 | No disponible | No disponible | 307 | Apache 2.0 | No disponible |
| Otros correctores multilingues | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no sirve para generacion de texto, razonamiento, codigo ni tool calling.
- Riesgo de falsas correcciones: aunque se entrena con frases limpias y se calibra para no romper mas de 0,4 palabras correctas por 1.000, el modo `auto` aplica cambios sin confirmacion del usuario.
- Cobertura desigual por idioma: 89 idiomas tienen menos de 50 frases de test y la mayoria no tuvo texto de calibracion, por lo que usan los ajustes por defecto del modelo.
- 54 idiomas siguen usando Mend 1.0 porque 1.1 rompe mas palabras correctas en ellos; es necesario conocer el idioma concreto para saber que version se aplica.
- Los modos de envio varian por idioma: 156 en `auto`, 150 en `suggest` y 1 en `off`; no todos los idiomas corrigen automaticamente.
- Dependencia de listas lexicas por idioma: la calidad de la correccion de errores de palabras reales depende de la cobertura y frecuencia de esas listas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de las listas lexicas incluidas en `wordlists/`.
- El repositorio ocupa 1,2 GB, aunque la libreria descarga solo la carpeta del idioma necesario.
- No se dispone de informacion sobre sesgos, numero de tokens de entrenamiento ni composicion del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Mend-1.1
- Version anterior: https://huggingface.co/olaverse/YellowMIST-Mend-1.0
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
