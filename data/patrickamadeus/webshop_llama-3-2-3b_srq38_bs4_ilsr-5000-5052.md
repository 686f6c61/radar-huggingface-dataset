# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5000.5052 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra online con objetivos sinteticos. Lo publica el usuario patrickamadeus en Hugging Face y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones generadas a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 pesos reales en safetensors) y se entrena con supervisión completa sobre 20.207 filas: 15.678 filas expertas del dataset osunlp/early-experience y 4.529 filas de reflexion escritas por Qwen3.8-27B y filtradas con el modelo base. El checkpoint publicado corresponde a la actualizacion 5.000 de una programacion de 5.052, es decir, 0,99 epocas.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar como el aprendizaje por experiencia temprana mejora la toma de decisiones de un agente pequeno en tareas de navegacion web con recompensa escasa. El autor reporta una tasa de exito del 39,8% en su conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2: no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se mencionan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parametros, bf16, gradient checkpointing) del transformer decoder-only Llama-3.2-3B-Instruct. El entrenamiento se realizo con LlamaFactory en modo supervisado, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y batches de 4 filas (una por GPU). La perdida se calcula sobre cada turno del asistente en las filas multiturno.

Los datos combinan 15.678 filas expertas procedentes de las demostraciones humanas del dataset osunlp/early-experience (carpeta webshop) con 4.529 filas de reflexion generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas propuestas por el modelo base y ejecutadas en el entorno. Cada reflexion se conservaba solo si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la accion experta; se usaba la primera valida y se descartaba el estado si ninguna lo era. El checkpoint publicado corresponde a la actualizacion 5.000 de 5.052, equivalente a 0,99 epocas sobre 20.207 filas. No se incluye el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama-3.2-3B-Instruct.
- Actuacion como agente en el entorno WebShop: seleccion de acciones de busqueda, clic y compra a partir de observaciones textuales.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos.
- Aprendizaje por experiencia temprana: el modelo ha sido expuesto a reflexiones sobre consecuencias reales de acciones alternativas, lo que refuerza la seleccion de acciones.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion.

## Casos de uso

- Investigacion en aprendizaje por refuerzo y agentes: sirve como checkpoint de referencia para reproducir o comparar el metodo Early Experience en WebShop, ya que el autor documenta hiperparametros, datos y protocolo de evaluacion.
- Evaluacion de agentes en entornos simulados de comercio electronico: permite medir tasas de exito en episodios con objetivos sinteticos y catalogo de 1.000 productos, con hasta 15 pasos y temperatura 0,4.
- Generacion de datos de reflexion: el pipeline descrito (propuesta de acciones alternativas, ejecucion en entorno, filtrado con el modelo base) puede reutilizarse para construir datasets de experiencia en otros dominios.
- Baseline para ajustes finos con LlamaFactory: la receta (full fine-tune, bf16, ZeRO-2, lr 1e-05) es replicable en 4 x A100 40 GB y sirve de punto de partida para experimentos similares.
- Estudio de la brecha entre datos expertos y datos sinteticos: el modelo mezcla demostraciones humanas con reflexiones generadas por otro modelo, lo que permite analizar el impacto de cada fuente.
- Prototipado de agentes de navegacion web de bajo coste: con 3B parametros el modelo es desplegable en hardware modesto para pruebas de concepto, aunque su licencia y su especializacion limitan el uso productivo.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 39,8% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, objetivos sinteticos de verl-agent, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El propio autor advierte que el checkpoint se selecciono comparando sobre el mismo conjunto de test, por lo que la cifra es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB. No se publican cuantizaciones oficiales, por lo que habria que generarlas.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia de referencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama, aunque requeririan convertir los pesos safetensors a GGUF para las dos ultimas.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5000.5052 | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | no disponible en la informacion | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B (generador de reflexiones) | 27B (aproximado) | no disponible | Proposito general | no disponible | no disponible |

La comparacion con el modelo base es la mas relevante: este checkpoint anade especializacion en WebShop a costa de potencialmente degradar capacidades generales, y su tasa de exito del 39,8% no es directamente comparable con la del base porque este ultimo no se evaluo en el mismo protocolo en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para WebShop y su comportamiento fuera de ese entorno no esta caracterizado.
- Evaluacion optimista: el checkpoint se selecciono sobre el mismo conjunto de test usado para reportar la tasa de exito, sin conjunto de validacion separado.
- Desajuste de distribucion: el test usa objetivos sinteticos sobre un catalogo de 1.000 productos, mientras que el entrenamiento usa demostraciones humanas sobre el catalogo completo.
- Riesgo de alucinacion: inherente a un modelo de 3B ajustado con SFT; no se reportan medidas de calibracion.
- Sesgos conocidos: no disponibles en la informacion; hereda los del modelo base y los del dataset de demostraciones humanas.
- Idioma: no se documentan idiomas soportados; el entrenamiento se realizo presumiblemente en ingles (dataset WebShop), lo que limita su uso en castellano.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue productivo.
- Sin estado del optimizador: el repo solo contiene pesos, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Volumen de uso muy bajo (29 descargas, 0 likes): no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.5000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones (patrickamadeus/early-experience-srr_Qwen3.8-27B): https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
