# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4_ILSR.5474.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4_ILSR.5474.5474 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea de WebShop, un entorno de compras online en el que un agente debe navegar un catalogo web y completar objetivos de compra expresados en lenguaje natural. El modelo forma parte de una familia de experimentos de investigacion sobre "Early Experience" y reflexion (self-reflection) aplicada a agentes, y su nombre codifica de forma explicita el benchmark, el modelo base, la variante de datos (SR, self-reflection), el tamano de batch efectivo (4 filas por paso) y el estado del entrenamiento (5.474 de 5.474 pasos, es decir, una epoca completa sobre 21.894 filas).

Se trata de un modelo de 3.212.749.824 parametros (3,2 mil millones), con arquitectura transformer decoder-only heredada de Llama 3.2, entrenado mediante SFT con LlamaFactory en precision bf16, learning rate 1e-5, scheduler coseno con 3% de warmup y longitud maxima de 4.096 tokens. El repositorio ocupa 12,9 GB y contiene pesos en formato safetensors.

Su relevancia es acotada pero concreta: no es un modelo de proposito general, sino un checkpoint de investigacion para reproducir y comparar resultados de agentes en WebShop. El autor reporta una tasa de exito del 40,8% en el conjunto estandar de objetivos 0-499 y del 35,6% en un conjunto limpio de 500 objetivos sin solapamiento con el entrenamiento, cifras que deben interpretarse en el contexto de la tabla del paper de referencia (imitacion 41,8, modelado implicito del mundo 60,2, self-reflection 52,7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3,2 mil millones de parametros con atencion causal estandar y tokenizer de Llama 3. No se introducen cambios arquitectonicos respecto al modelo base: el interes del checkpoint esta en los datos y el procedimiento de entrenamiento, no en la arquitectura.

El entrenamiento se realizo con LlamaFactory en modalidad SFT, con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. La etapa unica ILSR.5474.5474 combina filas de experto y filas de reflexion del dataset WebShop liberado, mezcladas y barajadas, sumando 21.894 filas recorridas en una epoca completa (5.474 pasos con batch efectivo de 4 filas). La nomenclatura del nombre del modelo documenta el estado exacto del schedule: al coincidir los dos numeros, los pesos corresponden a un entrenamiento terminado, no a una instantanea intermedia. No se reporta uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama-3.2-3B-Instruct.
- Navegacion de entornos web simulados: seleccion de acciones (buscar, clicar, comprar) sobre el catalogo de WebShop.
- Seguimiento de objetivos de compra en lenguaje natural y descomposicion en pasos multi-turno.
- Razonamiento multi-paso orientado a agentes, con especial enfasis en la variante de self-reflection usada en el entrenamiento.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente para este checkpoint).
- Capacidades multilingues: no disponibles de forma explicita; se asume el perfil del modelo base, pero no hay documentacion al respecto.
- No se documentan capacidades de vision, audio ni modos de pensamiento extendido especificos para este checkpoint.

## Casos de uso

- Investigacion en agentes web: reproduccion de los experimentos de Early Experience sobre WebShop, comparando la variante SR con imitacion y modelado implicito del mundo usando las mismas metricas de tasa de exito.
- Evaluacion de self-reflection en agentes: analisis de como las filas de reflexion afectan a la politica aprendida, midiendo la diferencia entre el conjunto estandar (40,8%) y el conjunto limpio (35,6%).
- Baseline para ajustes finos posteriores: punto de partida para experimentos de RL, DPO o nuevas mezclas de datos sobre WebShop, dado que el checkpoint esta completamente entrenado y documentado paso a paso.
- Estudio de sobreajuste y contaminacion: el conjunto limpio de 500 objetivos sin solapamiento permite cuantificar la brecha entre rendimiento en distribucion y generalizacion.
- Prototipado de agentes de compra en entornos simulados: uso del modelo para generar trayectorias de navegacion en un sandbox antes de trasladar la logica a entornos reales.
- Docencia y divulgacion: ejemplo reproducible de pipeline SFT con LlamaFactory sobre un benchmark de agentes, con hiperparametros y estado del entrenamiento explicitos.
- Analisis de robustez ante instrucciones: evaluacion de la degradacion del modelo al cambiar temperatura (el autor reporta resultados a temperatura 0,4 y 15 pasos maximos).

## Benchmarks y rendimiento

| Conjunto de evaluacion | Tasa de exito (%) | IC 95% |
|---|---|---|
| Objetivos estandar 0-499 | 40,8 | 36,4-45,2 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 35,6 | 31,4-39,8 |

Referencia del paper (Early Experience, tabla 1, Llama-3.2-3B, WebShop): imitacion 41,8; modelado implicito del mundo 60,2; self-reflection 52,7. Las condiciones de evaluacion del paper pueden no ser identicas a las del autor (temperatura 0,4, 15 pasos), por lo que la comparacion directa requiere cautela. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 4.096 tokens conviene prever 10-12 GB.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en tarjetas de 8-12 GB con cuantizacion (aunque el repo no publica GGUF).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF, y transformers con LlamaFactory para evaluacion SFT.
- Latencia y throughput: no disponibles; dependen del backend y del hardware. Para agentes WebShop el cuello de botella suele ser el numero de pasos (15 en la evaluacion) mas que la latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4_ILSR.5474.5474 | 3,2 B | 4.096 | Agente WebShop (self-reflection) | llama3.2 | Hugging Face (42 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Proposito general | llama3.2 | Hugging Face |
| Variantes de imitacion y modelado implicito del mundo del paper Early Experience | 3,2 B | no disponible | Agente WebShop | no disponible | no disponible en la informacion proporcionada |

La comparacion con el modelo base es la mas informativa: comparten arquitectura y licencia, pero el checkpoint aqui descrito esta especializado en WebShop y ha perdido parte de la ventana de contexto original (4.096 frente a 128.000 tokens) por la configuracion de entrenamiento. Frente a las variantes del paper, el resultado de 40,8% en el conjunto estandar queda por debajo de la imitacion (41,8) y muy por debajo del modelado implicito del mundo (60,2) y de self-reflection (52,7) reportados, aunque las condiciones de evaluacion no son necesariamente identicas.

## Limitaciones y advertencias

- Modelo de investigacion altamente especializado: su rendimiento fuera de WebShop no esta documentado y probablemente sea inferior al del modelo base.
- Riesgo de sobreajuste al benchmark: la brecha entre el conjunto estandar (40,8%) y el limpio (35,6%) sugiere cierta dependencia de tareas vistas durante el entrenamiento.
- Ventana de contexto reducida a 4.096 tokens por el entrenamiento, muy por debajo de los 128.000 del modelo base.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue fiable.
- Riesgo de alucinacion en la generacion de acciones o URLs dentro del entorno simulado, inherente a los modelos de 3 B.
- Sesgos: no se documentan analisis de sesgo; se heredan los del modelo base y los del dataset WebShop.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con obligaciones de atribucion y restricciones de la politica de uso aceptable de Meta.
- Sin pipeline declarado, sin likes y con solo 42 descargas: no hay validacion independiente de los resultados reportados.
- El formato de pesos es unicamente safetensors; no hay GGUF ni cuantizaciones publicadas, lo que anade un paso de conversion para despliegue en CPU o GPU de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4_ILSR.5474.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper de referencia citado (Early Experience, tabla 1, Llama-3.2-3B, WebShop): no disponible el enlace directo en la informacion proporcionada
- Repositorio de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno WebShop: no disponible el enlace directo en la informacion proporcionada
