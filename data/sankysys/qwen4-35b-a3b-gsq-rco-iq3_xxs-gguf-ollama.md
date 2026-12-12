# sankysys/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama

## Resumen
Este repositorio es un reempaquetado en un unico archivo GGUF del modelo Qwen4-35B-A3B, en su cuantizacion GSQ-RCO IQ3_XXS, pensado para poder cargarse directamente en Ollama. El autor, sankysys, no recuantiza nada: toma la publicacion original de ISTA-DASLab (dividida en dos shards: pesos y tabla de embeddings n-gram) y fusiona ambos en un solo fichero, eliminando las claves de metadatos `split.*`, ya que Ollama no puede cargar GGUF partidos. El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE de Qwen con licencia Apache-2.0.

La relevancia practica es doble. Por un lado, acerca un modelo MoE de gran tamano (56.376.690.560 parametros totales segun safetensors) a equipos de consumo: el autor reporta inferencia al 100 % en GPU con 14,4 GB de VRAM a 8k de contexto y 20,9 GB a 256k en una RTX 2080 Ti de 22 GB, gracias a que la tabla n-gram no se descarga en la GPU. Por otro, mantiene el soporte de etiquetas think y tool calling mediante el renderer y parser nativos `qwen4` incorporados en Ollama 0.40.21 o superior.

El repositorio tiene 4766 descargas y un tamano de 37,3 GB. No incluye resultados de benchmarks propios: el autor remite a la model card de ISTA-DASLab para las cifras de calidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun tags del repositorio; detalles de capas no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B del nombre sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | hasta 262.144 tokens segun el ejemplo de `num_ctx` del autor; valor maximo nativo no disponible |
| Tipos de cuantizacion | IQ3_XXS para los pesos (GSQ-RCO) y Q8_0 para la tabla n-gram (`per_layer_token_embd.weight`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en un unico archivo (37,3 GB), compatible con Ollama |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), segun la etiqueta `moe` del repositorio y la convencion de nombres de Qwen. La informacion disponible no detalla el numero de capas, el numero de expertos, la dimension oculta ni la composicion del dataset de entrenamiento, ni si hubo fases de RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento.

La innovacion tecnica documentada en este repositorio no esta en el entrenamiento, sino en la cuantizacion y el empaquetado. ISTA-DASLab aplica una cuantizacion GSQ-RCO a IQ3_XXS, con una tabla de embeddings n-gram separada en Q8_0 que llama.cpp carga como segundo shard. Sankysys fusiona ambos ficheros byte a byte con el paquete `gguf` de llama.cpp (script `merge_gguf.py`), conservando los tensores intactos y descartando unicamente las claves `split.*`. El resultado es un GGUF monolito que Ollama puede cargar, con el SHA256 `58fbfc53de4fa6ac56664a47d534becf6f16a4db1045199f62d6372f8bf410e9`.

## Capacidades
- Generacion de texto conversacional multi-turno, con pipeline `text-generation`.
- Modo thinking con niveles de razonamiento (`think` levels) mediante el renderer y parser `qwen4` de Ollama 0.40.21 o superior.
- Tool calling y function calling a traves del mismo renderer nativo; requiere crear un modelo local con el `Modelfile` del repositorio, ya que la plantilla de chat generada por Hugging Face para pulls `hf.co/...` es simplificada.
- Contexto largo: el autor documenta funcionamiento a 256k tokens con `PARAMETER num_ctx 262144`.
- Muestreo recomendado por Qwen: en modo thinking, temperature 1.0, top_p 0.95 y top_k 20; en modo no thinking, temperature 0.7, top_p 0.8 y presence_penalty 1.5.
- Capacidades multilingues, de codigo o de vision: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local con contexto largo: con 256k tokens de ventana y 20,9 GB de VRAM en una GPU de 22 GB, permite mantener historiales extensos o documentos completos en memoria sin recurrir a la nube.
- Agentes con tool calling en estaciones de trabajo: el renderer `qwen4` de Ollama habilita function calling, lo que permite conectar el modelo a APIs internas, bases de datos o sistemas de ficheros en flujos multi-paso.
- Razonamiento asistido con modo thinking: util para tareas de analisis, planificacion o depuracion donde conviene exponer la cadena de razonamiento con niveles de esfuerzo configurables.
- Procesamiento de documentos largos en local: resumen, extraccion y preguntas sobre contratos, informes o codigo fuente que superan la ventana de modelos densos pequenos.
- Prototipado y evaluacion de modelos MoE sin infraestructura de datacenter: al caber en una RTX 2080 Ti de 22 GB, sirve para validar comportamiento antes de desplegar la version completa.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con Ollama en hardware propio y licencia Apache-2.0, encaja en escenarios donde los datos no pueden salir de la organizacion.
- Generacion de codigo y chat tecnico interactivo: con ~71 tok/s en contexto corto y ~1490 tok/s de procesamiento de prompt, la latencia es aceptable para autocompletado y revision en editor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card de ISTA-DASLab para las cifras de calidad de la cuantizacion.

Rendimiento medido por el autor en una RTX 2080 Ti de 22 GB con Ollama 0.40.21:

| Metrica | Valor |
|---|---|
| VRAM a 8k de contexto | 14,4 GB (100 % GPU) |
| VRAM a 256k de contexto | 20,9 GB (100 % GPU) |
| Generacion en contexto corto | ~71 tok/s |
| Generacion con prompt de 49k tokens | ~58-69 tok/s |
| Procesamiento de prompt | ~1490 tok/s |

## Requisitos de hardware
- VRAM estimada: 14,4 GB a 8k de contexto y 20,9 GB a 256k, segun medicion del autor; la tabla n-gram no se descarga en la GPU, por lo que el consumo es muy inferior a los 37,3 GB del fichero.
- GPU recomendadas: el autor valida una RTX 2080 Ti de 22 GB; por capacidad de VRAM son adecuadas tambien RTX 3090, RTX 4090, A100 y H100, aunque no hay mediciones publicadas en la informacion disponible para estas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 22 GB para contexto largo; con 8k de contexto bastan unos 15 GB.
- Opciones de despliegue: Ollama 0.40.21 o superior es el destino documentado; al ser GGUF, llama.cpp es compatible de forma implicita. vLLM y TGI no estan documentados para este fichero.
- Latencia y throughput: ~71 tok/s de generacion en contexto corto, ~58-69 tok/s con prompt de 49k y ~1490 tok/s de procesamiento de prompt en la RTX 2080 Ti citada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sankysys/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama | 56,4B totales (MoE) | hasta 262k documentado | GGUF unico | Apache-2.0 | Repack para Ollama, sin benchmarks propios |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales (MoE) | no disponible | GGUF en dos shards | Apache-2.0 | Origen de la cuantizacion; no carga en Ollama |
| Qwen/Qwen4-35B-A3B | 56,4B totales (MoE) | no disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar; requiere mucho mas hardware |

## Limitaciones y advertencias
- La cuantizacion IQ3_XXS es agresiva: puede degradar la calidad respecto al modelo base, especialmente en razonamiento y codigo; las cifras de calidad deben consultarse en la model card de ISTA-DASLab.
- El repositorio no aporta evaluaciones propias ni datos de sesgo, alucinacion o rendimiento por idioma.
- El soporte completo de thinking y tool calling exige Ollama 0.40.21 o superior y crear un modelo local con el `Modelfile`; un `ollama run` directo sobre `hf.co/...` pierde ambas funciones.
- La tabla n-gram no se descarga en GPU; el rendimiento depende de la CPU y del ancho de banda de memoria en esa parte del calculo.
- No hay informacion sobre idiomas soportados ni sobre calidad en castellano.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la cuantizacion de ISTA-DASLab.
- El contexto maximo nativo no esta confirmado; 262.144 tokens es el valor de ejemplo del autor, no una especificacion verificada del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sankysys/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Script de fusion: https://huggingface.co/sankysys/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama/blob/main/merge_gguf.py
- Modelfile para Ollama: https://huggingface.co/sankysys/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama/resolve/main/Modelfile
