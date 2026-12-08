# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5080.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5080.5080 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento experimental de 5.080 pasos, identificado internamente con el brazo "MemoSimR3S4" del repositorio github.com/patrickamadeus/imagined-experience. El nombre sugiere un entrenamiento orientado a la tarea WebShop (navegacion y compra en entornos web simulados), aunque la model card no lo confirma explicitamente.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.212.749.824 parametros segun los pesos en safetensors. No es un modelo de proposito general publicado con documentacion completa: es un artefacto de investigacion con cero descargas y cero likes en el momento de redactar esta ficha, sin pipeline declarado ni idiomas especificados.

Su relevancia es limitada fuera del contexto del experimento concreto para el que se entreno. Resulta util para reproducir o auditar ese trabajo, pero no como sustituto de Llama 3.2 3B Instruct en produccion, dado que no hay benchmarks publicados, la model card es minima y el checkpoint corresponde al paso final de una programacion de entrenamiento experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.2 mil millones de parametros con atencion causal estandar. No se introduce ninguna modificacion arquitectonica conocida: el ajuste fino se aplica sobre los pesos del modelo base. La model card no detalla hiperparametros, composicion del dataset ni tecnicas de alineacion adicionales (RLHF, DPO) mas alla del ajuste supervisado implicito en el proceso.

El entrenamiento consta de 5.080 pasos con batch size 4 (segun el sufijo "bs4" del nombre), ejecutado en la rama repro/srreal del repositorio imagined-experience con identificador de run NR_RUN=srrwsmemoqr3s4 y brazo MemoSimR3S4. El checkpoint publicado corresponde al paso final de la programacion. Solo se suben los pesos: el estado del optimizador permanece en la maquina de entrenamiento, y el directorio resume/ del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git. Los sufijos "ILSR.5080.5080" probablemente codifican la estrategia de aprendizaje (imagined experience / learning from simulated rollouts) y el rango de pasos, pero la model card no lo aclara.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso basico y seguimiento de instrucciones, en la medida en que el ajuste fino no lo haya degradado.
- Capacidad potencial de navegacion en entornos web simulados (tipo WebShop), sugerida por el nombre del checkpoint, aunque no verificada en la model card.
- Soporte de tool calling y function calling: no confirmado en este checkpoint; el modelo base lo soporta parcialmente, pero el ajuste fino puede haber alterado este comportamiento.
- Capacidades multilingues: no disponibles; el modelo base soporta varios idiomas, pero no hay evaluacion de este checkpoint.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite replicar los resultados del brazo MemoSimR3S4 del repositorio imagined-experience usando la configuracion en resume/.
- Auditoria de entrenamiento: util para inspeccionar como evolucionan los pesos de Llama 3.2 3B tras 5.080 pasos de ajuste fino con batch size 4 en la tarea concreta.
- Estudio de olvido catastrofico: comparar las respuestas de este checkpoint con las del modelo base en tareas generales para medir la degradacion introducida por el ajuste.
- Punto de partida para ajustes posteriores: puede servir como inicializacion si el experimento original resulta relevante, aunque no hay garantia de que supere al modelo base.
- Evaluacion de agentes en entornos simulados: si el nombre "webshop" es correcto, el modelo podria probarse en tareas de compra simulada, siempre con validacion empirica previa.
- Docencia y divulgacion: ejemplo de artefacto de investigacion con licencia Llama 3.2, util para explicar el ciclo de vida de un fine-tuning experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 8-10 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,2 GB para pesos; en 4 bits, alrededor de 1,8 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o inferencia con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en FP16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en FP16 con contexto moderado; en GPUs de 8 GB requiere cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), dado que el formato publicado es safetensors.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint experimental de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128k tokens (segun model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32k tokens | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.800 millones aprox. | 128k tokens | MIT | Hugging Face | Alternativa con licencia MIT y benchmarks publicados |

La comparativa se limita a parametros, contexto y licencia: no hay datos de rendimiento de este checkpoint que permitan comparaciones cuantitativas con las alternativas.

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, hiperparametros, evaluacion ni limitaciones conocidas.
- Sin benchmarks publicados: no hay evidencia de que el ajuste fino mejore al modelo base en ninguna tarea.
- Riesgo de olvido catastrofico: 5.080 pasos de ajuste sobre un dataset especifico (probablemente WebShop) pueden degradar capacidades generales del modelo base.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros, no mitigado por este ajuste.
- Sesgos: no evaluados; se heredan los del modelo base y los del dataset de ajuste, que no se describe.
- Idiomas: no especificados; el comportamiento multilingue puede diferir del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de cualquier despliegue.
- Uso en produccion desaconsejado sin evaluacion previa: es un artefacto de investigacion con cero adopcion y sin mantenimiento documentado.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5080.5080
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
