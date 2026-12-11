# Prismner/RayerCrafter-V2-9B

## Resumen

RayerCrafter-V2-9B es un adaptador LoRA (PEFT) publicado por el usuario Prismner en Hugging Face, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base ornith-ai/Ornith-1.5-9B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que requieren cargar el modelo base para poder utilizarse. El repositorio ocupa 0,1 GB, lo que es coherente con un adaptador LoRA y no con un modelo de 9.000 millones de parametros.

La model card publicada es la plantilla por defecto de Hugging Face sin rellenar: no incluye informacion sobre datos de entrenamiento, hiperparametros, evaluacion, licencia ni idiomas. El autor no ha documentado el proceso de entrenamiento ni los objetivos del ajuste, por lo que la mayor parte de las especificaciones tecnicas no estan disponibles.

El modelo es relevante unicamente como artefacto de investigacion temprana: tiene cero descargas y cero likes en el momento de la consulta, fue creado y actualizado el mismo dia (11 de diciembre de 2026) y no cuenta con documentacion que permita evaluar su calidad o idoneidad para produccion. Cualquier uso deberia considerarse experimental y requeriria una evaluacion propia por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base ornith-ai/Ornith-1.5-9B); arquitectura del base no disponible |
| Parametros totales | 9B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin documentar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Metodo de ajuste | SFT (supervised fine-tuning) con TRL |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT (version 0.22.0) y TRL, segun las etiquetas del repositorio. Esto implica que el entrenamiento se realizo congelando los pesos del modelo base ornith-ai/Ornith-1.5-9B e inyectando matrices de bajo rango en determinadas capas, aunque no se especifica en que capas, con que rango ni con que valores de alpha.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, la presencia de RLHF o DPO, ni los hiperparametros del SFT (tasa de aprendizaje, batch size, epocas). Tampoco se documenta si el ajuste se realizo en precision mixta bf16 o fp16. La unica referencia tecnica concreta es la version de PEFT empleada.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican que el adaptador esta orientado a dialogo, aunque no se detalla el formato de chat esperado.
- Ajuste supervisado sobre el modelo base: se espera que herede las capacidades del modelo ornith-ai/Ornith-1.5-9B, pero al no estar documentadas las del base en esta ficha, no es posible confirmarlas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion con adaptadores LoRA: el caso de uso mas realista es cargar el adaptador sobre el modelo base con `PeftModel.from_pretrained` para estudiar como un SFT de bajo rango modifica el comportamiento del modelo original. Adecuado por su tamano reducido (0,1 GB) y su naturaleza modular.
- Investigacion de tecnicas de fine-tuning: sirve como ejemplo reproducible de un pipeline TRL + PEFT, aunque la falta de hiperparametros limita su valor como referencia metodologica.
- Pruebas de formato conversacional: si el autor ajusto el adaptador para un formato de chat concreto, podria emplearse para validar plantillas de prompt, siempre verificando manualmente la salida.
- Base para un segundo ajuste: al ser un adaptador LoRA, puede combinarse o continuar entrenandose con datos propios, aunque sin documentacion del base el resultado es impredecible.
- Evaluacion comparativa de adaptadores: util para medir el impacto de un SFT sobre el modelo ornith-ai/Ornith-1.5-9B frente al base sin ajustar.
- Docencia y demostraciones de PEFT: por su ligereza, es adecuado para mostrar en un entorno controlado como se carga y aplica un adaptador LoRA con la libreria peft.

En ningun caso se recomienda su uso en produccion sin una evaluacion previa exhaustiva, dado que no hay benchmarks ni documentacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base ornith-ai/Ornith-1.5-9B. Para un transformer denso de 9B en fp16 se requieren aproximadamente 18 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits (si el base la soporta) podria bajar a 6-7 GB. El adaptador LoRA anade un overhead minimo.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo: probablemente si, en cuantizacion de 4 u 8 bits, en RTX 3090, 4080, 4090 o equivalentes con 16 GB o mas, siempre que el modelo base sea compatible con llama.cpp o GPTQ/AWQ.
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM y TGI soportan adaptadores LoRA de forma nativa (verificar compatibilidad con la arquitectura del base); llama.cpp y Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, paso no documentado por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RayerCrafter-V2-9B | 9B (base) + LoRA | no disponible | no disponible | safetensors (PEFT) | Hugging Face, 0 descargas |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | no disponible | no disponible | Modelo base del adaptador |
| Mistral 7B Instruct | 7B | 32k | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community License | safetensors, GGUF | Ampliamente disponible |

La comparativa con Mistral 7B y Llama 3.1 8B se incluye como referencia de categoria (modelos densos de 7-9B para generacion de texto), no porque exista una equivalencia funcional demostrada: RayerCrafter-V2-9B carece de benchmarks y de licencia declarada, lo que impide una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla por defecto, sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion; ademas, la licencia efectiva puede venir condicionada por la del modelo base ornith-ai/Ornith-1.5-9B, que no se detalla.
- Riesgo de alucinacion: desconocido, al no haber evaluacion publicada; se hereda el del modelo base mas el posible efecto del SFT.
- Sesgos: no documentados; el SFT sin descripcion del dataset puede haber introducido o amplificado sesgos.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar el soporte de castellano ni la ventana de contexto efectiva.
- Estado del repositorio: cero descargas y cero likes, creado y actualizado el mismo dia, sin senales de validacion por parte de la comunidad.
- Requiere el modelo base: el adaptador no es autonomo; hay que descargar ornith-ai/Ornith-1.5-9B y verificar compatibilidad de version de PEFT (0.22.0).
- No apto para produccion sin evaluacion propia: sin benchmarks, sin model card y sin licencia, cualquier despliegue conlleva riesgo legal y de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prismner/RayerCrafter-V2-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
