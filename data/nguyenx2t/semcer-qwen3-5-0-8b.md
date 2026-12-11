# nguyenx2t/semcer-qwen3.5-0.8b

## Resumen

semcer-qwen3.5-0.8b es un modelo de evaluacion, no un modelo generativo de proposito general. Lo desarrolla nguyenx2t como componente de puntuacion del paquete `semcer`, una metrica de tasa de error de caracteres (CER) para OCR que pondera cada edicion segun su gravedad. El modelo recibe una transcripcion de referencia y una hipotesis generada por un sistema OCR o un VLM, y asigna a cada edicion de caracteres una puntuacion de severidad entre 0 (inocua) y 1 (perdida de significado).

La relevancia practica es que el CER clasico trata igual un error tipografico cosmetico que un cambio en un digito de una factura, algo que penaliza por igual a sistemas OCR muy distintos en cuanto a dano real. semcer propone una metrica ponderada por severidad y este modelo de 753 millones de parametros es el encargado de estimar esa severidad. Se apoya en el backbone de texto de Qwen/Qwen3.5-0.8B-Base, con una ventana de hasta 2.048 tokens.

El modelo se distribuye bajo licencia Apache-2.0, esta afinado sobre el modelo base de Qwen y se publica junto al paper arXiv:2610.20461. Su pipeline declarado en Hugging Face es `text-classification`, aunque su uso real es la puntuacion de ediciones dentro de la libreria `semcer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5, solo texto) |
| Parametros totales | 753.180.997 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | fp32 (model.safetensors, 3,0 GB) y bf16 (model.bf16.safetensors, 1,5 GB) |
| Idiomas soportados | ar, de, en, es, fr, hi, kn, mr, pt, ru, ta, te, th, ur, vi, zh (16 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Qwen/Qwen3.5-0.8B-Base y se reutiliza como clasificador de severidad. La entrada es la referencia y la hipotesis, seguidas de la edicion concreto con diez grafemas de contexto a cada lado, y la salida son probabilidades sobre cinco niveles de rubrica (0 a 4). La severidad final es el nivel esperado dividido entre 4, de modo que el resultado queda en el rango 0 a 1.

El entrenamiento es por destilacion de un juez LLM, DeepSeek V4 Flash, que puntuo cada edicion en la rubrica de 0 a 4. El modelo se entreno durante 100.000 pasos para predecir la distribucion del juez sobre los cinco niveles. Los datos de entrenamiento son transcripciones OCR y VLM de 25 conjuntos de datos publicos en 16 idiomas. No se utilizo valoracion humana: las etiquetas son generadas por IA. La innovacion destacable no esta en la arquitectura sino en el uso: convertir una metrica agregada de OCR en una puntuacion ponderada por el dano semantico de cada edicion.

## Capacidades

- Puntuacion de severidad de ediciones de caracteres entre una referencia y una hipotesis, con salida en el rango 0 a 1.
- Clasificacion en cinco niveles de rubrica (0 a 4) con distribucion de probabilidad por edicion.
- Evaluacion de transcripciones OCR y de VLM en 16 idiomas.
- Calculo de la metrica semcer agregada: suma de severidades dividida entre la longitud de la referencia.
- Integracion con la libreria `semcer` mediante `semcer.score(reference=..., hypothesis=...)` y `result.explain()`.
- No soporta tool calling, agentes ni generacion de texto libre: es un modelo de clasificacion de ediciones.
- No dispone de vision ni audio: el backbone es solo texto.

## Casos de uso

- Evaluacion de pipelines OCR: sustituir o complementar el CER clasico por una metrica que distinga errores cosmeticos de errores que alteran el significado, usando la severidad por edicion que produce el modelo.
- Control de calidad en digitalizacion de documentos financieros: detectar si un OCR ha cambiado un digito en un importe o una fecha, priorizando las ediciones con severidad alta frente a las que solo afectan a tipografia.
- Comparacion de sistemas OCR o VLM: ordenar candidatos por semcer en lugar de por CER bruto, ya que el modelo permite construir una clasificacion mas alineada con el dano real de cada error.
- Monitorizacion en produccion de extraccion de texto: puntuar lotes de transcripciones contra una referencia conocida y activar alertas cuando la severidad media supera un umbral.
- Investigacion en metricas de OCR: reproducir y extender los resultados del paper arXiv:2610.20461 con las 1.623 lineas de evaluacion en 16 idiomas.
- Evaluacion multilingue: aplicar la metrica en entornos con alfabetos y escrituras diversas (arabe, devanagari, tamil, telugu, kannada, tailandes, chino) gracias a la cobertura de 16 idiomas del entrenamiento.
- Auditoria de datasets de transcripcion: detectar ediciones de alta severidad en corpus OCR ya publicados para decidir que lineas requieren revision manual.

## Benchmarks y rendimiento

Los unicos datos publicados son los de concordancia con el juez LLM en 1.623 lineas retenidas en 16 idiomas (75.082 ediciones):

| Medida | Valor |
|---|---|
| Error absoluto medio por edicion | 0,038 |
| Pares de ediciones claras ordenados como el juez | 90,3% (intervalo del 95%: 89,5 a 91,1) |
| Mismo dato, idioma con menor y mayor concordancia | 87,3% y 95,1% |

Un par claro se define como dos ediciones de una misma linea cuyas severidades del juez difieren en al menos 0,125. No se han publicado resultados frente a benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otras metricas de OCR mas alla de la del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB en fp32 y 1,5 GB en bf16 para los pesos; con overhead de activaciones y contexto, un margen de 4 a 6 GB en fp32 y de 2 a 4 GB en bf16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 8 GB o mas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la via oficial es el paquete `semcer`, que descarga el repositorio en el primer uso; al ser safetensors de un backbone Qwen, tambien puede cargarse con transformers, aunque la model card solo documenta el uso via `semcer`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de una comparativa publicada con otras metricas o modelos de puntuacion de severidad en la informacion proporcionada. Como referencia de categoria, se puede contrastar con el CER clasico (metrica determinista sin modelo) y con el uso directo de un juez LLM como DeepSeek V4 Flash, del que este modelo es destilacion:

| Alternativa | Tipo | Contexto | Coste de inferencia | Licencia |
|---|---|---|---|---|
| semcer-qwen3.5-0.8b | Clasificador de severidad (0,75 B) | 2.048 tokens | Bajo (cabe en GPU de consumo) | Apache-2.0 |
| CER clasico | Metrica determinista | No aplica | Nulo | No aplica |
| Juez LLM (DeepSeek V4 Flash) | LLM generativo | No disponible | Alto | No disponible |

## Limitaciones y advertencias

- Requiere una transcripcion de referencia; no funciona como evaluador sin referencia.
- Las diferencias de severidad por debajo de aproximadamente 0,1 no son fiables.
- El juez LLM solo se comparo con lectores humanos en ingles, vietnamita y chino, por lo que la validacion humana en el resto de idiomas es limitada.
- Las ediciones que superan la ventana de 2.048 tokens no se puntuan.
- Los resultados de concordancia provienen de una unica ejecucion de entrenamiento.
- Las etiquetas de entrenamiento son generadas por IA (DeepSeek V4 Flash), no por valoracion humana, lo que puede heredar sesgos del juez.
- Riesgo de alucinacion: al ser un clasificador de ediciones, el riesgo se manifiesta como severidades mal calibradas en ediciones ambiguas, no como texto inventado.
- Licencia Apache-2.0, permisiva para uso comercial; los pesos son una version modificada de Qwen/Qwen3.5-0.8B-Base (Copyright Alibaba Cloud, Apache-2.0), y deben conservarse `LICENSE` y `NOTICE`.
- Para produccion, conviene fijar umbrales de severidad con margen superior a 0,1 y validar la calibracion en el idioma y dominio concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenx2t/semcer-qwen3.5-0.8b
- Repositorio del proyecto semcer: https://github.com/nguyenx2t/semcer
- Paper: https://arxiv.org/abs/2610.20461
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
