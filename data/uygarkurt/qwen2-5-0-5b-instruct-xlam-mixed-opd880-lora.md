# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd880-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-opd880-lora es un adaptador LoRA entrenado sobre el modelo instructivo Qwen2.5-0.5B-Instruct de Alibaba, publicado por el investigador uygarkurt. El adaptador especializa un modelo muy pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la peticion del usuario. Se entrena mediante destilacion on-policy (OPD) desde un profesor congelado, Qwen2.5-3B-Instruct, de modo que el estudiante aprende de las probabilidades por token del profesor sobre sus propias respuestas generadas.

El interes del artefacto es metodologico y practico: demuestra que 880 actualizaciones de OPD, en unos 0,4 horas de entrenamiento en una GPU de consumo, bastan para mejorar la precision de llamadas a herramientas en un modelo de 0,5B. El adaptador forma parte del proyecto Post-Training Lab del autor y acompana al articulo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU".

El repositorio contiene unicamente los pesos del adaptador (formato PEFT/safetensors), no el modelo completo, por lo que debe cargarse sobre Qwen/Qwen2.5-0.5B-Instruct. La model card solo declara soporte de ingles y no especifica licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre atencion y proyecciones; entrenamiento por destilacion on-policy |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador anade un numero reducido de parametros LoRA (no disponible el rango exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5 soporta hasta 32.768 tokens, aunque las evaluaciones del adaptador usan un limite de prompt de 640 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ por separado) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal, RoPE y normalizacion RMSNorm, entrenado originalmente por Alibaba con datos multilingues y ajuste instructivo. El adaptador LoRA congela los pesos base e inyecta matrices de bajo rango en las proyecciones del transformer; la model card no detalla el rango, el alpha ni las capas objetivo.

El entrenamiento usa destilacion on-policy (OPD): el estudiante genera respuestas, y la perdida se calcula contra las distribuciones de probabilidad por token del profesor congelado Qwen2.5-3B-Instruct sobre esas mismas secuencias. Se realizaron 880 actualizaciones de OPD sobre el dataset uygarkurt/xlam-tool-calling-mixed, con un tiempo de bucle de entrenamiento de 0,4 horas. El objetivo declarado es doble: aprender llamadas a herramientas con formato estructurado y aprender a abstenerse cuando las herramientas ofrecidas son irrelevantes. No se mencionan fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones con nombre de funcion y argumentos, evaluado con exactitud de llamada (xLAM ETC) y exactitud de nombre de funcion (xLAM FNA).
- Abstención ante herramientas irrelevantes: el adaptador esta entrenado explicitamente para no invocar herramientas cuando no procede, aunque los datos muestran que esta mejora viene con un coste en la metrica de irrelevancia.
- Razonamiento basico y matematicas heredados del modelo base, con rendimiento limitado por el tamano (0,5B).
- Capacidad multilingue limitada: la model card solo declara ingles, aunque el modelo base Qwen2.5 es multilingue.
- No se documentan capacidades de vision, audio, modo thinking explicito ni agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede decidir que funcion invocar y con que argumentos en un pipeline de agentes, con un coste de inferencia muy bajo al ejecutarse sobre un modelo de 0,5B.
- Filtrado de peticiones irrelevantes: gracias al entrenamiento en abstención, puede usarse como primera capa que descarta consultas que no requieren herramientas antes de llamar a un modelo mayor.
- Prototipado rapido de function calling en local: al ser un adaptador pequeno, permite experimentar con tool calling en una GPU de consumo sin infraestructura dedicada.
- Educacion e investigacion en post-entrenamiento: sirve como ejemplo reproducible de destilacion on-policy con profesor de 3B y estudiante de 0,5B, util para estudiar el equilibrio entre precision de llamada y abstención.
- Clasificacion de intenciones con salida estructurada: el modelo puede mapear una consulta a una funcion predefinida en entornos con catalogo de herramientas cerrado.
- Base para fine-tuning posterior: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores para tareas especificas de dominio en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el modelo base y la segunda el adaptador OPD):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04 | 15,80 | 26,80 | 62,61 | 86,57 | 50,28 | 77,78 | 66,93 |
| OPD (este adaptador) | 42,34 | 13,60 | 26,99 | 61,43 | 86,14 | 52,79 | 83,33 | 45,72 |

Notas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta y xLAM FNA es exactitud del nombre de funcion, evaluadas sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de prompt de 640 tokens. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. El adaptador mejora BFCL (+2,51 puntos) y Relevance (+5,55), pero empeora Irrelevance (-21,21 puntos) y MATH-500 (-2,20 puntos).

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; en 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA anade una cantidad marginal. La VRAM total para inferencia practica ronda 1-3 GB segun cuantizacion y longitud de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU. Para lotes grandes o baja latencia, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI tras fusionar o cargar el adaptador, llama.cpp/Ollama si se fusiona y convierte a GGUF. El adaptador no se distribuye en GGUF.
- Latencia y throughput: no disponibles en la model card; el tiempo de entrenamiento de 0,4 horas sugiere un coste computacional muy bajo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA OPD) | 0,5B | no disponible (base hasta 32k; evaluado a 640 tokens de prompt) | Si, especializado con abstención | no disponible | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens | Si, generico | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens | Si, generico | Apache 2.0 | Hugging Face |
| Modelos especializados en tool calling de mayor tamano (p. ej. xLAM o Hermes) | 7B+ | variable | Si | variable | Hugging Face |

La comparacion directa con el modelo base es la mas informativa: el adaptador mejora BFCL single-turn y Relevance, pero pierde en Irrelevance y MATH-500. Frente al profesor de 3B, el estudiante de 0,5B ofrece un coste de inferencia mucho menor a cambio de menor capacidad general.

## Limitaciones y advertencias

- La metrica de Irrelevance cae de 66,93% a 45,72%, lo que indica que el adaptador tiende a invocar herramientas cuando no deberia en mas casos que el modelo base; la abstención declarada no se traduce en mejora de esta metrica.
- MATH-500 baja de 15,80% a 13,60%, y xLAM ETC y FNA tambien descienden ligeramente, por lo que el adaptador no mejora de forma uniforme.
- El modelo base es de 0,5B, con capacidad de razonamiento y conocimiento limitada; no es adecuado para tareas complejas de matemáticas o codigo.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta evaluado.
- La licencia no esta especificada en la model card; antes de uso comercial debe verificarse la licencia del modelo base Qwen2.5 y contactar con el autor.
- Riesgo de alucinacion en argumentos de funciones y en nombres de herramientas, inherente a un modelo de este tamano.
- Las evaluaciones usan scripts propios del autor y agregados especificos del estudio, no comparables directamente con resultados publicos de BFCL o xLAM.
- El repositorio pesa 0,0 GB y contiene solo el adaptador; no es un modelo autonomo y requiere cargar Qwen2.5-0.5B-Instruct.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd880-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Articulo citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
