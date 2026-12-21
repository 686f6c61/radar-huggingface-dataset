# SchrodingerJAG/PhysicsGPT-0.1

## Resumen

PhysicsGPT-0.1 es un adaptador LoRA publicado por el usuario SchrodingerJAG sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se distribuye como un repositorio PEFT (no como pesos completos), por lo que su uso requiere cargar primero el modelo base y aplicar el adaptador. El nombre sugiere un ajuste orientado a fisica, aunque la model card no documenta el dataset ni el procedimiento de entrenamiento.

El modelo base es un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5 Instruct, disenado para generacion de texto conversacional y con soporte de tool calling. El adaptador anade, en teoria, especializacion de dominio mediante un numero reducido de parametros entrenados, lo que reduce el coste de almacenamiento y de entrenamiento frente a un fine-tuning completo.

Su relevancia practica es limitada: el repositorio tiene 31 descargas, 1 like y un tamano de 0,0 GB, y la model card es una plantilla sin rellenar. Es un ejemplo de adaptador experimental de dominio cientifico mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct declara 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT 0.22.0 sobre Qwen2.5-0.5B-Instruct. El modelo base es un transformer decoder-only con normalizacion RMSNorm, atencion con RoPE y embeddings atados, de 0,5B parametros. El adaptador congela los pesos base e introduce matrices de bajo rango en las capas de atencion y/o MLP, lo que permite un ajuste eficiente en memoria.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros (rango LoRA, alpha, tasa de aprendizaje, epocas) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card mantiene todos los campos con el marcador "[More Information Needed]". El unico dato de trazabilidad es la version de PEFT (0.22.0) y la referencia generica a Lacoste et al. (2019) para el calculo de emisiones, que es texto por defecto de la plantilla.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,5B parametros.
- Soporte de tool calling / function calling segun las capacidades del modelo base (no verificado en el adaptador).
- Capacidad multilingue heredada del modelo base (Qwen2.5 cubre varios idiomas), aunque no se documenta en este repositorio.
- Especializacion en fisica: inferida unicamente del nombre "PhysicsGPT"; no hay evidencia documentada en la model card.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso.

## Casos de uso

- Prototipado de asistentes de fisica en entornos educativos: el adaptador puede cargarse sobre Qwen2.5-0.5B-Instruct para experimentar con respuestas de dominio fisico en un portatil con GPU consumer, dado el bajo coste de almacenamiento del LoRA.
- Investigacion sobre fine-tuning eficiente: sirve como caso de estudio de un adaptador PEFT de dominio cientifico, util para comparar tecnicas LoRA frente a fine-tuning completo en modelos pequenos.
- Generacion de texto en entornos con recursos muy limitados: al requerir solo 0,5B parametros en el base, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion sencilla.
- Base para experimentos de destilacion o evaluacion de dominio: permite medir si un adaptador pequeno mejora el rendimiento del base en preguntas de fisica antes de escalar a modelos mayores.
- Aprendizaje y docencia: repositorio didactico para ilustrar el flujo de carga de un adaptador PEFT con transformers y el formato safetensors.
- Evaluacion de riesgos de modelos no documentados: util como ejemplo de por que las model cards incompletas dificultan la reproducibilidad y la auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en FP16/BF16 para el modelo base de 0,5B, mas el pequeno overhead del adaptador LoRA (decenas de MB como maximo).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: transformers con PEFT (carga del base + adaptador), vLLM (con soporte de adaptadores LoRA), TGI con adaptadores; llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhysicsGPT-0.1 (adaptador sobre Qwen2.5-0.5B-Instruct) | 0,5B base + LoRA | No disponible (base: 32.768) | MIT | Hugging Face, PEFT |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 (segun el modelo base) | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | 8.192 | Apache 2.0 | Hugging Face |

La comparativa se basa en el modelo base, ya que no hay datos de rendimiento del adaptador. Frente al base sin adaptar, PhysicsGPT-0.1 anade un LoRA de dominio sin documentar; frente a modelos mayores como Qwen2.5-1.5B-Instruct, el techo de capacidad es menor por el tamano del base.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay documentacion de datos, entrenamiento, evaluacion ni uso previsto, lo que impide verificar que el adaptador realmente mejore el dominio de fisica.
- Riesgo de alucinacion alto: el modelo base de 0,5B parametros tiene capacidad limitada de razonamiento y verificacion factual.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-0.5B-Instruct, no evaluados en este repositorio.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del modelo base.
- Restricciones de licencia: el adaptador declara MIT, pero el uso comercial debe verificar tambien la licencia del modelo base Qwen2.5-0.5B-Instruct.
- Caveat para produccion: el repositorio tiene 31 descargas y 1 like, sin senales de mantenimiento ni validacion externa; no es recomendable para despliegues en produccion sin evaluacion propia.
- El adaptador no es autonomo: requiere descargar el modelo base y aplicar PEFT; un uso incorrecto (cargar solo el adaptador) fallara.

## Enlaces

- Hugging Face: https://huggingface.co/SchrodingerJAG/PhysicsGPT-0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Referencia de emisiones citada en la plantilla: https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
