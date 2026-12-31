# RockTheBoat/DataDecide-300M-OPRD-D56-C-200

## Resumen

DataDecide-300M-OPRD-D56-C-200 es un modelo experimental de 300 millones de parametros publicado por el usuario RockTheBoat en Hugging Face. Se trata de un checkpoint de destilacion de conocimiento (knowledge distillation) derivado de allenai/DataDecide-dolma1_7-300M, un modelo base de la familia DataDecide de AI2 orientada a estudiar el efecto de las decisiones de datos de preentrenamiento en modelos pequenos.

El modelo corresponde a la ejecucion experimental `link06_d56-c`, que parte del checkpoint `step42500-seed-default` y utiliza como profesor el checkpoint `step45787-seed-default`. Los pesos se han convertido a la arquitectura Llama para facilitar su carga en herramientas estandar. El entrenamiento se realizo con batch 64 y un learning rate maximo de 2e-05.

Su relevancia es acotada y de caracter investigador: sirve como evidencia reproducible de una metodologia de destilacion sobre modelos de 300M, con una mejora marginal en la perdida de validacion (NLL 2.3546425 frente a 2.3606719 del modelo de partida). No dispone de model card detallada, licencia declarada ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only); pesos convertidos desde el checkpoint base DataDecide |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de allenai/DataDecide-dolma1_7-300M, un transformer decoder-only de la familia DataDecide de AI2, entrenado sobre el corpus Dolma. Sobre ese checkpoint (`step42500-seed-default`) se aplica un proceso de destilacion de conocimiento experimental denominado OPRD (por los tags `oprd` y `knowledge-distillation`), usando como profesor el checkpoint `step45787-seed-default` del mismo linaje. Los hiperparametros declarados son batch 64 y learning rate maximo 2e-05, y el checkpoint publicado corresponde al paso 200 (`D56-C-200`).

No se especifica en la informacion disponible la composicion exacta de los datos empleados durante la destilacion, ni si hubo fases de RLHF o DPO (poco probable en un modelo base de este tamano). La unica metrica reportada es la NLL en el conjunto retenido de Dolma: 2.3546425, frente a 2.3606719 del modelo de partida, lo que indica una mejora modesta. Los pesos finales se convirtieron a la arquitectura Llama.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo base de 371M de parametros.
- Capacidad de modelado de lenguaje y calculo de perplejidad sobre texto en ingles principalmente (el corpus Dolma es mayoritariamente anglosajon, aunque no se declaran idiomas oficialmente).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas.
- No se documentan modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: reproducir el experimento comparando la NLL del checkpoint destilado frente al modelo original en el conjunto retenido de Dolma, como hace el autor.
- Experimentos de scaling y decisiones de datos: usar el modelo como punto de comparacion en estudios del proyecto DataDecide sobre el impacto de la composicion del dataset en modelos de 300M.
- Prototipado de pipelines de evaluacion de modelos pequenos: servir como checkpoint de referencia para validar metricas de perplejidad y NLL en frameworks de evaluacion.
- Base para fine-tuning academico en tareas de bajo coste computacional: por su tamano (371M), puede ajustarse en una unica GPU consumer para tareas de clasificacion o generacion acotada.
- Estudio de metodologias OPRD: analizar la implementacion disponible en el repositorio de codigo de entrenamiento como referencia para replicar el metodo en otros modelos base.
- Docencia y formacion: ilustrar en cursos de machine learning como se publica, convierte y evalua un checkpoint experimental de destilacion con arquitectura Llama.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL en held-out Dolma (modelo destilado) | 2.3546425 |
| NLL en held-out Dolma (modelo de partida) | 2.3606719 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GB en fp16 (371M parametros x 2 bytes) mas overhead de contexto; aproximadamente 0,8 GB en int8.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para fp16; no requiere CPU especial ni aceleradores de datacenter.
- Cabe con holgura en GPU consumer: NVIDIA RTX 3060, RTX 4070, RTX 4090, e incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers (al estar en arquitectura Llama y safetensors, es compatible con loaders estandar de Llama); llama.cpp y Ollama si se convierte a GGUF (no se publican conversiones); vLLM y TGI son compatibles tecnicamente pero no se documenta configuracion.
- Latencia y throughput estimados: no disponibles; por el tamano, la generacion sera viable en tiempo interactivo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D56-C-200 | 371,5M | no disponible | NLL held-out Dolma 2.3546 | no disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M | no disponible en esta ficha | NLL de partida 2.3607 | no disponible en esta ficha | Hugging Face |
| Otros modelos DataDecide de AI2 (variantes dolma) | ~300M | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar con modelos como TinyLlama, Pythia-410M o Qwen-0.5B.

## Limitaciones y advertencias

- Modelo base sin alineacion: no es un modelo de chat ni de instrucciones, por lo que no debe esperarse seguimiento fiable de ordenes ni formato conversacional.
- Riesgo de alucinacion elevado al ser un modelo pequeno (371M) sin ajuste instructivo; su uso en produccion para generacion abierta no es recomendable sin evaluacion exhaustiva.
- Contexto maximo desconocido: no se declara la longitud de contexto soportada, lo que complica su integracion en aplicaciones con ventanas largas.
- Licencia no declarada: al no especificarse licencia en el Hub, el uso comercial queda sujeto al regimen del modelo base allenai/DataDecide-dolma1_7-300M; conviene verificar su licencia antes de cualquier uso fuera de investigacion.
- Idiomas no declarados: aunque el corpus Dolma es mayoritariamente en ingles, no hay confirmacion oficial de cobertura multilingue.
- Caracter experimental: la model card lo etiqueta explicitamente como `experimental`, con 0 descargas y 0 likes al publicarse; no hay garantia de mantenimiento ni soporte.
- El cambio de arquitectura a Llama tras la conversion puede implicar diferencias menores frente al checkpoint original si no se mantiene fidelidad numerica exacta.
- No se publican evaluaciones de seguridad, sesgos ni toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D56-C-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
