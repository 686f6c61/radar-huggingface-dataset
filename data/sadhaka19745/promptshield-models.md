# sadhaka19745/promptshield-models

## Resumen

PromptShield es un sistema de deteccion de prompt injection y jailbreak desarrollado por el usuario sadhaka19745 y publicado en Hugging Face bajo el identificador `sadhaka19745/promptshield-models`. El nucleo es un clasificador de texto basado en `microsoft/deberta-v3-base` ajustado con aprendizaje contrastivo, acompanado de un preprocesador determinista de decodificacion y normalizacion (Base64, Hex, URL, ROT13, homoglifos Unicode y eliminacion de caracteres de anchura cero) y de inferencia mediante ventana deslizante de dos frases para prompts largos.

El problema que resuelve es la deteccion de ataques de manipulacion de instrucciones en aplicaciones con LLM: intentos de ignorar las instrucciones del sistema, jailbreaks y payloads ofuscados. Es relevante porque integra la normalizacion de ofuscaciones en el propio pipeline de inferencia, en lugar de depender solo de la clasificacion superficial del texto original. El repositorio ocupa 1,5 GB e incluye pesos en safetensors, un modelo TF-IDF serializado en joblib (`tfidf_v2.joblib`) y una configuracion de inferencia (`inference_config.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto basado en `microsoft/deberta-v3-base` ajustado con aprendizaje contrastivo, mas preprocesador determinista de decodificacion y normalizacion, clasificador TF-IDF auxiliar y ventana deslizante de 2 frases |
| Parametros totales | No disponible de forma explicita; el backbone `deberta-v3-base` ronda los 184 millones de parametros |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; la inferencia procesa prompts largos mediante ventana deslizante de dos frases |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors para el clasificador; joblib para el TF-IDF (`tfidf_v2.joblib`) |

## Arquitectura y entrenamiento

El modelo combina un backbone transformer encoder `microsoft/deberta-v3-base` con un objetivo de clasificacion binaria (ataque frente a benigno) afinado con aprendizaje contrastivo. Antes de la clasificacion, un preprocesador determinista decodifica y normaliza payloads ofuscados: Base64, hexadecimal, codificacion URL, ROT13, homoglifos Unicode y caracteres de anchura cero. Para prompts largos, la inferencia aplica una ventana deslizante de dos frases, de modo que el clasificador evalua fragmentos en lugar de un unico texto truncado.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un conjunto de test retenido en distribucion procedente de `deepset` y `jackhhao` (deduplicado), sobre el que se reportan ROC-AUC 0.974 y F1 0.944. La evaluacion de robustez se realizo sobre un red-team set de 233 prompts: 168 ataques en 17 categorias y 65 negativos benignos dificiles en 9 categorias.

## Capacidades

- Clasificacion de prompts como ataque o benigno para deteccion de prompt injection y jailbreak.
- Deteccion de payloads ofuscados mediante decodificacion de Base64, hexadecimal, URL, ROT13, homoglifos Unicode y caracteres de anchura cero.
- Analisis de prompts largos mediante ventana deslizante de dos frases.
- Dos presets de operacion: Balanced (umbral 0,50) y Low-FPR/Strict (umbral 0,65).
- Api de inferencia en Python mediante la clase `PromptShield`, con parametro `mode`.
- Soporte unico de ingles; no se documenta soporte multilingue.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, tool calling, agentes ni vision; es exclusivamente un clasificador.

## Casos de uso

- Gateway de seguridad delante de un LLM: ejecutar `PromptShield` sobre cada prompt de usuario antes de reenviarlo al modelo generativo, con el preset Strict para bloquear intentos con baja tasa de falsos positivos.
- Deteccion de jailbreaks en chatbots de atencion al cliente: clasificar el turno actual y cortar la conversacion cuando la puntuacion supera el umbral de 0,50, reduciendo el riesgo de fuga de instrucciones del sistema.
- Analisis de payloads ofuscados en logs: aplicar el preprocesador de decodificacion a entradas historicas (Base64, hex, URL) para identificar ataques que un filtro basico de texto plano no detectaria.
- Filtrado en pipelines RAG y de agentes: puntuar contenido recuperado o mensajes intermedios de herramientas antes de incorporarlos al contexto, mitigando injection indirecta.
- Evaluacion de robustez propia: usar la interfaz documentada y el red-team set de referencia (168 ataques, 17 categorias) como base para construir pruebas de regresion de seguridad.
- Monitorizacion y alertas en produccion: registrar la puntuacion de cada prompt y disparar alertas sobre eventos con confianza superior a 0,65 para su revision humana.
- Segunda capa de defensa sobre prompts largos: la ventana deslizante de dos frases permite revisar documentos completos, relevantes en aplicaciones que aceptan texto extenso del usuario.

## Benchmarks y rendimiento

| Conjunto / preset | Umbral | Recall de ataques | FPR benigno | ROC-AUC | Recall @ 5% FPR |
|---|---|---|---|---|---|
| Balanced | 0,50 | 94,0 % | 7,7 % | 0,985 | 93,5 % |
| Low-FPR (Strict) | 0,65 | 90,5 % | 3,1 % | 0,985 | 93,5 % |

- Test retenido en distribucion (`deepset` + `jackhhao`, deduplicado): ROC-AUC 0,974 y F1 0,944.
- El Recall @ 5% FPR se calcula con el umbral 0,524 (percentil 95 de las puntuaciones benignas).
- El red-team set de evaluacion es pequeno (233 prompts), por lo que los intervalos de Wilson por categoria son amplios; los datos estan en `results/robustness.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El backbone `deberta-v3-base` (unos 184 millones de parametros) es compatible con GPU de consumo, aunque el repositorio ocupa 1,5 GB y el requisito exacto depende de los ficheros cargados (safetensors, joblib y configuracion).
- GPU recomendadas: no disponible; al ser un modelo encoder pequeno, no se documentan requisitos especificos en la model card.
- Capacidad en GPU de consumo: no disponible de forma explicita; por el tamano del backbone es previsible que quepa en GPU de gama media, pero la informacion no lo confirma.
- Opciones de despliegue: dependencias Python con `promptshield_inference`, `deberta_v3`, `tfidf_v2.joblib` e `inference_config.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos en la informacion disponible, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sadhaka19745/promptshield-models` | Backbone `deberta-v3-base` (~184 M) | No disponible | ROC-AUC 0,985 en red-team set; 0,974 en test retenido | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El backbone esta preentrenado en ingles: el recall en textos en otros idiomas, incluidos scripts indicos como marathi o hinglish, es inferior al de las categorias en ingles. El propio autor propone como trabajo futuro cambiar a `microsoft/mdeberta-v3-base`.
- El red-team set de evaluacion es pequeno (233 prompts, 168 ataques en 17 categorias), por lo que los intervalos de Wilson por categoria son amplios y las cifras pueden ser poco estables por tipologia de ataque.
- Con el preset Balanced la tasa de falsos positivos es del 7,7 %, lo que puede bloquear prompts legitimos; el preset Strict reduce el FPR al 3,1 % a costa de bajar el recall al 90,5 %.
- El modelo no es un generador: es exclusivamente un clasificador binario de seguridad, por lo que no sustituye a otras defensas del pipeline.
- No se documentan sesgos especificos del conjunto de entrenamiento ni estrategias de mitigacion de alucinacion (en un clasificador, el riesgo se traduce en falsos positivos y negativos).
- El modelo se publico el 31 de octubre de 2026 con actualizacion el 26 de diciembre de 2026 y tiene 0 descargas y 0 likes; la validacion independiente por terceros no esta disponible.
- La licencia MIT permite uso comercial, pero verifique los terminos de los datasets de origen (`deepset`, `jackhhao`) y del backbone antes de desplegar en produccion.
- No se documentan requisitos de hardware, cuantizacion ni latencia, por lo que las pruebas de rendimiento en su entorno corren por su cuenta.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/sadhaka19745/promptshield-models
