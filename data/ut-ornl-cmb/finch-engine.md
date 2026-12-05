# ut-ornl-cmb/finch-engine

## Resumen

finch es un motor de inferencia y un conjunto de pesos para la prediccion de funciones moleculares (terminos GO, Gene Ontology) a partir de secuencias de proteinas. Lo desarrolla el grupo ut-ornl-cmb, una colaboracion entre la Universidad de Tennessee y el Oak Ridge National Laboratory, y se distribuye como paquete de Python (`finch-engine`) con binarios autonomos para Linux y Windows. El modelo resuelve el problema de anotacion funcional de proteinas: dada una secuencia de aminoacidos, devuelve los terminos GO mas probables con una puntuacion entre 0 y 1 propagada hacia arriba en la ontologia.

La relevancia practica del proyecto esta en su empaquetado: un unico programa, sin dependencias de frameworks de deep learning, que funciona en CPU o GPU y expone una CLI, una API de Python y una interfaz grafica en el navegador. Se ofrecen dos tamanos de pesos, 650M (aproximadamente 0,7 GB, el valor por defecto) y 3B (mas preciso, unas 4 veces mas lento). El repositorio de Hugging Face ocupa 3,6 GB, coherente con la distribucion de ambos conjuntos de pesos.

La model card advierte explicitamente de que se trata de modelos de despliegue entrenados con todas las anotaciones disponibles, incluidos proteinas de test de benchmarks, por lo que no deben usarse para reportar resultados de evaluacion. La licencia del codigo es MIT; los pesos se distribuyen por separado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de proteinas; la model card no detalla la arquitectura) |
| Parametros totales | 650M (modelo por defecto) y 3B (modelo grande) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada: secuencias de proteinas) |
| Licencia | MIT (codigo); pesos distribuidos aparte en Hugging Face |
| Formato de pesos | safetensors (`finch-650m.safetensors`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de red, numero de capas, mecanismo de atencion ni tokenizacion de secuencias). Se sabe que existen dos variantes de parametros, 650M y 3B, y que la salida es un conjunto de terminos GO con puntuaciones en el rango 0-1 que se propagan hacia arriba en la ontologia, de modo que un termino puntua al menos tanto como sus descendientes mas especificos. Esta propagacion es una decision de diseno relevante: garantiza consistencia jerarquica en las predicciones.

Respecto al entrenamiento, la unica informacion disponible es que los modelos se entrenaron con todas las anotaciones disponibles, incluidas proteinas que forman parte de los conjuntos de test de benchmarks. No se detalla el numero de secuencias de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco probables en este dominio). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de funciones moleculares: asigna terminos GO con puntuacion 0-1 a una secuencia de proteinas.
- Propagacion ontologica: las puntuaciones se propagan hacia arriba en la jerarquia GO; la opcion `--no-parents` permite quedarse solo con los terminos mas especificos.
- Procesamiento por lotes: acepta una secuencia, una lista, un diccionario `{id: secuencia}` o una ruta a un FASTA, y devuelve un resultado por proteina en orden.
- Multiples formatos de salida: TSV, CSV, JSON y JSONL, tanto a fichero (`-o`) como a la salida estandar (`--format`).
- Control de resultados: `--top N` limita el numero de terminos por proteina y `--min-score X` fija la puntuacion minima.
- Ejecucion en CPU o GPU: seleccion automatica de dispositivo (`--device auto`), seleccion de GPUs NVIDIA (`--gpus`) y numero de hilos de CPU (`--threads`).
- Interfaz grafica local en el navegador (`finch gui`), util para uso interactivo sin escribir codigo.
- Herramientas de diagnostico: `finch test` compara el equipo contra puntuaciones de referencia, `finch bench` mide velocidad y `finch info` muestra la configuracion detectada.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; el modelo esta especializado exclusivamente en anotacion funcional de proteinas.

## Casos de uso

- Anotacion funcional a gran escala de genomas recien secuenciados: pasar un FASTA con miles de proteinas por `finch proteins.fasta -o results.tsv` y obtener una tabla de terminos GO lista para curar o cargar en una base de datos.
- Priorizacion en pipelines de metagenomica: anotar proteinas de muestras ambientales para identificar funciones metabolicas sobrerrepresentadas antes de un analisis manual costoso.
- Enriquecimiento de bases de datos internas: integrar `finch_engine.predict` en un script de Python que recorra un catalogo de proteinas y complete anotaciones ausentes con terminos GO y sus puntuaciones.
- Analisis interactivo por biologos sin perfil de programacion: usar `finch gui` en local para pegar una secuencia y revisar sus terminos principales sin instalar un entorno de deep learning.
- Filtrado previo a la validacion experimental: seleccionar candidatos con alta puntuacion en terminos GO de interes (por ejemplo, familias enzimaticas) antes de ensayos de laboratorio, usando `--min-score` para fijar el umbral.
- Despliegue en entornos con hardware heterogeneo: el mismo binario funciona en un portatil (unos pocos proteinas por segundo en CPU) y en un servidor con H100 (unas 650 proteinas/s con el modelo 650M), lo que simplifica la infraestructura.
- Clasificacion rapida en pipelines de control de calidad: ejecutar `finch test` y `finch bench` en cada nodo de un cluster para verificar que la instalacion produce puntuaciones de referencia y velocidad esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de velocidad: aproximadamente 650 proteinas por segundo con el modelo 650M en una NVIDIA H100 y unos pocos proteinas por segundo en la CPU de un portatil; el modelo 3B es aproximadamente 4 veces mas lento que el 650M. El autor advierte explicitamente de que estos modelos no deben usarse para reportar resultados de benchmarks, ya que se entrenaron con todas las anotaciones disponibles, incluidos proteinas de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, los pesos del modelo 650M ocupan 0,7 GB en safetensors y el repositorio completo 3,6 GB (ambos modelos); el modelo 3B requiere bastante mas memoria.
- GPU recomendadas: NVIDIA H100 para maximo rendimiento (unas 650 proteinas/s con el modelo 650M). La CLI admite cualquier GPU NVIDIA (`--gpus`) y, en modo `auto`, recurre a otra GPU si no hay NVIDIA, y si no a la CPU.
- GPU de consumo: no se documenta compatibilidad concreta con RTX 4090 u otras tarjetas de consumo; por el tamano de los pesos del modelo 650M es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: binario autonomo (`finch` en Linux, `finch.exe` en Windows), paquete de Python (`pip install finch-engine`) y API de Python (`finch_engine.predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unos 650 proteinas/s con el modelo 650M en H100; unos pocos proteinas/s en CPU de portatil; el modelo 3B es aproximadamente 4 veces mas lento.
- Almacenamiento: los pesos se guardan en `~/.local/share/finch` (Linux) o `%LOCALAPPDATA%\finch` (Windows); la variable `FINCH_HOME` permite cambiar la ubicacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni referencias a modelos comparables de prediccion de funciones de proteinas, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Los pesos se entrenaron con todas las anotaciones disponibles, incluidas proteinas de test de benchmarks: no deben usarse para reportar resultados de evaluacion, tal como advierte el autor.
- No hay informacion sobre sesgos del modelo, tasas de alucinacion ni calibracion de las puntuaciones; las puntuaciones 0-1 no deben interpretarse como probabilidades calibradas sin validacion propia.
- La cobertura de la ontologia GO y el comportamiento con proteinas muy alejadas de la distribucion de entrenamiento (por ejemplo, proteinas de diseno o de organismos poco anotados) no estan documentados.
- La licencia del codigo es MIT, pero los pesos se distribuyen por separado en Hugging Face y la model card no detalla condiciones adicionales para uso comercial de los pesos; conviene revisar el repositorio antes de un despliegue en produccion.
- El modelo 3B es aproximadamente 4 veces mas lento que el 650M; en entornos con grandes volumenes de secuencias el coste computacional puede ser determinante.
- Solo se soportan Linux y Windows de 64 bits; no se menciona soporte para macOS ni otras plataformas.
- La documentacion no cubre la arquitectura interna ni el proceso de entrenamiento, lo que dificulta evaluar su comportamiento fuera del dominio de uso previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ut-ornl-cmb/finch-engine
