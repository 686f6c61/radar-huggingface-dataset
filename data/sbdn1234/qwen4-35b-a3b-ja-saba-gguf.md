# sbdn1234/Qwen4-35B-A3B-JA-Saba-GGUF

## Resumen

GemDistill es un ajuste fino supervisado (SFT) en japones del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, cuyo origen es `Qwen/Qwen4-35B-A3B` (Apache-2.0). Lo desarrolla el usuario `sbdn1234` y su objetivo es triple: eliminar la fuga de caracteres chinos simplificados en las respuestas en japones, forzar que la traza de razonamiento se ejecute en japones y mejorar la precision del tool calling. El repositorio contiene builds GGUF fusionados (F16, Q8_0 y Q4_K_M) listos para llama.cpp.

El modelo parte de una arquitectura Mixture of Experts (MoE) con atencion lineal hibrida, segun se deduce de las capas entrenadas (proyecciones de atencion lineal `in_proj_qkv`, `in_proj_z`, `out_proj` y expertos compartidos). El entrenamiento se hizo mediante LoRA sobre pesos base con los expertos enrutados cuantizados a INT4, manteniendo el resto en BF16. Se generaron aproximadamente 30 000 ejemplos japoneses nuevos usando Gemma 4 31B como modelo profesor, sin reutilizar datasets publicos.

La relevancia actual radica en que aborda un problema concreto y poco tratado: los modelos Qwen, originalmente fuertes en chino, tienden a filtrar caracteres simplificados y a razonar en ingles cuando se les pide japones. GemDistill demuestra que un SFT pequeno y bien dirigido (tres etapas, menos de 1000 pasos totales) puede corregir estos defectos. La advertencia principal es su fragilidad ante cuantizacion: en Q4_K_M y Q8_0 el razonamiento revierte al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (arquitectura llama.cpp `qwen4exp`) |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors para el adaptador LoRA original) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con atencion lineal en parte de sus capas, lo que explica que el LoRA entrene `in_proj_qkv`, `in_proj_z` y `out_proj` ademas de las proyecciones clasicas `q/k/v/o_proj`. El ajuste se aplico exclusivamente sobre un adaptador LoRA de rango 16 y alpha 32, con dropout 0, mientras los expertos enrutados, el router y la tabla n-gram permanecieron congelados. Los pesos de los expertos se mantuvieron en una cuantizacion INT4 propia (grupo 128, simetrica) durante el entrenamiento; el resto de pesos en BF16.

El entrenamiento se estructuro en tres etapas de SFT. La primera (29 994 ejemplos de japones basico: conversacion, multi-turno, keigo, redaccion, lectura, resumen y traduccion) uso learning rate 2e-5, 1 epoch y 1855 pasos con batch efectivo 16 y longitud maxima 1024. La segunda (5427 ejemplos centrados en razonamiento y tool calling, con trazas generadas por post-racionalizacion estilo STaR) uso learning rate 1e-5 y 339 pasos. La tercera (5752 ejemplos de correccion de defectos, incluyendo un remuestreo de las trazas con la misma configuracion de inferencia usada en evaluacion) uso learning rate 1e-5 y 359 pasos. El adaptador final se fusiono en BF16 y se convirtio a GGUF.

## Capacidades

- Generacion de texto en japones con calidad mejorada: eliminacion casi total de caracteres chinos simplificados (de 70 a 1 en el conjunto de validacion).
- Razonamiento con traza en japones (etiquetas think), aunque solo de forma fiable en la version F16.
- Tool calling / function calling: 9 de 10 llamadas validas en la comprobacion interna.
- Conversacion multi-turno y mantenimiento de contexto conversacional.
- Redaccion formal en japones, incluyendo keigo (lenguaje honorifico).
- Lectura comprensiva, resumen y traduccion.
- Capacidad de vision heredada del modelo base mediante el proyector `mmproj-BF16.gguf` incluido (no verificada con el ajuste GemDistill).
- Capacidad multilingue limitada a japones e ingles; el modelo esta pensado para responder en japones.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno y usa keigo de forma consistente, lo que lo hace adecuado para entornos de soporte donde el tono formal es obligatorio. Requiere la version F16 para preservar el razonamiento en japones.
- Generacion de correos y comunicaciones corporativas: la tercera etapa de entrenamiento corrigio errores sistematicos como confundir una peticion de envio de correo con una consulta de calendario, lo que lo hace util para asistentes de correo.
- Agentes con tool calling en japones: con 9/10 llamadas validas en la evaluacion interna, puede integrarse en pipelines de automatizacion donde el usuario interactua en japones y el modelo debe invocar APIs.
- Resumen y analisis de documentos japoneses: entrenado especificamente en tareas de lectura y resumen, evita la fuga de caracteres simplificados que degrada la salida de modelos Qwen sin ajustar.
- Traduccion japones-ingles: cubre ambos idiomas del entrenamiento, con salida en japones natural y sin contaminacion de caracteres chinos.
- Prototipado de asistentes conversacionales en local: al distribuirse en GGUF, puede ejecutarse con llama.cpp en hardware modesto usando streaming desde SSD, util para demos y pruebas offline.
- Investigacion sobre SFT de bajo coste: el modelo documenta un proceso reproducible de tres etapas con LoRA sobre MoE cuantizado, util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona evaluaciones internas sobre conjuntos propios:

| Metrica (holdout 299, sin thinking) | Base | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|---|
| Caracteres simplificados (total) | 70 | 1 | 0 | 1 |
| Respuestas con simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Bucles de repeticion | 0 | 3 | 2 | 3 |
| Caracteres totales generados | 72 308 | 92 935 | 80 836 | 99 717 |

| Metrica (spot check 60, con thinking) | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|
| Bloque de razonamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Razonamiento predominantemente en ingles | 49 | 49 | 4 |
| Acierto en tareas de capacidad (on/off) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada a herramienta valida | 8/10 | 8/10 | 9/10 |
| Respuesta en japones con valores clave | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- VRAM estimada: la version F16 ocupa aproximadamente 113 GB, por lo que requiere multiples GPU o descarga en streaming desde SSD.
- GPU recomendadas: para F16, configuraciones multi-GPU tipo 2x A100 80GB o 2x H100; para Q8_0 y Q4_K_M, una sola A100 80GB o H100 podria bastar segun el tamano exacto del archivo (el repositorio completo ocupa 209,8 GB, incluyendo todas las variantes).
- GPU de consumo: el autor indica que en una maquina con 16 GB de memoria es necesario usar un motor con streaming desde SSD (por ejemplo, llama.cpp con mmap). No cabe integramente en una RTX 4090 de 24 GB en F16.
- Opciones de despliegue: llama.cpp (arquitectura `qwen4exp`), con soporte de `llama-cli`. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.
- Nota critica: las versiones Q8_0 y Q4_K_M estan desaconsejadas por el autor porque el razonamiento revierte al ingles; solo F16 preserva el thinking en japones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GemDistill (este modelo) | 35B totales / 3B activos | no disponible | ja, en | Apache-2.0 | SFT japones sobre base sin censura; fragil ante cuantizacion |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | multilingue | Apache-2.0 | Modelo original; filtra caracteres simplificados y razona en ingles en japones |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | multilingue | Apache-2.0 | Base intermedia sin censura; sin ajuste japones |
| Gemma 4 31B IT | 31B | no disponible | multilingue | Apache-2.0 | Usado como profesor en la generacion de datos; no es un competidor directo en despliegue |

## Limitaciones y advertencias

- Bucles de repeticion: 3 de 299 respuestas en el holdout entraron en bucle hasta el limite de generacion (por ejemplo, repeticion de "towards" o de "moshi"). Se mitiga con repetition penalty de 1,05 a 1,1, pero no se elimina.
- Persiste un caracter simplificado residual ("guo") en una respuesta conversacional.
- El razonamiento puede volver al ingles si el contexto contiene muchas definiciones de herramientas o logs en ese idioma.
- Baja tolerancia a la cuantizacion: en Q4_K_M y Q8_0 el thinking se vuelve ingles. Solo F16 mantiene el razonamiento en japones, lo que dispara los requisitos de hardware.
- La evaluacion se limita a 299 ejemplos de holdout y 60 de spot check; no hay benchmarks estandar ni evaluacion humana de fluidez.
- Hereda las caracteristicas del modelo base sin censura: no se garantiza la precision ni la seguridad de las salidas. Apto para uso comercial bajo Apache-2.0, pero el despliegue en produccion exige filtros propios.
- La capacidad de vision no esta validada con el ajuste GemDistill; el proyector `mmproj-BF16.gguf` proviene del modelo base sin modificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-JA-Saba-GGUF
- Adaptador LoRA original: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-Adapter
- Modelo base intermedio: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
