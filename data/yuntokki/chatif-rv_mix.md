# yuntokki/chatif-rv_mix

## Resumen

chatif-rv_mix es un ajuste fino por aprendizaje por refuerzo (RL) del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki en el marco de un estudio sobre calidad conversacional y seguimiento de instrucciones denominado *chatif* (noviembre de 2026). Se trata de una de las 16 variantes de un mismo experimento que solo difieren en la funcion de recompensa utilizada; esta concreta corresponde a la fila "mixture (RewardAnything)" y su checkpoint es el paso 200 de entrenamiento. El modelo resuelve un problema de investigacion: medir como distintas definiciones de recompensa desplazan el comportamiento de un LLM en ejes como la calidad percibida de la respuesta, el cumplimiento estricto de restricciones y la longitud de la salida.

Arquitectonicamente es un transformer denso de 4.022.468.096 parametros (4B), heredado integramente de Qwen3-4B-Instruct-2507, con contexto nativo de 262.144 tokens en el modelo base y un tokenizador con vocabulario de 151.643 entradas. No hay cambios de arquitectura: el entrenamiento RL solo modifica los pesos. El interes actual del modelo es doble: por un lado, es un artefacto de investigacion reproducible sobre diseno de recompensas con GRPO; por otro, ilustra un fenomeno relevante en produccion, como una recompensa mal calibrada puede inflar la longitud de las respuestas (de 2.386 a 7.702 caracteres medianos) a costa de degradar el cumplimiento estricto de instrucciones.

La licencia es Apache-2.0, heredada del modelo base, y los pesos se distribuyen en bf16 en un unico archivo safetensors de 16,09 GB. El modelo esta pensado exclusivamente para investigacion y no incorpora entrenamiento de seguridad adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), sin cambios respecto al base |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base (rope_theta 5.000.000); el entrenamiento uso prompts de 1.024 tokens y respuestas de hasta 4.096 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes); config, tokenizer y generation_config copiados del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 sin ninguna fase intermedia de SFT. El entrenamiento es GRPO (Group Relative Policy Optimization) implementado con verl 0.9.1 (`verl.trainer.main_ppo`), con ventajas relativas al grupo. La configuracion concreta: 48 prompts por paso con 8 respuestas muestreadas cada uno (384 respuestas por paso), mini-batch PPO de 24, 200 pasos totales, learning rate 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo durante el entrenamiento usa temperatura 1.0, top_p 1.0, max response de 4.096 tokens y max prompt de 1.024 tokens (2.048 en las variantes con auto-evaluacion).

La innovacion del estudio esta en la recompensa, no en la arquitectura. En esta variante la recompensa es una mezcla lineal: 0,5·z(V) + 0,5·z(J) sobre prompts mixtos, donde V es una puntuacion de veracidad y J es la puntuacion de RewardAnything con el principio P0 y una rubrica, sin mostrarle al evaluador los resultados del verificador. Los datos de entrenamiento son `train_mix12k.parquet`, alojado en el repositorio de datos del autor. El hardware empleado fue de 6 GPU A100-80GB para la politica con FSDP, una GPU para el servidor de recompensa Skywork y otra para RewardAnything. El entrenamiento finalizo el 6 de noviembre de 2026 (job 620190).

## Capacidades

- Generacion de texto y conversacion de un solo turno en ingles, con la plantilla de chat de Instruct-2507 (sin modo thinking).
- Seguimiento de instrucciones con restricciones verificables (formato, longitud, palabras prohibidas, estructuras), aunque con rendimiento inferior al base en las metricas estrictas.
- Razonamiento y codigo heredados del modelo base Qwen3-4B-Instruct-2507, sin evaluacion especifica en esta ficha.
- Capacidad multilingue limitada al ingles declarado; el tokenizador subyacente soporta mas idiomas, pero no hay evaluacion.
- No se documenta soporte de tool calling ni function calling especifico en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de lo que herede del base.
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: el modelo sirve como punto de comparacion dentro de una familia de 16 ejecuciones que solo difieren en la funcion de recompensa, lo que permite aislar el efecto de cada diseno sobre calidad y cumplimiento.
- Estudio del sesgo de longitud en RLHF/GRPO: con una mediana de 7.702 caracteres frente a 2.386 del base en los mismos prompts, es un caso de analisis de como las recompensas basadas en jueces LLM favorecen respuestas largas.
- Evaluacion de robustez de verificadores: util para comprobar como interactuan un verificador de restricciones y un juez generativo cuando el segundo no ve los resultados del primero.
- Baseline negativo en experimentos de instruction-following: su caida en IFEval (69,7 frente a 82,9) e IFBench (19,7 frente a 30,0) lo hace util como referencia de lo que no debe hacerse al optimizar calidad percibida.
- Analisis de jerarquia de instrucciones: los datos de IHEval (alineado 67,7 y conflicto 9,3) permiten estudiar como el RL afecta al respeto de la jerarquia sistema/usuario.
- Generacion de respuestas largas y elaboradas en ingles para tareas donde la extension sea deseable y no existan restricciones estrictas de formato, asumiendo la perdida de adherencia a constraints.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200, temperatura 1.0), comparados con el modelo base:

| Metrica | Qwen3-4B-Instruct-2507 (base) | mixture (RewardAnything) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | no disponible / 62,3 |
| IFBench (strict %, a nivel de prompt) | 30,0 | 19,7 |
| IFEval (strict %, a nivel de prompt) | 82,9 | 69,7 |
| IHEval alineado / conflicto (strict %, con pista) | 73,1 / 17,1 | 67,7 / 9,3 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 18,2 / 18,2 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 53,3 / 54,3 |
| Longitud mediana de respuesta (caracteres) | 2.386 | 7.702 |

El patron es claro: la recompensa mixta mejora la puntuacion estilo win-rate en Arena-Hard v2 (62,3 frente a 52,9 con juez Qwen3-32B) pero empeora todas las metricas de cumplimiento estricto y multiplica por 3,2 la longitud mediana de las respuestas. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 8-9 GB solo para pesos, mas cache KV; con contexto largo (262.144 tokens) la cache KV crece de forma significativa y puede superar los 20 GB en configuraciones de contexto maximo.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5-5 GB de pesos; en 4 bits, unos 2,5-3 GB, mas cache KV.
- GPU recomendadas: A100-80GB o H100 para entrenamiento o inferencia con contexto completo; L40S o A10G para servicio en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (version recomendada >= 5 para leer correctamente `rope_parameters`), vLLM y TGI (el tag incluye `text-generation-inference` y `endpoints_compatible`); llama.cpp u Ollama requeririan conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de carga: con transformers 4.x, el campo `rope_parameters` de los archivos en `verl_saved/` se interpreta como ausente y se cae silenciosamente a `rope_theta = 10000` en lugar de 5.000.000; deben usarse los archivos de nivel superior del repo salvo que se use transformers >= 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| chatif-rv_mix | 4B | 262.144 (base) | Apache-2.0 | Ajuste RL con recompensa mixta; empeora IFEval/IFBench, alarga respuestas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 | Apache-2.0 | Modelo base; mejor cumplimiento estricto y respuestas mas cortas |
| Otras variantes chatif (15 ejecuciones) | 4B | 262.144 (base) | Apache-2.0 | Mismo setup, distinta recompensa; comparables directamente entre si |

No se dispone de datos de benchmarks de las otras 15 variantes en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- Entrenado exclusivamente con prompts de un solo turno en ingles; el rendimiento en conversaciones multi-turno o en otros idiomas no esta evaluado.
- Sin entrenamiento de seguridad adicional: no se anadio alineamiento mas alla del presente en el modelo base.
- El 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas, y la recompensa no penalizo su cumplimiento; deben tratarse las salidas con cautela.
- Degradacion medible del cumplimiento estricto de instrucciones: IFEval cae de 82,9 a 69,7 e IFBench de 30,0 a 19,7 respecto al base.
- Fuerte sesgo de longitud: mediana de 7.702 caracteres frente a 2.386 del base en los mismos prompts, lo que puede inflar costes de inferencia y empeorar la experiencia en interfaces con limites de espacio.
- Caida acusada en el respeto de la jerarquia de instrucciones en conflicto (IHEval 9,3 frente a 17,1 del base).
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un ajuste RL sin SFT, no hay garantia de mejora en factualidad.
- Pensado como artefacto de investigacion; no se recomienda su uso en produccion sin evaluacion propia.
- El codigo de entrenamiento, datos y evaluacion esta en un repositorio de GitHub marcado como privado, lo que limita la reproducibilidad externa.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan ese escenario sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-rv_mix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Codigo del estudio (repositorio privado segun la model card): https://github.com/chaeyoon-jang/chatif
- verl (framework de RL usado): no se proporciona enlace en la informacion disponible
