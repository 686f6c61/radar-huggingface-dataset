# sand-steer/minicpm5-1b-sand-nudge

## Resumen

`minicpm5-1b-sand-nudge` es un artefacto de "steering vector" publicado por el usuario sand-steer, no un modelo entrenado de forma independiente. Contiene un unico vector float32 de 1.536 valores que actua como "empujon de pensamiento" (thinking nudge) para el modelo base `openbmb/MiniCPM5-1B` dentro del metodo SAND (Steerable Activation Nudge Decoding), descrito en el articulo arXiv:2612.35187 de John T. Halloran.

SAND aborda el coste de los modelos hibridos de razonamiento: en lugar de elegir a ciegas entre responder directamente (thinking-off) o generar una traza larga de razonamiento (thinking-on), decodifica dos borradores thinking-off —uno plano y otro con el vector sumado una sola vez en el token de inicio de respuesta— y acepta la respuesta si ambos coinciden; si discrepan, recurre a una fila thinking-on. El vector se obtiene en forma cerrada como diferencia de medias entre activaciones thinking-off y thinking-on sobre preguntas dificiles de GSM8K, en la salida de la capa 13 del decodificador, sin entrenamiento por gradiente ni modificacion de pesos.

Su relevancia es metodologica: demuestra que un desplazamiento de activacion de 1.536 dimensiones, aplicado en un unico punto de la red, permite enrutar dinamicamente el modo de razonamiento y recuperar buena parte de la precision de thinking-on con menor coste en tokens en modelos pequenos (1B) ejecutados en Apple Silicon con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de activation steering sobre transformer decoder-only (modelo base `openbmb/MiniCPM5-1B`); vector aplicado en la salida de la capa 13 |
| Parametros totales | 1B (modelo base); el artefacto contiene un vector de 1.536 valores float32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | EPL-2.0 (el modelo base conserva su propia licencia) |
| Formato de pesos | `nudge.npz` (vector float32) + `manifest.json` (formato `sand-nudge/1`); el modelo base en formato MLX |

## Arquitectura y entrenamiento

El artefacto no entrena pesos. El vector se calcula como diferencia de medias entre activaciones thinking-off y thinking-on en la salida de la capa 13 del decodificador, sobre preguntas dificiles del conjunto de entrenamiento de GSM8K. Se aplica una unica vez, en el token de inicio de respuesta del borrador thinking-off nudged, mediante `h_L <- h_L + alpha * vector`, con L = 13 y alpha = 0,9587 (fuerza 0,4: 0,4 veces la norma media de las activaciones thinking-off en la capa 13, dividida por la norma del vector).

La seleccion del vector (SAND pick) se hizo sobre el conjunto de validacion de GSM8K; segun la model card, nada se ajusto ni selecciono sobre MATH-500. El manifiesto incluye modelo, checkpoint, capa, fuerza, alpha y el hash del vector (`vec_sha`), que el paquete verifica al cargar. El metodo SAND completo decodifica dos borradores thinking-off (plano y nudged), compara respuestas y solo activa thinking-on cuando hay desacuerdo o no se extrae respuesta.

## Capacidades

- Generacion de texto y razonamiento matematico en el modelo base MiniCPM5-1B.
- Control dinamico del modo de razonamiento (thinking-off frente a thinking-on) mediante el vector de steering.
- Decodificacion con test-time compute adaptativo: solo se paga la traza larga cuando los dos borradores discrepan.
- Ejecucion en Apple Silicon mediante MLX (libreria `sand-steer[mlx,ui]`).
- Reproduccion de evaluaciones sobre GSM8K y MATH-500 niveles 1-4 con los comandos `sand-test` y `sand-eval-math500`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico con presupuesto de tokens ajustado: usar SAND para responder problemas de aritmetica tipo GSM8K con precision cercana a thinking-on (82,3% frente a 83,7%) sin disparar el coste en tokens en la mayoria de consultas.
- Evaluacion de tecnicas de activation steering: reproducir las filas QuickSAND del articulo con `sand-test` y `sand-eval-math500` para validar el metodo en un modelo de 1B antes de escalar a modelos mayores.
- Prototipado en portatil Apple Silicon: el articulo reporta ejecucion en un Apple M2 Pro con 16 GB, lo que permite experimentar con razonamiento hibrido sin GPU dedicada.
- Investigacion sobre enrutado de modos de razonamiento: comparar el comportamiento del modelo con y sin nudge (alpha = 0,9587) para estudiar cuando conviene pensar y cuando no.
- Integracion en pipelines de evaluacion de modelos pequenos: usar el manifiesto con hash para garantizar reproducibilidad del vector en experimentos comparativos.
- Demostracion interactiva: `sand-chat --model minicpm5-1b --nudge-from-hub sand-steer/minicpm5-1b-sand-nudge` ofrece una interfaz de chat con el nudge aplicado para inspeccionar cualitativamente las respuestas.

## Benchmarks y rendimiento

Resultados del articulo (una semilla, Apple M2 Pro con 16 GB). Los tokens son la media de tokens generados por pregunta.

| Benchmark | Thinking-off | Thinking-on | SAND | Tokens SAND vs thinking-on |
|---|---|---|---|---|
| GSM8K test (300 preguntas) | 65,0% | 83,7% | 82,3% | 2.495 vs 2.440 (102%) |
| MATH-500 niveles 1-4 (213 preguntas) | 56,8% | 87,8% | 84,5% | 4.242 vs 4.502 (94%) |

La precision QuickSAND reportada en la model card es de 84,0% en GSM8K y 85,9% en MATH-500 niveles 1-4; una decodificacion nueva puede diferir ligeramente por empates cercanos.

## Requisitos de hardware

- Modelo base de 1B: cabe en GPUs de consumo; el articulo lo ejecuta en un Apple M2 Pro con 16 GB de memoria unificada.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende de la cuantizacion del modelo base).
- GPUs recomendadas: no disponible; el flujo publicado esta orientado a Apple Silicon con MLX.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1B, aunque no se detallan modelos concretos.
- Opciones de despliegue: paquete `sand-steer` con backend MLX (`sand-chat`, `sand-test`, `sand-eval-math500`); vLLM, llama.cpp, Ollama o TGI no estan mencionados.
- Latencia y throughput: no disponibles; solo se reporta el numero medio de tokens generados por pregunta.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos o artefactos de steering en la informacion disponible. Como referencia interna del propio articulo, el modelo base en modo thinking-off obtiene 65,0% en GSM8K y 56,8% en MATH-500 niveles 1-4, frente a 83,7% y 87,8% en thinking-on y 82,3% y 84,5% con SAND.

## Limitaciones y advertencias

- El artefacto es un vector de steering, no un modelo autonomo: requiere el modelo base `openbmb/MiniCPM5-1B` y el paquete `sand-steer`.
- Los resultados provienen de una unica semilla y de un unico entorno (Apple M2 Pro, 16 GB); no hay datos de robustez en otros hardware o cuantizaciones.
- El vector se ajusto y selecciono exclusivamente con GSM8K; su transferencia a otros dominios o tareas no esta documentada.
- En GSM8K el coste en tokens de SAND es ligeramente superior al de thinking-on (102%), por lo que la ventaja de eficiencia no se cumple en ese benchmark.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia EPL-2.0 para el artefacto; el modelo base mantiene su propia licencia, que debe verificarse para uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigacion reciente, no un modelo con soporte de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sand-steer/minicpm5-1b-sand-nudge
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Articulo: https://arxiv.org/abs/2612.35187
- Codigo: https://github.com/johnhalloran321/sand-steer
- Coleccion de nudges: https://huggingface.co/collections/sand-steer/sand-nudges
