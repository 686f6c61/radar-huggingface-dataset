# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5000.5248

## Resumen

`patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5000.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de compra online en el entorno WebShop. Lo publica el usuario de Hugging Face `patrickamadeus` como parte del proyecto `imagined-experience`, una linea de investigacion sobre entrenamiento de modelos de mundo (world models) para agentes.

El checkpoint se entrena en dos etapas secuenciales: primero con 18.911 filas de modelo de mundo (pares estado-accion que predicen la siguiente observacion) durante 4.728 pasos, y despues con 15.678 filas expertas de WebShop durante una programacion de 5.248 pasos, de la cual se publica una instantanea en el paso 5.000. El resultado es un modelo de 3.606.752.256 parametros con ventana de 4.096 tokens que alcanza un 42,2 % de exito y una puntuacion de 60,8 en 256 episodios de validacion de WebShop.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de SFT en dos fases (world model + imitation learning) sobre un modelo base pequeno, con configuracion, hashes de dataset y commit de git documentados en el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.606.752.256 parametros. El ajuste se realiza con LlamaFactory SFT en modo full fine-tune, con tasa de aprendizaje 1e-5, programacion coseno con un 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas con batch efectivo de 4 filas por paso. La primera (`WM.4728.4728`) cubre 18.911 filas de modelo de mundo sobre las filas compartidas del ablation IWM: transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct con el resultado devuelto por el entorno real; se completa 1,00 epoca en 4.728 pasos. La segunda (`IL.5000.5248`) usa 15.678 filas expertas publicadas en `osunlp/early-experience` (`webshop/expert_sft.jsonl`), con 1,28 epocas sobre una programacion de 5.248 pasos; los pesos publicados son la instantanea del paso 5.000. No se documenta RLHF ni DPO. El estado del optimizador no se sube al Hub; la carpeta `resume/` contiene la configuracion exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Planificacion de acciones en el entorno WebShop (busqueda de productos, seleccion de variantes, compra) mediante interaccion multi-turno.
- Prediccion de la siguiente observacion a partir de estado y accion (capacidad de modelo de mundo adquirida en la primera etapa).
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos de interaccion.
- Soporte de tool calling y function calling: no documentado de forma especifica para este checkpoint; hereda las capacidades del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Agentes de compra simulada en investigacion: el modelo actua como politica de un agente WebShop, generando acciones a partir de la observacion del entorno; es adecuado porque fue entrenado especificamente sobre transiciones y trayectorias expertas de ese benchmark.
- Evaluacion reproducible de world models: la primera etapa permite usar los pesos para estudiar la prediccion de observaciones futuras y comparar el efecto del entrenamiento de modelo de mundo frente a imitation learning puro.
- Linea base para experimentos de imitation learning: con 15.678 filas expertas y 5.248 pasos documentados, sirve como referencia de partida para ablaciones sobre datos, batch o programacion.
- Generacion de trayectorias sinteticas: el modelo puede proponer alternativas de accion cuyo resultado real se consulta en el entorno, alimentando un bucle de aumento de datos como el descrito en la etapa WM.
- Prototipado de agentes de bajo coste: con 3.600 millones de parametros y contexto de 4.096 tokens, cabe en GPU de consumo y permite iterar rapidamente en tareas de decision secuencial.
- Investigacion sobre planificacion con modelos de mundo: la combinacion de prediccion de observacion y politica experta facilita experimentos de busqueda o rollout interno sobre el estado del entorno.
- Docencia y replicacion de pipelines SFT en dos fases: la configuracion completa, los hashes y el commit estan publicados, lo que permite reproducir el entrenamiento paso a paso.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| WebShop | Tasa de exito | 42,2 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuacion | 60,8 | Mismas condiciones |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en bf16/fp16 (coincide con el tamano del repo); alrededor de 2,5-3 GB en cuantizacion de 4 bits y 4-4,5 GB en 8 bits.
- GPU recomendadas: A100, H100 o L40S para servido de alta concurrencia; RTX 4090 o RTX 3090 para inferencia en bf16 sin problemas.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en bf16 (RTX 3070/4060 Ti 8 GB) y en tarjetas de 6-8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; al ser un Llama 3.2 estandar, los formatos GGUF y los motores habituales son compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMrealshared (este) | 3,6 B | 4.096 | 42,2 exito / 60,8 puntuacion | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6 B | 128.000 (modelo base) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros agentes WebShop publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada al modelo base sin cifras publicadas.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a WebShop; su comportamiento fuera de ese dominio no esta evaluado y puede degradarse respecto al modelo base.
- Instantanea intermedia: los pesos corresponden al paso 5.000 de una programacion de 5.248, por lo que no es el checkpoint final del entrenamiento.
- Riesgo de alucinacion: como todo modelo de 3.600 millones de parametros, puede generar observaciones o acciones plausibles pero incorrectas; en el bucle de modelo de mundo esto se mitiga consultando el entorno real.
- Sesgos: no se documenta analisis de sesgos; hereda los del corpus de Llama 3.2 y de los datos expertos de WebShop.
- Idioma: la model card no declara idiomas soportados; el entrenamiento se realiza sobre datos en ingles de WebShop.
- Licencia: Llama 3.2 Community License, con las restricciones de uso comercial y atribucion de la licencia de Meta; revisar los terminos antes de uso en produccion.
- Reproducibilidad: el estado del optimizador no se publica, solo la configuracion, hashes y commit en `resume/`.
- Adopcion muy baja (28 descargas, 0 likes) y sin pipeline declarado en el Hub; no es un modelo con soporte comunitario.
- No hay informacion sobre cuantizaciones publicadas ni sobre latencia o throughput medidos.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (archivo `webshop/expert_sft.jsonl`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
