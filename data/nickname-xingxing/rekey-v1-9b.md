# nickname-xingxing/ReKey-v1-9B

## Resumen

ReKey-v1-9B es un adaptador LoRA publicado por nickname-xingxing que se monta sobre el modelo base Qwen/Qwen3.5-9B. Forma parte del trabajo de investigacion "ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation", aceptado en ICLR 2027, y corresponde al checkpoint de 9B reportado en las tablas 1 a 4 del articulo. Su proposito es la reflexion agentica sobre fotogramas clave (keyframes) dentro de un pipeline de generacion de video: el modelo recibe imagenes candidatas y decide si un keyframe es adecuado, corrigiendolo antes de pasar a la siguiente etapa.

El adaptador se entrena mediante destilacion on-policy auto-guiada por QAE, con rango 32, alpha 64 y precision float32, en el paso 2000. No es un modelo de generacion de video por si mismo, sino un componente multimodal de evaluacion y reflexion que se integra con el modelo base y con el benchmark ReKey-Bench. El repositorio pesa 0,3 GB y contiene unicamente los pesos del adaptador en formato safetensors, por lo que el modelo base debe descargarse por separado.

Su relevancia actual es doble: por un lado, documenta un metodo de aprendizaje por reflexion agentica aplicado a video; por otro, proporciona un punto de partida reproducible para investigar la evaluacion de keyframes con modelos de lenguaje multimodal de 9B parametros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo multimodal de lenguaje Qwen3.5-9B; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se publica en float32 y se recomienda cargar el base en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 para el adaptador; el uso del modelo base se rige por la licencia de Qwen3.5 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, r=32, alpha=64) |
| Libreria | peft (probado con transformers==5.5.4 y peft==0.19.1) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 0,3 GB |
| Modo de decodificacion recomendado | Greedy, con enable_thinking=False |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo multimodal de tipo imagen-texto (cargado con AutoModelForImageTextToText). El entrenamiento descrito en la model card es una destilacion on-policy auto-guiada por QAE, con LoRA de rango 32, alpha 64 y pesos en float32, detenido en el paso 2000. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal es el mecanismo de reflexion agentica sobre keyframes: el modelo evalua imagenes candidatas (una imagen inicial en el primer turno y el par de keyframe previo mas candidato en turnos posteriores) y produce una decision de reflexion. El prompt de reflexion para cada tarea del benchmark se distribuye en ReKey-Bench, en el campo prompt_text del fichero tasks_784.jsonl. El adaptador se fusiona con merge_and_unload tras cargarlo con PeftModel.

## Capacidades

- Evaluacion multimodal de imagenes: recibe una o dos imagenes junto con texto y emite una decision de reflexion sobre el keyframe candidato.
- Razonamiento de tipo agentico en un bucle de varios pasos, donde cada paso condiciona el siguiente keyframe.
- Generacion de texto y puntuaciones de evaluacion (accuracy y F1 sobre ReKey-Bench).
- Soporte de modo de pensamiento desactivable mediante enable_thinking=False, tal como recomienda la model card.
- Compatibilidad con el ecosistema transformers y PEFT (carga, fusion y descarga del adaptador).
- No se declaran capacidades de tool calling, function calling, audio ni vision general fuera del flujo de reflexion de keyframes.

## Casos de uso

- Reproduccion de resultados del articulo ReKey: cargar el adaptador sobre Qwen3.5-9B, fusionarlo y ejecutar las tareas de ReKey-Bench con los prompts de tasks_784.jsonl para obtener las metricas de las tablas 1 a 4.
- Filtrado de keyframes en pipelines de generacion de video: integrar el modelo como evaluador entre la generacion de un fotograma candidato y su aceptacion, rechazando o corrigiendo keyframes de baja calidad antes de continuar la sintesis.
- Investigacion en reflexion agentica: usar el adaptador como linea base de 9B para comparar metodos de auto-reflexion y destilacion on-policy frente a los modelos ReKey-v2-27B y ReKey-v2-9B.
- Evaluacion automatica de coherencia visual: dado un par de keyframes, el modelo emite una decision que puede usarse como metrica auxiliar en experimentos de video, complementando metricas como S_rect^I y S_imp^V.
- Prototipado academico con recursos limitados: al ser un adaptador de 0,3 GB sobre un base de 9B, permite experimentar con reflexion multimodal en una unica GPU de consumo sin entrenar desde cero.
- Construccion de benchmarks derivados: reutilizar el formato de prompts de ReKey-Bench para crear nuevas tareas de evaluacion de keyframes y medir la capacidad de reflexion del modelo en dominios propios.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| ReKey-Bench (tabla 1) | Acc. / F1 | 0,832 / 0,733 |
| ReKey-Bench (tabla 1) | S_rect^I / S_imp^V | 0,440 / 0,438 |
| T2V-CompBench | Media | 0,675 (Direct 0,492) |
| VBench-2.0 | Media | 0,639 (Direct 0,411) |

Los valores entre parentesis corresponden a la variante Direct indicada en la model card. No se han publicado en la informacion disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,3 GB y el modelo base Qwen3.5-9B en bfloat16 requiere del orden de 18 a 20 GB de VRAM, aunque este calculo no figura en la informacion proporcionada.
- GPU recomendadas: no disponibles en la model card; por tamano del base, cabria esperar GPU de 24 GB o superiores (por ejemplo, RTX 4090, A100, H100), pero no se confirma.
- Cabe en GPU de consumo: no confirmado; el base de 9B en bfloat16 no cabe en GPU de 16 GB sin cuantizacion, y no se documentan recetas de cuantizacion del adaptador.
- Opciones de despliegue: carga mediante transformers (AutoModelForImageTextToText) y peft (PeftModel con merge_and_unload); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReKey-v1-9B | Adaptador LoRA sobre base de 9B | No disponible | Acc. 0,832 / F1 0,733 en ReKey-Bench | Apache 2.0 (adaptador) | Hugging Face, 12 descargas |
| ReKey-v2-9B | No disponible | No disponible | No disponible; la model card lo describe como mas fuerte que v1 | No disponible | Hugging Face |
| ReKey-v2-27B | No disponible | No disponible | No disponible; la model card lo describe como el mas fuerte publicado | No disponible | Hugging Face |

La model card recomienda ReKey-v2-27B y ReKey-v2-9B para obtener los mejores resultados, reservando ReKey-v1-9B para reproducir el articulo. No se dispone de datos comparativos con otros modelos de reflexion de keyframes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere descargar y cargar Qwen/Qwen3.5-9B por separado.
- El uso del modelo base esta sujeto a la licencia de Qwen3.5, distinta de la Apache 2.0 del adaptador; conviene revisar ambas antes de un uso comercial.
- La model card no detalla sesgos, idiomas soportados ni riesgos de alucinacion; no hay informacion disponible al respecto.
- El modo de uso es muy especifico: un mensaje de usuario con las imagenes antes del texto, greedy decoding y enable_thinking=False; desviarse de esta configuracion puede degradar los resultados.
- Los prompts de reflexion dependen del benchmark ReKey-Bench (tasks_784.jsonl); fuera de ese conjunto no se garantiza el comportamiento.
- El repositorio tiene solo 12 descargas y 0 likes, por lo que el soporte de la comunidad y la validacion independiente son limitados.
- No se documentan recetas de cuantizacion ni despliegue en servidores de inferencia (vLLM, TGI, llama.cpp), lo que complica su uso en produccion.
- La model card indica que este checkpoint es para reproducir el articulo; para aplicaciones reales recomienda las versiones v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nickname-xingxing/ReKey-v1-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Articulo (arXiv): https://arxiv.org/abs/2612.45908
- Pagina del proyecto: https://lxh118.github.io/ReKey/
- Benchmark ReKey-Bench: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- ReKey-v2-27B: https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- ReKey-v2-9B: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
