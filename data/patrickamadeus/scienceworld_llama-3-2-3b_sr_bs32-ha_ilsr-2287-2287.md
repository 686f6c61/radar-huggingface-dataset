# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Por el nombre del repositorio, el ajuste se ha realizado sobre el entorno ScienceWorld, un banco de pruebas de tareas cientificas interactivas orientado a agentes, y los sufijos "SR", "bs32", "hA" e "ILSR.2287" parecen corresponder a hiperparametros y a un identificador de ejecucion del entrenamiento (probablemente batch size 32 y algun esquema de aprendizaje por refuerzo o imitacion). No obstante, la model card no documenta ninguno de estos detalles.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.600 millones de parametros, con una ventana de contexto de 128.000 tokens segun las especificaciones oficiales de la familia Llama 3.2, y pesos en formato safetensors. El repositorio ocupa 7,2 GB y acumula 32 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada y muy especializada: se trata de un artefacto de investigacion para experimentos de agentes en entornos cientificos simulados, no de un modelo de proposito general. La ausencia de documentacion, de datos de evaluacion y de una pipeline declarada hace que deba tratarse con cautela en cualquier evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), derivado de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion posterior a 8 y 4 bits con herramientas estandar) |
| Idiomas soportados | no disponible en la model card; el modelo base esta entrenado oficialmente para ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante ajuste supervisado y optimizacion por preferencias humanas.

Sobre el proceso de ajuste fino de esta variante no hay informacion tecnica en la model card: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida ni si se emplearon tecnicas de aprendizaje por refuerzo, imitacion o decodificacion especulativa. El nombre del repositorio sugiere un entrenamiento sobre ScienceWorld con un tamano de lote de 32, pero se trata de una inferencia a partir de la nomenclatura y no de un dato documentado.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a agentes, presumiblemente especializado en tareas del entorno ScienceWorld (manipulacion de objetos, experimentos cientificos simulados), aunque sin verificacion publica.
- Capacidad de seguir instrucciones conversacionales multi-turno.
- Soporte de tool calling y function calling heredado del modelo base, no verificado tras el ajuste.
- Capacidades multilingues limitadas a las del modelo base (ocho idiomas oficiales), sin confirmacion de que se conserven tras el fine-tune.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en agentes cientificos simulados: el modelo puede emplearse como politica de un agente en ScienceWorld para ejecutar secuencias de acciones (medir, calentar, mezclar sustancias) y evaluar estrategias de planificacion en entornos controlados.
- Experimentos de aprendizaje por refuerzo con retroalimentacion: sirve como modelo de referencia para comparar variantes de ajuste (por ejemplo, distintas ejecuciones con hiperparametros diferentes) en tareas de razonamiento cientifico.
- Generacion de trayectorias sinteticas: puede producir pasos intermedios de procedimientos experimentales que luego se filtran y se usan como datos de entrenamiento para modelos mayores.
- Evaluacion de robustez de fine-tunes pequenos: al ser un modelo de 3B, permite estudiar como afecta el ajuste especializado a las capacidades generales del modelo base (olvido catastrofico) con un coste computacional bajo.
- Prototipado de asistentes de laboratorio: en un entorno de desarrollo, puede integrarse en un chatbot que guie al usuario por protocolos experimentales sencillos, siempre con supervision humana.
- Docencia e investigacion academica: util como ejemplo reproducible de pipeline de fine-tune sobre Llama 3.2 3B para cursos de aprendizaje automatico, dado su reducido tamano y su licencia permisiva con restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 7,2 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 10-12 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos, con un total practico de 6-8 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): aproximadamente 2-2,5 GB de pesos, con un total practico de 4-5 GB.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090, A10G o L4 para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits (RTX 3060 Ti, RTX 4060, RTX 3070 y superiores); en fp16 requiere al menos 12 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con accelerate; al ser safetensors estandar de Llama 3.2, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287 | 3,6 B | 128.000 (heredado del base) | Llama 3.2 Community License | Hugging Face, 32 descargas | Fine-tune especializado sin documentacion ni benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Llama 3.2 Community License | Hugging Face, ampliamente distribuido | Modelo base oficial, alineado y documentado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en codigo y matematicas |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face | Modelo pequeno con buen razonamiento, licencia muy permisiva |

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe el dataset, el procedimiento de entrenamiento ni las metricas, lo que impide evaluar su calidad de forma objetiva.
- Riesgo alto de sobreajuste al entorno ScienceWorld: es probable que el rendimiento fuera de ese dominio sea inferior al del modelo base, aunque no hay datos que lo confirmen.
- Riesgo de alucinacion y de degeneracion en conversaciones generales, especialmente si el ajuste fue agresivo o con pocos datos.
- Sesgos heredados del modelo base Llama 3.2, incluidos sesgos de idioma (predominio del ingles) y de representacion social; no se han documentado mitigaciones adicionales.
- Idiomas: la model card no declara idiomas soportados; el ajuste puede haber degradado el multilingueismo del modelo base.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama" y de nombrar el modelo derivado con el prefijo "Llama"), pero debe revisarse antes de cualquier despliegue en produccion.
- No apto para produccion sin evaluacion previa: no hay pipeline declarada, ni demos, ni resultados de benchmarks, ni garantias de mantenimiento por parte del autor.
- El identificador del repositorio incluye un timestamp futuro (2026-12-03) en los metadatos de creacion, lo que sugiere posibles inconsistencias en la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno de referencia): https://github.com/allenai/scienceworld
