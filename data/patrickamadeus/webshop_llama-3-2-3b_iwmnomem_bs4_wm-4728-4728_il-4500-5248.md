# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4500.5248` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario de Hugging Face `patrickamadeus`, orientado a la resolucion de tareas del entorno WebShop (compra online simulada). El modelo forma parte de un experimento de investigacion sobre "experiencia imaginada" (imagined experience), en el que se entrena primero con filas de modelo del mundo (world model) y despues con filas expertas de imitacion (imitation learning) del conjunto Early Experience de osunlp.

El checkpoint subido corresponde al paso 4.500 de un calendario de 5.248 pasos de la segunda etapa (IL), por lo que es una instantanea intermedia y no el modelo final del entrenamiento. El ajuste se realizo con LlamaFactory en precision bf16, con una longitud maxima de 4.096 tokens y un learning rate de 1e-5. Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (con configuracion, hashes de dataset y commit de git en el repositorio) mas que de un modelo de proposito general.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso), con 3.606.752.256 parametros totales segun los metadatos del Hub y un repositorio de 7,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; la del modelo base no se detalla en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo (full fine-tune) en dos etapas encadenadas mediante LlamaFactory SFT. La primera etapa, etiquetada `WM.4728.4728`, entrena con 18.911 filas de modelo del mundo que mapean (estado, accion) a la siguiente observacion; incluye transiciones expertas con la observacion real siguiente y alternativas generadas por el propio Llama-3.2-3B-Instruct en el simulador sin memoria (`MEMOSIM_MEMORY=none`). Esta etapa completa 1,00 epoch (4.728 pasos de 4.728). La segunda etapa, `IL.4500.5248`, parte de los pesos de la primera y entrena con 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`), alcanzando 1,15 epochs en el paso 4.500 de un calendario de 5.248 pasos.

Los hiperparametros documentados son: learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0. El nombre del checkpoint codifica la convencion `<benchmark>_<model>_<ARM>_bs<batch>_<LABEL>.<step>.<steps>`; un bloque con numeros iguales indica etapa finalizada, mientras que `IL.4500.5248` indica una instantanea intermedia. El lote efectivo es de 4 filas por paso (un paso equivale a una actualizacion del optimizador).

## Capacidades

- Generacion de texto y razonamiento en el dominio de WebShop: seleccion de acciones de compra (busqueda, clic en productos, seleccion de variantes, compra) a partir de observaciones textuales.
- Modelado del mundo: prediccion de la siguiente observacion dado un estado y una accion, gracias a la primera etapa de entrenamiento.
- Aprendizaje por imitacion de trayectorias expertas en el entorno WebShop.
- Soporte de conversaciones multi-turno heredado del modelo base Llama 3.2 3B Instruct.
- Capacidad multilingue: no disponible en la informacion proporcionada (el modelo base soporta varios idiomas, pero no se documenta para este ajuste).
- Tool calling / function calling: no documentado para este checkpoint.
- Capacidades de agente: orientado a agentes de un solo entorno (WebShop), con horizonte de 15 pasos segun la evaluacion reportada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes web: el modelo sirve como punto de partida reproducible para estudiar el efecto de entrenar con filas de modelo del mundo antes de la imitacion experta, comparando la rama `IWM` frente a la ablacion sin memoria.
- Evaluacion de politicas en WebShop: permite reproducir la evaluacion del autor (256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4) y obtener metricas de exito y puntuacion comparables.
- Generacion de datos sinteticos de transiciones: la etapa de modelo del mundo puede emplearse para proponer observaciones alternativas en el simulador y aumentar el conjunto de entrenamiento de otros agentes.
- Estudio de la brecha entre modelo del mundo y politica experta: al ser un checkpoint intermedio (paso 4.500 de 5.248), es util para analizar la curva de aprendizaje y el efecto de la segunda etapa sobre el rendimiento final.
- Base para ajustes especificos en entornos de comercio electronico simulados: su tamano de 3B permite iterar rapidamente en una sola GPU consumer con cuantizacion, aunque la cuantizacion no este documentada por el autor.
- Analisis de reproducibilidad: el repositorio incluye `resume/` con configuracion exacta, hashes de dataset y commit de git, lo que facilita auditorias de experimentos en publicaciones.

## Benchmarks y rendimiento

El autor reporta una unica evaluacion en WebShop (256 episodios, validacion al estilo de verl-agent, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4) con los pesos del paso 4.500 de 5.248:

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop (256 episodios) | Success rate | 48,4 |
| WebShop (256 episodios) | Score | 67,6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantizaciones no documentadas por el autor, pero aplicables por ser un Llama 3.2 3B estandar).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para inferencia comoda en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), y en 12 GB o mas en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, al tratarse de pesos safetensors de un Llama 3.2 3B estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6B | 4.096 (entrenamiento) | Success 48,4 / Score 67,6 | llama3.2 | Hugging Face (31 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | no disponible | llama3.2 | Hugging Face |
| Modelos de agente WebShop de osunlp (Early Experience) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face / GitHub |

La comparativa directa con otros ajustes especificos de WebShop no esta disponible en la informacion proporcionada. El modelo base Llama-3.2-3B-Instruct es el punto de referencia natural, pero no se reportan sus metricas en WebShop en la model card.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.500 de 5.248 en la etapa IL), no el modelo final del entrenamiento; su rendimiento puede diferir del modelo completo.
- El ajuste esta especializado en WebShop; fuera de ese dominio el comportamiento puede degradarse respecto al modelo base.
- El conjunto de evaluacion es pequeno (256 episodios) y con objetivos sinteticos, por lo que las metricas tienen alta varianza y no garantizan generalizacion a entornos reales.
- Riesgo de alucinacion en observaciones generadas por el modelo del mundo: las transiciones sinteticas de la etapa 1 pueden contener observaciones no realistas.
- Sesgos: no se documentan analisis de sesgo; hereda los del modelo base Llama 3.2 3B Instruct.
- Idiomas: no se documenta el soporte multilingue de este ajuste concreto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar los terminos completos antes de uso en produccion.
- No se documentan cuantizaciones oficiales ni resultados de tool calling, por lo que su uso en pipelines de agentes genericos no esta validado.
- El repositorio no incluye el estado del optimizador, solo los pesos; la reproducibilidad exacta del entrenamiento depende de la configuracion en `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Documentacion de Llama 3.2: https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_2/
