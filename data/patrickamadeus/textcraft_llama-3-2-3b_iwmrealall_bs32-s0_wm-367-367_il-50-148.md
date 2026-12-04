# patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.50.148

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.50.148. Se trata de un experimento de entrenamiento sobre el modelo base de Meta, presumiblemente orientado a tareas de "textcraft" (generacion o manipulacion de texto), aunque la model card no documenta la tarea concreta ni el dataset utilizado. El checkpoint corresponde al paso 50 de un schedule de 148 pasos, con batch size 32 segun la nomenclatura del nombre.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parametros reales (segun los pesos en safetensors), con una ventana de contexto de 128.000 tokens heredada del modelo base. No incorpora cambios arquitectonicos conocidos; es un ajuste de pesos sobre el Instruct original, por lo que sus capacidades de partida son las de Llama 3.2 3B Instruct (generacion de texto, razonamiento basico, codigo, soporte multilingue limitado y tool calling).

La relevancia de esta ficha es acotada: se trata de un checkpoint intermedio de un experimento personal, sin benchmarks publicados, sin dataset documentado y sin pipeline declarado. Es util como referencia para quienes sigan la serie de experimentos del autor o quieran reutilizar los pesos como punto de partida, pero no debe considerarse un modelo listo para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en el repo; compatible con GGUF/AWQ/GPTQ via herramientas externas |
| Idiomas soportados | no disponibles (heredados del base: principalmente ingles, con soporte limitado de otros idiomas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso del checkpoint | 50 de 148 (schedule de entrenamiento) |
| Batch size | 32 (segun nomenclatura del nombre) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones: transformer decoder-only con atencion por compuertas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El contexto maximo es de 128.000 tokens. El checkpoint publicado contiene unicamente los pesos del paso 50 de un schedule de 148 pasos; el estado del optimizador no se incluye, lo que impide reanudar el entrenamiento de forma exacta desde este punto.

La model card no documenta el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si hubo RLHF, DPO o cualquier etapa de alineamiento posterior al ajuste supervisado. El nombre del repositorio sugiere un experimento sobre "textcraft" con batch size 32 y semilla 0, pero no hay informacion publica que confirme la tarea, la perdida utilizada ni la hiperparametrizacion. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles principalmente, con capacidad multilingue limitada heredada del base.
- Razonamiento basico y respuesta a instrucciones (el base es Instruct, por lo que conserva el formato de chat de Llama 3.2).
- Generacion de codigo y tareas de matematicas simples dentro de las capacidades del base de 3B.
- Soporte de tool calling / function calling heredado del base Instruct (formato de herramientas de Llama 3.2).
- Capacidad de conversacion multi-turno con contexto largo (hasta 128.000 tokens teoricos).
- No se documentan capacidades especiales adicionales (vision, audio, modo thinking explicito) en este checkpoint.

## Casos de uso

- Experimentacion academica: reutilizar el checkpoint como punto de partida para comparar el efecto del ajuste fino sobre el base Instruct en tareas de generacion de texto.
- Generacion de texto asistida en ingles: el modelo puede redactar borradores y resumir documentos cortos, aunque requiere evaluacion previa por ser un checkpoint intermedio.
- Prototipado de asistentes conversacionales: su contexto de 128.000 tokens permite probar conversaciones multi-turno largas en entornos de desarrollo.
- Evaluacion de tecnicas de fine-tuning: util para estudiar como evoluciona el rendimiento entre el paso 50 y el paso 148 del schedule.
- Base para cuantizacion y despliegue en hardware consumer: al tener 3,6B parametros, puede cuantizarse a 4 bits y ejecutarse en GPUs de 8-12 GB.
- Investigacion sobre tool calling: permite probar pipelines de function calling heredados del base Instruct en un checkpoint ajustado.
- Generacion de codigo en entornos de prueba: adecuado para autocompletado y explicacion de fragmentos, no para produccion sin validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (10-12 GB en la practica).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,8-4,5 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 2,2-2,8 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia de alta concurrencia; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090/4080 (16-24 GB) para FP16; RTX 3060/4060 (8-12 GB) para cuantizacion 4-8 bits.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superior con cuantizacion; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (tras conversion a GGUF), transformers con accelerate.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| textcraft_Llama-3.2-3B (este) | 3,6B | 128k | llama3.2 | HF, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | HF, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | HF, modelo oficial |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | HF, modelo oficial |

El checkpoint de este repositorio no aporta mejoras documentadas frente al base Instruct; su interes es experimental. Los modelos oficiales de la comparativa cuentan con benchmarks publicados y soporte de la comunidad, mientras que este checkpoint carece de evaluacion.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 50 de 148): el entrenamiento no esta completado, por lo que el rendimiento puede ser inferior al del base Instruct.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de que mejore al base en ninguna tarea.
- Sin dataset documentado: se desconoce la composicion de los datos de ajuste, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinacion heredado del base de 3B, agravado por un ajuste no verificado.
- Idiomas: no se documentan; el base esta orientado principalmente al ingles.
- Licencia llama3.2: restricciones de uso comercial y obligacion de cumplir la politica de uso aceptable de Meta; revisar los terminos antes de cualquier despliegue.
- No apto para produccion sin una evaluacion exhaustiva previa.
- El estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento de forma exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable de Llama: https://www.llama.com/llama3_2/use-policy/
