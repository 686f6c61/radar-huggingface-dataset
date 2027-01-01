# Tiendat88/Qwen3-4B-VietNamese-Legal-Chat-mlx-6bit

## Resumen
Tiendat88/Qwen3-4B-VietNamese-Legal-Chat-mlx-6bit es una cuantizacion comunitaria en 6 bits con MLX del modelo luanngo/Qwen3-4B-VietNamese-Legal-Chat, un ajuste de Qwen3-4B orientado a conversacion legal en vietnamita. La distribucion la mantiene un tercero (Tiendat88) y no tiene filiacion con los autores originales; su objetivo es reducir el peso en disco de 8,04 GB a 3,27 GB para ejecutar inferencia en Apple Silicon con mlx-lm.

El modelo original parte de la familia Qwen3 de 4.000 millones de parametros, con licencia Apache 2.0 e idiomas vietnamita e ingles. La relevancia practica de esta variante es que permite desplegar un asistente legal en vietnamita en un Mac con memoria unificada reducida, algo inviable con el checkpoint original de 8,04 GB.

La cuantizacion no preserva exactamente la distribucion del modelo original: segun la model card, la perplejidad sobre 13.797 tokens de vietnamita (frases de test de FLEURS) pasa de 18,79 a 19,08, con una divergencia KL de 0,0175 y un 92,8% de coincidencia en el token predicho top-1. No hay mediciones equivalentes para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), cuantizado a 6 bits con MLX |
| Parametros totales | 4.000 millones (nominales, segun el nombre del modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6-bit MLX (existen variantes comunitarias del autor en 8-bit y 6-bit) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Qwen3-4B: un transformer decoder-only denso de 4.000 millones de parametros. Esta variante concreta no reentrena el modelo: aplica una cuantizacion de 6 bits en formato MLX sobre el checkpoint original luanngo/Qwen3-4B-VietNamese-Legal-Chat, que a su vez es un ajuste del modelo Qwen3-4B con datos legales en vietnamita. No se detallan en la informacion disponible los datasets, el numero de tokens de entrenamiento ni si el ajuste original uso RLHF o DPO; la model card remite a la ficha del modelo base para esos apartados.

La conversión comunitaria introduce dos ajustes tecnicos relevantes. Primero, la cuantizacion 6-bit con MLX (mitad de rango respecto a 8-bit) reduce el peso del repo a 3,27 GB, un 59% menos que los 8,04 GB del original, con una degradacion medida de perplejidad de 0,29 puntos. Segundo, se anade el token `<|im_end|>` a `eos_token_id`, ya que la configuracion del modelo original lo omitia y la generacion no se detenia al finalizar la respuesta, lo que provocaba continuaciones innecesarias.

## Capacidades
- Generacion de texto conversacional para consultas y asistencia de contenido legal en vietnamita, que es el ambito para el que fue ajustado.
- Comprension y respuesta en ingles (el modelo declara `vi` y `en`), aunque el ajuste se orienta al vietnamita y no se han medido metricas en ingles.
- Conversaciones multiturno mediante `apply_chat_template` de mlx-lm.
- Inferencia local optimizada para Apple Silicon (Metal) usando MLX.
- No se documentan capacidades de tool calling, agentes, codigo, matematicas ni vision en la informacion disponible.

## Casos de uso
- Asistente legal en vietnamita en un Mac: el modelo responde preguntas sobre normativa o conceptos legales en local, sin conexion y sobre un equipo de escritorio con memoria unificada, gracias a los 3,27 GB del checkpoint.
- Prototipado de chatbots legales en Apple Silicon: se carga con `mlx_lm.chat` o la API de `mlx_lm` para validar el comportamiento del ajuste antes de mover la carga a un servidor con GPU.
- Aplicacion de escritorio offline para despachos: el asistente legal puede incorporarse en una app nativa de macOS que no envia datos de clientes a la nube.
- Desarrollo de demos para publico vietnamita: las frases FLEURS y la latencia local permiten evaluar respuestas en un portatil frente a usuarios.
- Filtros y clasificacion de consultas legales: usar el modelo como primera capa para reformular o resumir consultas legales antes de derivarlas a un sistema mayor.
- Investigacion en compresion de modelos: la cuantizacion 6-bit sirve como caso de estudio de degradacion respecto a 8-bit y al original, con perplejidad y KL ya publicados.
- Evaluacion comparativa de idioma: el checkpoint permite obtener respuestas en vietnamita sin depender de servicios externos, util para comparar modelos en entornos controlados.

## Benchmarks y rendimiento
La unica metrica publicada por el autor es la calidad de la cuantizacion frente al original, medida sobre 13.797 tokens de texto vietnamita de las frases de test de FLEURS.

| Version | Tamano | Perplejidad (menor es mejor) | KL | Coincidencia top-1 |
|---|---|---|---|---|
| Original | 8,04 GB | 18,79 | no disponible | no disponible |
| 8-bit | 4,27 GB | 18,79 | 0,0031 | 96,7% |
| 6-bit (esta) | 3,27 GB | 19,08 | 0,0175 | 92,8% |

El propio autor advierte de que estos valores miden la deriva respecto al original y no la calidad de las respuestas. No se han publicado resultados de benchmarks task-oriented (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se han medido metricas para idiomas distintos del vietnamita.

## Requisitos de hardware
- Inferencia en Apple Silicon: el peso cuantizado ocupa 3,27 GB en disco; la memoria unificada necesaria supera esa cifra por el overhead de activaciones y cache KV, por lo que un Mac con 8 GB es el minimo practico y 16 GB da margen.
- No pensado para GPU NVIDIA: el formato es MLX (`library_name: mlx`), por lo que no puede cargarse directamente en vLLM, TGI o llama.cpp en su forma actual.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.chat` o Python `load`/`generate`) y el ecosistema MLX de Apple. No se documenta soporte para Ollama ni llama.cpp.
- Para ejecutar el modelo con otros runners seria necesario convertir el checkpoint a otro formato o usar el modelo original de luanngo, que con 8,04 GB requiere al menos 10 GB de memoria de GPU en fp16/8-bit estimado.
- Latencia y throughput: no disponibles; dependen del chip Apple y de la longitud de generacion. No hay cifras publicadas.
- No se recomienda usar el repositorio con la biblioteca transformers directamente, porque los pesos estan en el formato master de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Perplejidad (vi, FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-VietNamese-Legal-Chat (original) | 4B | 8,04 GB | 18,79 | apache-2.0 | HF (luanngo) |
| Qwen3-4B-VietNamese-Legal-Chat-mlx-8bit | 4B | 4,27 GB | 18,79 | apache-2.0 | HF (Tiendat88) |
| Este modelo (mlx-6bit) | 4B | 3,27 GB | 19,08 | apache-2.0 | HF (Tiendat88) |

Frente al original, este 6-bit pierde 4,8 puntos porcentuales de coincidencia top-1 pero reduce casi 5 GB el peso. Frente a la variante 8-bit del mismo autor, ahorra 1 GB adicional a cambio de 3,9 puntos de coincidencia top-1 y un KL cinco veces mayor. No hay datos comparativos con otros modelos legales en vietnamita en la informacion disponible.

## Limitaciones y advertencias
- Es una conversion comunitaria, no afiliada a los autores originales; para informacion de entrenamiento, sesgos y citacion hay que consultar la ficha del modelo base.
- Degradacion cuantificada: perplejidad +0,29 respecto al original, KL 0,0175 y 92,8% de coincidencia top-1; los errores pueden concentrarse en tokens raros del dominio legal.
- No hay evaluacion en ingles ni de tareas legales; la perplejidad FLEURS no garantiza acierto juridico.
- Riesgo de alucinacion: es un modelo pequeno (4B) ajustado a un dominio especializado; no debe usarse como fuente de asesoramiento legal sin verificacion humana.
- Contexto: la longitud de contexto real del checkpoint no se especifica en la informacion disponible, por lo que hay que consultar el modelo base antes de asumir ventanas largas.
- Licencia Apache 2.0 heredada del original; permite uso comercial, pero conviene revisar las condiciones del modelo base.
- Requiere Apple Silicon y `mlx-lm`; no es portable a GPU NVIDIA sin conversion de formato.
- Bug corregido: el modelo original no incluia `<|im_end|>` en `eos_token_id`; si se reutiliza el original en otro runner debe aplicarse el mismo parche para que genere con parada correcta.
- No se han publicado resultados de benchmarks de tareas; cualquier decision basada solo en la perplejidad FLEURS es insuficiente para produccion.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/Tiendat88/Qwen3-4B-VietNamese-Legal-Chat-mlx-6bit
- Modelo base: https://huggingface.co/luanngo/Qwen3-4B-VietNamese-Legal-Chat
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/Qwen3-4B-VietNamese-Legal-Chat-mlx-8bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
