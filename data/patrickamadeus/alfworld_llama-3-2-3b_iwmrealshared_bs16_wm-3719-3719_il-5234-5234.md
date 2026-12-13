# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5234.5234

## Resumen

Este repositorio contiene un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador `alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5234.5234`. El nombre codifica el contexto del experimento: se trata de un entrenamiento sobre la tarea ALFWorld (entornos de texto con instrucciones en lenguaje natural para agentes), con brazo IWM (imagined world model), batch size 16 y dos ventanas de pasos (WM.3719.3719 e IL.5234.5234). El modelo parte de la arquitectura Llama 3.2 de 3B parametros en su variante Instruct.

Se publican unicamente los pesos en formato safetensors (7,2 GB de repositorio), sin estado del optimizador, y el autor indica que en la carpeta `resume/` se conservan la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git del proyecto `github.com/patrickamadeus/imagined-experience`. El checkpoint corresponde al paso 5.234 de un schedule de 5.234 pasos, es decir, el final del entrenamiento.

Es relevante como artefacto de investigacion reproducible en el area de agentes basados en modelos de lenguaje y aprendizaje con experiencia imaginada, no como modelo de proposito general. No cuenta con descargas ni likes y no dispone de model card descriptiva mas alla de la nota tecnica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizer BPE, del que este repositorio solo modifica los pesos mediante ajuste fino. El autor no documenta cambios estructurales en la model card.

El entrenamiento se realizo sobre la tarea ALFWorld, un conjunto de entornos textuales de tipo hogar donde un agente debe completar tareas mediante comandos en lenguaje natural. El identificador indica un run denominado `srralfabreal`, brazo `IWM` (probablemente "imagined world model"), rama `repro/srreal` del repositorio `imagined-experience`, con batch size 16 y dos ventanas de pasos (WM.3719.3719 e IL.5234.5234). El checkpoint publicado es el paso 5.234 de 5.234, es decir, el estado final del schedule. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en entornos textuales tipo ALFWorld: interpretacion de instrucciones, planificacion de acciones y emision de comandos.
- Razonamiento multi-paso orientado a la resolucion de tareas secuenciales en entornos simulados.
- Soporte de conversacion multi-turno (formato Instruct del modelo base).
- Capacidades multilingues: no documentadas especificamente para este fine-tune.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigacion en agentes basados en LLM: reproduccion de experimentos de ALFWorld con el checkpoint final del run `srralfabreal`, comparando el brazo IWM con otras variantes del proyecto `imagined-experience`.
- Evaluacion de aprendizaje con experiencia imaginada: uso del modelo para medir como influye el world model imaginado en la tasa de exito de tareas de ALFWorld frente al modelo base sin ajustar.
- Baseline para fine-tuning de agentes en entornos textuales: punto de partida para experimentos propios con Llama 3.2 3B Instruct sobre tareas de manipulacion de objetos y navegacion en texto.
- Analisis de reproducibilidad: el repositorio incluye configuracion, hashes de dataset y commit de git en `resume/`, lo que permite auditar el entrenamiento y repetirlo en la misma infraestructura.
- Estudio de degradacion/olvido catastrofico: comparar las capacidades generales del modelo base con las de este fine-tune para cuantificar cuanto se pierde tras 5.234 pasos sobre una tarea especifica.
- Docencia y divulgacion: ejemplo practico de como se nombra y versiona un checkpoint de investigacion (run, brazo, rama, batch size, ventanas de pasos) para trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB, aunque no se publican versiones GGUF/AWQ/GPTQ en el repositorio.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16 y en tarjetas de 8 GB con cuantizacion a 8 bits (si se generan los pesos cuantizados).
- Opciones de despliegue: transformers con safetensors, vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este fine-tune (alfworld_Llama-3.2-3B_IWM) | 3,6 B | no disponible | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (segun model card del base) | llama3.2 | Hugging Face, safetensors |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Apache 2.0 | Hugging Face, safetensors/GGUF |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face, safetensors/GGUF |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados para este checkpoint. Frente al modelo base, la diferencia es el ajuste fino sobre ALFWorld; frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la especializacion en tareas de agente.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas generales; el ajuste fino sobre ALFWorld puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion: al ser un modelo de 3B ajustado sobre una tarea concreta, puede generar comandos o acciones invalidas fuera del entorno ALFWorld.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos del modelo base Llama 3.2.
- Limitaciones de contexto e idioma: no documentadas; el modelo fue ajustado sobre una tarea en ingles, por lo que el rendimiento en castellano puede ser inferior al del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; el autor no anade restricciones adicionales en la model card.
- Ausencia de estado del optimizador: el repositorio solo contiene pesos; para reanudar el entrenamiento hay que reconstruir el estado a partir de `resume/` o reiniciar.
- Sin model card descriptiva: no hay documentacion de hiperparametros, datos ni evaluacion, lo que limita la confianza para reutilizacion fuera de la reproduccion del experimento.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5234.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- ALFWorld (paper y entorno): no disponible en la informacion proporcionada.
