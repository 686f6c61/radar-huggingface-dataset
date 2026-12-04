# zjh3417/aivc-eval-scarf-archive-weights-r2

## Resumen

AIVC-Eval scarf-archive-weights-r2 es un repositorio de pesos y artefactos auxiliares publicado por el usuario zjh3417 bajo el paraguas del proyecto AIVC-Eval, cuyo objetivo declarado es la reproducibilidad academica de evaluaciones. No se trata de un modelo de lenguaje generativo, sino de un archivo de checkpoints asociados a la herramienta Scarf (JiekaiLab), una libreria de analisis de datos de celula unica (single-cell) en Python. El repositorio contiene un clasificador entrenado (`classifier.pt`), un modelo principal en formato PyTorch con pesos shardeados (`pytorch_model-00001-of-00002.bin` y `pytorch_model-00002-of-00002.bin`) y una serie de ficheros de priors y diccionarios de tokenizacion especificos del dominio genomico.

El contenido suma aproximadamente 6,9 GB, dominado por los dos ficheros de pesos del modelo nativo de Scarf (6,29 GB y 0,44 GB respectivamente). El resto son artefactos auxiliares: diccionarios de mapeo ENSG2token, tablas de peaks a tokens, matrices IDF y ficheros pickle con estadisticos de expresion RNA. La model card no describe arquitectura, tamano de parametros, contexto ni capacidades generativas, y se limita a indicar atribuciones y terminos de las fuentes upstream.

La relevancia de este repositorio es, por tanto, reproducibilidad cientifica en el ambito de la biologia computacional y no la evaluacion de un LLM. Cualquier uso como modelo de lenguaje, asistente o generador de codigo es inadecuado: los pesos corresponden a un modelo de Scarf para datos de expresion genica, no a un transformer de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pesos de Scarf para datos single-cell; sin descripcion en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch `.bin`, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (dominio genomico, no linguistico) |
| Licencia | `other` (terminos upstream de Scarf y del estudio citado) |
| Formato de pesos | PyTorch `.bin` (sharded), `classifier.pt`, ficheros `.pickle` y `.npz` |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna del modelo contenido en `scarf/native/weights/`. Los pesos estan divididos en dos shards PyTorch con un fichero de indice (`pytorch_model.bin.index.json`), lo que sugiere un modelo de tamano medio-grande (los 6,7 GB de pesos implican, a fp32, del orden de 1,6-1,7 mil millones de parametros, aunque esta estimacion es orientativa y no confirmada por el autor). El `config.json` incluido en el repositorio (3822 bytes) contiene la configuracion del modelo, pero su contenido no se detalla en la model card.

El repositorio incluye ademas artefactos de preprocesamiento propios de Scarf: `hm_ENSG2token_dict.pickle` (mapeo de identificadores de gen a tokens), `peak2token_dict.pickle` (mapeo de regiones genomicas a tokens), `peakToken_idf.npz` (matriz IDF sobre tokens de peaks) y `RNA_nonzero_median_10W.hg38.pickle` (estadisticos de expresion RNA sobre genoma hg38). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Analisis de datos de celula unica (single-cell) a traves del ecosistema Scarf, segun la atribucion upstream.
- Clasificacion mediante el checkpoint `classifier.pt` incluido en el repositorio.
- Tokenizacion de identificadores genicos (ENSG) y de regiones genomicas (peaks) mediante los diccionarios incluidos.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: no es un modelo de lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de evaluaciones academicas: el repositorio esta disenado explicitamente para "academic reproducibility" segun la model card, de modo que un investigador puede descargar los pesos y priors exactos y replicar los resultados de un estudio previo.
- Verificacion de integridad de artefactos cientificos: cada fichero incluye SHA-256 en la model card, lo que permite comprobar que los pesos descargados coinciden con los usados en la publicacion original.
- Analisis single-cell con Scarf: cargando los pesos en la libreria Scarf (JiekaiLab) se pueden reproducir los flujos de anotacion o clasificacion de celulas descritos en el estudio upstream.
- Trazabilidad de procedencia en pipelines bioinformaticos: los diccionarios `ENSG2token` y `peak2token` permiten reconstruir la tokenizacion exacta aplicada a los datos de entrada.
- Archivo y preservacion a largo plazo: el repositorio actua como snapshot congelado de pesos y configuracion para futuras replicas, con hashes documentados.
- Auditoria de modelos cientificos: investigadores que revisen el estudio citado pueden inspeccionar los checkpoints y la configuracion sin depender de los autores originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa, los 6,7 GB de pesos en fp32 requieren al menos 7-8 GB de VRAM solo para cargar el modelo, mas overhead de activaciones y del entorno Scarf.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) o superior (A100, H100) seria suficiente para cargar los pesos, aunque la idoneidad depende del pipeline de Scarf.
- Cabe en GPU consumer: probablemente si, en modelos con 12 GB o mas de VRAM, aunque no esta confirmado.
- Opciones de despliegue: la model card solo referencia la libreria Scarf (https://github.com/JiekaiLab/scarf). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (pesos de Scarf para single-cell) con los que establecer una comparativa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo, traduccion ni tareas de NLP.
- La model card no documenta arquitectura, parametros, contexto ni datos de entrenamiento, lo que limita cualquier evaluacion tecnica independiente.
- Licencia `other`: los terminos exactos dependen de las fuentes upstream (Scarf y el estudio DOI 10.1101/2025.04.07.647689). Es imprescindible revisarlas antes de cualquier uso, incluido el comercial.
- Riesgo de sesgo y alucinacion: no aplica en el sentido habitual de LLM, pero los pesos pueden heredar sesgos de los datos genomicos de entrenamiento (composicion de tejidos, poblaciones, plataformas de secuenciacion).
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de soporte activo.
- El contenido esta pensado para reproducibilidad academica; su uso en produccion clinica o diagnostico no esta respaldado por la documentacion disponible.
- Los ficheros `.pickle` requieren precaucion al deserializarse, ya que pueden ejecutar codigo arbitrario si su procedencia no es confiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-scarf-archive-weights-r2
- Dataset de fuentes y atribuciones: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Estudio upstream (DOI): https://doi.org/10.1101/2025.04.07.647689
- Repositorio Scarf (JiekaiLab): https://github.com/JiekaiLab/scarf
