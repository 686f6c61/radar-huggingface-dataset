# p-hoep/jevma-4-E2B-it-L25-v2-8bit

## Resumen

jevma-4-E2B-it-L25-v2-8bit es una compilacion cuantizada a 8 bits (INT8) del modelo Jevma-4-E2B-it-L25-v2, publicado por el autor independiente p-hoep. Se trata de un modelo derivado de la familia Gemma 4 (tag `gemma4_text`) con 3.304.504.601 parametros totales, disenado especificamente como un "modelo de decision System 1": recibe un contexto y una lista de opciones (potencialmente ilimitada) y devuelve una eleccion calibrada con probabilidades asociadas, en una sola pasada.

El modelo incorpora innovaciones poco habituales: una cabeza de salida equivariante (`EquivariantOptionHead`) en float32, seis tokens de pausa latentes, temperatura aprendida por prompt y truncado central de contextos a partir de 2048 tokens. Su proposito no es la generacion libre de texto, sino la seleccion rapida y calibrada de opciones en escenarios operativos (por ejemplo, decidir entre acciones de remediacion ante una alerta de infraestructura), con latencias del orden de 230 ms en GPU.

Esta variante de 8 bits ocupa 5,06 GB en disco (frente a los 6,28 GB del modelo bf16) y conserva practicamente la precision del modelo insignia en las divisiones `easy` y `hard` de JevBench, con una ligera perdida en `original` (81,94 % frente a 84,72 %). La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (tag `gemma4_text`), 25 capas, con cabeza de decision `EquivariantOptionHead` en float32 |
| Parametros totales | 3.304.504.601 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | contextos truncados por el centro a partir de 2048 tokens (limite maximo no disponible) |
| Tipos de cuantizacion | INT8 (8-bit) via bitsandbytes; el modelo base dispone de variantes bf16, NF4 (4-bit) y ONNX-Q4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (runtime PyTorch / bitsandbytes) |

## Arquitectura y entrenamiento

El modelo se construye sobre una columna de 25 capas de Gemma 4 orientada a texto, a la que se anade una cabeza de decision equivariante en float32 (`EquivariantOptionHead`) que puntua cada opcion de forma independiente del numero y orden de las alternativas, permitiendo "opciones ilimitadas". El autor describe un esquema de "System 1": una unica pasada de inferencia, sin cadena de razonamiento explicita, con seis tokens de pausa latentes que actuan como estado interno de computo y una temperatura aprendida por prompt que calibra la distribucion de salida.

El entrenamiento parte del corpus de destilacion `SargeDev/jev-distill-corpus-v3`, segun los metadatos de la model card. No se detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el diseno de la cabeza de salida y la calibracion por prompt, orientados a producir probabilidades bien calibradas (medidas con ECE y Brier) en tareas de eleccion multiple, mas que a la generacion de lenguaje.

## Capacidades

- Seleccion calibrada entre opciones: dada una situacion y un conjunto de alternativas (sin limite declarado), devuelve la eleccion con probabilidades.
- Decision de una sola pasada (System 1) con baja latencia, sin razonamiento multi-paso explicito.
- Salida estructurada con esquema estricto: el autor reporta 100 % de validez de esquema estricta en JevBench.
- Calibracion de confianza medida con ECE y Brier score por division.
- Robustez a parafraseo de las opciones (metrica `Paraphrase` en JevBench).
- Manejo de contextos truncados por el centro a partir de 2048 tokens.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni uso como agente.

## Casos de uso

- Triaje de alertas de infraestructura: dado un contexto operativo (por ejemplo, CPU al 100 % y pool de conexiones agotado) y un conjunto de acciones de remediacion, el modelo elige la mas adecuada con una probabilidad asociada, como muestra el ejemplo de la model card.
- Enrutamiento de tickets de soporte: clasificar una incidencia entre categorias o equipos de resolucion, aprovechando la cabeza equivariante para admitir un numero variable de destinos sin reentrenar.
- Moderacion y politicas de contenido: seleccionar la accion apropiada (permitir, revisar, bloquear) entre un conjunto de politicas configurables, con confianza calibrada para decidir cuando escalar a revision humana.
- Sistemas de recomendacion de accion en pipelines CI/CD: ante un fallo de build o test, elegir entre reintentar, revertir, escalar o ignorar, con latencia de unos 230 ms compatible con bucles automatizados.
- Clasificacion con conjuntos de etiquetas dinamicos: cualquier tarea donde las clases cambien por peticion, ya que el modelo no requiere un cabezal fijo por numero de clases.
- Filtrado previo en pipelines de agentes: usar el modelo como selector rapido de la siguiente accion entre un conjunto de herramientas o pasos candidatos, delegando la ejecucion a un modelo mayor.
- Decisiones con umbral de confianza: en entornos donde se necesita una probabilidad calibrada (ECE bajo en `easy` y `original`) para derivar automaticamente los casos inciertos a un humano.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (`fstandhartinger/jevbench`) sobre 231 tareas publicas, con 100 % de validez de esquema estricta:

| Division | Precision | ECE (menor mejor) | Brier (menor mejor) | Parafraseo | Latencia p50 |
|---|---|---|---|---|---|
| easy (48 tareas) | 100,00 % | 0,0197 | 0,0059 | no disponible | 230,4 ms |
| original (72 tareas) | 81,94 % | 0,0619 | 0,2436 | 80,6 % | 231,4 ms |
| hard (111 tareas) | 45,95 % | 0,2116 | 0,7280 | no disponible | 240,1 ms |

Comparativa dentro de la familia L25-v2:

| Variante | Disco (GB) | easy Acc | original Acc | original ECE | original Parafraseo | hard Acc | hard Brier | original p50 (ms) |
|---|---|---|---|---|---|---|---|---|
| bf16 (insignia) | 6,28 | 100,00 % | 84,72 % | 0,0703 | 86,1 % | 45,95 % | 0,7325 | 55,2 |
| 8-bit (esta) | 5,06 | 100,00 % | 81,94 % | 0,0619 | 80,6 % | 45,95 % | 0,7280 | 231,4 |
| 4-bit (NF4) | 4,51 | 100,00 % | 75,00 % | 0,0975 | 88,9 % | 41,44 % | 0,7485 | 90,9 |
| ONNX-Q4 (WebGPU) | 2,02 | 100,00 % | 80,56 % | 0,0557 | 88,9 % | 48,65 % | 0,7152 | 68,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB para los pesos en INT8 mas overhead de activaciones y contexto; el repo ocupa 5,06 GB en disco.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB de VRAM; el runtime es PyTorch con bitsandbytes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en 8 GB el margen es ajustado.
- Opciones de despliegue: PyTorch + bitsandbytes (runtime oficial); el autor expone un endpoint `/v1/systemone`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no esta disponible.
- Latencia y throughput: latencia p50 de 230-240 ms en la evaluacion oficial; curiosamente, la variante 8-bit reporta mayor latencia que la bf16 (55,2 ms) y la NF4 (90,9 ms), probablemente por el coste de las operaciones de cuantizacion en bitsandbytes. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-8bit (esta) | 3,30 B | truncado a 2048+ | Apache 2.0 | Hugging Face | Decision calibrada, 81,94 % en original |
| jevma-4-E2B-it-L25-v2 (bf16) | 3,30 B | truncado a 2048+ | Apache 2.0 | Hugging Face | Insignia, 84,72 % en original, 55,2 ms |
| jevma-4-E2B-it-L25-v2-4bit (NF4) | 3,30 B | truncado a 2048+ | Apache 2.0 | Hugging Face | Menor huella (4,51 GB), 75,00 % en original |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | 3,30 B | truncado a 2048+ | Apache 2.0 | Hugging Face | Ejecutable en navegador via WebGPU, 80,56 % en original |

No se dispone de comparacion con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en seleccion de opciones: no es un modelo de chat o generacion libre; usarlo fuera de su tarea prevista dara resultados pobres.
- Precision limitada en tareas dificiles: 45,95 % en la division `hard` de JevBench y ECE de 0,2116, lo que indica calibracion deficiente en casos complejos.
- Solo ingles: el unico idioma declarado es `en`; no hay evidencia de comportamiento en castellano.
- Perdida de precision frente a bf16: 2,78 puntos en la division `original` y 5,5 puntos en parafraseo.
- Mayor latencia que las variantes bf16 y NF4 en la evaluacion del autor (231,4 ms frente a 55,2 y 90,9 ms), lo que puede sorprender en produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez fuera de JevBench; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Ecosistema inmaduro: 0 descargas y 0 likes en el momento de la consulta, autor independiente y libreria propia (`jevmma`); no hay garantias de mantenimiento.
- El ejemplo de codigo de la model card contiene erratas en el nombre de la libreria (`jevmma` / `Jevmma`), lo que sugiere poca validacion del paquete publicado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base Gemma 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Variante ONNX-Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Benchmark JevBench: https://huggingface.co/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
