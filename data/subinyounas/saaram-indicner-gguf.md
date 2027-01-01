# subinyounas/saaram-indicner-gguf

## Resumen

`subinyounas/saaram-indicner-gguf` es una conversion a formato GGUF del modelo IndicNER de AI4Bharat, un clasificador de secuencias (token classification) entrenado para reconocimiento de entidades nombradas (NER) en once idiomas indios: asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, punyabí, tamil y telugu. La conversion la firma el usuario `subinyounas` y forma parte de Saaram, una aplicacion de escritorio que explica documentos legales y oculta datos personales ejecutandose de forma local en el equipo del usuario.

El modelo base es un transformer tipo BERT con 166.765.824 parametros. Esta version GGUF almacena las tablas grandes en 8 bits para reducir el peso del archivo a unos 180 MB. La capa final que traduce la salida de BERT a etiquetas de entidad no forma parte del grafo estandar de llama.cpp: reside en los metadatos bajo el prefijo `saaram.finder.*`, junto con el vocabulario y la lista de etiquetas, por lo que las herramientas GGUF genericas no extraeran entidades sin codigo adicional que aplique esa tabla.

Su relevancia practica es acotada pero concreta: permite ejecutar NER multilingue indio en CPU o GPU de forma local, sin conexion y con licencia MIT, lo que encaja en escenarios de privacidad de datos como el que plantea la aplicacion Saaram. La ficha recoge unicamente los datos aportados por la model card y los metadatos del repositorio; no se han publicado mediciones propias ni benchmarks en esta informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (clasificacion de tokens) |
| Parametros totales | 166.765.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tablas grandes almacenadas en 8 bits (q8); un unico archivo GGUF |
| Idiomas soportados | as, bn, gu, hi, kn, ml, mr, or, pa, ta, te |
| Licencia | MIT |
| Formato de pesos | GGUF (`saaram-indicner-q8.gguf`, 179.662.304 bytes, SHA-256 `0b2a7d477a0d48679640a61458616a4da717d8ae8d6eb5626d3a9b205c4e0a68`) |

Datos adicionales del repositorio: tamano del repo 0,2 GB, pipeline `token-classification`, `base_model: ai4bharat/IndicNER` (revision `b56cb5e9bdf37cb0d653e658b3d4dbe563bebf34`), 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un modelo entrenado desde cero. El autor indica explicitamente que "no se ha entrenado ni ajustado nada aqui": el modelo y el trabajo original corresponden a AI4Bharat, y esta version es una conversion de `ai4bharat/IndicNER` a GGUF con las tablas grandes almacenadas en 8 bits. La arquitectura subyacente es un BERT dispuesto en el layout habitual de llama.cpp; la capa final que mapea la representacion de BERT a las etiquetas de entidad se guarda en los metadatos bajo `saaram.finder.*`, junto con el vocabulario y las etiquetas, y llama.cpp no la conoce por defecto.

El modelo base IndicNER se asocia en la model card con el articulo Naamapadam (arXiv:2212.10168), que describe un corpus anotado de entidades nombradas a gran escala para idiomas indios. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO; un modelo de este tipo (clasificacion de tokens) no suele emplear esas tecnicas, pero no hay confirmacion en los datos aportados.

## Capacidades

- Reconocimiento de entidades nombradas: deteccion de nombres de personas, organizaciones y lugares, segun la descripcion de su uso en la aplicacion Saaram.
- Clasificacion de tokens en once idiomas indios: asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, punyabí, tamil y telugu.
- Ejecucion local: el archivo GGUF de 179.662.304 bytes permite inferencia en el propio equipo del usuario sin conexion.
- Tratamiento de texto legal: la aplicacion que lo integra lo emplea para explicar documentos legales y ocultar datos personales.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; no disponible en la informacion proporcionada.

## Casos de uso

- Anonimizacion de documentos legales en local: el modelo marca nombres de personas, organizaciones y lugares en textos legales en varios idiomas indios; al ejecutarse desde un GGUF de ~180 MB en el equipo del usuario, evita enviar documentos confidenciales a terceros. La propia model card advierte que no debe usarse como unico mecanismo de supresion de datos personales.
- Preprocesamiento de texto para pipelines de analisis documental: etiquetar entidades en expedientes, contratos o resoluciones antes de indexarlos o resumirlos, con el fin de construir indices por entidad o enlazar referencias a personas y organismos.
- Enmascarado previo a reenvio a modelos generativos: sustituir por marcadores las entidades detectadas en un texto en hindi, tamil o maratí antes de pasarlo a un modelo mayor alojado en la nube, reduciendo la exposicion de informacion sensible.
- Extraccion de entidades para busqueda y catalogacion: en una biblioteca o archivo con documentos en varios idiomas indios, generar metadatos de personas y organizaciones para permitir consultas por entidad.
- Construccion de conjuntos de datos anotados: usar las predicciones como preetiquetado en un flujo de anotacion humana para el corpus Naamapadam o para dominios propios, revisando manualmente las etiquetas.
- Control de calidad en procesos de redaccion: detectar menciones a organizaciones y localidades en textos institucionales para comprobar nombres oficiales o detectar referencias a lugares fuera de una lista autorizada.
- Escritorio sin conectividad: despliegue en aplicaciones de escritorio tipo Saaram donde el requisito es que los datos no salgan del ordenador, aprovechando el formato GGUF y el tamano reducido del archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall o F1 para IndicNER ni para esta version cuantizada, y tampoco se aportan comparaciones con otros modelos. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El archivo pesa 179.662.304 bytes (~171 MiB); con el overhead de llama.cpp cabe holgadamente en cualquier GPU de consumo y en CPUs convencionales.
- GPU recomendadas: cualquiera con suficiente RAM/VRAM para cargar un modelo de ~172 MB; no se requieren A100, H100 ni RTX 4090. No se especifican modelos concretos en la informacion.
- Cabida en GPU de consumo: si, en cualquier GPU de consumo moderna dada la huella de memoria del archivo; no se indican cifras exactas de memoria pico.
- Opciones de despliegue: llama.cpp (layout BERT habitual) con codigo que aplique la capa final guardada en `saaram.finder.*`; vLLM, Ollama o TGI no estan documentados y, segun la model card, los programas GGUF genericos no resolveran las entidades sin implementar esa tabla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subinyounas/saaram-indicner-gguf | 166.765.824 | no disponible | NER (token classification), 11 idiomas indios | MIT | GGUF, requiere logica para `saaram.finder.*` |
| ai4bharat/IndicNER | 166.765.824 | no disponible | NER (token classification), 11 idiomas indios | MIT | Hugging Face, version original en framework estandar |
| Otros modelos NER para idiomas indios | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa directa y recomendada por el propio autor es `ai4bharat/IndicNER`, sin cuantizar y compatible con las librerias habituales; la version GGUF solo aporta valor cuando se requiere un archivo unico para despliegue local con llama.cpp y codigo propio. No se dispone de datos de terceros para comparar rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor de la conversion: es una cuantizacion de IndicNER, y no se han aportado evaluaciones de la perdida de calidad introducida por el almacenamiento en 8 bits.
- La model card advierte de que el modelo "falla nombres" (misses names), y de forma mas acusada en malabar legal que en texto cotidiano.
- No debe utilizarse como unico mecanismo para eliminar datos personales: el propio autor lo desaconseja explicitamente.
- Los programas GGUF genericos de llama.cpp no conocen la capa final de proyeccion a etiquetas; sin codigo que aplique la tabla de `saaram.finder.*` no se obtienen entidades.
- La salida es clasificacion por token, no generacion de texto: no cubre razonamiento, resumen, traduccion ni respuesta a preguntas.
- El ambito linguistico se limita a once idiomas indios; no se documenta comportamiento en castellano u otras lenguas.
- Riesgo de sesgos en las etiquetas: no se han publicado analisis de sesgo ni evaluaciones por dominio distintos del corpus de referencia.
- Riesgo de alucinacion en sentido estricto bajo, pero si hay riesgo de falsos positivos y falsos negativos en la deteccion de entidades, sin metricas publicadas que lo cuantifiquen.
- Licencia MIT, que permite uso comercial y modificacion con atribucion; conviene conservar el archivo `LICENSE` y citar el articulo de Naamapadam segun pide la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado en la misma fecha que su actualizacion; no hay historial de uso ni mantenimiento demostrable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/subinyounas/saaram-indicner-gguf
- Modelo base: https://huggingface.co/ai4bharat/IndicNER
- Organizacion AI4Bharat: https://ai4bharat.org
- Articulo Naamapadam (arXiv:2212.10168): https://arxiv.org/abs/2212.10168 y DOI https://doi.org/10.48550/ARXIV.2212.10168
