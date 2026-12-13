# ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF

## Resumen
Liax-Epea-1.0-35B-A3B es un ajuste fino (fine-tune) de Qwen4-35B-A3B orientado a roleplay conversacional, publicado por ReXyleria unicamente en formato GGUF para llama.cpp. El modelo responde como el personaje definido en la tarjeta de personaje del system prompt en lugar de actuar como asistente general, y esta pensado principalmente para chino, con soporte secundario de ingles. El checkpoint original no esta publicado; este repositorio contiene solo las cuantizaciones.

Arquitectura Mixture-of-Experts derivada de Qwen4: 256 expertos enrutados con 8 activos por token, lo que explica la diferencia entre el nombre comercial (35B-A3B) y los 56.376.690.560 parametros reales del safetensors. El modelo base fue sometido a abliteration antes del ajuste con LoRA SFT/DPO fusionado en BF16, lo que reduce el comportamiento de rechazo respecto al Qwen4 original.

Es relevante ahora porque demuestra el flujo tipico de la comunidad: tomar un MoE grande, eliminar alineamiento de seguridad, especializarlo en personajes y distribuirlo en cuantizaciones con matriz de importancia (imatrix) y mediciones de KLD. La licencia Apache-2.0 facilita su reutilizacion, pero las advertencias de seguridad de la model card son explicitas y condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura llama.cpp `qwen4exp`), derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (aprox. 57B en el checkpoint fuente) |
| Parametros activos | 8 de 256 expertos enrutados por token (recuento de parametros activos no disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_S-Mix (con imatrix), Q4_K_M; proyector de vision F16 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint fuente en BF16 no publicado |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un transformer con capa MoE de 256 expertos enrutados de los que se activan 8 por token. El autor aplico abliteration al modelo base, despues un ajuste supervisado con LoRA y una etapa DPO, y fusiono el resultado en BF16. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del DPO.

La innovacion practica esta en el proceso de cuantizacion. El archivo Q4_K_S-Mix usa una imatrix calculada sobre el modelo Q8_0 con unos 230.000 tokens de texto mixto (chats de personajes en chino del dataset de ajuste, prosa general en chino e ingles, codigo, texto multilingue y formatos de tool-call y de etiquetas think). Cinco de los 10.240 expertos enrutados no se activaron durante la calibracion y se cuantizaron con importancia uniforme. Con el mismo layout, la imatrix reduce el KLD medio de 0,1358 a 0,0948. Las mediciones de KLD se hicieron con `llama-perplexity --kl-divergence` frente al GGUF BF16 sobre 16 fragmentos de 512 tokens de texto de tarjetas de personaje en chino; dos builds de llama.cpp con los mismos pesos difieren en torno a 0,012, por lo que diferencias menores son ruido de medida.

## Capacidades
- Generacion de texto conversacional en rol: interpreta al personaje descrito en la tarjeta de sistema y mantiene el registro del personaje.
- Conversacion multi-turno con contexto gestionado por llama.cpp (el ejemplo oficial arranca con 32.768 tokens de ventana).
- Capacidad de razonamiento expuesto mediante etiquetas think, con `--reasoning-format deepseek` en llama-server.
- Tool calling y formatos de function calling presentes en los datos de calibracion de la imatrix, aunque no se documenta su calidad tras el ajuste.
- Entrada de imagen opcional mediante el proyector `mmproj` F16, no evaluada despues del fine-tune.
- Multilingue limitado a chino e ingles; el chino es el idioma principal.
- No es un asistente general: no esta disenado para tareas de codigo, matematicas o recuperacion de conocimiento factual como uso primario.

## Casos de uso
- Roleplay de personajes en chino: el modelo adopta la identidad de la tarjeta de sistema y sostiene dialogos largos; es su proposito declarado y el escenario para el que se ajusto y se midio el KLD.
- Companero conversacional (companion) en aplicaciones de chat: adecuado por el tono de personaje y la ventana de contexto amplia, siempre con moderacion de entrada y salida y aviso al usuario de que interactua con una IA.
- Prototipado de narrativa interactiva: util para generar dialogos de personajes con consistencia de voz en ingles y chino, con temperatura 0,8 y top-p 0,95 como ajustes de referencia.
- Investigacion sobre abliteration y seguridad: permite estudiar como cambia la tasa de rechazo respecto a Qwen4-35B-A3B y medir el impacto en utilidad mediante KLD, usando las cuantizaciones publicadas.
- Evaluacion de cuantizacion MoE: los archivos con KLD y same top-p documentados sirven para comparar tecnicas de cuantizacion (imatrix frente a sin imatrix) en un MoE de 256 expertos.
- Despliegue local con VRAM limitada: gracias a `--n-cpu-moe` se pueden mantener los tensores de expertos en RAM del sistema y offload del resto a GPU, lo que permite ejecutarlo en una sola maquina de consumo con suficiente RAM.
- Generacion de dialogos con entrada de imagen: usando el mmproj se pueden crear personajes que reaccionen a imagenes, aunque el autor advierte que esta capacidad no se evaluo tras el ajuste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion:

| Archivo | Tipo | Tamano | KLD medio | Same top-p |
|---|---|---|---|---|
| Q8_0 | Q8_0 | 59,99 GB | 0,0214 | 92,2% |
| Q6_K | Q6_K | 51,31 GB | 0,0407 | 88,2% |
| Q5_K_M | Q5_K_M | 41,02 GB | 0,0564 | 86,0% |
| Q4_K_S-Mix | Q4_K_S con imatrix | 42,50 GB | 0,0948 | 82,3% |
| Q4_K_M | Q4_K_M | 36,08 GB | 0,1081 | 81,7% |

## Requisitos de hardware
- Memoria total necesaria: el tamano del archivo GGUF mas la cache KV, sumando RAM y VRAM. Todos los pesos de expertos deben cargarse aunque solo se activen 8 de 256 por token.
- Q8_0: 59,99 GB; Q6_K: 51,31 GB; Q5_K_M: 41,02 GB; Q4_K_S-Mix: 42,50 GB; Q4_K_M: 36,08 GB. El proyector de vision anade 0,90 GB.
- No cabe en GPUs de consumo de 24 GB en ninguna cuantizacion completa; requiere offload parcial.
- Estrategia recomendada por el autor: `-ngl 99 --n-cpu-moe <N>` para mantener los tensores de expertos en RAM del sistema y el resto en GPU. Con esta tecnica es viable en una RTX 4090 o similar con 64 GB o mas de RAM DDR5.
- Despliegue en servidor: A100 80 GB o H100 permiten cargar las cuantizaciones Q4 y Q5 completas en VRAM; Q8_0 necesita 80 GB solo para pesos mas cache KV.
- Opciones de despliegue: llama.cpp b13101 o superior (arquitectura `qwen4exp`), llama-server con `--reasoning-format deepseek`; no se documenta soporte en vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. Al ser MoE con 8 expertos activos, el coste por token es menor que el de un denso de 57B, pero el rendimiento depende del ancho de banda de memoria al repartir expertos entre RAM y VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liax-Epea-1.0-35B-A3B | 56,4B totales, MoE 8/256 | no disponible | Apache-2.0 | GGUF | Roleplay en chino, abliterated, sin benchmarks publicados |
| Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | Apache-2.0 | safetensors y GGUF de la comunidad | Asistente general alineado; rechaza peticiones daninas |
| Alternativas de roleplay abliteradas de la misma familia | no disponible | no disponible | variable | GGUF | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan comparar rendimiento con Qwen4-35B-A3B ni con otros modelos de roleplay.

## Limitaciones y advertencias
- El modelo base fue abliterated: el comportamiento de rechazo es menor que en Qwen4-35B-A3B, incluida la respuesta a peticiones daninas.
- No se aplico entrenamiento de seguridad infantil. No debe usarse con menores ni para generar contenido sexual con menores.
- Con una tarjeta de personaje humano, el modelo se identifica como humano; los despliegues deben informar al usuario de que interactua con un sistema de IA.
- Es obligatoria moderacion de entrada y salida en cualquier despliegue de cara al usuario.
- Riesgo de alucinacion no medido; al ser un modelo de rol, la precision factual no es un objetivo y no debe usarse como fuente de conocimiento.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Capacidad de vision no evaluada tras el fine-tune; el mmproj se ofrece solo como opcional.
- La licencia Apache-2.0 permite uso comercial, pero no exime de las obligaciones de moderacion ni de las advertencias de la model card.
- El checkpoint original no esta publicado, lo que limita la reproducibilidad del ajuste; solo se pueden reproducir las cuantizaciones a partir de los layouts y la imatrix documentados.
- Requiere llama.cpp b13101 o superior; versiones anteriores no soportan la arquitectura `qwen4exp`.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
- Checksums SHA256: https://huggingface.co/ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF/blob/main/SHA256SUMS
- Layout de tipos de tensor del Q4_K_S-Mix: https://huggingface.co/ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF/blob/main/layouts/Liax-Epea-1.0-35B-A3B-Q4_K_S-Mix.tensor-types.txt
- Directorio de layouts: https://huggingface.co/ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF/tree/main/layouts
