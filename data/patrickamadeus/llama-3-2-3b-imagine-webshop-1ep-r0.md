# patrickamadeus/Llama-3.2-3B-imagine-webshop-1ep-r0

## Resumen

`patrickamadeus/Llama-3.2-3B-imagine-webshop-1ep-r0` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, entrenado por el usuario patrickamadeus para la tarea de navegacion y compra en entornos web (WebShop). El modelo aprende por imitacion (imitation learning) a partir de trayectorias de un experto en las que se mapea un estado de la pagina (observacion) a una accion (clic, busqueda, seleccion de producto). No es un modelo de proposito general nuevo, sino una especializacion de un modelo base ya existente.

El entrenamiento se realizo con LlamaFactory mediante SFT sobre 15.678 filas de experto del conjunto "Early Experience" de WebShop, durante una epoca completa (3.920 pasos con batch efectivo de 4). El resultado es un checkpoint de 3.212.749.824 parametros (3,2 mil millones) que conserva la arquitectura transformer decoder-only del Llama 3.2 original, con contexto de 4.096 tokens durante el entrenamiento y licencia Llama 3.2.

Su relevancia es acotada: se trata de un artefacto de investigacion con 56 descargas y 0 likes, orientado a experimentar con agentes que operan interfaces web. Los resultados publicados por el autor (36,6 % de exito en el conjunto estandar y 28,0 % en el conjunto limpio) quedan por debajo de las cifras de referencia del paper citado para el mismo modelo base (41,8 % en imitacion), lo que sugiere margen de mejora o diferencias metodologicas en la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base; no se especifica en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,2 mil millones de parametros. Sobre el se aplica un ajuste fino completo (no LoRA ni adaptadores) mediante SFT con LlamaFactory, con tasa de aprendizaje 1e-5, schedule coseno con un 3 % de warmup, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso y se completan 3.920 pasos, equivalentes a 1,00 epoca sobre las 15.678 filas de experto liberadas de WebShop.

La tarea de entrenamiento es imitation learning sobre pares (estado, accion) generados por un experto: dado el estado textual de la pagina web, el modelo debe producir la accion correcta (buscar, hacer clic en un enlace, seleccionar un producto, etc.). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La nomenclatura del checkpoint (`IL.3920.3920`) indica que la etapa de imitacion esta completa (paso final igual al programado).

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Toma de decisiones secuenciales en entornos web: mapear observaciones de pagina a acciones concretas (busqueda, clic, seleccion).
- Razonamiento multi-paso orientado a completar una compra en WebShop dentro de un limite de 15 pasos.
- Comprension de instrucciones de compra en lenguaje natural y traduccion a acciones sobre la interfaz.
- Capacidad de operar como politica de agente en un bucle de interaccion con el entorno (estado -> accion -> nuevo estado).
- Soporte de tool calling / function calling: no disponible de forma especifica en la informacion proporcionada (el modelo base lo soporta, pero no se documenta para este ajuste).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no soportado.

## Casos de uso

- Investigacion en agentes web: usar el modelo como politica de imitacion de referencia en experimentos con WebShop, comparando su tasa de exito con la de otros metodos (implicit world modeling, self-reflection) citados en el paper.
- Generacion de datos sinteticos de navegacion: desplegar el modelo para producir trayectorias de accion sobre paginas de comercio electronico y usarlas como datos de aumento o para entrenar modelos de reward.
- Prototipado de asistentes de compra: integrar el modelo en un entorno simulado de tienda online para probar flujos de busqueda y seleccion de producto antes de pasar a un entorno real.
- Evaluacion de robustez de agentes: emplear el conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) para medir generalizacion a tareas no vistas y detectar sobreajuste.
- Baseline para comparacion de metodos de RL: servir como punto de partida de imitation learning frente a variantes con modelado implicito del mundo o auto-reflexion.
- Docencia y experimentacion con fine-tuning: ejemplo reproducible de ajuste completo de un Llama 3.2 3B con LlamaFactory, util para estudiar hiperparametros (lr 1e-5, AdamW 8-bit, bf16) en tareas de agente.
- Analisis de errores en agentes: inspeccionar las acciones generadas en los fallos para caracterizar modos de error (bucles, clics erroneos, busquedas mal formuladas) en un entorno controlado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (tasa de exito en WebShop, temperatura 0,4, 15 pasos, intervalo de confianza al 95 %):

| Conjunto de prueba | Tasa de exito (%) | IC 95 % |
|---|---|---|
| Objetivos estandar 0-499 | 36,6 | 32,4-40,8 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 28,0 | 24,2-32,0 |

Referencia del paper citado (Early Experience, tabla 1, Llama-3.2-3B, WebShop):

| Metodo | Tasa de exito (%) |
|---|---|
| Imitation learning | 41,8 |
| Implicit world modeling | 60,2 |
| Self-reflection | 52,7 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para los pesos, mas memoria para el contexto y el estado del runtime (aproximadamente 8-10 GB en total).
- VRAM estimada en cuantizacion de 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB (estimaciones a partir del tamano de parametros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante) en bf16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con LlamaFactory para evaluacion. El repo solo incluye safetensors, por lo que habria que convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (webshop-1ep-r0) | 3,2 B | 4.096 (entrenamiento) | 36,6 % estandar / 28,0 % limpio | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,2 B | no disponible en la informacion | 41,8 % (imitation learning, paper citado) | llama3.2 | Hugging Face |
| Modelos con implicit world modeling (paper) | no disponible | no disponible | 60,2 % | no disponible | no disponible |
| Modelos con self-reflection (paper) | no disponible | no disponible | 52,7 % | no disponible | no disponible |

La comparacion con el modelo base debe tomarse con cautela: las cifras del paper corresponden a la configuracion de imitation learning descrita en el articulo, no necesariamente a la misma evaluacion (temperatura, numero de pasos) que la del autor de este checkpoint.

## Limitaciones y advertencias

- El modelo esta especializado en WebShop; fuera de esa tarea su comportamiento no esta documentado y probablemente degrade respecto al modelo base.
- La tasa de exito publicada (36,6 % estandar, 28,0 % limpio) es inferior a la referencia de imitation learning del paper (41,8 %), lo que indica que este checkpoint no supera el estado del arte citado.
- Riesgo de alucinacion en las acciones: puede generar clics o busquedas sobre elementos que no existen en la pagina, especialmente en estados fuera de distribucion.
- La ventana de contexto de 4.096 tokens limita la longitud de las observaciones de pagina que puede procesar; paginas largas pueden truncarse.
- Entrenado solo con filas de experto (imitation learning), sin RLHF ni DPO; no se ha alineado especificamente para seguridad o rechazo de peticiones daninas.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base Llama 3.2.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta, que incluyen restricciones y obligaciones de atribucion; conviene revisarla antes de desplegar en produccion.
- Artefacto de investigacion con muy poca traccion (56 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento ni soporte.
- No se especifican idiomas soportados para este ajuste; el entrenamiento se realizo presumiblemente en ingles (WebShop), por lo que el rendimiento en castellano no esta validado.
- El repo ocupa 12,9 GB, coherente con pesos en bf16; no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-webshop-1ep-r0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- WebShop (entorno y datos): no disponible en la informacion proporcionada
- Paper "Early Experience" citado en la model card: no disponible en la informacion proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la informacion proporcionada
