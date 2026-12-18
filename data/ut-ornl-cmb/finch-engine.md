# ut-ornl-cmb/finch-engine

## Resumen

finch es un programa de prediccion de funcion molecular basada en la Gene Ontology (GO) a partir de secuencias de proteinas, desarrollado por ut-ornl-cmb (University of Tennessee y Oak Ridge National Laboratory) y distribuido como el paquete `finch-engine`. A diferencia de la mayoria de modelos biologicos, se presenta como una herramienta autocontenida: un unico programa que funciona en CPU o GPU sin dependencias externas, con opciones de interfaz de linea de comandos, API de Python y una interfaz grafica local en el navegador.

El proyecto ofrece dos variantes de pesos, etiquetadas como `650m` (por defecto) y `3b`, lo que sugiere arquitecturas de tipo transformer con aproximadamente 650 millones y 3.000 millones de parametros respectivamente, aunque la model card no detalla la arquitectura interna. El repositorio de Hugging Face ocupa 3,6 GB, coherente con pesos en precision reducida de un modelo de ese tamano. La prediccion devuelve terminos GO con puntuaciones entre 0 y 1 propagadas hacia arriba en la jerarquia de la Gene Ontology.

La relevancia practica de finch radica en su enfoque de despliegue: permite anotar genomas o proteomas completos en un portatil, en un nodo GPU de un cluster via SSH o en un servidor remoto, con soporte para ejecucion reanudable y en streaming sobre ficheros FASTA. El codigo se publica bajo licencia MIT. Un aviso critico del autor: los modelos estan entrenados sobre todas las anotaciones disponibles, incluidos proteinas de test de benchmarks, por lo que no deben emplearse para reportar resultados de evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (variantes etiquetadas `650m` y `3b`, compatibles con transformer de proteinas) |
| Parametros totales | no disponible (etiquetas comerciales `650m` y `3b`; no se confirma el numero exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada: secuencias de aminoacidos en formato FASTA o cadena) |
| Licencia | MIT (codigo); licencia de pesos no especificada de forma explicita en la model card, se remite a LICENSE |
| Formato de pesos | no disponible (descarga gestionada por `finch download`; repo de 3,6 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico que se deduce de la informacion disponible es que existen dos variantes de pesos (`650m` y `3b`), que el modelo toma secuencias de proteinas como entrada y que produce terminos de la Gene Ontology con puntuaciones en el rango 0-1 propagadas hacia arriba en la jerarquia GO. El autor advierte explicitamente que los modelos son de despliegue y que se entrenaron con todas las anotaciones disponibles, incluidas proteinas de test de benchmarks, lo que implica que no son adecuados para evaluacion comparativa.

Las innovaciones destacables son de ingenieria de despliegue mas que de modelado: ejecucion sin dependencias en CPU o GPU (Metal, CUDA, Vulkan), inferencia en streaming sobre FASTA y FASTA.gz, trabajos reanudables, ejecucion remota sobre SSH con gestion automatica del trabajo en cluster (por ejemplo mediante `srun`) y una interfaz grafica local en el navegador. El paquete Python expone `finch_engine.predict` y una clase `Session` para reutilizar el modelo cargado entre llamadas.

## Capacidades

- Prediccion de funcion molecular mediante terminos de la Gene Ontology a partir de secuencias de proteinas.
- Puntuaciones de confianza en el rango 0-1, propagadas hacia arriba en la jerarquia GO.
- Filtrado por numero maximo de terminos (`--top N`), umbral de puntuacion (`--min-score X`) y opcion `--no-parents` para devolver solo los terminos mas especificos.
- Procesamiento por lotes de ficheros FASTA y FASTA.gz con salida en TSV, CSV, JSON, JSONL o GAF.
- API de Python con `predict` (acepta cadena, lista, diccionario `{id: secuencia}` o ruta FASTA) y `Session` para cargas repetidas del modelo.
- Interfaz grafica local en navegador (`finch gui`).
- Ejecucion remota sobre SSH en otra maquina o en un nodo GPU de cluster, con instalacion y prueba guiadas (`finch remote add`, `finch remote setup`).
- Seleccion de dispositivo (`auto`, `gpu`, `cpu`), numero de GPUs NVIDIA y numero de hilos de CPU.
- Seleccion de variante de modelo (`650m` o `3b`).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Anotacion funcional de proteomas completos: a partir de un fichero FASTA o FASTA.gz, `finch proteins.fasta -o results.tsv` genera una tabla de terminos GO con puntuaciones, adecuada para pipelines de anotacion en genomica y metagenomica.
- Priorizacion de proteinas no caracterizadas: con `--top N` y `--min-score X` se obtienen los terminos mas probables y se filtra por confianza, lo que permite ordenar candidatos para validacion experimental.
- Integracion en pipelines bioinformaticos en Python: la funcion `predict` acepta listas o diccionarios `{id: secuencia}` y devuelve estructuras con `go_id` y `score`, integrables en flujos existentes sin levantar servidores.
- Exportacion a formatos estandar de anotacion: la salida en GAF permite incorporar las predicciones a flujos que consumen Gene Association File, y las salidas JSON/JSONL facilitan su carga en bases de datos o almacenes analiticos.
- Ejecucion en clusters HPC sin instalacion manual: `finch remote add` y `finch remote setup` permiten lanzar el trabajo en un nodo GPU mediante el planificador (por ejemplo `srun --gres=gpu:1`) mientras los datos y resultados permanecen en la maquina del usuario.
- Analisis interactivo en estaciones de trabajo: `finch gui` ofrece una interfaz local en el navegador para consultar secuencias individuales o lotes pequenos sin escribir codigo.
- Procesamiento de grandes lotes con reanudacion: las opciones de streaming y trabajos reanudables descritas en GUIDE.md permiten interrumpir y retomar anotaciones extensas sin perder progreso.
- Evaluacion rapida de secuencias concretas: `finch MKTAYIAKQRQISFVKSHFSRQLEERLGLIEVQ` devuelve los terminos GO mas probables para una proteina aislada en una sola llamada de linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte ademas que estos modelos no deben usarse para reportar resultados de benchmarks, ya que se entrenaron sobre todas las anotaciones disponibles, incluidas proteinas de test de benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio de pesos ocupa 3,6 GB, lo que da una referencia del orden de magnitud para almacenamiento; la VRAM de inferencia depende de la variante (`650m` o `3b`) y del tipo de cuantizacion, no especificados.
- GPU recomendadas: no disponible. El programa soporta aceleracion por Metal, CUDA y Vulkan, y permite seleccionar GPUs NVIDIA con `--gpus`.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; el soporte de Metal y Vulkan sugiere ejecucion en equipos de escritorio y portatiles, pero no se indican modelos concretos.
- Ejecucion en CPU: si, `--device cpu` con control de hilos mediante `--threads`.
- Opciones de despliegue: binario independiente o paquete `pip install finch-engine`; interfaz CLI, API de Python, GUI local en navegador y servidor remoto via SSH (`finch serve`, `finch remote add`, `finch remote setup`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de finch que permitan una comparacion cuantitativa con alternativas de prediccion de funcion proteica basadas en GO. La model card no cita modelos comparables ni resultados de evaluacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finch (`650m` / `3b`) | no disponible (etiquetas `650m` y `3b`) | no disponible | no disponible | MIT (codigo) | Hugging Face `ut-ornl-cmb/finch-engine`, `pip install finch-engine` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los modelos se entrenaron sobre todas las anotaciones disponibles, incluidas proteinas de test de benchmarks; el autor prohibe explicitamente usarlos para reportar resultados de benchmarks.
- Las puntuaciones GO se propagan hacia arriba en la jerarquia, por lo que terminos ancestros pueden aparecer con puntuaciones altas aunque la evidencia especifica sea debil; conviene usar `--no-parents` cuando se necesiten terminos especificos.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones por tipo de proteina, longitud de secuencia u organismo.
- No se especifica la licencia de los pesos de forma independiente a la del codigo; la model card remite a LICENSE y menciona MIT para el proyecto, pero conviene verificarlo antes de uso comercial.
- La ejecucion remota por SSH requiere acceso sin contrasena y que el comando de arranque (`finch serve`) funcione en el nodo remoto; la conexion y el trabajo en cluster terminan al cerrar finch, tras 15 minutos de inactividad o si el proceso se mata.
- No hay informacion sobre el formato de pesos, cuantizaciones soportadas ni requisitos minimos de memoria, lo que dificulta planificar el despliegue en hardware concreto.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe evidencia publica de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ut-ornl-cmb/finch-engine
- Repositorio GitHub: https://github.com/jacksonstempel/finch-engine
- Guia tecnica (GUIDE.md): https://github.com/jacksonstempel/finch-engine/blob/main/GUIDE.md
- Paquete Python: `pip install finch-engine`
