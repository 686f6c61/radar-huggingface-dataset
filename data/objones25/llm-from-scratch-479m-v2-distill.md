# objones25/llm-from-scratch-479m-v2-distill

## Resumen

`llm-from-scratch-479m-v2-distill` es un modelo de lenguaje de 478.553.760 parametros desarrollado por objones25 como proyecto educativo, entrenado desde cero y posteriormente sometido a un proceso de destilacion a nivel de secuencia. Se obtiene afinando el modelo `llm-from-scratch-479m-v2-sft` sobre respuestas generadas por OLMo 2 1B Instruct, que actua como profesor, de modo que el estudiante aprende a imitar el texto del profesor y no sus probabilidades (los dos modelos usan tokenizadores distintos).

La arquitectura es un transformer decoder-only con 20 capas, anchura de 1440, 20 cabezas de atencion con 4 cabezas key/value (atencion agrupada), MLP SwiGLU de 3840 de anchura, RMSNorm previa a cada subcapa, RoPE con base 10.000 y embeddings compartidos con la proyeccion de salida. El contexto maximo es de 2.048 tokens y el unico idioma declarado es el ingles.

Es relevante ahora por su valor didactico y como referencia reproducible: el autor publica codigo, diseno y resultados, y los pesos usan un formato propio que no carga con `AutoModel` de Transformers. La propia model card advierte de que la version SFT previa a la destilacion es la mejor opcion para uso real, porque esta variante repite texto con mas frecuencia. No cuenta con descargas ni valoraciones en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion agrupada (20 cabezas de atencion, 4 key/value), MLP SwiGLU, RMSNorm y RoPE |
| Parametros totales | 478.553.760 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) en formato propio del proyecto, con `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 20 capas con anchura 1440 y 20 cabezas de atencion, de las cuales 4 son cabezas key/value, lo que reduce el coste de memoria de la cache KV. Emplea MLP SwiGLU de 3840 de anchura interoperada, RMSNorm antes de cada subcapa, codificacion posicional RoPE con base 10.000 y comparte los embeddings de entrada con la proyeccion de salida. El tokenizador es un BPE a nivel de byte de 32.768 tokens, con `[PAD]` (id 1) usado como token de fin. La arquitectura y el tokenizador son identicos a los de la version v1 del proyecto.

El entrenamiento es un experimento educativo en dos fases. Primero se dispuso de un modelo base entrenado sobre `HuggingFaceFW/fineweb-edu` y afinado con `HuggingFaceTB/smoltalk` (fase SFT). Sobre esa version se aplico destilacion a nivel de secuencia: se tomaron 173.020 prompts de seis subconjuntos de `allenai/tulu-3-sft-mixture` (WildChat, Persona IF, Persona GSM, Persona Python, CoCoNot y OpenAssistant) y se generaron respuestas con `allenai/OLMo-2-0425-1B-Instruct` (revision `48d788ec`) muestreando con temperatura 0,7, top-p 0,95 y hasta 1.024 tokens. Se conservaron 167.133 respuestas que terminaban por si solas, no estaban vacias y no mencionaban OLMo, Tulu ni Ai2. El ajuste fue de 180 pasos con 256 filas de 2.048 tokens, learning rate con calentamiento en 50 pasos hasta 3e-5 y decaimiento coseno hasta 3e-6. No se reporta RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles con prompts de chat en formato `<|user|>` / `<|assistant|>` y parada mediante `[PAD]`.
- Conversacion de un solo turno y multi-turno dentro de la ventana de 2.048 tokens.
- Razonamiento basico y respuesta a preguntas de conocimiento general (ARC-Easy, HellaSwag, PIQA).
- Seguimiento de instrucciones heredado del conjunto de prompts de Tulu-3 (WildChat, Persona IF, CoCoNot).
- Resolucion de problemas aritmeticos sencillos derivados de Persona GSM (sin datos de benchmark de matematicas publicados).
- Generacion de codigo basica derivada de Persona Python (sin benchmarks de codigo publicados).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: el repositorio y el dashboard permiten reproducir el pipeline completo (tokenizador, preentrenamiento, SFT y destilacion) con trazabilidad de pasos y hiperparametros.
- Estudio de destilacion a nivel de secuencia: comparar el comportamiento de esta variante con el modelo v2 SFT usando las metricas publicadas (perdida sobre respuestas del profesor, tasa de finalizacion y de repeticiones) para validar tecnicas de destilacion entre tokenizadores distintos.
- Prototipado ligero de asistentes conversacionales en ingles: el formato de prompt y la ventana de 2.048 tokens permiten montar un chatbot de un solo turno en una GPU de consumo, aunque el autor recomienda el modelo SFT en su lugar.
- Evaluacion de pipelines de decodificacion: sus 478 millones de parametros y su codigo propio de generacion greedy lo hacen apto para probar estrategias de parada, longitudes maximas y penalizaciones antes de escalar a modelos mayores.
- Banco de pruebas de integracion con `huggingface_hub`: sirve para validar scripts de descarga, carga de pesos propios (`load_weights`) y tokenizacion con `tokenizers` sin depender de `AutoModel`.
- Generacion de respuestas cortas en tareas de clasificacion o extraccion mediante prompting, con coste de inferencia bajo y sin requisitos de licencia restrictivos (Apache 2.0).

## Benchmarks y rendimiento

| Modelo | ARC-Easy | HellaSwag | PIQA | Perdida en SmolTalk |
|---|---|---|---|---|
| Este modelo (v2 distill) | 46,5 % (44,5-48,5 %) | 36,4 % (35,5-37,3 %) | 65,9 % (63,8-68,1 %) | 1,2581 |
| v2 SFT, antes de la destilacion | 47,8 % (45,7-49,8 %) | 36,3 % (35,4-37,3 %) | 66,6 % (64,4-68,7 %) | 1,1522 |

Comparacion adicional sobre 200 prompts con decodificacion greedy y limite de 256 tokens:

| Metrica | v2 SFT | Este modelo |
|---|---|---|
| Perdida sobre las respuestas del profesor (nats por token) | 1,380 | 1,272 |
| Respuestas que terminan por si solas | 113 | 85 |
| Respuestas cortadas mientras se repiten | 60 | 86 |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,9 GB de pesos mas la cache KV. Con cuantizacion a 8 bits el peso ronda 0,5 GB y a 4 bits alrededor de 0,25 GB; estos valores son estimaciones a partir del numero de parametros, no datos publicados.
- La cache KV es reducida gracias a las 4 cabezas key/value: con 2.048 tokens de contexto ocupa del orden de decenas de MB, lo que permite contextos completos en tarjetas pequenas.
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, asi como en Apple Silicon con memoria unificada.
- GPU de centro de datos (A100, H100, L40S) no son necesarias para inferencia; solo tendrian sentido para reentrenar el modelo.
- Opciones de despliegue: no hay soporte de `AutoModel` ni de vLLM, TGI u Ollama publicado. La unica via documentada es el codigo propio del repositorio `objones25/llm-from-scratch-v2` en el commit `9c7d67d26a9f`, con `packedlm.convert.load_weights`, `packedlm.chat.format_prompt` y `packedlm.generate.generate_greedy`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (v2 distill) | 478,6 M | 2.048 | Apache 2.0 | Pesos en safetensors con codigo propio | Requiere el repositorio del proyecto para cargar |
| llm-from-scratch-479m-v2-sft | 478,6 M | 2.048 | Apache 2.0 | Pesos en safetensors con codigo propio | Mejor perdida en SmolTalk (1,1522) y mas respuestas bien terminadas; recomendado por el autor |
| OLMo 2 1B Instruct (profesor) | ~1.000 M | no disponible en la informacion proporcionada | Apache 2.0 | Pesos publicados en el Hub | Modelo de referencia usado como profesor para generar las respuestas de destilacion |
| llm-from-scratch-479m-v1 | ~478,6 M | 2.048 | no disponible en la informacion proporcionada | Pesos en el Hub | Misma arquitectura y tokenizador, primera version del proyecto |

## Limitaciones y advertencias

- El autor indica explicitamente que esta variante repite texto con mas frecuencia que el modelo SFT: sobre 200 prompts, 86 respuestas quedaron cortadas por repeticion frente a 60 en el SFT.
- La perdida en SmolTalk empeora tras la destilacion (1,2581 frente a 1,1522), y ARC-Easy y PIQA bajan ligeramente respecto al SFT.
- Es un proyecto educativo; no hay evidencia publicada de robustez, seguridad ni calidad en produccion.
- Solo soporta ingles; el resto de idiomas no esta cubierto declaradamente.
- La ventana de contexto es de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni tasas de error.
- Sesgos heredados de `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/smoltalk`, `allenai/tulu-3-sft-mixture` y de las respuestas del profesor OLMo 2 1B; no hay analisis de sesgos publicado.
- Los pesos no cargan con `AutoModel` de Transformers: requieren el commit `9c7d67d26a9f` del repositorio del proyecto, lo que complica el despliegue estandar.
- La licencia Apache 2.0 permite uso comercial, pero los conjuntos de datos de origen tienen licencias propias (ODC-BY-1.0 y Apache 2.0) que conviene revisar en funcion del uso previsto.
- No hay soporte publicado para tool calling, agentes, vision ni audio, lo que descarta escenarios que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/objones25/llm-from-scratch-479m-v2-distill
- Modelo base SFT: https://huggingface.co/objones25/llm-from-scratch-479m-v2-sft
- Version v1: https://huggingface.co/objones25/llm-from-scratch-479m-v1
- Profesor: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Codigo: https://github.com/objones25/llm-from-scratch-v2
- Dashboard: https://objones25.github.io/llm-from-scratch-v2/
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset de prompts: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
