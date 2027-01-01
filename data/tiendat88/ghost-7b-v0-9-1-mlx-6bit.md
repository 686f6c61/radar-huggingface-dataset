# Tiendat88/ghost-7b-v0.9.1-mlx-6bit

## Resumen

ghost-7b-v0.9.1-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo ghost-x/ghost-7b-v0.9.1, un modelo de generacion de texto de 7.000 millones de parametros de tipo Mistral. La conversion la ha realizado el usuario Tiendat88 de forma independiente, sin afiliacion con los autores originales, y esta pensada para ejecutarse en Apple silicon (Mac con chip M) mediante la libreria mlx-lm.

El objetivo del modelo es reducir el peso en disco del original de 14,48 GB a 5,88 GB (un 59 % menos) manteniendo una deriva minima respecto a los pesos de referencia: sobre 30.660 tokens de vietnamita del conjunto de test FLEURS, la perplejidad pasa de 4,80 a 4,84 y la coincidencia top-1 con el original es del 95,8 %.

Es relevante ahora porque permite desplegar un modelo de 7B en portatiles Mac con memoria unificada de 16 GB sin recurrir a CUDA ni a GPUs dedicadas, con una perdida medible y acotada frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (según tag de Hugging Face; no se detalla más) |
| Parametros totales | 7B (según nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), con variante 8 bits disponible del mismo autor de conversion |
| Idiomas soportados | ingles (en) y vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm); tamano del repo 5,9 GB |

## Arquitectura y entrenamiento

El modelo base es ghost-x/ghost-7b-v0.9.1, de arquitectura Mistral (el tag del repositorio indica "mistral"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la del modelo original para esos detalles.

Esta version es una conversion cuantizada a 6 bits realizada con MLX para Apple silicon. El autor de la conversion reporta metricas de deriva frente al original: sobre 30.660 tokens de vietnamita del test FLEURS, el modelo de 6 bits obtiene perplejidad 4,84 frente a 4,80 del original (14,48 GB), con una divergencia KL de 0,0108 y una coincidencia top-1 del 95,8 %. Para comparar, la variante de 8 bits (7,69 GB) obtiene perplejidad 4,80, KL de 0,0016 y coincidencia top-1 del 98,3 %. Estas cifras miden el alejamiento respecto a los pesos originales, no la calidad de las respuestas, y solo se midieron en vietnamita.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Instrucciones mediante plantilla de chat (apply_chat_template en el ejemplo de uso).
- Soporte de ingles y vietnamita.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento (etiquetas think).

## Casos de uso

- Asistentes conversacionales en local para usuarios de Mac: mediante mlx_lm.chat o la API de Python se puede mantener una conversacion en ingles o vietnamita sin enviar datos a la nube, con un modelo que ocupa 5,88 GB en disco y se carga en memoria unificada.
- Atencion al cliente en vietnamita: el modelo esta evaluado especificamente en vietnamita (perplejidad 4,84 en FLEURS) y su licencia MIT permite integrarlo en un producto comercial sin coste de licencia.
- Prototipado rapido en portatiles de desarrollo: al ejecutarse con mlx-lm sobre Apple silicon, permite iterar sobre prompts y plantillas de chat sin GPU dedicada ni instalacion de CUDA.
- Fine-tuning o adaptacion ligera en Mac: el formato MLX y el soporte de mlx-lm facilitan entrenar adaptadores o evaluar variantes sobre el modelo cuantizado antes de pasar a una version de mayor precision.
- Generacion de texto en entornos sin conectividad: aplicaciones de escritorio o CLI con requisitos de privacidad pueden empaquetar los 5,88 GB de pesos junto con el binario de mlx-lm.
- Evaluacion comparativa de cuantizacion: sirve como referencia practica para medir la perdida de calidad de 6 bits frente a 8 bits y al original en un modelo de 7B, usando las metricas de deriva publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de deriva frente al modelo original:

| Modelo | Tamano | Perplejidad ↓ | KL ↓ | Coincidencia top-1 ↑ |
|---|---|---|---|---|
| ghost-7b-v0.9.1 (original) | 14,48 GB | 4,80 | – | – |
| ghost-7b-v0.9.1-mlx-8bit | 7,69 GB | 4,80 | 0,0016 | 98,3 % |
| ghost-7b-v0.9.1-mlx-6bit | 5,88 GB | 4,84 | 0,0108 | 95,8 % |

Las mediciones se realizaron sobre 30.660 tokens de vietnamita del conjunto de test FLEURS. No se midieron otros idiomas.

## Requisitos de hardware

- Plataforma: Apple silicon (Mac con chip M); la libreria mlx-lm no soporta CUDA. No se indica compatibilidad con GPU NVIDIA ni CPU x86.
- Peso en disco: 5,88 GB en formato MLX 6 bits. La model card no especifica el tamaño del repositorio (en Hugging Face figura 5,9 GB).
- Memoria unificada recomendada: no disponible de forma explicita; con 5,88 GB de pesos, los Mac con 16 GB de memoria unificada resultan el entorno razonable segun el peso del modelo, pero no hay cifra publicada.
- GPUs recomendadas (NVIDIA): no aplica; el modelo no esta en formato compatible con CUDA.
- Despliegue: mlx-lm (comandos mlx_lm.chat y API de Python load/generate).
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| ghost-7b-v0.9.1-mlx-6bit | 7B (sin verificar) | 5,88 GB | 6 bits MLX | MIT | Apple silicon (mlx-lm) |
| ghost-7b-v0.9.1-mlx-8bit | 7B (sin verificar) | 7,69 GB | 8 bits MLX | MIT | Apple silicon (mlx-lm) |
| ghost-7b-v0.9.1 (original) | 7B (sin verificar) | 14,48 GB | sin cuantizar | MIT | original |
| Otras alternativas de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion disponible sobre modelos comparables de otros autores (ventana de contexto, benchmarks de tareas y rendimiento de los tres formatos aqui listados no se detallan).

## Limitaciones y advertencias

- Conversion comunitaria: realizada por Tiendat88, sin afiliacion con los autores de ghost-x/ghost-7b-v0.9.1; los fallos derivados de la cuantizacion no estan respaldados por el autor original.
- Deriva medida solo en vietnamita: las metricas de perplejidad y coincidencia top-1 corresponden a 30.660 tokens de vietnamita (FLEURS); no hay mediciones en ingles.
- Perdida cuantificable: la coincidencia top-1 del 95,8 % implica que aproximadamente 1 de cada 24 predicciones de token difiere del modelo original.
- Riesgo de alucinacion: no se documenta en la model card; debe asumirse el comportamiento tipico de un modelo de 7B sin datos de evaluacion de fidelidad.
- Idiomas limitados a ingles y vietnamita; no se garantiza rendimiento en castellano ni en otros idiomas.
- Contexto, entrenamiento y sesgos del modelo base no estan detallados en esta model card; se remite a la del original.
- Licencia MIT: permite uso comercial, con la obligacion habitual de conservar el aviso de copyright y la licencia; conviene verificar la licencia del modelo base antes de redistribuir.
- Uso restringido a Apple silicon: no es desplegable en infraestructura CUDA con las herramientas habituales (vLLM, TGI o llama.cpp).
- Recuento de parametros sin verificar segun Hugging Face; no debe inferirse el consumo de VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/ghost-7b-v0.9.1-mlx-6bit
- Modelo base: https://huggingface.co/ghost-x/ghost-7b-v0.9.1
- Variante 8 bits: https://huggingface.co/Tiendat88/ghost-7b-v0.9.1-mlx-8bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
