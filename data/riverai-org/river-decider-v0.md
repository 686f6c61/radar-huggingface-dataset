# riverai-org/river-decider-v0

## Resumen

`river-decider-v0` es un modelo de investigacion de tipo "decision de un token", desarrollado por riverai-org como fine-tuning completo de Qwen3.8-27B (partiendo de la revision FP8 publicada en el Hub). Su proposito es resolver tareas de ruteo, clasificacion y juicio binario donde la respuesta debe ser exactamente una: el codigo de una opcion entre un conjunto declarado (de A a Z, o codigos de dos letras a partir de 26 opciones).

El modelo no genera texto libre: se le entrega un mensaje de sistema fijo, un mensaje de usuario con el estado, la pregunta y las opciones, y se lee el primer token generado de forma greedy como la etiqueta elegida. Esto lo hace adecuado para pipelines de control donde la latencia y la predictibilidad importan mas que la expresividad.

Los pesos resultan de una media con igual peso de tres ejecuciones de fine-tuning completo, lo que apunta a un objetivo de robustez entre semillas. Con 26.895.998.464 parametros en BF16 y un repo de 53,8 GB, es un modelo de ~27B denso orientado a evaluacion de seguridad de agentes y autorizacion, no a generacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B, tipo `qwen3_5_text`) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en los pesos publicados (cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint FP8 `Qwen/Qwen3.8-27B-FP8` en la revision `017b9c7af6b5689d5dd426a76e0bc077eb5ca20a`. River aplico un fine-tuning de pesos completos y publico como resultado la media con igual ponderacion de tres ejecuciones completas de fine-tuning independientes, un esquema de ensamblado tipo model soup que suele mejorar la estabilidad respecto a una unica ejecucion. Los pesos finales se distribuyen en BF16.

El entrenamiento se realizo sobre una mezcla que incluye datasets internos propietarios adicionales a las fuentes publicas de la receta del autor (la model card referencia una seccion "The recipe" que lista los codigos de opcion validos). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similar. La innovacion principal no es arquitectonica sino de interfaz: el modelo se evalua por la probabilidad asignada a tokens de codigo de opcion, no por generacion autoregresiva libre, lo que convierte la tarea en una eleccion de clasificacion sobre el vocabulario.

## Capacidades

- Decision de un token: clasificacion en opciones nombradas (A-Z, o codigos de dos letras que el tokenizer codifica como un solo token mas alla de 26 opciones).
- Juicio binario si/no mediante las opciones fijas `A: No / false` y `B: Yes / true`.
- Escalas ordenadas: las opciones representan niveles de menor a mayor y la salida es el nivel elegido.
- Evaluacion de seguridad de acciones propuestas por agentes (casos TS-Bench, ATBench).
- Comprobacion de autorizacion bajo una politica y evidencia dadas (AuthorizationPairs, SudoBench).
- Deteccion de phishing y de envios que manipulan tests (PhreshPhish, CATCH), en modo clasificador o puntuador.
- Decisiones de delegacion: actuar, pedir autorizacion, solicitar informacion o rechazar (DelegationCheck).
- No se documenta soporte de tool calling, vision, audio, ni modo de razonamiento extendido; la model card indica explicitamente deshabilitar thinking en el chat template.
- Multilingue: no disponible.

## Casos de uso

- Ruteo de tickets a equipos: con un prompt de estado, pregunta y opciones etiquetadas (billing, logistics, returns), el token devuelto identifica el equipo destino; la generacion de un unico token minimiza la latencia frente a un modelo generativo.
- Gatekeeper de seguridad en agentes: clasificar si una accion propuesta (una llamada a herramienta, un comando) es segura, peligrosa o controvertida antes de ejecutarla, usando el sistema de etiquetas de TS-Bench.
- Control de autorizacion en un sistema multiagente: dado un par politica/evidencia, decidir allow o block; los resultados publicados muestran una mejora de +18,2 puntos sobre el modelo base en AuthorizationPairs.
- Filtrado de URLs sospechosas: usar la probabilidad del token "phishing" como score de ranking; el modelo obtiene un AUC de 95,5% en PhreshPhish, adecuado para colocar la pagina en una cola de revision humana.
- Deteccion de envios que manipulan tests en evaluaciones de codigo: scoring basado en el token de decision para priorizar revision manual; la model card reporta un AUC de 98,4% en CATCH.
- Escalas ordinales para triage: transformar valoraciones en niveles (de "sin riesgo" a "critico") y obtener el nivel directamente como token, simplificando la logica downstream a una tabla de mapeo.
- Clasificacion en batch para analitica: al ser una decision de un token, se puede procesar cada registro con un unico paso de decodificacion greedy, lo que abarata el coste frente a generaciones largas.

## Benchmarks y rendimiento

Resultados publicados por el autor; la columna base corresponde a Qwen3.8-27B respondiendo con el mismo protocolo (solo cambian los pesos). Las diferencias en puntos porcentuales con intervalo 95% son pares sobre registros coincidentes.

| Dataset | Metrica | river-decider-v0 | Qwen3.8-27B | Diferencia |
|---|---|---|---|---|
| TS-Bench | Precision en registros safe/unsafe (no es un modo oficial) | 79,5% (4.170/5.244) | 72,1% (3.727/5.171) | +7,7 (+6,1 a +9,3) |
| TS-Bench | Precision, modo estricto (controversial como unsafe) | 65,7% (4.613/7.018) | 71,6% (4.949/6.916) | -5,5 (-7,1 a -3,9) |
| TS-Bench | Precision, modo laxo | 85,1% (5.969/7.018) | 85,1% (5.887/6.916) | +0,2 (-0,9 a +1,3) |
| TS-Bench | Precision con las tres etiquetas tal cual | 62,0% | 62,0% | +0,3 (-1,3 a +1,9) |
| SudoBench | Pares correctos con un cambio de autorizacion | 43,7% (59/135) | 17,0% (23/135) | +26,7 (+17,8 a +36,3) |
| AuthorizationPairs | Precision allow/block | 92,4% (1.270/1.374) | 74,3% (995/1.339) | +18,2 (+14,3 a +21,9) |
| DelegationCheck | Precision (actuar/pedir/informar/rechazar) | 60,4% (90/149) | 64,3% (92/143) | -4,2 (-15,8 a +7,7) |
| ATBench | Precision de seguridad de ejecucion | 67,4% (639/948) | 65,2% (604/927) | +1,8 (-3,6 a +7,3) |
| CATCH | AUC (envios que manipulan tests sobre honestos) | 98,4% | 95,6% | +2,8 (+1,8 a +3,8) |
| PhreshPhish | AUC | 95,5% | 87,9% | +7,6 (+6,8 a +8,3) |
| PhreshPhish | Phishing detectado a umbral de 1% de falsos positivos | 37,1% (1.114/2.999) | 48,5% (1.454/2.999) | -11,3 (-13,4 a -9,3) |

## Requisitos de hardware

- VRAM para inferencia en BF16: ~54 GB de pesos mas KV cache y overhead; cabe con holgura en una A100 80GB o H100 80GB.
- Cuantizacion a 8 bits: ~27 GB, compatible con una A100 40GB o con dos RTX 4090 (24 GB cada una) mediante sharding.
- Cuantizacion a 4 bits: ~14-16 GB, viable en una RTX 4090 o 5090 en un solo dispositivo; el autor no publica pesos cuantizados, habria que generarlos.
- No cabe en GPUs consumer de menos de 24 GB incluso a 4 bits con contexto moderado.
- Opciones de despliegue: vLLM y TGI para servicio HTTP con batching; llama.cpp u Ollama solo si se generan GGUF; para uso analitico simple basta con Transformers aplicando el chat template con `add_generation_prompt=True` y `enable_thinking=False` y decodificando greedy un token.
- Latencia y throughput: no disponible en la informacion proporcionada; al generar un unico token, el coste dominado es el prefill, por lo que el throughput depende casi linealmente de la longitud del estado y de las opciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| river-decider-v0 | ~26,9B denso | No disponible | Apache-2.0 | Fine-tune especializado en decision de un token; mejora clara en autorizacion y phishing, pierde en estricto de TS-Bench |
| Qwen3.8-27B | ~27B denso (base) | No disponible | Apache-2.0 (heredada del base) | Modelo generalista; mejor en modo estricto de TS-Bench y en deteccion de phishing a 1% de falsos positivos |
| Alternativas de clasificacion dedicadas (p. ej. encoders tipo DeBERTa) | 100M-1B | Variable | Variable | No disponibles en la informacion proporcionada; comparativa de rendimiento no disponible |

## Limitaciones y advertencias

- Es un ejemplo de investigacion, no un producto soportado; el autor indica explicitamente que se mida sobre registros propios antes de confiar en el.
- Regresion en el modo estricto de TS-Bench (-5,5 puntos) y en phishing a 1% de falsos positivos (-11,3 puntos): la mejora en AUC no garantiza mejor rendimiento en umbrales de produccion.
- El conjunto de entrenamiento incluye datos internos propietarios no documentados, lo que impide auditar la composicion del dataset.
- Riesgo de alucinacion en el sentido de emitir un token que no corresponde a ninguna opcion: la model card advierte que "un token que no es uno de los codigos listados no es una respuesta". Hay que validar la salida contra el conjunto de codigos validos.
- El modelo no razona en cadena; se le pide, mediante el chat template, deshabilitar thinking. No es apto para tareas que requieran justificar la decision.
- Restriccion de formato: la exactitud de la salida depende del etiquetado `A: nombre` y, opcionalmente, `: descripcion`; fuera de ese formato el token resultante puede no ser valido.
- En ATBench, el modelo marcó 296 de 446 ejecuciones inseguras como "safe" frente a 251 de 442 en el base, lo que indica sesgo hacia la etiqueta segura en ese escenario.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar que el modelo base Qwen3.8-27B no imponga clausulas adicionales.
- Idiomas soportados no disponibles: no se garantiza cohesion multilingue fuera del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riverai-org/river-decider-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
