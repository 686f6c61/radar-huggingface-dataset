# neodium02/fdm27b-archive-textsft-1

## Resumen

`neodium02/fdm27b-archive-textsft-1` es un modelo publicado en Hugging Face por el usuario `neodium02`, distribuido en formato safetensors y con un repositorio de 215,2 GB. El nombre sugiere un modelo de aproximadamente 27.000 millones de parametros (prefijo "27b") sometido a un ajuste supervisado (SFT) sobre textos de archivo, aunque la model card no proporciona confirmacion explicita de estos extremos. El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos.

La relevancia de esta ficha es limitada por la ausencia casi total de documentacion tecnica publicada: no se declaran arquitectura, longitud de contexto, idiomas, datos de entrenamiento ni resultados de benchmarks. El modelo se encuentra en un estado de publicacion inicial (0 descargas, 0 likes en el momento de la consulta) y la licencia figura como "other", sin que se detallen sus terminos en la informacion disponible. Cualquier evaluacion en produccion deberia posponerse hasta que el autor publique una model card completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre sugiere ~27B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 215,2 GB |
| Acceso | restringido (gated) |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. El sufijo "textsft" del identificador sugiere que se ha aplicado un ajuste supervisado (supervised fine-tuning) sobre datos textuales, y el prefijo "archive" podria indicar que el corpus de entrenamiento proviene de un archivo documental, pero ninguno de estos extremos esta confirmado por el autor.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato objetivo es el tamano del repositorio (215,2 GB), coherente con pesos en precision alta (posiblemente bf16 o fp16) de un modelo de decenas de miles de millones de parametros, aunque sin confirmacion.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje ajustado con SFT, aunque no documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

Dado que no se documentan capacidades ni requisitos, los casos de uso son hipoteticos y deberian validarse antes de cualquier despliegue:

- Procesamiento de corpus documentales: si el ajuste SFT se ha realizado sobre textos de archivo, el modelo podria emplearse para tareas de resumen, extraccion o clasificacion sobre documentacion historica o administrativa, previa evaluacion empirica.
- Generacion de texto asistida en entornos internos: el acceso restringido (gated) sugiere un uso controlado, adecuado para prototipos internos con datos sensibles.
- Investigacion sobre ajuste supervisado: el modelo puede servir como referencia en estudios comparativos de SFT sobre dominios textuales especificos.
- Fine-tuning posterior: al distribuirse en safetensors y con acceso gated, puede utilizarse como base para ajustes adicionales en dominios concretos, siempre que la licencia "other" lo permita.
- Evaluacion de calidad de datos de archivo: util para medir como un SFT sobre textos historicos afecta a la coherencia y al estilo de generacion.
- Despliegue en infraestructura propia: el formato safetensors facilita la carga en frameworks como vLLM o TGI, aunque el tamano de 215,2 GB exige hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~27B en bf16 requiere del orden de 54 GB solo para pesos, mas KV cache; en cuantizacion de 8 bits rondaria 27-30 GB y en 4 bits unos 14-16 GB, pero estos calculos son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, serian necesarias GPU con 80 GB (A100, H100) para precision completa, o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada; en cuantizacion agresiva (4 bits) podria caber en RTX 4090 (24 GB) o similares, pero no hay datos oficiales.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con vLLM, TGI y transformers; la conversion a GGUF para llama.cpp u Ollama no esta documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La ausencia de datos de arquitectura, contexto y rendimiento impide establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; sin model card no es posible evaluar sesgos.
- Riesgo de alucinacion: no cuantificado; todo modelo de lenguaje sin evaluacion publicada debe tratarse con cautela.
- Limitaciones de contexto o idioma: no disponible; no se declaran idiomas ni ventana de contexto.
- Restricciones de licencia: la licencia figura como "other" sin terminos detallados, por lo que el uso comercial no esta garantizado y requiere consulta al autor.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que anade una dependencia externa para pipelines automatizados.
- Documentacion insuficiente: la ausencia de model card, benchmarks y datos de entrenamiento impide recomendar el modelo para produccion sin una evaluacion propia exhaustiva.
- Estado de publicacion inicial: 0 descargas y 0 likes en el momento de la consulta; sin comunidad que haya validado su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/neodium02/fdm27b-archive-textsft-1
