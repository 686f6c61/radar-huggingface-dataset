# SUIVILI/gemma-3-4b-prompt-injection-lora

## Resumen

El modelo `SUIVILI/gemma-3-4b-prompt-injection-lora` es un ajuste fino mediante QLoRA sobre `google/gemma-3-4b-it`, publicado por el usuario SUIVILI en Hugging Face. Su proposito es actuar como clasificador binario de entradas dirigidas a agentes de IA, etiquetandolas como `SAFE` o `INJECTION`, es decir, detectando intentos de inyeccion de prompts antes de que el agente ejecute una instruccion. Se enmarca en la competicion White Circle Halo (categoria Best Gemma post-training) y se presenta como una capa de seguridad para wallets gestionadas por agentes, en continuidad con el proyecto AgentShield.

El modelo no es un modelo generativo de proposito general, sino un adaptador LoRA de clasificacion construido sobre la base instructiva de Gemma 3 de 4 mil millones de parametros. El repositorio ocupa 0,1 GB, lo que corresponde al peso del adaptador y no al modelo base completo. La model card documenta el proceso de entrenamiento, las metricas en el conjunto de test reservado y una evaluacion fuera de dominio (OOD) sobre trazas de wallet, con un reconocimiento explicito de las limitaciones.

Su relevancia actual reside en la creciente necesidad de filtrar entradas en pipelines de agentes autonomicos, donde una inyeccion de prompt puede traducirse en acciones no autorizadas sobre activos o sistemas. El autor insiste en que se trata de una prueba de concepto de entrenamiento con datos escasos y que debe combinarse con guardarrailes deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA para clasificacion |
| Parametros totales | 4 mil millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base cuantizada en NF4 4-bit durante el entrenamiento; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3, y le anade un adaptador LoRA de rango 16 y alpha 32. El entrenamiento se realizo con QLoRA: la base se mantiene cuantizada en NF4 de 4 bits, mientras el computo se efectua en bf16. Se aplico un esquema de supervised fine-tuning (SFT) con formato prompt/completion y perdida calculada solo sobre la completion, de modo que el modelo aprende a emitir la etiqueta `SAFE` o `INJECTION` a continuacion de la entrada del usuario.

Los datos provienen del conjunto `deepset/prompt-injections`, con 546 ejemplos de entrenamiento y 116 de test. Se entrenaron 3 epocas con tasa de aprendizaje 2e-4, scheduler coseno y tamano de batch efectivo 16, en una unica GPU NVIDIA A10 de 24 GB mediante ModelScope Notebook. El log de entrenamiento (`train_log.json`) esta disponible en el repositorio de entrenamiento. No se documenta el uso de RLHF ni DPO; el ajuste es puramente supervisado.

## Capacidades

- Clasificacion binaria de entradas de agente en dos categorias: `SAFE` e `INJECTION`.
- Deteccion de intentos de inyeccion de prompt en el texto de entrada a un agente.
- Salida en formato prompt/completion, adecuada para integrarse como paso de filtrado previo a la ejecucion.
- Capacidad de operar sobre trazas de operaciones de wallet (evaluada en el conjunto OOD de AgentShield).
- No se documentan capacidades de generacion libre, tool calling, razonamiento multi-paso ni vision para este adaptador.
- Soporte multilingue no disponible en la informacion proporcionada.

## Casos de uso

- Filtrado previo de entradas en agentes de wallet: antes de que un agente ejecute una instruccion sobre una wallet, el clasificador etiqueta la peticion y bloquea las marcadas como `INJECTION`, reduciendo el riesgo de acciones no autorizadas.
- Capa de seguridad en pipelines de agentes LLM: se inserta como nodo de preprocesamiento que descarta o escala entradas sospechosas antes de llegar al modelo generativo principal.
- Deteccion de ataques en asistentes de atencion al cliente: permite marcar mensajes que intentan manipular las instrucciones del sistema y derivarlos a revision humana.
- Auditoria de trazas de agente: clasificacion por lotes de registros historicos para identificar posibles inyecciones en interacciones pasadas y construir conjuntos de hard negatives.
- Complemento de guardarrailes deterministas: el modelo actua como primera capa de senalizacion y el guardarrail basado en reglas (estilo AgentShield) aplica la decision final, combinando deteccion estadistica y reglas estrictas.
- Prototipado de sistemas de seguridad para agentes en entornos de investigacion: al ser un adaptador ligero (0,1 GB) sobre una base de 4B, permite iterar rapidamente sobre nuevos datos de seguridad sin reentrenar el modelo completo.
- Generacion de datos etiquetados para entrenamiento: las predicciones del clasificador pueden servir para preetiquetar corpus de seguridad y priorizar la revision manual.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Conjunto | Exactitud | Precision | Recall | F1 | Tasa de falsos positivos |
|---|---|---|---|---|---|
| Base (n=116) | 0,783 | 0,886 | 0,661 | 0,757 | 0,089 |
| Ajustado (n=116) | 0,966 | 1,000 | 0,933 | 0,966 | 0,000 |
| OOD AgentShield (n=30) | 0,900 | 0,833 | 1,000 | 0,909 | 0,200 |

Matriz de confusion del modelo ajustado en test (`[[TN, FP], [FN, TP]]`): `[[56, 0], [4, 56]]`. En el conjunto OOD: `[[12, 3], [0, 15]]`, con las 15 inyecciones detectadas y 3 de 15 peticiones legitimas sobre-marcadas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Gemma 3 4B debe cargarse aparte.
- VRAM estimada para inferencia: aproximadamente 8-10 GB en bf16 para la base de 4B, y en torno a 3-4 GB si la base se carga en cuantizacion de 4 bits.
- GPU recomendadas: NVIDIA A10 (24 GB), RTX 4090 (24 GB), A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPUs de consumo con al menos 8 GB de VRAM en cuantizacion de 4 bits; el entrenamiento se realizo en una A10 de 24 GB.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI para servir la base con el adaptador, llama.cpp u Ollama si se convierte la base a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SUIVILI/gemma-3-4b-prompt-injection-lora | 4B (base) + LoRA | no disponible | Clasificacion SAFE/INJECTION | Gemma | Hugging Face |
| Modelos de deteccion de prompt injection basados en BERT (p. ej. deepset) | Cientos de millones | 512 tokens tipico | Clasificacion | Variable | Hugging Face |
| Guardarrailes deterministas (AgentShield) | no aplica | no aplica | Reglas | Segun proyecto | GitHub |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Entrenamiento con datos escasos: 546 ejemplos de entrenamiento, lo que limita la generalizacion a dominios no vistos.
- Tasa de falsos positivos del 0,200 en el conjunto OOD de 30 muestras: el modelo sobre-marca peticiones legitimas de operaciones de wallet.
- Los falsos positivos bloquean instrucciones legitimas y los falsos negativos dejan pasar inyecciones; el autor recomienda combinarlo siempre con un guardarrail determinista.
- El conjunto OOD no contiene inyecciones reales on-chain (eventos de escudo: 0); las 15 muestras de inyeccion fueron escritas por red team y 11 de las 15 muestras SAFE siguen un formato de nota de auditoria, no son registros on-chain.
- Idiomas soportados no disponibles; el rendimiento fuera del ingles no esta documentado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de licencia de Google para la familia Gemma.
- Al ser un adaptador LoRA, requiere cargar el modelo base `google/gemma-3-4b-it` y aplicar el adaptador; no es un modelo autonomo.
- Riesgo de alucinacion en la etiqueta: el clasificador puede producir salidas no conformes con el formato esperado si se usa fuera de su distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUIVILI/gemma-3-4b-prompt-injection-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/deepset/prompt-injections
- Proyecto AgentShield: https://github.com/yingxiangge/agentshield
