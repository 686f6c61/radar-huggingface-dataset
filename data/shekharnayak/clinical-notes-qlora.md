# ShekharNayak/clinical-notes-qlora

## Resumen

clinical-notes-qlora es un adaptador LoRA entrenado sobre el modelo base unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit, publicado por ShekharNayak en Hugging Face. Su funcion es convertir transcripciones simuladas de visitas clinicas en notas estructuradas en JSON con cinco campos, un formato util para pipelines de documentacion medica automatica. El adaptador se distribuye como pesos PEFT (safetensors) con un tamano de repositorio de 0,1 GB.

El entrenamiento se realizo con Unsloth QLoRA sobre 67 visitas del conjunto ACI-Bench, durante dos epocas en una GPU Colab T4, con rango 16, alpha 32 y tasa de aprendizaje 2e-4. El proyecto es experimental y de investigacion: el propio autor advierte que los resultados en 50 visitas de validacion, aunque generaron JSON valido en todos los casos, presentaron historiales vacios e incluso dosis de medicacion inventadas.

Su relevancia es limitada y practica a la vez: sirve como ejemplo reproducible de QLoRA aplicado a un dominio regulado y demuestra por que la evaluacion estricta es imprescindible antes de acercar este tipo de adaptadores a datos reales de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | Modelo base 1.500 millones; adaptador LoRA con rango 16 y alpha 32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Modelo base entrenado en bnb-4bit; pesos del adaptador en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parametros en configuracion Instruct, cargado en cuantizacion de 4 bits (bnb-4bit) durante el ajuste. El metodo de entrenamiento es QLoRA mediante Unsloth, con rango 16, alpha 32 y tasa de aprendizaje 2e-4, durante dos epocas sobre 67 visitas del benchmark ACI-Bench.

No se dispone de informacion sobre la composicion detallada del dataset de entrenamiento, longitud de secuencias ni tecnicas adicionales de optimizacion. El prompt de inferencia asociado al adaptador se encuentra en el archivo prepare.py del repositorio de GitHub del autor.

## Capacidades

- Generacion de notas clinicas estructuradas en JSON con cinco campos a partir de transcripciones de visitas.
- Generacion de texto en ingles.
- Ajuste fino especifico de dominio sobre un modelo Instruct, por lo que conserva parte de las capacidades conversacionales del base.
- No hay informacion sobre soporte de tool calling, function calling ni comportamiento en agentes.
- No hay informacion sobre capacidades multilingues: el modelo esta etiquetado solo como ingles.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.

## Casos de uso

- Investigacion academica sobre generacion de notas clinicas: el adaptador permite reproducir el pipeline de QLoRA en un conjunto publico como ACI-Bench y analizar errores de extraccion de entidades y medicacion.
- Evaluacion de metodos de cuantizacion y ajuste eficiente: sirve para comparar variantes de LoRA y QLoRA sobre un modelo de 1.500 millones en un entorno T4.
- Prototipado de esquemas de salida estructurada: se puede usar como punto de partida para disenar plantillas JSON de notas medicas antes de escalar a modelos mayores.
- Analisis de fallos en extraccion de historial clinico: el comportamiento documentado (historiales vacios, dosis inventadas) lo convierte en un caso de estudio para metricas de fidelidad y validacion.
- Demos educativas de despliegue con PEFT: permite mostrar la carga de un adaptador LoRA junto al modelo base mediante hf download y peft.
- Benchmark de validacion de salidas JSON: util para construir tests de esquema y detectar campos vacios en produccion simulada.
- No debe emplearse en atencion clinica real ni con datos de pacientes; el propio autor lo restringe a investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta una evaluacion cualitativa sobre 50 visitas cortas de validacion: el 100 % genero JSON valido, todos los campos de historial quedaron vacios y algunas dosis de medicacion fueron inventadas. No se proporcionan metricas numericas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ocupa aproximadamente 1-1,5 GB de pesos; con sobrecarga de contexto y activaciones se estima entre 2 y 4 GB para inferencia.
- GPU recomendadas: T4 (entrenamiento usado por el autor), RTX 3060 o superiores, RTX 4090, A10G, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en cuantizacion 4 bits.
- Opciones de despliegue: PEFT junto a transformers; el modelo base admite variantes GGUF para llama.cpp u Ollama, aunque el adaptador debe fusionarse o cargarse con peft. No hay informacion sobre compatibilidad directa con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-notes-qlora | Base 1,5B + adaptador LoRA | no disponible | Notas clinicas JSON (ingles) | no disponible | Hugging Face y GitHub |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Modelo generalista Instruct | no disponible | Hugging Face |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | 1,5B | no disponible | Modelo generalista en 4 bits | no disponible | Hugging Face |

No se dispone de informacion sobre modelos comparables especificos de notas clinicas en la documentacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es solo para investigacion y no debe usarse con datos reales de pacientes ni para decisiones clinicas.
- Los 50 casos de validacion produjeron campos de historial vacios en su totalidad.
- Se documento invencion de dosis de medicacion, un riesgo critico en ambito clinico.
- Licencia no disponible: no se puede verificar si permite uso comercial.
- Solo ingles.
- Entrenado con 67 visitas y dos epocas, lo que limita la generalizacion.
- Riesgo de alucinacion en entidades clinicas y valores numericos.
- No hay documentacion sobre sesgos ni evaluacion de robustez.
- Al ser un adaptador LoRA, requiere cargar el modelo base y el tokenizer correctamente, lo que anade complejidad al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShekharNayak/clinical-notes-qlora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio de codigo y evaluacion: https://github.com/ShadowOO7/clinical-notes-qlora
- Prompt de inferencia (prepare.py): https://github.com/ShadowOO7/clinical-notes-qlora/blob/main/prepare.py
- ACI-Bench: https://github.com/wyim/aci-bench
