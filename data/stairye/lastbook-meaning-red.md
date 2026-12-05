# STAirye/lastbook-meaning-red

## Resumen

lastbook-meaning-red es un artefacto de inferencia publicado por el usuario STAirye para el fork de la aplicacion de biblioteca offline Lastbook. No es un modelo de lenguaje generativo, sino un componente de clasificacion semantica: un GGUF q8_0 de BAAI/bge-small-en-v1.5 (un modelo de embeddings de 33,2 millones de parametros) acompanado de 31 vectores centroide que representan categorias de preguntas potencialmente urgentes y no urgentes. Su funcion es detectar si una consulta del usuario sugiere una situacion de emergencia (no respirar, atragantamiento, hemorragia, ictus, sobredosis, suicidio, entre otras) para que la aplicacion muestre siempre las paginas de biblioteca encontradas junto con botones de emergencia.

El problema que aborda es acotado y pragmatico: en una aplicacion offline de biblioteca, una pregunta urgente no debe quedar sin respuesta util. El autor lo plantea explicitamente como un paso de cribado (screening), no como un diagnostico medico, y lo disena para maximizar la sensibilidad aceptando baja especificidad. La relevancia actual es limitada al ecosistema de esa aplicacion, pero el patron (embedding pequeno cuantizado + centroides + umbral calibrado, todo local y sin enviar datos) resulta interesante como ejemplo de clasificacion semantica ligera en el borde.

El modelo base, bge-small-en-v1.5, es un transformer encoder de la familia BGE de BAAI, disenado para similitud de frases y recuperacion, con 384 dimensiones de embedding y entrenamiento orientado a ingles. Este repositorio solo distribuye los pesos cuantizados y los centroides; no incluye codigo de inferencia propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.212.160 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 320 tokens en el uso descrito por el autor (limite del pipeline de la aplicacion) |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | MIT |
| Formato de pesos | GGUF (`bge-small-en-v1.5-q8_0.gguf`, 37 MB) + `centroids.npz` (float32) |
| Dimension de embedding | 384 |
| Pooling | [CLS] |
| Tamano del repo | 0,0 GB (segun Hugging Face; el GGUF declarado pesa 37 MB) |
| Descargas / likes | 145 / 0 |

## Arquitectura y entrenamiento

El componente de embeddings es bge-small-en-v1.5, un transformer encoder de tipo BERT pequeno entrenado por BAAI dentro del proyecto C-Pack para tareas de similitud de frases y recuperacion en ingles. En este repositorio aparece convertido a GGUF con `convert_hf_to_gguf.py --outtype q8_0` (tag b12032 de llama.cpp) y pooling [CLS]. No se aporta informacion adicional sobre el entrenamiento del modelo base (numero de tokens, composicion del corpus, tecnicas de alineacion); esos datos corresponden a la model card original de BAAI.

La parte especifica de este repositorio son los centroides: 20 vectores unitarios de 384 dimensiones para categorias "red" (urgentes) y 11 para "nonred", derivados de 689 frases cortas escritas ad hoc. De ellas, 315 son urgentes repartidas en 20 categorias (no respirar, atragantamiento, sangrado, ictus, sobredosis, suicidio y otras), 144 son "amarillas" y 230 son imitaciones superficiales (modismos, cocina, deporte, preguntas de cursos de primeros auxilios). Los umbrales `strict` y `wide` (este ultimo 0,0084) se fijaron solo sobre esos ejemplos, fuera de pliegue. La puntuacion de una consulta es la mayor similitud coseno con un centroide red menos la mayor con uno nonred; por encima del umbral `wide` se considera posiblemente urgente.

## Capacidades

- Generacion de embeddings de frases en ingles (vector [CLS] de 384 dimensiones, normalizado a longitud unitaria).
- Clasificacion binaria por similitud coseno contra centroides: posible urgencia frente a no urgencia.
- Funcionamiento completamente local y offline: no envia datos a ningun servicio.
- Integracion con llama.cpp en modo embedding mediante el runner de la aplicacion.
- Verificacion de integridad de ficheros mediante manifiesto con SHA-256.
- Solo anade senales a las reglas de palabras de la aplicacion; nunca retira una marca de urgencia ni actua de forma autonoma.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Cribado de urgencia en una biblioteca offline: cada consulta del usuario se embebe y se compara con los centroides; si supera el umbral, la aplicacion muestra siempre las paginas encontradas junto con botones de emergencia. Es adecuado porque funciona sin conexion y con un coste computacional minimo.
- Complemento de reglas lexicas: el modelo se usa como OR logico con las reglas de palabras de la aplicacion, de modo que amplia la cobertura ante formulaciones que no contienen palabras clave (por ejemplo, descripciones indirectas de sintomas).
- Despliegue en dispositivos de bajos recursos: con 37 MB en q8_0 y 33 millones de parametros, puede ejecutarse en CPU en portatiles modestos o en el propio escritorio del usuario final.
- Clasificacion semantica de textos cortos en ingles: el mismo pipeline (embedding + centroides + umbral) sirve para otras taxonomias cerradas de pocas categorias, siempre que se disponga de ejemplos representativos.
- Filtrado previo en pipelines de atencion al ciudadano: como primera capa barata antes de derivar a un operador humano o a un servicio de emergencias, aceptando el coste de falsos positivos.
- Referencia metodologica para equipos que quieran replicar el patron: el autor documenta como reconstruir los ficheros con `tools/meaning_red_model.py` a partir del modelo original, con resultados deterministas byte a byte.

## Benchmarks y rendimiento

El autor publica cifras sobre tres listas de test retenidas (una linea urgente no marcada cuenta como infratriage; una linea cotidiana marcada cuenta como sobretriage):

| Configuracion | Urgentes detectadas | Infratriage | Cotidianas marcadas |
|---|---|---|---|
| Solo este chequeo | 81–87% | 13–19% | 25–30% |
| Palabras de la app OR este chequeo | 99,4% / 97,6% / 94,5% | 0,6% / 2,4% / 5,5% | 43% / 60% / 68% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible. Las cifras anteriores son metricas propias del autor sobre listas escritas con ayuda de IA, por lo que el propio autor advierte que son optimistas para mensajes reales.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en q8_0 (37 MB de pesos mas overhead de llama.cpp); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con soporte CUDA, Metal o Vulkan acelera la inferencia.
- Cabe en GPU consumer: si, en todas las gamas actuales (RTX 3060 y superiores, Apple Silicon, integradas compatibles con Vulkan).
- Opciones de despliegue: llama.cpp en modo embedding (el runner propio de la aplicacion), y en general cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Por el tamano del modelo y la longitud maxima de 320 tokens, se espera una latencia muy baja en CPU, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lastbook-meaning-red (este) | 33,2 M | 320 tokens (uso descrito) | 384 | MIT | GGUF + centroides |
| BAAI/bge-small-en-v1.5 | 33,2 M | 512 tokens | 384 | MIT | safetensors, GGUF |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | 768 | MIT | safetensors, GGUF |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | safetensors, GGUF |

La comparacion con alternativas de clasificacion de urgencia no esta disponible: no se conocen modelos publicos equivalentes en la informacion proporcionada. Frente a los embeddings genericos, este repositorio anade los centroides y umbrales calibrados, pero no mejora las capacidades de representacion del modelo base.

## Limitaciones y advertencias

- No es un dispositivo medico ni una herramienta de triaje: no puede determinar si alguien esta en peligro. Ante una emergencia debe llamarse al numero de emergencias local.
- No debe usarse de forma aislada: por si solo detecta el 81–87% de las lineas urgentes y marca el 25–30% de las cotidianas.
- Solo ingles: otros idiomas se detectan o se pierden por azar.
- Sesgos conocidos: las preguntas cotidianas sobre ninos y personas mayores, y los modismos no representados en los ejemplos, se marcan con demasiada frecuencia.
- Riesgo de medicion optimista: los ejemplos y las listas de test se escribieron con ayuda de IA de la misma familia de modelos, lo que comparte habitos de redaccion y favorece los resultados.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias; el uso en contextos de salud o emergencias queda fuera del proposito declarado.
- Dependencia de la aplicacion: los umbrales y los centroides estan calibrados para el pipeline concreto de Lastbook (correccion ortografica previa, sin prefijo de consulta, pooling [CLS], maximo 320 tokens); reutilizarlo fuera de ese contexto exige recalibrar.
- Sin soporte de generacion ni de tool calling: no sustituye a un modelo de lenguaje en tareas generales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/STAirye/lastbook-meaning-red
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Fork de la aplicacion: https://github.com/STAirye/lastbook
- Proyecto original Lastbook: https://github.com/Immortal-Protocols/lastbook
- Paper C-Pack (Xiao et al., 2023): no disponible como enlace directo en la informacion proporcionada
- Manifiesto de integridad: `engine/data/meaning_red_manifest.json` en el repositorio del fork
- Herramienta de reconstruccion: `tools/meaning_red_model.py` en el repositorio del fork
