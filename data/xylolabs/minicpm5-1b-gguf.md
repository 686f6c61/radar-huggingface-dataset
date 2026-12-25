# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la distribucion en formato GGUF del modelo MiniCPM5-1B de OpenBMB, preparada por Xylolabs para su uso en llama.cpp y otros runtimes compatibles con GGUF. El modelo base es un transformer denso de aproximadamente 1.080 millones de parametros, disenado por OpenBMB como primer miembro de la serie MiniCPM5 y orientado a despliegue local, on-device y entornos con recursos limitados.

La relevancia de esta publicacion radica en que Xylolabs ofrece un conjunto amplio de cuantizaciones (desde Q8_0 hasta IQ2_XXS) generadas con matriz de importancia (imatrix) y, en algunos casos, con OBS/GPTQ, acompanadas de una evaluacion cuantitativa de la perdida de calidad frente al checkpoint BF16 mediante divergencia KL y grading de respuestas clave. Esto permite a desarrolladores elegir el equilibrio entre tamano en disco, memoria y fidelidad de forma informada.

El modelo soporta razonamiento hibrido mediante el modo think activable por plantilla de chat, y esta publicado bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales. El repositorio acumula mas de 22.000 descargas a fecha de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso |
| Parametros totales | 1.080.632.832 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens segun la model card (ejemplo con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, Q5_K_M, MIX-Q4_K_M, Q4_K_S, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, IQ3_M, IQ3_S, MIX-Q3_K_S, MIX-IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con matrices de importancia; cuantizacion híbrida MIX y OBS/GPTQ en algunos ficheros) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B es un transformer denso de 1.080 millones de parametros, disenado por OpenBMB para despliegue en dispositivo y escenarios con restricciones de memoria. Segun la informacion disponible de la model card upstream, el checkpoint final BF16 se ha sometido a post-entrenamiento con RL y OPD (on-policy distillation), y existen variantes adicionales: MiniCPM5-1B-SFT (solo SFT, antes de RL/OPD) y MiniCPM5-1B-Base (solo pre-entrenamiento). La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La aportacion especifica de esta publicacion de Xylolabs es el proceso de cuantizacion: las cuantizaciones se han generado con matriz de importancia (imatrix) para preservar los canales mas sensibles, y los ficheros MIX-IQ4_XS, MIX-IQ4_NL, MIX-Q4_K_M, MIX-Q6_K y Q8_0 fueron reconstruidos el 7 de diciembre de 2026 con OBS/GPTQ. La model card reporta la divergencia KL de cada cuantizacion frente al BF16 en tres particiones de texto de igual peso, lo que permite evaluar la degradacion de forma objetiva.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento hibrido con modo think integrado en la plantilla de chat, activable o desactivable mediante `enable_thinking`.
- Uso de herramientas (agentic tool use) y generacion de codigo, areas donde la model card upstream destaca como ventaja principal del modelo dentro de su clase de tamano.
- Razonamiento deliberado en tareas complejas cuando el modo think esta activo.
- Integracion en llama.cpp y runtimes compatibles con GGUF.
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo cabe en GPUs de 4 GB o superiores y en Apple Silicon con contexto de hasta 32K tokens, lo que permite ejecutar un chatbot privado sin envio de datos a la nube usando `MiniCPM5-1B-Q8_0.gguf` (1,15 GB).
- Agentes de codigo en el portatil: con soporte de tool calling y generacion de codigo, puede integrarse en flujos de edicion asistida o scripts de automatizacion ejecutados en llama.cpp b12847 o superior.
- Prototipado rapido de aplicaciones basadas en LLM: al tener cuantizaciones desde 388 MB (IQ2_XXS) hasta 1,15 GB (Q8_0), es adecuado para pruebas en equipos modestos antes de escalar a modelos mayores.
- Razonamiento con modo think en entornos sin GPU dedicada: activando `enable_thinking` se obtiene un modo de razonamiento deliberado para problemas de matematicas o logica en CPU, sacrificando latencia.
- Despliegue embebido y edge: el checkpoint Q4_K_M (688 MB) ofrece una relacion razonable entre calidad (KL 0,0314) y memoria, apto para Raspberry Pi, NUCs o mini-PCs con llama.cpp.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un CSV de precision y graficas de KL/top-1 por tamano, util para investigacion en metodos de cuantizacion (imatrix, GPTQ, IQ).
- Aplicaciones de escritorio tipo mascota de escritorio: la propia model card upstream menciona MiniCPM Desk Pet como ejemplo de uso con LLM local.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad de la cuantizacion (divergencia KL frente a BF16 y respuestas clave acertadas) para cada fichero GGUF:

| Cuantizacion | Tamano (bytes) | Media KL | Respuestas clave |
|---|---|---|---|
| Q8_0 | 1.153.137.728 | 0,0013 | 2/6 |
| MIX-Q6_K | 891.833.408 | 0,0042 | 3/6 |
| Q5_K_M | 786.813.760 | 0,0225 | - |
| MIX-Q4_K_M | 688.061.504 | 0,0314 | 3/6 |
| Q4_K_S | 667.804.256 | 0,0910 | - |
| MIX-IQ4_NL | 666.133.568 | 0,0425 | 4/6 |
| MIX-IQ4_XS | 638.927.936 | 0,0469 | 4/6 |
| MIX-Q3_K_M | 582.894.400 | 0,1620 | 3/6 |
| IQ3_M | 562.176.832 | 0,3024 | - |
| IQ3_S | 549.329.728 | 0,3429 | - |
| MIX-Q3_K_S | 548.073.280 | 0,2695 | 4/6 |
| MIX-IQ3_XS | 533.401.408 | 0,2858 | 4/6 |
| IQ3_XXS | 489.517.888 | 0,6240 | - |
| IQ2_M | 459.989.824 | 1,0908 | - |
| IQ2_S | 442.073.920 | 1,7406 | - |
| IQ2_XS | 408.933.184 | 3,0157 | - |
| IQ2_XXS | 388.657.984 | 4,0619 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card upstream menciona SOTA en la clase 1B y ventajas en agentic tool use, generacion de codigo y razonamiento, pero sin cifras directas accesibles en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: desde 388 MB (IQ2_XXS) hasta 1,15 GB (Q8_0) solo para los pesos; anadir el KV cache y overhead segun contexto.
- GPUs recomendadas: la model card indica que cabe en GPUs de 4 GB o mas y en Apple Silicon Macs; tambien puede ejecutarse en CPU con llama.cpp.
- Consumer GPU: si, cabe en cualquier GPU con 4 GB o mas (por ejemplo GTX 1650, RTX 3060, Apple M1), incluso con contexto de 32K segun la model card.
- Opciones de despliegue: llama.cpp (b12847 o superior), runtimes compatibles con GGUF y endpoints compatibles (tag `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ejemplo de invocacion de la model card: `llama-cli -m MiniCPM5-1B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados numericos de benchmarks publicos que permitan una comparativa cuantitativa fiable con modelos de la misma clase. La model card upstream menciona que MiniCPM5-1B alcanza SOTA en su clase (1B) frente a otros modelos open source de tamano similar, pero no se detallan los rivales concretos ni las cifras. No disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; al ser un modelo de 1B, es previsible una fiabilidad menor que la de modelos mas grandes en tareas abiertas.
- Los idiomas soportados no estan listados; la model card upstream esta en ingles y chino, pero no se garantiza el rendimiento en castellano sin evaluacion propia.
- Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) estan pensadas para uso con memoria muy limitada y presentan degradaciones de KL notables (por ejemplo, IQ2_XXS con KL 4,0619).
- Licencia Apache 2.0: permite uso comercial, pero el repositorio indica consultar los ficheros LICENSE y NOTICE por si hay avisos adicionales.
- El repositorio pesa 10,5 GB en total por contener todas las cuantizaciones; descargar solo el fichero necesario.
- Requiere llama.cpp b12847 o superior para el ejemplo de ejecucion.
- La model card menciona un changelog que reconstruye varios ficheros el 7 de diciembre de 2026; asegurarse de usar la version actualizada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Variante SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Variante Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- MiniCPM Tech Report (paper): https://arxiv.org/pdf/2506.07900
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- ModelScope (espejo de MiniCPM5-1B): https://www.modelscope.cn/models/OpenBMB/MiniCPM5-1B
