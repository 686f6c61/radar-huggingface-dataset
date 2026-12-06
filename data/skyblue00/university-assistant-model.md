# skyblue00/university-assistant-model

## Resumen

university-assistant-model es un adaptador LoRA publicado por el usuario skyblue00 en Hugging Face, construido sobre el modelo base microsoft/Phi-4-mini-instruct. Se distribuye como repositorio PEFT (librería peft 0.22.0) con pesos en safetensors y un tamano de repositorio de 2,6 GB. Por su nombre y su base, esta orientado a tareas de asistencia conversacional en el ambito universitario, aunque la model card no documenta el conjunto de datos de entrenamiento ni el proceso de ajuste.

El modelo hereda la arquitectura y las capacidades del Phi-4-mini-instruct de Microsoft, un transformer denso de la familia Phi-4 en su variante mini, pensado para generacion de texto e instrucciones en entornos con recursos limitados. El adaptador anade un ajuste especifico de dominio sin modificar los pesos base, lo que permite cargarlo junto al modelo original mediante PEFT.

Su relevancia practica es limitada pero concreta: sirve como ejemplo de ajuste ligero de un modelo pequeno para un dominio vertical (asistencia universitaria) y como punto de partida para quien quiera reproducir o extender el ajuste. La informacion publicada es escasa: la model card es la plantilla por defecto de Hugging Face sin rellenar, y no se declaran licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso microsoft/Phi-4-mini-instruct |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el modelo base Phi-4-mini-instruct tiene 3,8 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Phi-4-mini-instruct soporta 128 000 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. Se aplica sobre microsoft/Phi-4-mini-instruct, un transformer decoder-only denso de la familia Phi-4 de Microsoft, disenado para instrucciones y conversacion con un contexto declarado de 128 000 tokens en el modelo base. El adaptador modifica un subconjunto de matrices de atencion y proyeccion mediante descomposicion de bajo rango, lo que reduce el numero de parametros entrenables y el coste de ajuste.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos, el regimen de precision (fp16, bf16, fp32) ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta hiperparametros de LoRA (rango, alpha, dropout) ni la duracion del entrenamiento. El unico dato tecnico explicito es la version de PEFT utilizada (0.22.0) y la referencia a la calculadora de impacto de Lacoste et al. (2019) en la seccion de impacto ambiental, que no aporta cifras concretas.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas no declarados; se asume herencia del modelo base).
- Razonamiento de instrucciones y respuesta a preguntas, heredado de Phi-4-mini-instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Phi-4-mini-instruct lo soporta, pero no se confirma que el adaptador lo preserve.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no declaradas.
- Modo thinking, vision o audio: no disponible (Phi-4-mini-instruct es solo texto).

## Casos de uso

- Asistente de informacion universitaria: el adaptador puede responder consultas sobre calendario academico, normativa o tramites si el ajuste se realizo con datos de ese dominio; conviene validar la calidad con un conjunto de prueba propio antes de desplegarlo.
- Prototipo de chatbot de atencion al estudiante: al estar construido sobre un modelo pequeno, permite iterar rapidamente en local con una sola GPU consumer y evaluar el ajuste antes de invertir en un modelo mayor.
- Base para ajustes de dominio adicionales: al ser un adaptador LoRA, se puede combinar con otros adaptadores o seguir entrenando con PEFT sobre el mismo modelo base.
- Experimentacion academica: util como referencia de como empaquetar y publicar un adaptador LoRA sobre Phi-4-mini-instruct en Hugging Face.
- Generacion de respuestas FAQ: para preguntas frecuentes de un departamento o servicio universitario, con contexto corto y respuestas acotadas.
- Despliegue en entornos con recursos limitados: el modelo base de 3,8 mil millones de parametros cabe en GPUs consumer de 8-16 GB en cuantizacion de 4 bits, lo que facilita pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Phi-4-mini-instruct (3,8 mil millones de parametros). En fp16, aproximadamente 7,6 GB; en cuantizacion de 4 bits, en torno a 2-3 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para fp16; GPUs consumer de 8 GB o mas para cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion, y en 16 GB en fp16.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| skyblue00/university-assistant-model | adaptador LoRA sobre 3,8 mil millones | no disponible (base: 128 000 tokens) | no disponible | Hugging Face, 97 descargas |
| microsoft/Phi-4-mini-instruct | 3,8 mil millones | 128 000 tokens | MIT | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 mil millones | 32 768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,2 mil millones | 128 000 tokens | Llama 3.2 Community License | Hugging Face |

El adaptador no aporta mejoras medibles frente al modelo base sin evaluacion publicada; su interes esta en el ajuste de dominio, no en el rendimiento bruto.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay informacion sobre datos, evaluacion, sesgos ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido. La licencia del modelo base (MIT en Phi-4-mini-instruct) no cubre automaticamente el adaptador.
- Riesgo de alucinacion inherente al modelo base, agravado por la falta de evaluacion del ajuste.
- No hay evidencia de que el adaptador preserve tool calling, modo thinking ni capacidades multilingues del modelo base.
- El ajuste puede haber sobreajustado al dominio universitario y degradar el rendimiento general.
- Solo 97 descargas y 0 likes: sin validacion por parte de la comunidad.
- Para produccion, conviene evaluar el adaptador contra el modelo base en un conjunto de prueba propio y verificar la licencia con el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyblue00/university-assistant-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Calculadora de impacto de Lacoste et al. (2019): https://mlco2.github.io/impact#compute
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
