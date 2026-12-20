# Thuul/Decider-0.8B-mlx-2-4bit

## Resumen

Decider-0.8B-mlx-2-4bit es la version cuantizada a 2 y 4 bits en formato MLX safetensors del modelo Mapika/decider-0.8b, publicado por el usuario Thuul. No es un modelo conversacional: es un modelo de decision que recibe un contexto (texto o JSON), una pregunta y una lista de entre 2 y 255 opciones, y devuelve una probabilidad por opcion en un unico forward pass. Las probabilidades se extraen de los logits de las etiquetas de opcion en la ultima posicion del prompt.

El modelo parte de la pila de texto Qwen3.5 (tag `qwen3_5_text`) y se ha destilado y cuantizado en dos regimenes (2-bit y 4-bit) con escalas float32 para reproducir exactamente el comportamiento del build de navegador. El repositorio ocupa unos 0,5 GB, con `model.safetensors` de 529 MB frente a los 1.505 MB de los pesos bfloat16 originales (2,8 veces mas pequeno). Segun el autor, mantiene la precision del modelo de 16 bits dentro del ruido estadistico (84,2 % frente a 84,0 % en una prueba privada de 480 decisiones).

Su relevancia actual reside en que ofrece un clasificador de decisiones tipadas extremadamente ligero, multilingue (ingles, aleman, frances e italiano) y ejecutable en navegador o en motores propios que implementen la pila Qwen3.5, lo que lo hace adecuado para sistemas de enrutado, evaluacion de opciones y agentes que necesitan decisiones estructuradas sin generar texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (pila de texto `qwen3_5_text`), con cabeza de decision adicional (`decision_head.weight`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2-bit y 4-bit, cuantizacion afin con group size 32 y escalas/sesgos en float32 |
| Idiomas soportados | Ingles, aleman, frances, italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con metadatos `{"format": "mlx"}`; empaquetado uint32 para capas cuantizadas |
| Tamano del repositorio | 0,5 GB (model.safetensors 529 MB, tokenizer 20 MB) |
| Pipeline | text-classification |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 orientado a texto, adaptado como modelo de decision. Sobre la pila base se anade un tensor `decision_head.weight` que permite proyectar los logits hacia las etiquetas de opcion. Las capas lineales estan cuantizadas de forma afin (grupo de 32 valores, `w = scale * q + bias`) con escalas y sesgos en float32; el bloque `quantization` de `config.json` indica 4 bits por defecto y lista por nombre cada modulo en 2 bits. La tabla de embeddings (`embed_tokens`, 248.320 x 1024) se mantiene en 4 bits con redondeo al vecino mas cercano, sin destilar.

El entrenamiento parte de Mapika/decider-0.8b y utiliza el dataset `LocalLLaMA/typed-decisions`. El autor indica que el build se selecciono entre 57 builds trazados (16 ejecutados en Chrome y 41 simulados en PyTorch, unas 45 variantes distintas). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la preservacion de escalas en float32 para que la cuantizacion reproduzca exactamente el calculo `scale * (q - zp)` del build de navegador, manteniendo equivalencia numerica con el.

## Capacidades

- Clasificacion de decisiones tipadas: dada una pregunta y entre 2 y 255 opciones, devuelve una probabilidad por opcion en un solo forward pass.
- Preguntas de si/no y de eleccion multiple.
- Preguntas de puntuacion (score) con 2 a 10 niveles, requiriendo un forward pass por nivel.
- Entrada de estado en texto plano o en JSON.
- Multilingue en ingles, aleman, frances e italiano.
- No genera texto: es un modelo de clasificacion, no un modelo conversacional.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Enrutado de peticiones en un backend: dado un mensaje de usuario y una lista de intenciones candidatas, el modelo devuelve la probabilidad de cada una en un unico forward pass, lo que permite construir un clasificador de intenciones ligero sin generacion de texto.
- Evaluacion de opciones en agentes: cuando un agente necesita elegir entre varias acciones (herramientas, rutas, parametros), se le pasa el estado en JSON y la lista de acciones, y el modelo puntua cada una para seleccionar la mas probable.
- Moderacion y politicas de contenido: con un contexto y una pregunta de si/no, el modelo puede puntuar si un texto cumple una politica concreta, aprovechando su tamano reducido para ejecutarse en el navegador o en el borde.
- Sistemas de encuesta y puntuacion: para preguntas con 2 a 10 niveles (por ejemplo, valorar satisfaccion o riesgo), el modelo ejecuta un forward pass por nivel y produce una distribucion de probabilidad sobre la escala.
- Inferencia en navegador con WebGPU: el build de navegador asociado (399,4 MB) permite ejecutar el modelo en Chrome con WebGPU en equipos como un Apple M4 Max, util para aplicaciones client-side sin servidor.
- Motores propios en Rust u otros lenguajes: el formato MLX safetensors con nombres de tensor upstream y la cabeza de decision adicional facilita integrar el modelo en motores que implementen la pila Qwen3.5.
- Clasificacion multilingue en Europa: al cubrir ingles, aleman, frances e italiano, sirve para enrutado y decision en aplicaciones con usuarios de esos cuatro idiomas.

## Benchmarks y rendimiento

Los datos provienen de la prueba privada del autor de 480 decisiones, con una ejecucion por build, en Chrome/WebGPU sobre Apple M4 Max para los builds de navegador. El build MLX no ha sido servido aun por un motor; sus pesos se verificaron como numericamente identicos al build de navegador y se ejecutaron en PyTorch sobre los 20 prompts de `golden_set.json`.

| Modelo / build | Precision | Tamano | Notas |
|---|---|---|---|
| Decider-0.8B-mlx-2-4bit (build navegador equivalente) | 84,2 % (404/480) con loader opcional; 84,4 % (405/480) tal cual | 399,4 MB (navegador); 529 MB (MLX) | Prueba privada de 480 decisiones |
| Decider-0.8B 16-bit | 84,0 % (403/480) | 2.014,0 MB (navegador); 1.505 MB (bfloat16 upstream) | Referencia del autor |
| Laya typed-decisions fp16 | 51,0 % | 847 MB listados | Modelo de otro equipo, ejecutado en Chrome 158 / Apple M5 |
| Laya multilingual q4f16 | 47,1 % | 190 MB | Modelo de otro equipo |

El test paired no detecta diferencia significativa frente al modelo de 16 bits (p = 0,84 tal cual, p = 1,0 con loader). En el cuarto de prueba en ingles, estos pesos obtienen 83,3 % frente a 65,8 % de Laya. El autor advierte que el build se selecciono sobre los mismos 480 items, por lo que su puntuacion es optimista; el error estandar de una precision sobre 480 items es de aproximadamente 1,7 puntos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 0,5 GB y `model.safetensors` 529 MB, por lo que la huella de pesos es inferior a 1 GB en cuantizacion 2/4-bit.
- GPU recomendadas: no disponible; el build de navegador se ejecuto en Chrome/WebGPU sobre Apple M4 Max y los modelos comparables del benchmark en Apple M5.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano de pesos es plausible en GPU de consumo, pero no hay datos de ejecucion en RTX u otras.
- Opciones de despliegue: MLX (libreria declarada) y motores propios que implementen la pila Qwen3.5; el autor menciona un motor en Rust como ejemplo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo requiere un forward pass por decision en preguntas de eleccion o si/no, y un forward pass por nivel en preguntas de puntuacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (test privado 480) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider-0.8B-mlx-2-4bit | No disponible (base 0.8B) | No disponible | 84,2 % (navegador) | Apache-2.0 | Hugging Face, formato MLX safetensors |
| Mapika/decider-0.8b (16-bit) | 0.8B | No disponible | 84,0 % | No disponible en la informacion | Hugging Face, bfloat16 |
| Laya typed-decisions fp16 | No disponible | No disponible | 51,0 % | No disponible en la informacion | Benchmark archive / README del equipo |
| Laya multilingual q4f16 | No disponible | No disponible | 47,1 % | No disponible en la informacion | Benchmark archive / README del equipo |

Laya es un modelo encoder afinado para el benchmark publico typed-decisions en ingles; su tarjeta reporta 76,6 % en ese benchmark. La comparacion con Decider se realiza sobre la prueba privada del autor, donde tres cuartas partes de los items son en aleman, frances o italiano.

## Limitaciones y advertencias

- No es un modelo de chat ni genera texto; solo produce probabilidades sobre opciones.
- La puntuacion de 84,2 % es optimista porque el build se selecciono sobre el mismo conjunto de 480 items usado para medirlo.
- El archivo MLX no ha sido servido aun por un motor MLX ni por un motor Rust; la validacion se hizo en PyTorch desde los tensores almacenados sobre 20 prompts de `golden_set.json`.
- La comparacion con Laya procede del archivo de resultados del benchmark (Chrome 158, Apple M5), no de una reejecucion del autor, y cada modelo usa su propio formato de prompt o puntuacion.
- Cobertura linguistica limitada a ingles, aleman, frances e italiano.
- No se dispone de datos sobre sesgos, riesgo de alucinacion en el sentido habitual (al no generar texto), longitud de contexto maxima ni restricciones adicionales de licencia mas alla de Apache-2.0.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thuul/Decider-0.8B-mlx-2-4bit
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Build de navegador: https://huggingface.co/Thuul/Decider-0.8B-web-2-4bit
- Dataset: LocalLLaMA/typed-decisions (referenciado en la model card)
