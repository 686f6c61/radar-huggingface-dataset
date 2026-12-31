# Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora

## Resumen

`Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora` es un adaptador LoRA publicado por el usuario Nevyaro sobre el modelo base `Qwen/Qwen2.5-1.5B`, especializado en razonamiento matematico de nivel escolar (problemas de enunciado tipo GSM8K). El adaptador se entrena con un bucle GRPO (Group Relative Policy Optimization) implementado desde cero y una recompensa de coincidencia exacta sobre la respuesta final; el codigo, las predicciones y los resultados completos se publican en el repositorio `Nevyaro/grpo_from_scratch`.

El modelo resuelve un problema practico muy concreto: demostrar que el ajuste por refuerzo con recompensa verificable sobre un modelo de 1,5B parametros mejora de forma medible el razonamiento aritmetico en un dominio acotado. Segun la model card, la exactitud estricta en GSM8K test pasa de 64,5 % en el base a 73,2 % con el adaptador (+8,7 puntos, IC 95 % [+6,4, +11,1]), con mejoras tambien en MATH-500 (+6,0) y SVAMP (+6,5) y sin cambios claros en IFEval (-1,7, IC que cruza cero).

Es relevante ahora porque, en diciembre de 2026, sigue siendo poco frecuente encontrar recetas publicadas de extremo a extremo (prompt, bucle GRPO, recompensa, seleccion de checkpoint por validacion y evaluacion con intervalos de confianza) para modelos pequenos, reproducibles y con licencia permisiva. Su tamano (adaptador de en torno a 0,1 GB) y su dependencia de un prompt few-shot especifico lo convierten en una referencia didactica mas que en un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Qwen2.5-1.5B, PEFT); rango 32 |
| Parametros totales | No disponible en la informacion proporcionada (adaptador PEFT sobre un base de 1,5B; el tamano del repo es 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada para el adaptador; hereda la del base Qwen2.5-1.5B |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se publican en safetensors (16 bits tipico en PEFT). El base admite cuantizacion en carga (bitsandbytes, GGUF) pero no se documenta en la model card |
| Idiomas soportados | Ingles (`en`); el entrenamiento es en ingles (GSM8K) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |
| Modelo base | `Qwen/Qwen2.5-1.5B` |
| Dataset de entrenamiento | `openai/gsm8k` (train, excluyendo 500 preguntas de validacion y 11 solapadas) |
| Hiperparametros | 300 pasos, 4 preguntas x 8 respuestas por paso, temperatura 1,0, LR 5e-5, peso KL 0,04, una actualizacion por batch; checkpoint 250 seleccionado por validacion |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El adaptador no introduce cambios estructurales en el transformer del modelo base: se anaden matrices LoRA de rango 32 y se entrenan con GRPO, una variante de optimizacion de politica que estima la ventaja a partir de un grupo de respuestas muestreadas para cada pregunta. La recompensa es de coincidencia exacta sobre la respuesta final, lo que restringe la senal al acierto/error aritmetico y no penaliza la forma del razonamiento intermedio.

El entrenamiento se realizo en un unico bucle de 300 pasos, con 4 preguntas por paso y 8 muestras por pregunta (32 respuestas por actualizacion), temperatura 1,0, learning rate 5e-5 y un coeficiente de KL de 0,04 frente a la politica de referencia. La model card senala que el clipping estilo PPO nunca llego a activarse porque solo se hacian una actualizacion por batch en cada paso. El checkpoint se eligio por exactitud en un conjunto de validacion de 500 preguntas; el paso 250 fue el seleccionado. El conjunto de entrenamiento es GSM8K train sin esas 500 preguntas de validacion ni 11 preguntas solapadas.

La model card documenta un experimento posterior: reemplazar preguntas cuyas respuestas muestreadas eran todas correctas o todas incorrectas, con 3 semillas. Ese experimento elevo la mejor exactitud de validacion de 83,6 a 85,7, pero no supero al adaptador publicado en test (GSM8K 71,5 frente a 73,2), por lo que se mantuvo la version original. Los detalles estan en `results/v2.md` del repositorio.

## Capacidades

- Generacion de texto con foco en problemas aritmeticos de enunciado (nivel escolar) y cadenas de razonamiento que culminan en una respuesta final.
- Razonamiento matematico de varios pasos: sumas, restas, proporciones, problemas de tasas y variantes de planteo textual.
- Seguimiento de formato estricto inducido por el prompt few-shot del repositorio: la generacion se detiene con `</answer>` o al inicio del turno de usuario.
- Aprendizaje por refuerzo con recompensa verificable (GRPO + exact-match) como receta reproducible, replicable en otros dominios con recompensa programatica.
- Multiplataforma de inferencia via PEFT: se carga sobre el base con `PeftModel.from_pretrained`, con o sin fusión de pesos.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning en sentido amplio: no disponible; el adaptador esta ajustado a un patron de razonamiento corto con prompt few-shot fijo.
- Capacidades multilingues: no; el modelo se entrena y se evalua solo en ingles.
- Modo "pensar" explicito: no documentado.
- Vision o audio: no aplica (modelo de texto).

## Casos de uso

- Evaluacion comparativa de algoritmos RL para LLM: usar el adaptador y su base en el mismo harness (misma prompt few-shot, decodificacion greedy) para medir el delta atribuible a GRPO frente a SFT o DPO en un dominio con verificador deterministico. Las cifras con IC 95 % y el codigo publicado en `grpo_from_scratch` permiten reproducir el resultado.
- Aprendizaje y ensenanza de RLHF/RLVR: el adaptador sirve como punto de partida para quien quiere entender GRPO sin frameworks de alto nivel, ya que el bucle completo, el calculo de ventajas y la recompensa exact-match estan implementados y comentados en el repositorio.
- Prototipado de tutores de matematicas escolares: sobre un modelo de 1,5B se obtiene un asistente que resuelve problemas de planteo en formato paso a paso con salida delimitada por etiquetas `</answer>`, util en entornos con poco presupuesto de inferencia (una RTX 4090 o incluso una GPU de 8 GB con cuantizacion del base).
- Evaluacion de robustez fuera de dominio: usando MATH-500 (+6,0) y SVAMP (+6,5) como sondas de generalizacion, se puede estudiar si el refuerzo mejora el metodo de resolucion o solo memoriza patrones de GSM8K.
- Generacion sintetica de trazas de razonamiento matematico: las respuestas muestreadas con temperatura pueden usarse como candidatos para destilar un modelo mayor o para aumentar un conjunto de entrenamiento en tareas de aritmetica simple, filtrando por verificador.
- Base para experimentos de reward hacking y colapso de formato: comparar IFEval antes y despues (-1,7, sin cambio claro) ayuda a disenar pruebas de regresion cuando se ajusta por refuerzo con recompensa estricta.
- Benchmarking de infraestructura de inferencia: al ser un adaptador de ~0,1 GB sobre un base pequeno, es un caso de prueba comodo para medir latencia, throughput y sobrecarga de PEFT frente a pesos fusionados con vLLM o llama.cpp.

## Benchmarks y rendimiento

Resultados publicados en la model card, decodificacion greedy, exactitud estricta (%):

| Conjunto | Base Qwen2.5-1.5B | Adaptador | Diferencia (IC 95 %) |
|---|---|---|---|
| GSM8K test | 64,5 | 73,2 | +8,7 [+6,4, +11,1] |
| MATH-500 | 34,4 | 40,4 | +6,0 [+2,6, +9,4] |
| IFEval | 26,1 | 24,4 | -1,7 [-3,7, +0,4] (sin cambio claro) |
| SVAMP | 71,7 | 78,2 | +6,5 [+4,1, +8,9] |

Notas de lectura: IFEval no muestra mejora y su intervalo cruza el cero, por lo que no hay evidencia de degradacion significativa ni de ganancia en seguimiento de instrucciones. El experimento posterior con 3 semillas alcanzo 85,7 de mejor exactitud de validacion frente a 83,6, pero en test obtuvo 71,5 frente a 73,2 del adaptador publicado. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1,5B parametros; en fp16 ocupa aproximadamente 3 GB de pesos, mas KV cache y activaciones. El adaptador LoRA anade un consumo marginal (repo de 0,1 GB) y puede fusionarse con los pesos para eliminar la sobrecarga de PEFT.
- GPU recomendadas: cualquier GPU con 6 GB o mas en fp16; con cuantizacion 4 bits del base el requisito baja a 2-3 GB. A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo tendrian sentido en cargas de evaluacion en lote.
- Cabe en GPU de consumo: si, en RTX 3060/4060, RTX 3080/4080, RTX 4090 y GPUs integradas con 8 GB o mas de memoria unificada (Apple Silicon), con cuantizacion o fp16.
- Opciones de despliegue: Transformers + PEFT (ruta documentada en la model card), fusion de pesos y exportacion a GGUF para llama.cpp/Ollama (no documentado por el autor, pero factible al ser arquitectura Qwen2.5), vLLM o TGI tras fusionar el adaptador. Nota: la model card indica que se espera el prompt few-shot del repositorio `grpo_from_scratch`, por lo que el despliegue requiere portar `build_fewshot_prompt` y el conjunto de stop strings.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Cualquier cifra concreta requeriria medicion propia con la prompt few-shot (que alarga el contexto y por tanto incrementa el coste por token generado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora` | 1,5B base + LoRA r32 | No disponible para el adaptador (hereda del base) | 73,2 (test, greedy) | Apache-2.0 | Hugging Face, 28 descargas, 1 like |
| `Qwen/Qwen2.5-1.5B` (base) | 1,5B | No disponible en la informacion proporcionada | 64,5 (test, greedy) | Apache-2.0 | Hugging Face |
| Qwen2.5 matemáticos oficiales (p. ej. `Qwen2.5-Math-1.5B`) | 1,5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores LoRA GRPO comunitarios sobre Qwen2.5-1.5B | 1,5B base + LoRA | No disponible | No disponible | Variable segun autor | No disponible en la informacion proporcionada |

La comparativa solo puede ser rigurosa frente al propio modelo base, porque es el unico punto de referencia numerico documentado en la informacion proporcionada. Frente a `Qwen2.5-Math-1.5B` la comparacion natural seria GSM8K y MATH-500, pero no se dispone de esas cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Un unico entrenamiento sin dispersion de semillas: el autor no reporta variabilidad entre ejecuciones, por lo que el intervalo de confianza publicado proviene del set de test, no de repetir el entrenamiento.
- Dependencia fuerte de la prompt: la model card indica que el modelo espera el prompt few-shot del repositorio y los stop strings `</answer>` y `\nUser:`. Fuera de ese formato, el rendimiento puede degradarse de forma no medida.
- Dominio muy limitado: entrenado solo con problemas de matematicas de escuela primaria; puede producir razonamiento incorrecto y respuestas erroneas en cuanto se sale de ese patron.
- El clipping estilo PPO nunca se activo (una actualizacion por batch), de modo que el adaptador ilustra una version simplificada de GRPO, no la configuración completa.
- IFEval no mejora y el intervalo de confianza incluye el cero: no hay garantia de que el seguimiento de instrucciones genericas se mantenga intacto en produccion.
- No evaluado para seguridad: no hay analisis de sesgos, toxicidad, jailbreaks ni adherencia a politicas de contenido. Su uso en productos orientados al usuario requiere evaluacion propia.
- Idioma: solo ingles; no hay evaluacion multilingue ni en castellano.
- Longitud de contexto del adaptador no documentada; el prompt few-shot consume parte del presupuesto de contexto y la generacion tiene un limite de 400 tokens nuevos en el ejemplo del autor.
- Licencia Apache-2.0 heredada del base, pero el dataset GSM8K tiene sus propios terminos que conviene revisar antes de reutilizar sus datos derivados en productos comerciales.
- Solo 28 descargas y 1 like en el momento de la ficha: no hay validacion independiente por parte de la comunidad.
- El adaptador es un PEFT no fusionado; desplegarlo en servidores que no soportan LoRA en tiempo de carga exige fusionar pesos manualmente, lo que puede alterar el resultado si se hace con precision incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Codigo, predicciones y limites: https://github.com/Nevyaro/grpo_from_scratch
- Detalles del experimento posterior (v2): archivo `results/v2.md` en el repositorio anterior
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada
