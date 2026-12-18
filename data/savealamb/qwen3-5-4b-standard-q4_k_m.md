# savealamb/Qwen3.5-4B-Standard-Q4_K_M

## Resumen

Qwen3.5-4B-Standard-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo Qwen/Qwen3.5-4B, publicada por el usuario savealamb. Se trata de una conversion independiente del modelo base en su variante solo texto: se ha omitido el codificador de vision y se ha mantenido la capa auxiliar de prediccion multi-token que incorpora el modelo original. El resultado es un unico archivo GGUF de 2,82 GB (repositorio de 2,8 GB) con tokenizador y plantilla de chat embebidos, listo para ejecutarse con llama.cpp o aplicaciones compatibles.

El modelo base tiene 4.326.350.848 parametros (aproximadamente 4,3 mil millones) y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen 3.5 en hardware modesto, incluido CPU, con un peso de menos de 3 GB. Es una opcion practica para entornos sin GPU dedicada o para despliegues en el borde. La informacion publicada por el autor es escasa: no hay datos de contexto maximo, idiomas ni benchmarks completos, solo una evaluacion parcial en ARC-Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun el modelo base; detalles no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el autor recomienda arrancar con 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 2,82 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se sabe que Qwen/Qwen3.5-4B es un modelo de generacion de texto de la familia Qwen 3.5, que esta conversion conserva la capa auxiliar de prediccion multi-token (multi-token prediction) presente en el original, y que el codificador de vision fue eliminado para producir una variante solo texto. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO.

El proceso de conversion consistio en llevar el modelo de lenguaje a F16 y cuantizarlo posteriormente a Q4_K_M. El autor verifico que la limpieza de metadatos preservo los 393 tensores, el tokenizador y la plantilla de chat byte a byte, y cargo el archivo final con validacion de tensores en llama.cpp build 12870 sobre CPU Linux. No se realizo entrenamiento adicional ni edicion de comportamiento: es una cuantizacion pura del modelo base. La prediccion multi-token depende del runtime que se utilice.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno, con plantilla de chat embebida.
- Razonamiento aritmetico basico y respuesta a preguntas de conocimiento general (verificado por el autor en dos pruebas cortas: una comprobacion aritmetica y una de capitales).
- Modo de razonamiento controlable: la model card muestra el flag `--reasoning off` en llama.cpp, lo que implica soporte de etiquetas think gestionadas por el runtime.
- Capacidad de prediccion multi-token auxiliar, sujeta a que el runtime la soporte.
- Soporte de mensajes de sistema en la plantilla de chat (verificado con y sin system message).
- Capacidades de codigo, matematicas avanzadas, tool calling, agentes y multilingues: no documentadas en la informacion disponible.
- Vision: no incluida (el codificador de vision fue omitido en esta conversion).

## Casos de uso

- Asistente conversacional local en CPU: con 2,82 GB de pesos, el modelo cabe en memoria RAM de portatiles y estaciones sin GPU; se puede servir con llama.cpp y la plantilla de chat embebida para atender consultas generales.
- Clasificacion y respuesta a preguntas de opcion multiple: el autor verifico 92/100 en las primeras 100 preguntas de ARC-Challenge con respuestas restringidas a una letra, lo que lo hace util para tareas de evaluacion o filtrado con formato cerrado.
- Prototipado rapido de aplicaciones de texto: al ser un archivo GGUF unico con tokenizador incluido, se integra en demos y pruebas de concepto sin descargar pesos separados.
- Despliegue en el borde o en dispositivos con recursos limitados: el peso reducido y la ejecucion en CPU permiten ejecutarlo en entornos sin acelerador, aunque el autor no ha medido velocidad ni consumo en movil.
- Generacion de texto con control de razonamiento: el flag de razonamiento permite desactivar las etiquetas think para respuestas directas y activarlas para tareas que requieran pasos intermedios.
- Base para cuantizaciones adicionales o ajustes: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para derivados o para comparar el efecto de la cuantizacion frente al modelo base en F16.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de Q4_K_M frente al original en tareas concretas, dado que el autor documenta el proceso de conversion y el hash SHA-256 del archivo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ARC-Challenge (primeras 100 preguntas, test split) | 92/100 | llama.cpp en CPU, razonamiento desactivado, respuestas restringidas a una letra |

El autor advierte que esta medida corresponde a una tarea estrecha y que la cuantizacion puede alterar las respuestas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Tampoco hay mediciones de velocidad ni de consumo en movil.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,82 GB para los pesos en Q4_K_M, mas memoria adicional para el runtime y la cache KV; el autor recomienda reservar memoria extra y arrancar con 2.048 tokens de contexto.
- GPU recomendadas: no disponible; el autor solo documenta ejecucion en CPU Linux con llama.cpp build 12870.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano, el modelo cabe en GPUs de consumo con al menos 4 GB de memoria, pero no hay pruebas publicadas.
- Opciones de despliegue: llama.cpp (build 12870 o posterior) y aplicaciones compatibles con GGUF; el autor menciona que el soporte de prediccion multi-token depende del runtime. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no ha medido velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Standard-Q4_K_M | 4,3 mil millones | no disponible | 92/100 en ARC-Challenge (100 preguntas) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,3 mil millones | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Otras cuantizaciones Q4_K_M de Qwen3.5-4B | 4,3 mil millones | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede modificar las respuestas respecto al modelo base en F16; el autor lo advierte explicitamente.
- La evaluacion publicada es muy limitada (100 preguntas de ARC-Challenge) y no permite extrapolar rendimiento general.
- No hay datos sobre sesgos, idiomas soportados ni calidad multilingue.
- No se ha documentado la longitud de contexto maxima del modelo base; el autor solo recomienda empezar con 2.048 tokens.
- El codificador de vision fue eliminado: esta variante no procesa imagenes.
- El soporte de prediccion multi-token depende del runtime; en runtimes que no lo implementen, esa capacidad no estara activa.
- No hay mediciones de velocidad, latencia ni consumo en dispositivos moviles.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de atribucion del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (18 de diciembre de 2026), por lo que no hay validacion comunitaria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/savealamb/Qwen3.5-4B-Standard-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp: https://github.com/ggml-org/llama.cpp
