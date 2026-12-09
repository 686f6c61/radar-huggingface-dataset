# richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic-GGUF

## Resumen

Olmo-3.1-32B-Instruct-DiM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic, que a su vez deriva del Olmo 3.1 de 32B parametros en su variante Instruct. El autor, richardyoung, publica esta version "heretic" y "abliterated", un proceso de modificacion de pesos orientado a reducir los mecanismos de rechazo del modelo original, junto con una variante DiM (probablemente una tecnica de mezcla o intervencion de direcciones de activacion, no documentada en la informacion disponible). El resultado es un modelo conversacional de 32.233.522.176 parametros con licencia Apache 2.0, pensado para investigacion sobre alineamiento y para casos donde se requiere baja tasa de negativas.

La relevancia de esta ficha radica en que combina tres elementos: un modelo base abierto de escala media-grande (32B), una intervencion de "abliteration" que altera el comportamiento de rechazo, y una empaquetadura GGUF optimizada para llama.cpp y Ollama. El repositorio ocupa 103,1 GB, lo que sugiere la presencia de multiples niveles de cuantizacion (habitualmente desde Q2 hasta Q8 y, posiblemente, f16). El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La informacion disponible no incluye detalles sobre la composicion del dataset de entrenamiento, el numero de tokens, ni resultados de benchmarks. Esta ficha se limita, por tanto, a lo que puede verificarse a partir de los metadatos y del linaje del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Olmo 3.1; detalles no disponibles) |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo de 103,1 GB sugiere Q2 a Q8 y posible f16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Olmo 3.1 en su variante Instruct de 32B, un transformer decoder-only de la familia Olmo. Sobre esa base, richardyoung aplica un proceso de "abliteration" (etiquetado como heretic) que modifica selectivamente los pesos para atenuar las direcciones de activacion asociadas al rechazo de peticiones. La informacion disponible no documenta la tecnica DiM con precision, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se empleo RLHF o DPO adicional tras la intervencion. Tampoco se especifica si la ventana de contexto se mantiene respecto al modelo original.

La publicacion en GGUF con etiqueta imatrix indica que la cuantizacion se realizo con una matriz de importancia, un metodo que preserva mejor la calidad en niveles bajos de bits al ponderar los pesos segun su relevancia. El repositorio incluye la etiqueta endpoints_compatible, lo que sugiere compatibilidad con endpoints de inferencia tipo OpenAI.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones, heredado del modelo Instruct original.
- Generacion de codigo y matematicas (capacidad esperable del base; no verificada con benchmarks en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- Modo "uncensored": baja tasa de rechazo ante peticiones que el modelo original declinaria.
- No se documenta vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazo y a la calidad de las respuestas, comparando con el Olmo 3.1 Instruct original en el mismo conjunto de prompts.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles donde el modelo original impondria negativas, en un entorno controlado y con revision humana.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con suficiente VRAM o RAM, sin depender de APIs externas.
- Evaluacion de cuantizaciones: el repositorio con multiples niveles permite medir la degradacion de calidad de Q2 a Q8 con imatrix frente al modelo en safetensors.
- Prototipado de asistentes conversacionales en ingles: gracias a su tamano de 32B, ofrece respuestas mas coherentes en contextos largos que modelos de 7B-13B, con la salvedad de que la longitud de contexto no esta documentada.
- Red teaming y pruebas de robustez: util para generar respuestas adversarias y evaluar clasificadores de seguridad o filtros de contenido en pipelines propios.
- Fine-tuning posterior sobre GGUF no es directo; para ajuste fino habria que partir del modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (32B parametros):
  - Q4_K_M: aproximadamente 19-21 GB.
  - Q5_K_M: aproximadamente 23-25 GB.
  - Q6_K: aproximadamente 27-29 GB.
  - Q8_0: aproximadamente 34-36 GB.
  - f16: aproximadamente 64-65 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 6000 Ada 48 GB para Q8 o f16; RTX 4090 24 GB para Q4_K_M o Q5 con offload parcial.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con Q3 o menores y offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints OpenAI; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Instruct-DiM-heretic-GGUF (este) | 32,2B | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles, acceso gated |
| Olmo 3.1 32B Instruct (original) | 32B | no disponible | Apache 2.0 | safetensors | Modelo de referencia con alineamiento estandar |
| Qwen2.5-32B-Instruct | 32,5B | 128K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Multilingue, con tool calling documentado |
| Gemma 2 27B Instruct | 27B | 8K | Gemma license | safetensors, GGUF | Menor tamano, licencia mas restrictiva |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no hay datos de rendimiento comparables en la informacion disponible para este modelo.

## Limitaciones y advertencias

- La abliteration elimina parte de los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para produccion orientada al publico sin filtros adicionales.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de 32B, agravado por la falta de benchmarks publicados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribucion automatizada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- La longitud de contexto no esta documentada; no asumir la del modelo original sin verificacion.
- La tecnica DiM y el proceso heretic no estan descritos en la informacion disponible, lo que dificulta reproducir o auditar la intervencion.
- El repositorio de 103,1 GB requiere espacio en disco considerable y una descarga selectiva del nivel de cuantizacion deseado.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo concreto.
