# yggdrasil75/HEURDU

## Resumen

HEURDU es un modelo publicado por el usuario yggdrasil75 en Hugging Face, etiquetado con el pipeline `image-feature-extraction` y orientado a la deteccion heuristica de imagenes duplicadas o casi duplicadas. A diferencia de los modelos de vision de proposito general, su objetivo es concreto: identificar pares de imagenes que representan practicamente la misma escena pero difieren por compresion JPEG agresiva, recortes de un pixel, miniaturas o variaciones minimas de expresion, casos en los que un comparador byte a byte falla por exceso de sensibilidad y un hash perceptual (pHash) falla por exceso de tolerancia.

El modelo se distribuye como un repositorio de aproximadamente 0,1 GB bajo licencia Apache 2.0, lo que sugiere un conjunto de pesos ligero o una implementacion compacta, aunque la model card no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto. La documentacion disponible es escasa y funcional: describe el problema, el enfoque heuristico y remite al proyecto `customimagemanager` del autor como unica via de uso documentada.

Su relevancia es acotada pero practica: encaja en tareas de deduplicacion de bibliotecas de imagenes, limpieza de miniaturas antiguas y deteccion de variantes de una misma fotografia, un nicho donde las soluciones genericas suelen requerir umbrales manuales. No obstante, al no publicarse benchmarks, arquitectura ni datos de entrenamiento cuantificados, cualquier evaluacion debe hacerse mediante pruebas propias sobre el corpus de interes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como "duplicate heuristic mapper") |
| Parametros totales | no disponible (repo de 0,1 GB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo. Se describe como un "duplicate heuristic mapper" cuyo proposito es acelerar la deteccion de imagenes similares y determinar si son la misma, senalando las diferencias menores en lugar de contar bytes distintos. El autor menciona variantes de tamano ("medium" como la opcion recomendada para la mayoria de usuarios, y "xxl" como la unica que la supera de forma notable), lo que sugiere una familia de configuraciones de distinta capacidad, aunque no se detallan parametros ni capas.

Respecto al entrenamiento, los datos proceden de "fotos de uso publico aleatorias de internet", sin cifras de tokens, numero de imagenes ni composicion del dataset. El autor indica que el modelo se entreno mayoritariamente con imagenes de la vida real y que una version futura ampliara el conjunto de datos para incluir anime y otros dominios. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con una tarea de extraccion de caracteristicas y comparacion, no de generacion. Tampoco se describen innovaciones tecnicas como atencion lineal o decodificacion especulativa.

## Capacidades

- Extraccion de caracteristicas de imagen para comparacion de similitud entre pares.
- Deteccion de imagenes casi identicas pese a recompresion JPEG agresiva.
- Identificacion de recortes de uno o pocos pixeles que un comparador exacto no detectaria.
- Discriminacion de variaciones minimas de escena, como dos fotos de una persona tomadas con medio segundo de diferencia y una sonrisa ligeramente distinta.
- Deteccion de miniaturas derivadas de originales, util para limpiar gestores de medios antiguos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni procesamiento de texto.
- No se documenta vision generativa, audio ni modo de razonamiento explicito.

## Casos de uso

- Deduplicacion de bibliotecas fotograficas personales: el modelo compara pares de imagenes y senala diferencias menores, de modo que se pueden agrupar variantes de una misma foto sin depender de umbrales manuales de pHash.
- Limpieza de miniaturas en gestores de medios heredados: permite localizar miniaturas recomprimidas que corresponden a un original ya presente y eliminarlas de forma automatizada, tal como propone el autor.
- Deteccion de recortes casi identicos en catalogos de producto: identifica la misma imagen subida con un recorte de un pixel o con distinta compresion, evitando duplicados en el catalogo.
- Curacion de datasets de vision: agrupa imagenes casi duplicadas antes del entrenamiento para reducir fuga de datos entre particiones de train y test.
- Moderacion y control de contenido duplicado: detecta republicaciones de una misma imagen con recompresion para evitar spam visual en plataformas.
- Seleccion de la mejor toma en rafagas fotograficas: distingue fotogramas consecutivos de una rafaga con cambios minimos de expresion, donde un enfoque algoritmico los marcaria como demasiado similares.
- Integracion en pipelines de gestion documental: comparacion de imagenes escaneadas o capturas de pantalla con ligeras variaciones de recorte y compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos visuales de deteccion (entre ellos una imagen de una nebulosa que, segun el autor, no estaba en los datos de entrenamiento), pero no ofrece metricas cuantitativas de precision, recall ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,1 GB) sugiere que la inferencia en CPU es viable, pero no se confirma.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: probablemente si, dado el tamano reducido del repositorio, aunque no esta documentado.
- Opciones de despliegue: la model card indica que el modelo solo es usable a traves del proyecto `customimagemanager` del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEURDU | Deteccion heuristica de imagenes casi duplicadas | no disponible | no disponible | Apache 2.0 | Hugging Face, uso via repositorio del autor |
| pHash / dHash (algoritmos) | Hashing perceptual | no aplica | no aplica | Dominio publico / multiples | Amplia, implementaciones en multiples lenguajes |
| CLIP (variantes) | Extraccion de caracteristicas de imagen | ~150 M en adelante segun variante | no aplica (texto-imagen) | MIT en variantes abiertas | Hugging Face, ampliamente integrado |
| DINOv2 | Extraccion de caracteristicas visuales | ~22 M a 1,1 B segun variante | no aplica | Apache 2.0 en variantes abiertas | Hugging Face |

La comparacion es orientativa: HEURDU no es un modelo de proposito general, sino una herramienta especializada en un caso concreto. Frente a pHash, su propuesta es tolerar recompresion y recortes sin perder sensibilidad ante cambios minimos de escena; frente a CLIP o DINOv2, no se dispone de datos que permitan comparar calidad de representacion.

## Limitaciones y advertencias

- El autor reconoce que "no es un modelo al 100%" y que requiere verificacion adicional en algunos casos.
- Entrenado mayoritariamente con fotos reales; el propio autor advierte que el anime y otros dominios quedan fuera de la cobertura actual.
- Datos de entrenamiento escasamente documentados ("fotos de uso publico aleatorias de internet"), sin cifras ni procedencia detallada, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de falsos positivos y falsos negativos en dominios no representados en el entrenamiento.
- La unica via de uso documentada es el repositorio `customimagemanager`; no se publican instrucciones de carga directa de pesos, formato ni API.
- Licencia Apache 2.0 permite uso comercial, pero al no documentarse la procedencia exacta de los datos de entrenamiento conviene revisar implicaciones antes de un despliegue en produccion.
- No se documentan idiomas ni capacidades de texto, por lo que no debe emplearse fuera de la tarea de comparacion de imagenes.
- No se han publicado benchmarks que respalden el rendimiento frente a alternativas establecidas.

## Enlaces

- Hugging Face: https://huggingface.co/yggdrasil75/HEURDU
- Repositorio del autor (unica via de uso documentada): https://github.com/yggdrasil75/customimagemanager
