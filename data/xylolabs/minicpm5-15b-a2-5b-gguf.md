# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la distribucion cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, un LLM de arquitectura MoE dispersa (15.002.556.640 parametros totales, con aproximadamente 2.500 millones activos por token segun el sufijo A2.5B del nombre) publicado por OpenBMB y cuantizado por Xylolabs para su uso con llama.cpp. Esta pensado para agentes que se ejecutan en dispositivo (movil y PC), con soporte declarado para harnesses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy.

La relevancia de esta ficha concreta es practica: Xylolabs ofrece una escalera de cuantizaciones de 16 GB (Q8_0) hasta 3,9 GB (IQ1_M), con metricas de divergencia KL frente al BF16 en tres conjuntos (WikiText-2, chat y held-out) y una comprobacion de respuestas de 6 preguntas. La model card afirma que cualquier fichero cabe en una GPU de 24 GB con contexto de 32K, lo que lo situa en el rango de RTX 3090/4090 y GPUs de consumo de gama alta.

El modelo base se presenta como el mejor LLM por debajo de 20B en el indice AA-Index (puntuacion 11) y con certificacion de medalla de oro en la Olimpiada Matematica China 2026 (123/126), ademas de una autoevaluacion de 32 puntos en la IMO 2026. Licencia Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) dispersa |
| Parametros totales | 15.002.556.640 (~15,0B) |
| Parametros activos | ~2,5B (indicado por el sufijo A2.5B del nombre; cifra exacta no disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-cli de la model card) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_L, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_M, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere b12847 o superior) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts disperso de 15B parametros totales con aproximadamente 2,5B activos por token. La model card de Xylolabs no aporta detalles de la arquitectura interna (numero de capas, dimensiones, numero de expertos, mecanismo de enrutamiento) ni del proceso de entrenamiento; remite a la documentacion del modelo base. Los tags del repositorio incluyen dos referencias arXiv: 2506.07900 (MiniCPM Tech Report) y 2602.09003, que probablemente contienen la descripcion tecnica del entrenamiento, aunque su contenido no esta disponible en la informacion proporcionada.

La contribucion especifica de este repositorio es la cuantizacion. Xylolabs emplea ficheros etiquetados como MIX, con uso de imatrix (importance matrix) segun los tags, y publica una tabla de divergencia KL frente al GGUF BF16 de referencia en WikiText-2, chat y held-out, junto con una comprobacion de respuestas de 6 preguntas. El 17 de diciembre de 2026 se elimino el fichero BF16 completo (30,03 GB) del repositorio; las cuantizaciones no cambiaron.

## Capacidades

- Generacion de texto conversacional e instruction-following (el upstream es instruction-tuned).
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y 32 puntos en autoevaluacion de IMO 2026, por encima del corte de medalla de oro (29) segun la model card.
- Capacidades de agente y codificacion: la model card declara compatibilidad con harnesses como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y capacidades de work-agent y coding-agent.
- Diseno para agentes en dispositivo: inferencia local en telefonos y PC manteniendo los datos privados en el dispositivo.
- Soporte de contexto de 32K tokens.
- Capacidades multilingues: no disponible (los idiomas no estan listados en el repositorio).
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo locales: el modelo se integra en harnesses tipo Claude Code o Codex sobre un PC con GPU de 24 GB usando Q8_0 (16 GB) y contexto de 32K, permitiendo asistencia de programacion sin enviar codigo propietario a la nube.
- Asistente personal en portatil con GPU de consumo: con MIX-Q4_K_M (9,6 GB) o MIX-Q4_K_S (9,2 GB) cabe en una RTX 4090/3090 o en una GPU de 12 GB con contexto reducido, gestionando conversaciones multi-turno y tareas de productividad.
- Automatizacion de tareas administrativas con privacidad: al ejecutarse en el dispositivo, encaja en flujos donde los datos no pueden salir del equipo (documentos internos, correo, agendas) mediante un harness de agente.
- Resolucion de problemas matematicos y razonamiento tecnico: el rendimiento declarado en CMO/IMO lo hace adecuado para tutoria o generacion de explicaciones paso a paso en entornos educativos, siempre con verificacion humana.
- Prototipado rapido con llama.cpp: la escalera de cuantizaciones permite desplegar en CPU (IQ3/IQ2, 4-7 GB) para pruebas de concepto y subir a Q8_0 en produccion local sin cambiar de modelo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye accuracy-by-size.csv y BENCHMARKS.md, utiles para decidir el punto de equilibrio tamano/calidad (por ejemplo, Q4_K_M mantiene 6/6 en la comprobacion de respuestas con 9,6 GB, mientras que IQ1_M baja a 3/6 con 3,9 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo base en la informacion disponible (la model card cita AA-Index 11, CMO 2026 123/126 e IMO 2026 32 sin tabla comparativa completa). Si se publican metricas de cuantizacion de Xylolabs:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15,972 GB | 0,007007 | 0,006021 | 0,007679 | 6/6 |
| MIX-Q6_K | 12,680 GB | 0,008048 | 0,006247 | 0,008928 | 6/6 |
| MIX-Q5_K_M | 11,344 GB | 0,010731 | 0,007603 | 0,011200 | 6/6 |
| MIX-Q4_K_M | 9,617 GB | 0,021845 | 0,013910 | 0,021136 | 6/6 |
| MIX-IQ4_NL | 9,617 GB | 0,023991 | 0,015185 | 0,023468 | 6/6 |
| MIX-Q3_K_L | 7,500 GB | 0,072477 | 0,044586 | 0,069455 | 6/6 |
| MIX-IQ3_M | 7,365 GB | 0,077626 | 0,047075 | 0,074621 | 6/6 |
| MIX-IQ2_M | 5,579 GB | 0,216634 | 0,138380 | 0,224433 | 5/6 |
| MIX-IQ1_M | 3,941 GB | 0,805248 | 0,667559 | 0,873925 | 3/6 |

La divergencia KL crece de forma monotona al reducir precision; por debajo de Q4_K_M el incremento es pronunciado y en IQ1_M la comprobacion de respuestas cae a 3/6.

## Requisitos de hardware

- VRAM estimada: desde ~4 GB (IQ1_M, 3,9 GB) hasta ~16 GB (Q8_0, 16,0 GB) solo para pesos; anadir margen para cache KV con contexto de 32K.
- GPU recomendadas: la model card indica que todos los ficheros caben en una GPU de 24 GB con 32K de contexto; para 24 GB o mas recomienda Q8_0. En GPUs de 12-16 GB encajan Q4_K_M/Q5_K_M con contexto reducido.
- GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q8_0 y 32K; en GPUs de 12 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (b12847 o superior), con ejemplo `llama-cli -m MiniCPM5-15B-A2.5B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`. Otros runners compatibles con GGUF (Ollama, llama-cpp-python, servidores basados en llama.cpp) no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este, GGUF) | 15,0B totales / ~2,5B activos | 32K | AA-Index 11; CMO 2026 123/126; IMO 2026 32 (autoevaluacion) | Apache 2.0 | Hugging Face (GGUF de Xylolabs) |
| Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | La model card afirma que MiniCPM5 lo supera en capacidad global | no disponible | no disponible |
| Otros modelos <20B | no disponible | no disponible | MiniCPM5 se declara primero en AA-Index entre modelos <20B | no disponible | no disponible |

La comparativa se limita a lo que declara la model card; no hay datos verificables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4_K_M muestran un aumento marcado de la divergencia KL; IQ1_M e IQ2_XXS degradan la calidad de forma severa (answer check 3/6 y 4/6).
- Riesgo de aluhinacion no cuantificado en la informacion disponible; como todo LLM, requiere verificacion en tareas factuales y matematicas.
- Idiomas soportados no declarados: no se puede asumir buen rendimiento fuera de ingles y chino (la documentacion upstream incluye version en chino).
- El contexto de 32K es el usado en el ejemplo; no se confirma si el modelo soporta ventanas mayores.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos (LICENSE y NOTICE del repositorio).
- Requiere llama.cpp b12847 o superior; versiones antiguas pueden no cargar los ficheros MIX.
- El fichero BF16 de referencia fue eliminado del repositorio el 17-12-2026; para reproducir las metricas KL hay que usar el modelo base en BF16.
- Los datos de CMO/IMO y AA-Index son declaraciones del autor del modelo base, no verificaciones independientes en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003 (tag del repositorio, sin URL directa en la informacion)
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
