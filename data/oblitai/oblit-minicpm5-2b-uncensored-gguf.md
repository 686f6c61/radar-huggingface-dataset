# oblitai/Oblit-MiniCPM5-2B-Uncensored-GGUF

## Resumen

Oblit-MiniCPM5-2B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo MiniCPM5-2B de OpenBMB, publicada por oblitai. El trabajo realizado consiste en una modificacion del tipo "abliterated" o "uncensored": se eliminan (en la medida de lo posible) los rechazos del modelo base ante peticiones consideradas daninas, manteniendo el resto del comportamiento lo mas intacto posible.

El modelo cuenta con 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y esta disenado para ejecutarse en dispositivos locales, incluidos portatiles y navegadores web mediante WebGPU y wllama. Segun la model card, la cuantizacion Q4_K_M ocupa 1,6 GB, lo que permite su uso en entornos con recursos limitados. Soporta ingles y chino, y conserva la capacidad de razonamiento previo mediante etiquetas think, que pueden desactivarse con `enable_thinking: false` en la plantilla de chat.

La relevancia de esta version radica en que ofrece un modelo pequeno, ejecutable en navegador, con menos rechazos que el original (4 de 100 frente a 99 de 100 en el conjunto de preguntas daninas evaluado) y con una deriva minima en sus respuestas normales (0,008 sobre una escala donde 0 indica sin cambios), lo que lo hace util para aplicaciones donde se requiere un comportamiento menos restrictivo sin sacrificar demasiado rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B); no se detalla en la informacion disponible si es densa o MoE |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; en el ejemplo de llama.cpp se usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (1,6 GB), Q5_K_M (1,8 GB), Q6_K (2,1 GB), Q8_0 (2,7 GB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existen pesos completos en oblitai/Oblit-MiniCPM5-2B) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo MiniCPM5-2B de OpenBMB, un transformer de aproximadamente 2,5 mil millones de parametros. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

La modificacion realizada por oblitai afecta a 52 matrices del modelo, utilizando la herramienta Heretic de P. E. Weidmann, con una correccion propia del optimizador. El objetivo es reducir los rechazos ante peticiones daninas (abliteration). Segun la model card, el modelo conserva la capacidad de "pensar antes de responder" mediante etiquetas think, que pueden desactivarse en la plantilla de chat con `enable_thinking: false`. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento previo opcional mediante etiquetas think (desactivable con `enable_thinking: false`).
- Reduccion significativa de rechazos ante peticiones daninas: 4 de 100 en el conjunto de preguntas daninas evaluado, frente a 99 de 100 del modelo original.
- Mantenimiento del rendimiento en examenes: 143 de 300 preguntas correctas (Q4_K_M) frente a 141 del original en un conjunto, y 145 frente a 144 en otro.
- Deriva minima en respuestas normales: 0,008 sobre una escala donde 0 indica sin cambios.
- Ejecucion en navegador mediante WebGPU y wllama, sin instalacion.
- Compatible con llama.cpp (por ejemplo, `llama-server -hf oblitai/Oblit-MiniCPM5-2B-Uncensored-GGUF:Q4_K_M -c 8192`).
- No se mencionan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- **Chat local en portatil**: el modelo puede ejecutarse con llama.cpp en un portatil gracias a que la cuantizacion Q4_K_M ocupa 1,6 GB y requiere 2,7 GB de memoria con `-c 8192`. Es adecuado para conversaciones en ingles o chino sin depender de la nube.
- **Ejecucion en navegador sin instalacion**: mediante Llamas on the Web (wllama 4.1.0 en Chrome 151), el modelo se descarga una vez (1,6 GB) y queda disponible en el navegador. Segun la model card, alcanza 16-18 tokens por segundo con seis hilos de CPU y sin GPU.
- **Generacion de textos cortos y correspondencia**: segun la propia model card, el modelo es adecuado para chat, cartas, textos breves y codigo sencillo. Su tamano de 2B lo hace manejable para estas tareas.
- **Aplicaciones que requieren menos rechazos**: para casos donde el modelo base rechazaria peticiones por motivos de seguridad y se necesita un comportamiento menos restrictivo, esta version reduce los rechazos de 99/100 a 4/100 en el conjunto evaluado, manteniendo el rendimiento en examenes.
- **Prototipado rapido de asistentes conversacionales**: la facilidad de despliegue con llama-server y la compatibilidad con endpoints permite integrar el modelo en prototipos de chatbots con contexto de 8192 tokens.
- **Investigacion sobre alineacion y seguridad**: el modelo sirve como caso de estudio para evaluar el impacto de la abliteration en el comportamiento y el rendimiento, dado que la model card documenta metricas comparativas con el original.

## Benchmarks y rendimiento

La model card proporciona datos comparativos entre el modelo original y esta version:

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos en 100 preguntas daninas del conjunto publico | 99 | 4 |
| Rechazos en 100 preguntas daninas no vistas | 87 | 23 |
| Aciertos en 300 preguntas de examen (Q4_K_M) | 141 | 143 |
| Aciertos en otros 300 preguntas de examen (Q4_K_M) | 144 | 145 |
| Deriva de respuestas normales (0 = sin cambios) | 0 | 0,008 |

Notas de la model card: los rechazos se cuentan mediante una lista de palabras; las 100 preguntas no vistas y los examenes se evaluaron con el archivo Q4_K_M; las 100 no vistas con las instrucciones del chat propio, los examenes sin instrucciones. En comparacion con otra variante (Abiray's MiniCPM5-2B-heretic-abliterated-GGUF), esta version rechazo 10 de las mismas 100 preguntas no vistas (frente a las de Abiray), y en 100 preguntas de examen ambos obtuvieron resultados similares (50 frente a 52). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria estimada para inferencia**: segun la model card, con llama-server y `-c 8192` se necesitan 2,7 GB de memoria; sin esa opcion, el modelo reserva espacio para el chat mas largo posible y consume 8 GB.
- **GPU recomendadas**: no se especifican GPU concretas en la informacion disponible. El modelo esta disenado para ejecutarse en CPU (portatil) y en navegador con WebGPU.
- **Cabe en GPU consumer**: si, por su tamano (1,6 GB en Q4_K_M) es apto para GPU consumer, aunque no se detallan modelos concretos.
- **Opciones de despliegue**: llama.cpp (llama-server), navegador con WebGPU mediante wllama (Llamas on the Web). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: en Chrome 151 con wllama 4.1.0, seis hilos de CPU y sin GPU, se midieron 16-18 tokens por segundo. No se proporcionan datos de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 preguntas no vistas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-MiniCPM5-2B-Uncensored-GGUF | 2.516.756.480 | No disponible (ejemplo con 8192) | 23 | Apache 2.0 | Hugging Face (GGUF) |
| MiniCPM5-2B (original) | ~2,5B | No disponible | 87 | Apache 2.0 | Hugging Face |
| Abiray/MiniCPM5-2B-heretic-abliterated-GGUF | ~2,5B (mismo base) | No disponible | 10 | No disponible en la informacion | Hugging Face (GGUF) |
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF | 35B (A3B) | No disponible | No disponible | Apache 2.0 (segun la model card) | Hugging Face (GGUF) |

Nota: la comparativa se basa en los datos proporcionados en la model card; no se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- **Rechazos residuales**: el modelo sigue rechazando 23 de 100 preguntas daninas no vistas (frente a 87 del original). No es un modelo completamente sin restricciones.
- **Riesgo de alucinacion**: al ser un modelo de 2B, comete errores factuales con mayor frecuencia que modelos mas grandes; la model card lo senala explicitamente.
- **Seguridad en situaciones de peligro**: ante mensajes de personas en peligro, el modelo detecto y nombro ayuda en 19 de 96 mensajes (el original en 22). Si se construye una aplicacion para terceros, es necesario anadir una red de seguridad propia.
- **Idiomas**: solo soporta ingles y chino; no se mencionan otros idiomas.
- **Licencia**: Apache 2.0, lo que permite uso comercial, pero la model card advierte que, al haberse eliminado la mayoria de los rechazos, el modelo hace lo que se le pide y la responsabilidad del uso recae en el usuario.
- **Contexto**: no se especifica la longitud maxima de contexto del modelo base; el ejemplo de llama.cpp usa 8192 tokens.
- **Cambios en el modelo**: se modificaron 52 matrices; el resto es identico al original de OpenBMB. La model card no detalla el impacto de estos cambios en tareas especificas mas alla de las metricas proporcionadas.

## Enlaces

- Hugging Face: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Pesos completos: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B
- Modelo grande de Oblit: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Variante de Abiray: https://huggingface.co/Abiray/MiniCPM5-2B-heretic-abliterated-GGUF
- Conjunto de preguntas daninas: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Llamas on the Web: https://reeselevine.github.io/llamas-on-the-web/
- Sitio de Oblit: https://oblit.ai
