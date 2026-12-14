# phloid777/ThinkingCap-Qwen4-35B-A3B-PH-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-PH-GGUF es un conjunto de dos cuantizaciones GGUF de precisión mixta del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de BottleCap AI sobre Qwen/Qwen4-35B-A3B de Alibaba Cloud. Lo publica el usuario phloid777 y su proposito es permitir la inferencia de un modelo MoE de 35.000 millones de parametros totales en una unica GPU de 8 GB de VRAM, delegando la mayor parte de los expertos enrutados al calculo en CPU.

Los dos ficheros, PH-TRUNK8 (42,7 GB) y PH-K3LITE (41,6 GB), mantienen el tronco (atencion completa, proyecciones Gated DeltaNet, experto compartido y mezcladores de hiperconexion) en Q8_0 dentro de la VRAM, mientras que los expertos enrutados se cuantizan a IQ4_XS/Q4_K o, en capas seleccionadas, a Q3_K. Cada fichero incluye una tabla de embeddings n-gram por capa en Q8_0 de unos 21 GB que se lee desde disco fila a fila, por lo que no consume VRAM.

La relevancia de esta publicacion es practica: demuestra una receta reproducible de cuantizacion mixta orientada a hardware modesto, con mediciones de divergencia KL y perplejidad frente al Q8_0 original, y con decisiones de cuantizacion justificadas por el rendimiento de los productos escalares en CPU con AVX2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa y proyecciones Gated DeltaNet (hibrido atencion/SSM), hiperconexiones y experto compartido |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: tronco Q8_0; expertos enrutados gate/up IQ4_XS y down Q4_K; variante K3LITE con gate/up Q3_K en capas 10-29; tabla de embeddings n-gram en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incorpora atencion completa en algunas capas y proyecciones Gated DeltaNet (componentes de tipo SSM, con tensores `attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha`) en otras, ademas de un experto compartido y mezcladores de hiperconexion. ThinkingCap es un fine-tune de BottleCap AI sobre ese modelo base; no se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de esta publicacion se realizo con `llama-quantize` de llama.cpp partiendo del Q8_0 publicado por bottlecapai y usando la matriz de importancia de mradermacher (ThinkingCap-Qwen4-35B-A3B-i1-GGUF). Las reglas exactas de `--tensor-type-file` estan en el directorio `recipes/` del repositorio, con tipo base IQ4_XS y prioridad para la primera regla coincidente. La eleccion de Q3_K en lugar de IQ3 para los expertos de las capas 10-29 se justifica porque, en CPU con AVX2 (Ryzen 5 3600), los productos escalares de IQ3_XXS/IQ3_S se ejecutan a menos de la mitad de velocidad que Q3_K e IQ4_XS, de modo que unos expertos IQ3 mas pequenos ralentizarian la decodificacion en CPU.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B y del fine-tune ThinkingCap.
- Capacidad multimodal de imagen a texto (`image-text-to-text`), mediante el fichero `mmproj` publicado por bottlecapai en su repositorio GGUF.
- Ejecucion en llama.cpp y en cualquier runtime que soporte GGUF de Qwen4.
- Inferencia con la mayor parte de los expertos enrutados en CPU y el tronco en GPU, disenada para un unico acelerador de 8 GB de VRAM.
- Tabla de embeddings n-gram por capa en Q8_0 leida desde disco una fila por token, sin consumo de VRAM.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni capacidades multilingues especificas en la documentacion proporcionada.

## Casos de uso

- Inferencia local en equipos con GPU de 8 GB: el modelo se ejecuta con el tronco en VRAM y los expertos enrutados en CPU, lo que permite probar un MoE de 35B en hardware de consumo sin necesidad de GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: las dos variantes (TRUNK8 y K3LITE) permiten medir el compromiso entre tamano en disco, divergencia KL y velocidad de decodificacion en CPU AVX2 antes de elegir una para produccion.
- Procesamiento de documentos e imagenes en local: al incluir soporte `image-text-to-text` con el `mmproj` de bottlecapai, se puede usar para tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados en entornos sin conexion.
- Prototipado de asistentes con razonamiento en estaciones de trabajo modestas: el fine-tune ThinkingCap esta orientado a tareas de razonamiento, y esta cuantizacion permite desplegarlo en un portatil o PC con GPU de gama media.
- Servidores de bajo coste con almacenamiento rapido: la tabla de embeddings n-gram de 21 GB se lee desde disco fila a fila, por lo que un SSD NVMe permite servir el modelo en maquinas con poca RAM y poca VRAM.
- Integracion en pipelines de llama.cpp: al ser GGUF estandar, se puede cargar en herramientas basadas en llama.cpp para tareas de generacion de texto por lotes o analisis de codigo y documentacion, que es el tipo de datos usado en las mediciones de perplejidad.

## Benchmarks y rendimiento

Mediciones publicadas por el autor frente al Q8_0 de bottlecapai, con `llama-perplexity` de llama.cpp sobre 16 fragmentos de 1024 tokens de documentacion y codigo fuente mezclados:

| Cuantizacion | KLD vs Q8_0 | Mismo token top-1 | Perplejidad (Q8_0: 2,96) |
|---|---|---|---|
| PH-TRUNK8 | 0,135 | 90,2 % | 3,06 |
| bottlecapai IQ4_XS (referencia) | 0,162 | 89,3 % | 3,06 |
| PH-K3LITE | 0,183 | 88,6 % | 3,09 |

El propio autor advierte que estos numeros proceden de una unica muestra de texto en una sola maquina y deben interpretarse como comparacion entre estos ficheros, no como un benchmark. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: disenado para una GPU de 8 GB; el tronco en Q8_0 reside en VRAM y los expertos enrutados se calculan en CPU.
- Almacenamiento: 42,7 GB para PH-TRUNK8 y 41,6 GB para PH-K3LITE, de los cuales unos 21 GB corresponden a la tabla de embeddings n-gram en Q8_0 que se lee desde disco.
- RAM: el autor indica que la tabla de embeddings usa poca RAM, pero no se especifica el minimo total de memoria del sistema.
- CPU: se recomienda AVX2; el autor midio con un Ryzen 5 3600 y descarto IQ3 precisamente por su bajo rendimiento en AVX2.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU de 8 GB.
- Despliegue: llama.cpp con soporte para Qwen4, o cualquier runtime compatible con GGUF de Qwen4. Para vision, usar el `mmproj` de bottlecapai.
- Latencia y throughput: no disponibles; el autor solo menciona cualitativamente que IQ3 ralentiza la decodificacion en CPU frente a Q3_K e IQ4_XS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-PH-TRUNK8 (esta ficha) | 35B totales / ~3B activos | no disponible | KLD 0,135 vs Q8_0; perplejidad 3,06 | Apache 2.0 | GGUF en Hugging Face |
| ThinkingCap-Qwen4-35B-A3B-PH-K3LITE (esta ficha) | 35B totales / ~3B activos | no disponible | KLD 0,183 vs Q8_0; perplejidad 3,09 | Apache 2.0 | GGUF en Hugging Face |
| bottlecapai ThinkingCap-Qwen4-35B-A3B IQ4_XS | 35B totales / ~3B activos | no disponible | KLD 0,162 vs Q8_0; perplejidad 3,06 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones de KLD y perplejidad provienen de una unica muestra de texto y una sola maquina; no constituyen una evaluacion exhaustiva y pueden no generalizar a otros dominios.
- La decodificacion depende en gran medida de la CPU: con expertos enrutados en CPU, el rendimiento sera sensiblemente inferior al de una ejecucion completamente en GPU.
- La tabla de embeddings n-gram ocupa unos 21 GB y se lee desde disco en cada token; un almacenamiento lento degradara la latencia de forma significativa.
- La variante K3LITE reduce calidad (KLD 0,183 frente a 0,135 de TRUNK8) a cambio de ahorrar aproximadamente 1 GB; debe elegirse solo cuando el espacio sea restrictivo.
- Requiere una version de llama.cpp con soporte para Qwen4; las versiones antiguas no cargaran estos ficheros.
- Para vision es imprescindible descargar el fichero `mmproj` de bottlecapai; el GGUF por si solo no cubre la modalidad de imagen.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar tambien las condiciones del modelo base Qwen4-35B-A3B y del fine-tune de BottleCap AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre estos ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phloid777/ThinkingCap-Qwen4-35B-A3B-PH-GGUF
- Modelo base del fine-tune: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Matriz de importancia de mradermacher: https://huggingface.co/mradermacher/ThinkingCap-Qwen4-35B-A3B-i1-GGUF
- Sitio de BottleCap AI: https://www.bottlecapai.com/
