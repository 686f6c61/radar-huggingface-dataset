# StickmanCharles/Aiken-Coder-7B-v2.2

## Resumen
Aiken-Coder-7B-v2.2 es un ajuste fino de Qwen2.5-Coder-7B-Instruct desarrollado por Charles Tao (StickmanCharles, EchoForge) para escribir Aiken, el lenguaje de contratos inteligentes de Cardano. El modelo se obtiene mediante QLoRA (NF4, rango 32, alpha 64) sobre 1.906 ejemplos de codigo Aiken que compilan bajo Aiken v1.1.24 y stdlib v2.2.1, procedentes en su mayoria del dataset AmiBening/cardano-aiken-stdlib-v2-1 y de repositorios oficiales de aiken-lang.

El problema que aborda es la escasez de codigo abierto actualizado para Aiken v1.1 y la stdlib v2: la mayor parte del codigo Aiken disponible en linea corresponde a versiones anteriores de la biblioteca estandar, y el modelo base sin ajustar no escribe sintaxis Aiken valida en ningun caso (0 aciertos de 30 en el examen del autor). El ajuste consigue que el modelo produzca codigo que compila en algunos casos, pero con un rendimiento modesto: pasa 6 de 30 tareas del examen privado de Aiken, incluso por debajo de las 7 de la version v1.

Es relevante ahora como caso de estudio de un ajuste muy especializado sobre un modelo de 7B y de sus limites: el autor publica los numeros de forma transparente y detiene el entrenamiento en esta version. La model card advierte explicitamente de que es un lanzamiento de investigacion y no debe utilizarse para desplegar contratos que manejen fondos reales sin revision y auditoria.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct); ajuste fino QLoRA NF4 (rango 32, alpha 64) sobre proyecciones de atencion y MLP |
| Parametros totales | 7B (modelo base Qwen2.5-Coder-7B-Instruct; pesos del adaptador no detallados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M; adaptador LoRA en PEFT |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter/ en PEFT) y GGUF (Aiken-Coder-7B-v2.2-Q4_K_M.gguf); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros, y se ajusta con QLoRA en cuantizacion NF4, rango 32 y alpha 64, aplicando los adaptadores a todas las proyecciones de atencion y MLP. La perdida se calcula solo sobre las respuestas (loss on answers only) durante 2 epocas. El objetivo declarado es Aiken v1.1 con la biblioteca estandar v2.2.1.

El conjunto de datos consta de 1.906 ejemplos de entrenamiento y 211 de validacion, divididos por pregunta, con el codigo verificado por el compilador (Aiken v1.1.24, stdlib v2.2.1). Las fuentes son: 1.473 ejemplos de AmiBening/cardano-aiken-stdlib-v2-1 (MIT) filtrados por compilacion correcta; 106 de aiken-lang/stdlib; 90 de aiken-lang/aiken; 41 de aiken-lang/site; y 180 de arreglo de errores (codigo valido roto con un cambio pequeno y el error del compilador como senal). La regeneracion de v2.2 respecto a la vista previa v2.1 elimina el codigo de proyectos que importan paquetes de terceros (vodka, mocktail, modulos propios de FluidTokens) porque el modelo aprendia esas dependencias como si fueran de la biblioteca estandar y fallaba al importarlas.

## Capacidades
- Generacion de codigo Aiken para funciones, validadores simples y validadores con varias comprobaciones.
- Generacion de texto y conversacion multiturno en ingles (etiqueta conversational y pipeline text-generation).
- Ajuste especifico para errores de compilacion: el conjunto incluye 180 pares de correccion de errores con el diagnostico del compilador.
- Soporte de despliegue local via GGUF Q4_K_M y Modelfile para Ollama; adaptadores LoRA en PEFT.
- Capacidad de tool calling, agentes o vision: no disponible en la informacion proporcionada (el modelo hereda el formato de chat de Qwen2.5-Coder-7B-Instruct, pero no se documenta uso de herramientas en la ficha).
- Capacidades multilingues: limitadas al ingles segun la metadata.

## Casos de uso
- Asistente de desarrollo en Aiken dentro de un editor: completar funciones y validadores sencillos en ingles, aprovechando que el modelo compila en tasas superiores al modelo base (6 de 30 frente a 0 de 30).
- Generacion de borradores de validadores Cardano: el modelo produce plantillas de validadores con comprobaciones basicas que el desarrollador revisa y audita antes de llevarlas a produccion.
- Correccion de errores de compilacion: dado un codigo Aiken roto y el mensaje del compilador, el modelo ha sido entrenado con ese formato de par entrada-salida, adecuado para un asistente de depuracion.
- Educacion y ejemplos: generar fragmentos didacticos de Aiken v1.1 y stdlib v2.2.1 en documentacion o talleres, donde el coste de un error es bajo.
- Evaluacion de pipelines QLoRA: el repositorio incluye la curva de perdida y las metricas del examen, por lo que sirve como referencia para experimentos de ajuste fino de codigo en lenguajes poco representados.
- Prototipado rapido en entornos locales: el GGUF Q4_K_M y el Modelfile permiten ejecutarlo con Ollama en una maquina de desarrollo sin GPU de gran capacidad.
- No se recomienda para generacion automatica de contratos que gestionen fondos reales sin revision humana y auditoria, tal como advierte el autor.

## Benchmarks y rendimiento
Los unicos datos publicados son los de un examen privado de Aiken: 30 tareas con tests ocultos, corregidas con el compilador real (Aiken v1.1.24, stdlib v2.2.1), decodificacion greedy, un prompt por tarea, hasta 1.024 tokens nuevos, evaluado el 2026-12-04.

| Modelo | Aciertos (de 30) | Nivel 1 / 2 / 3 | Compilaciones | Perdida de test |
|---|:-:|:-:|:-:|:-:|
| Aiken-Coder 7B v1 | 7 | 7 / 0 / 0 | 7 | 0.342 |
| Aiken-Coder 7B v2.1 (vista previa, no publicada) | 7 | 7 / 0 / 0 | 8 | 0.257 |
| Aiken-Coder 7B v2.2 (este modelo) | 6 | 5 / 1 / 0 | 6 | 0.438 |
| v0 (3B), tal como se entreno | 2 | 2 / 0 / 0 | 2 | 0.540 |
| v0, tal como se publico | 0 | 0 / 0 / 0 | 0 | 0.754 |
| Qwen2.5-Coder-7B-Instruct sin ajuste | 0 | 0 / 0 / 0 | 0 | 0.798 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que perdida de test mas baja no implica mas aciertos (v2.1 tiene la menor perdida y empata con v1), que los 24 fallos de v2.2 son de compilacion (19 por nombres desconocidos de tipos, modulos o campos; 5 por errores de parseo) y que ninguna version ha superado una tarea de nivel 3.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada; el autor no publica estimaciones. El repositorio ocupa 5,0 GB; el unico cuantizado publicado es Q4_K_M.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor indica que la evaluacion se realizo en Colab, sin detallar el acelerador.
- Opciones de despliegue: Ollama mediante el Modelfile incluido; llama.cpp u otros motores compatibles con GGUF para el archivo Q4_K_M; PEFT/LoRA con el modelo base Qwen2.5-Coder-7B-Instruct para cargar adapter/. La etiqueta endpoints_compatible aparece en la metadata, pero no se detalla una configuracion concreta.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Aciertos en el examen de Aiken | Licencia | Disponibilidad |
|---|---|:-:|:-:|---|---|
| Aiken-Coder 7B v2.2 | 7B | no disponible | 6/30 | Apache-2.0 | Hugging Face (GGUF, LoRA, Modelfile) |
| Aiken-Coder 7B v1 | 7B | no disponible | 7/30 | Apache-2.0 | Hugging Face |
| Cardano-Aiken-by-Charles-Tao v0 | 3B | no disponible | 2/30 (0/30 publicado) | no disponible | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | 0/30 | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de comparativas con otros modelos especializados en Aiken en la informacion proporcionada.

## Limitaciones y advertencias
- Rendimiento bajo: solo supera 6 de 30 tareas del examen, todas de nivel 1 o 2; ningun modelo de la familia ha pasado nunca una tarea de nivel 3 (validadores con multiples comprobaciones).
- No mejora a la version anterior: v2.2 obtiene 6 aciertos frente a los 7 de v1, y el autor reconoce que "v2 no es mejor que v1".
- Principal modo de fallo: codigo que no compila, sobre todo por el uso de nombres inexistentes de tipos, modulos o campos de la stdlib v2.2.1; un modelo de 7B no llega a retener la ubicacion de cada simbolo de la biblioteca con tan pocos ejemplos.
- Datos escasos: solo 1.906 ejemplos de entrenamiento; los repositorios oficiales de aiken-lang aportaron 237, y la mayor parte del codigo Aiken disponible en linea apunta a la biblioteca estandar antigua.
- Sesgos: no se documentan sesgos especificos; al entrenarse solo con codigo Aiken y en ingles, las respuestas fuera de dominio o en otros idiomas no han sido evaluadas.
- Riesgo de alucinacion: alto en lo relativo a la API de la stdlib; el modelo puede inventar funciones o campos plausibles que no existen en stdlib v2.2.1.
- Restriccion de licencia: Apache-2.0 permite uso comercial, pero el autor indica explicitamente que no se deben desplegar contratos generados que manejen fondos reales sin revision y auditoria.
- Estado del proyecto: lanzamiento de investigacion y ultima version; el entrenamiento se ha detenido, por lo que no cabe esperar actualizaciones.
- Metodologia de evaluacion del autor: examen privado de 30 tareas, evaluado en Colab con decodificacion greedy y un solo prompt por tarea; no se han publicado resultados en benchmarks estandar.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v2.2
- Hugging Face (version v1): https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Hugging Face (v0, 3B): https://huggingface.co/StickmanCharles/Cardano-Aiken-by-Charles-Tao-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Aiken (lenguaje): https://aiken-lang.org
- Repositorio aiken-lang/stdlib: https://github.com/aiken-lang/stdlib
- Repositorio aiken-lang/aiken: https://github.com/aiken-lang/aiken
- Repositorio aiken-lang/site: https://github.com/aiken-lang/site
- Sitio del autor: https://stickmancharles.com
- Sitio de EchoForge: https://echoforgeef.com
