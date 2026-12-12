# Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8

## Resumen

LTX-2.5-Text-Encoder-Tensix-BFP8 es un componente cuantizado del codificador de texto del modelo de generacion de video Lightricks/LTX-2.5, publicado por Xylolabs y empaquetado especificamente para el hardware Tenstorrent (arquitectura Tensix) mediante la libreria TTNN. El modelo aplica cuantizacion de coma flotante por bloques (block floating point) en formato bfloat8_b y bfloat4_b, con un esquema de bloques de 32 elementos (block0), orientado a ejecutar el codificador de texto en aceleradores Tenstorrent en lugar de GPUs convencionales.

Se trata de un artefacto de inferencia, no de un modelo autonomo: no genera video ni texto por si mismo, sino que transforma las indicaciones textuales en embeddings que alimentan al pipeline image-to-video de LTX-2.5. Su relevancia radica en que demuestra la portabilidad de los componentes de LTX-2.5 a sustratos de hardware alternativos, en un momento en que la eficiencia energetica y el coste por inferencia de los modelos de video son factores criticos para despliegues en produccion.

El repositorio ocupa 26,9 GB y esta sujeto a la licencia comunitaria de LTX 2.x, con acceso restringido que exige aceptar las condiciones en Hugging Face. No se dispone de informacion publica sobre el numero de parametros del codificador, el contexto o los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto del modelo LTX-2.5, cuantizado para Tensix (TTNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point bfloat8_b y bfloat4_b, bloques de 32 elementos (block0) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (acceso restringido) |
| Formato de pesos | Pesos PyTorch/TTNN cuantizados (repo de 26,9 GB) |

## Arquitectura y entrenamiento

El artefacto deriva del codificador de texto de Lightricks/LTX-2.5, un modelo de generacion de video image-to-video. La intervencion de Xylolabs consiste en una conversion de los pesos a formatos de coma flotante por bloques propios de Tenstorrent: bfloat8_b (8 bits de mantisa compartida por bloque) y bfloat4_b (4 bits), con bloques de 32 elementos alineados con la microarquitectura Tensix. Este esquema reduce el ancho de banda de memoria y el area de silicio necesarios para ejecutar el codificador, a costa de una perdida de precision que no se cuantifica en la informacion disponible.

No se detalla el proceso de calibracion, el dataset empleado para ajustar los rangos de cuantizacion ni si hubo fine-tuning posterior. Tampoco se especifica el numero de tokens de entrenamiento del modelo base ni la composicion del corpus. La referencia arxiv:2601.03233 figura entre los metadatos del repositorio y presumiblemente documenta la tecnica de cuantizacion por bloques aplicada, aunque su contenido no se ha verificado en esta ficha.

## Capacidades

- Codificacion de texto a embeddings para el pipeline image-to-video de LTX-2.5.
- Procesamiento de indicaciones textuales en el subconjunto de idiomas que soporte el codificador original (no documentado).
- Ejecucion en hardware Tenstorrent mediante TTNN, sin requerir GPU NVIDIA.
- Cuantizacion configurable en dos precisiones (bfloat8_b y bfloat4_b) para ajustar el equilibrio entre calidad y coste.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes de forma autonoma.
- No incorpora vision ni audio: es exclusivamente un componente de codificacion textual.

## Casos de uso

- Despliegue de LTX-2.5 en aceleradores Tenstorrent: el codificador permite sustituir la fase de codificacion textual del pipeline por una ejecucion en Tensix, reduciendo la dependencia de GPUs NVIDIA en el nodo de inferencia.
- Inferencia de video con presupuesto energetico restringido: al ejecutarse en hardware Tenstorrent y con pesos de 8 o 4 bits, el componente encaja en entornos donde el consumo por vatio es un criterio de seleccion.
- Servicios de generacion de video image-to-video a partir de indicaciones de texto: el codificador produce los embeddings que condicionan la generacion, integrado en el pipeline completo de LTX-2.5.
- Prototipado de pipelines multimodales en hardware alternativo: util para equipos que evaluan la viabilidad de Tenstorrent frente a CUDA en cargas de difusion de video.
- Investigacion sobre cuantizacion por bloques: sirve como referencia practica de bfloat8_b y bfloat4_b aplicados a un codificador de texto de un modelo de video.
- Reduccion de huella de memoria en nodos de inferencia: los pesos cuantizados permiten alojar el codificador en menos memoria que la version original, liberando capacidad para el resto de componentes del pipeline.
- Validacion de reproducibilidad: permite comparar la calidad de los embeddings cuantizados frente a los de precisión completa en el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix, ejecutando la libreria TTNN.
- VRAM estimada: no aplica en el sentido convencional; la memoria requerida depende del dispositivo Tenstorrent empleado y no se documenta.
- GPU recomendadas: no disponible; el artefacto esta empaquetado para Tensix, no para CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el formato de pesos cuantizados para TTNN no es directamente compatible con llama.cpp, Ollama o vLLM.
- Opciones de despliegue: TTNN sobre hardware Tenstorrent; no se documentan otras vias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8 | Codificador de texto cuantizado | no disponible | no disponible | ltx-2.x-community | Tenstorrent (TTNN) |
| Lightricks/LTX-2.5 (codificador original) | Codificador de texto en precision completa | no disponible | no disponible | ltx-2.x-community | GPU (PyTorch) |
| Otros codificadores de texto para video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia comunitaria de LTX 2.x en Hugging Face antes de descargar.
- Licencia "other" con terminos comunitarios: es necesario revisar las condiciones de uso comercial antes de desplegar en produccion.
- La cuantizacion bfloat4_b puede degradar la calidad de los embeddings; no se documenta la perdida respecto a precision completa.
- Dependencia de hardware Tenstorrent: no es portable a GPUs convencionales sin reconversion.
- Modelo componente: no es util por si solo; requiere el resto del pipeline LTX-2.5.
- Sin informacion sobre sesgos, alucinacion o cobertura idiomatica del codificador original.
- Repositorio con cero descargas y cero likes: sin validacion comunitaria publica.
- No se documentan requisitos de version de TTNN ni del firmware del dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Paper referenciado: arxiv:2601.03233 (segun metadatos del repositorio)
- Documentacion de TTNN/Tenstorrent: no disponible en la informacion proporcionada
