# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de agente en el entorno ALFWorld (TextWorld). Lo publica el usuario `patrickamadeus` como parte del proyecto `imagined-experience`, una linea de investigacion sobre modelos del mundo (world models) aplicados a agentes embodied. El modelo se entrena en dos etapas: primero como world model (predecir la siguiente observacion a partir de estado y accion) y despues con filas de experto para imitacion (imitation learning) en ALFWorld.

El checkpoint subido corresponde al paso 4.500 de un schedule de 5.234 pasos en la segunda etapa, por lo que no es el modelo final del run. Con 3.606.752.256 parametros y una ventana de entrenamiento de 4.096 tokens, esta pensado para investigacion en agentes basados en texto dentro de entornos de tareas domesticas. Su relevancia es acotada: es un artefacto de investigacion reproducible (incluye hashes de dataset y commit en `resume/`) mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length durante entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (heredados del modelo base; no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de `meta-llama/Llama-3.2-3B-Instruct` y se realiza un full fine-tune con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas encadenadas:

- Etapa 1 (`WM.3719.3719`): 59.495 filas de world model con formato (estado, accion) -> siguiente observacion, combinando transiciones de experto con la observacion real y alternativas generadas por Llama-3.2-3B-Instruct etiquetadas con el resultado devuelto por el entorno. Se completa 1,00 epoca (3.719 pasos de 3.719).
- Etapa 2 (`IL.4500.5234`): 21.335 filas de experto del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con 3,37 epocas planificadas sobre 21.335 filas. El checkpoint publicado es una instantanea en el paso 4.500 de 5.234, es decir, la etapa no esta terminada.

El nombre del repositorio codifica benchmark (`alfworld`), modelo (`Llama-3.2-3B`), brazo experimental (`IWMrealshared`), batch efectivo (`bs16`, 16 filas por paso) y los bloques `LABEL.paso.pasos` de cada etapa. Un paso equivale a una actualizacion de optimizador.

## Capacidades

- Generacion de texto autoregresiva en el dominio de tareas domesticas de ALFWorld (TextWorld).
- Prediccion de la siguiente observacion dado un estado y una accion (capacidad de world model adquirida en la etapa 1).
- Ejecucion de tareas de agente en texto: navegacion entre habitaciones, manipulacion de objetos (tomar, colocar, abrir, limpiar, calentar, enfriar).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos (configuracion de evaluacion usada por el autor).
- No se declara soporte de tool calling, function calling, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el entrenamiento se realiza sobre datos en ingles de ALFWorld.

## Casos de uso

- Investigacion en agentes de texto: evaluar politicas de imitacion sobre ALFWorld con la configuracion del autor (128 episodios del split seen, semillas 1000+, 50 pasos, temperatura 0,4) para reproducir o comparar con otros brazos del proyecto.
- Estudio de world models para planificacion: usar la etapa 1 (o el checkpoint combinado) para simular transiciones (estado, accion) -> observacion y comparar la prediccion con el entorno real.
- Ablaciones de entrenamiento multi-etapa: comparar este checkpoint intermedio (paso 4.500 de 5.234) con el modelo final del run para medir el efecto de los pasos restantes.
- Generacion de datos sinteticos de trayectorias: proponer acciones alternativas en ALFWorld y filtrarlas segun el resultado real devuelto por el entorno, replicando el procedimiento de la etapa 1.
- Reproducibilidad de experimentos: el directorio `resume/` contiene configuracion exacta, hashes de dataset y commit, util para replicar el run en otra maquina.
- Linea base para comparativas de agentes en entornos TextWorld: sirve como referencia de un modelo de 3B ajustado especificamente frente a modelos generalistas del mismo tamano.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4 | 80,5% de exito (pesos en update 4.500 de 5.234) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion a gran escala; RTX 4090 o RTX 3090 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB con cuantizacion (no publicada).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al ser un safetensors estandar de Llama 3.2, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMrealshared) | 3,6B | 4.096 | Agentes ALFWorld / world model | llama3.2 | Hugging Face (31 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Proposito general | llama3.2 | Hugging Face |
| Modelos de agente ajustados sobre ALFWorld (p. ej. variantes de osunlp/early-experience) | no disponible | no disponible | Agentes ALFWorld | no disponible | no disponible |

La comparativa directa con otros checkpoints del mismo proyecto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.234; el rendimiento final del run puede diferir.
- Dominio muy restringido: entrenado exclusivamente sobre ALFWorld (TextWorld); el comportamiento fuera de ese entorno no esta caracterizado.
- Riesgo de alucinacion en observaciones simuladas: la etapa de world model puede generar transiciones plausibles pero incorrectas respecto al entorno real.
- Sesgos: no se documentan sesgos especificos; al heredar el modelo base, puede arrastrar los sesgos de Llama 3.2.
- Idiomas: no se declara soporte multilingue; los datos de entrenamiento estan en ingles.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribucion "Built with Llama" y cumplimiento de la politica de uso aceptable). Revisar antes de cualquier despliegue en produccion.
- Sin cuantizaciones ni configuracion de inferencia publicadas; el autor solo sube pesos y no el estado del optimizador.
- Uso previsto de investigacion: no hay garantias de robustez para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas de experto: https://huggingface.co/datasets/osunlp/early-experience (archivo `alfworld/expert_sft.jsonl`)
- Referencia de evaluacion: verl-agent (validacion ALFWorld, semillas 1000+)
