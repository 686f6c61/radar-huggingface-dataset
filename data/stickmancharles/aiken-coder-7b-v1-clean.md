# StickmanCharles/Aiken-Coder-7B-v1-clean

## Resumen

Aiken-Coder 7B v1-clean es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct orientado a la generacion de contratos inteligentes en Aiken, el lenguaje de programacion de la plataforma Cardano. Lo desarrolla StickmanCharles (Charles Tao) bajo el paraguas de EchoForge y se publica como un experimento de ablacion: utiliza la misma base, la misma receta y los mismos hiperparametros que su predecesor Aiken-Coder 7B v1, pero entrena exclusivamente con respuestas cuyo codigo compila bajo Aiken v1.1.24 y stdlib v2.2.1.

El objetivo del experimento es responder a una pregunta concreta: si filtrar los datos para quedarse solo con codigo compilable mejora el rendimiento frente a mantener un volumen mayor de datos con ruido. El resultado es negativo: v1-clean aprueba 4 de 30 tareas del examen de Aiken frente a las 9 de v1, y su loss de test (0.733) es peor que el de v1 (0.584). El autor lo publica para que la comparacion sea verificable y repetible, y recomienda explicitamente usar v1 para escribir Aiken en produccion.

El modelo tiene 7.615.616.512 parametros, una ventana de contexto heredada de Qwen2.5-Coder y se distribuye en safetensors, GGUF (Q4_K_M) y un adaptador LoRA en formato PEFT. Su relevancia es doble: como herramienta especializada para el ecosistema Cardano y como caso de estudio metodologico sobre la seleccion de datos en fine-tuning de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct); ajuste mediante QLoRA |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M; adaptador LoRA en precision de entrenamiento (NF4 para el base durante el ajuste) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |
| Tamano del repositorio | 4.8 GB |
| Metodo de ajuste | QLoRA (NF4), rank 16, alpha 32, todas las proyecciones de atencion y MLP, loss solo sobre respuestas, 1 epoch |
| Dataset de entrenamiento | AmiBening/cardano-aiken-stdlib-v2-1 (MIT), filtrado a respuestas compilables |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de aproximadamente 7.600 millones de parametros. Sobre esa base se aplica un ajuste QLoRA con cuantizacion NF4, rank 16, alpha 32, adaptadores en todas las proyecciones de atencion y MLP, y calculo de loss unicamente sobre los tokens de respuesta. El entrenamiento se limita a 1 epoch.

La innovacion del experimento esta en los datos, no en la arquitectura. El dataset original AmiBening/cardano-aiken-stdlib-v2-1 contiene 10.838 ejemplos antes del split, de los cuales 5.824 (54%) incluyen codigo. v1-clean elimina toda respuesta cuyo codigo no compila bajo Aiken v1.1.24 y stdlib v2.2.1: solo el 32% del codigo del dataset compila, de modo que la version filtrada conserva 6.859 ejemplos y reduce las respuestas con codigo a 1.845 (27% del total). El modelo ve, por tanto, menos de un tercio del Aiken que vio v1. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo en Aiken para contratos inteligentes de Cardano, incluyendo funciones, tipos e imports del lenguaje.
- Generacion de texto conversacional y finalizacion de codigo en el dominio de Aiken.
- Razonamiento de codigo limitado: el modelo falla en las tareas de mayor nivel del examen de Aiken (0 aprobados en nivel 2 y 3, 4 en nivel 1).
- Capacidades de codigo general heredadas de Qwen2.5-Coder-7B-Instruct (no evaluadas de forma especifica en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre seleccion de datos en fine-tuning de codigo: v1-clean sirve como punto de comparacion controlado frente a v1 para estudiar si filtrar por compilabilidad mejora o degrada el rendimiento. Su valor es metodologico y reproducible.
- Generacion de esqueletos de contratos Aiken en entornos de prototipado: el modelo produce la forma sintactica de funciones y tipos Aiken, util para arrancar borradores que un desarrollador revisa y corrige manualmente.
- Educacion sobre sintaxis de Aiken: dado que v1-clean aprendio de codigo compilable, puede usarse para mostrar estructuras correctas de nivel basico (funciones simples), siempre con validacion del compilador por parte del usuario.
- Reproduccion de experimentos de ablacion: investigadores que quieran replicar el estudio pueden descargar el adaptador LoRA y el dataset filtrado para verificar las cifras publicadas.
- Evaluacion de pipelines de filtrado de datos: util como caso negativo de referencia al disenar heuristicas de limpieza de datasets de codigo (compilabilidad como criterio unico frente a volumen y diversidad).
- Integracion local en Ollama para pruebas de concepto: gracias al GGUF Q4_K_M y al Modelfile incluido, se puede desplegar en maquinas de desarrollo para experimentar con generacion de Aiken sin infraestructura dedicada.
- No recomendado para produccion de contratos que custodien fondos reales, tal como advierte el propio autor.

## Benchmarks y rendimiento

El unico benchmark publicado es el examen de Aiken del autor: 30 tareas con tests ocultos, evaluadas por el compilador real (Aiken v1.1.24, stdlib v2.2.1). Las tareas se mantienen privadas.

| Modelo | Ejemplos antes del split | Respuestas con codigo | Aprobados (de 30) | Nivel 1 / 2 / 3 | Compila |
|---|---|---|---|---|---|
| Aiken-Coder 7B v1 | 10.838 | 5.824 (54%) | 9 | 8 / 1 / 0 | 9 |
| Aiken-Coder 7B v1-clean | 6.859 | 1.845 (27%) | 4 | 4 / 0 / 0 | 5 |

Loss de test: 0.733 en v1-clean frente a 0.584 en v1, medido sobre preguntas reservadas que aun incluyen respuestas rotas (que v1-clean nunca vio), por lo que el autor advierte que la comparacion no es directa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que una diferencia de cinco tareas supera el ruido del examen (una o dos tareas), pero que se trata de una sola ejecucion por modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con cuantizacion Q4_K_M (tamano del repo 4.8 GB); en precision completa (fp16) en torno a 15 GB.
- GPU recomendadas: para fp16, A100, H100 o RTX 4090 (24 GB); para Q4_K_M, cualquier GPU consumer con 6 GB o mas de VRAM.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/StickmanCharles/Aiken-Coder-7B-v1-clean:Q4_K_M`), llama.cpp con el GGUF, y vLLM/TGI con los pesos safetensors o el adaptador LoRA sobre el base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Examen Aiken (de 30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiken-Coder 7B v1-clean | 7,6 B | no disponible | 4 | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Aiken-Coder 7B v1 | 7,6 B | no disponible | 9 | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |

El autor menciona que la model card de v1 incluye un leaderboard completo con ocho modelos externos y una nota sobre como interpretarlo. Esa informacion no se recoge en los datos disponibles para esta ficha.

## Limitaciones y advertencias

- Rendimiento inferior a su predecesor v1 en el dominio objetivo: 4 de 30 tareas frente a 9. El autor recomienda usar v1 para escribir Aiken.
- El filtrado por compilabilidad reduce drasticamente el volumen de datos de Aiken: de 5.824 respuestas con codigo a 1.845, lo que limita la exposicion del modelo a estructuras del lenguaje.
- El modelo aprende peor la forma sintactica de Aiken porque nunca ve codigo roto con estructura correcta; incluso las tareas de nivel 1 caen de 8 a 4 aprobados.
- El loss de test no es comparable directamente con el de v1 por diferencias en la distribucion de las preguntas reservadas.
- Resultados basados en una unica ejecucion por modelo; el autor reconoce que la diferencia supera el ruido del examen pero no hay repeticiones.
- Idioma limitado al ingles.
- Riesgo de alucinacion y de generar codigo Aiken no compilable: el propio autor advierte que no debe usarse para contratos que custodien fondos reales.
- Estado de publicacion: release de investigacion (ablacion), no un modelo de produccion.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas desaconsejan su uso en produccion para el dominio Aiken.
- Capacidades de tool calling, agentes y contexto largo no documentadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1-clean
- Modelo predecesor (recomendado por el autor): https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Leaderboard del examen de Aiken (en la card de v1): https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1#results-on-the-aiken-exam
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Lenguaje Aiken: https://aiken-lang.org
- Sitio del autor: https://stickmancharles.com
- EchoForge: https://echoforgeef.com
