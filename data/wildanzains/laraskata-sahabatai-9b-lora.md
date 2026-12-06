# wildanzains/laraskata-sahabatai-9b-lora

## Resumen

laraskata-sahabatai-9b-lora es un adaptador LoRA (PEFT) publicado por el usuario wildanzains sobre el modelo Sahabat-AI/gemma2-9b-cpt-sahabatai-v1-instruct, que a su vez es un ajuste del Gemma 2 de 9.000 millones de parametros de Google orientado a instrucciones en indonesio. El adaptador se ha entrenado durante una sola epoca sobre un dataset no especificado, con un total de 169 pasos y un batch efectivo de 16, alcanzando una perdida de validacion de 0,0037.

El modelo hereda por tanto la arquitectura transformer decoder-only de Gemma 2, con 9B parametros, atencion con ventana deslizante alternada y un contexto de 8.192 tokens en el modelo base. El adaptador en si ocupa solo 0,3 GB en el repositorio, lo que refleja que unicamente se almacenan los pesos LoRA y no los pesos completos del modelo base.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de un autor individual, sin model card completada, sin benchmarks publicados y sin documentacion sobre el dataset de entrenamiento. Resulta util como referencia para entender el ecosistema de adaptadores LoRA sobre modelos regionales (en este caso, indonesio), pero no es un modelo recomendado para produccion sin una evaluacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), adaptador LoRA sobre el modelo base |
| Parametros totales | 9.000 millones (modelo base); el adaptador LoRA ocupa 0,3 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredado del modelo base Gemma 2 9B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible (el modelo base esta orientado a indonesio; el adaptador no declara idiomas) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Sahabat-AI/gemma2-9b-cpt-sahabatai-v1-instruct, un Gemma 2 de 9B ajustado por Sahabat-AI para instrucciones en indonesio. Gemma 2 9B emplea una arquitectura transformer decoder-only con atencion por ventana deslizante alternada entre capas locales y globales, normalizacion RMSNorm y activacion GeGLU. El adaptador LoRA congela los pesos base e inyecta matrices de baja rango en las capas de atencion y feed-forward, lo que permite un ajuste eficiente en memoria.

El entrenamiento se realizo con PEFT 0.22.0, Transformers 5.26.0, PyTorch 2.11.0+cu130 y Datasets 5.2.0. Los hiperparametros declarados son: learning rate 0,0002, batch de entrenamiento 1 con 16 pasos de acumulacion de gradiente (batch efectivo 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 1 epoca, precision mixta nativa AMP y semilla 42. El dataset de entrenamiento no se especifica ("unknown dataset"). La perdida de entrenamiento evoluciono de 0,0036 a 0,0032 y la de validacion de 0,0056 a 0,0037 en 169 pasos.

No se documenta ninguna innovacion tecnica adicional (no hay decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO declaradas en la informacion disponible). El ajuste parece ser un fine-tuning supervisado estandar sobre el modelo instruct.

## Capacidades

- Generacion de texto conversacional en el idioma del dataset de ajuste (no declarado; el modelo base esta orientado a indonesio).
- Razonamiento y respuesta a instrucciones heredados del modelo base Sahabat-AI/gemma2-9b-cpt-sahabatai-v1-instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base, que no lo declara explicitamente).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas; el modelo base esta especializado en indonesio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Ajuste fino regional para indonesio: el adaptador puede emplearse como punto de partida para tareas de generacion de texto en indonesio sobre el modelo base Sahabat-AI, aprovechando el ajuste adicional del autor.
- Experimentacion academica con LoRA: sirve como ejemplo reproducible de un fine-tuning de 1 epoca con PEFT sobre un modelo de 9B, util para comparar hiperparametros y curvas de perdida.
- Prototipado de asistentes conversacionales en indonesio: el modelo puede desplegarse con la libreria PEFT y Transformers para generar respuestas multi-turno en ese idioma, aunque requiere validacion manual.
- Base para merges y adaptadores adicionales: al ser un adaptador LoRA de bajo rango, puede combinarse con otros adaptadores o fusionarse con los pesos base para tareas especificas.
- Investigacion sobre sesgos y calidad en modelos regionales: permite estudiar como un ajuste de 169 pasos afecta al comportamiento del modelo base en dominios concretos.
- Evaluacion comparativa de adaptadores: util para medir el impacto de un fine-tuning corto frente al modelo base en tareas de generacion de texto, siempre que se disponga de un conjunto de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perdida de validacion de 0,0037 al final del entrenamiento (epoca 1, paso 169), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base completo. En fp16, Gemma 2 9B necesita aproximadamente 18-20 GB de VRAM; en cuantizacion 8-bit, unos 10-12 GB; en 4-bit (GGUF/AWQ), unos 6-8 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 justo o 8-bit; RTX 3090/4080 para cuantizacion 8-bit o 4-bit.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion 8-bit o 4-bit; en RTX 3090/4080 con 4-bit.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI (con adaptadores).
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| laraskata-sahabatai-9b-lora | 9B (adaptador LoRA) | 8.192 | gemma | Hugging Face (6 descargas) | Ajuste de 1 epoca, sin benchmarks |
| Sahabat-AI/gemma2-9b-cpt-sahabatai-v1-instruct | 9B | 8.192 | gemma | Hugging Face | Modelo base, orientado a indonesio |
| google/gemma-2-9b-it | 9B | 8.192 | gemma | Hugging Face | Modelo original de Google, multilingue |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

## Limitaciones y advertencias

- Model card incompleta: el autor no documenta el dataset de entrenamiento, los idiomas ni los usos previstos, lo que impide evaluar la calidad y los sesgos del ajuste.
- Riesgo de alucinacion: no evaluado; al ser un fine-tuning corto sobre un modelo instruct, el riesgo es similar o superior al del modelo base.
- Limitaciones de idioma: el modelo base esta orientado a indonesio; el adaptador no declara idiomas adicionales, por lo que su rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia Gemma Terms of Use impone condiciones de uso comercial, restricciones de redistribucion y obligaciones de atribucion; es necesario revisarlas antes de un uso en produccion.
- Perdida de validacion muy baja (0,0037) que puede indicar sobreajuste al dataset de entrenamiento, dado el reducido numero de pasos (169) y la ausencia de datos de evaluacion independientes.
- Sin benchmarks ni evaluacion humana: no hay evidencia de mejora frente al modelo base en tareas concretas.
- Numero de descargas muy bajo (6) y ausencia de likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- [Hugging Face: wildanzains/laraskata-sahabatai-9b-lora](https://huggingface.co/wildanzains/laraskata-sahabatai-9b-lora)
- [Modelo base: Sahabat-AI/gemma2-9b-cpt-sahabatai-v1-instruct](https://huggingface.co/Sahabat-AI/gemma2-9b-cpt-sahabatai-v1-instruct)
- [Gemma 2 de Google](https://huggingface.co/google/gemma-2-9b-it)
- [Licencia Gemma Terms of Use](https://ai.google.dev/gemma/terms)
