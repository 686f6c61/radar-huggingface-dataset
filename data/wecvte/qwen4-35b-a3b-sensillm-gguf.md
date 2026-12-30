# wecvte/Qwen4-35B-A3B-SensiLLM-GGUF

## Resumen

Qwen4-35B-A3B-SensiLLM-GGUF es una cuantizacion GGUF no oficial del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) publicado por el autor wecvte. El objetivo es reducir el peso en disco y en memoria del modelo original (111,09 GB en bf16) sin degradar apreciablemente su comportamiento, mediante una asignacion por matriz del tipo de cuantizacion (IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K) guiada por una puntuacion de "importancia" sensible a la sensibilidad de la salida (SensiLLM).

El resultado es un unico archivo GGUF de 34,45 GB (un 31 % del tamano original) que mantiene un 88,0 % de acuerdo en el siguiente token con el modelo original no comprimido, frente al 86,7 % de llama.cpp Q4_K_M con imatrix, y una perplejidad practicamente identica (14,27 frente a 14,26). Es relevante para desarrolladores que quieren ejecutar un modelo MoE grande en GPUs de consumo o con poca VRAM, ya que la tabla de embeddings n-gram (14,1 GB, Q5_0) puede residir en RAM del sistema y solo 20,4 GB necesitan GPU.

La version es "text-only": no incluye la parte de vision ni el bloque de prediccion multi-token (MTP) del modelo original. No se ha realizado entrenamiento ni fine-tuning; unicamente conversion y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer (derivada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) ≈ 55,5 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en pruebas de ejecucion (la ventana nativa del modelo base no se indica en la informacion) |
| Tipos de cuantizacion | Mezcla por tensor: 3 IQ3_S, 94 IQ4_XS, 2 Q4_K, 25 Q5_K, 408 Q6_K. Tabla de embeddings n-gram en Q5_0 |
| Idiomas soportados | no disponible (se observan textos de calibracion en ingles, espanol y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo de 34,45 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Qwen (familia Qwen4, variante 35B-A3B). Este repositorio no entrena ni ajusta el modelo: convierte los pesos originales a GGUF y asigna a cada una de las 532 matrices un tipo de cuantizacion distinto mediante un compromiso entre tamano y dano estimado. El dano de un error de cuantizacion se modela como (error de peso x actividad RMS de la entrada x sensibilidad de la salida)², donde la actividad y la sensibilidad (aproximacion Fisher diagonal con objetivos muestreados de las propias predicciones del modelo) se miden una vez sobre el modelo original, de forma separada para cada experto. Los gradientes solo se usan para medir; no se entrenan pesos.

Para cada matriz se miden el tamano y el dano total con IQ3_S, IQ4_XS, Q4_K, Q5_K y Q6_K; una busqueda lagrangiana elige el tipo con menor dano total dentro de un presupuesto de tamano (95 % de Q4_K_M con imatrix, excluida la tabla n-gram). La conversion y cuantizacion se hicieron con llama.cpp (commit b3c478156041f545dc4f36a036e1a283ccac62b2). No se indica el numero de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO, ni se detalla la composicion del dataset del modelo original.

## Capacidades

- Generacion de texto conversacional y no conversacional (pipeline text-generation, tag `conversational`).
- Razonamiento en modo "thinking": el `Modelfile` del repositorio usa los valores de muestreo recomendados por Qwen para thinking mode, y la model card menciona etiquetas think en el modelo original.
- Modo sin thinking con `temperature=0.7`, `top_p=0.8`, `presence_penalty=1.5`.
- Generacion de codigo (se menciona codigo entre los datos de calibracion).
- Textos en ingles y espanol (ciencia, enciclopedia y novelas), con riesgo de aparicion ocasional de palabras en chino.
- No incluye vision ni prediccion multi-token (MTP).
- Tool calling, function calling, agentes y capacidades multilingues extendidas: no disponibles o no verificados en la informacion.

## Casos de uso

- Ejecucion local en GPU de consumo: con 20,4 GB en VRAM y la tabla n-gram en RAM, puede correr en un sistema con RTX 3060 12 GB y 64 GB de RAM usando Ollama, con el resto del modelo en memoria del sistema.
- Asistente conversacional en espanol o ingles con contexto de 8192 tokens: adecuado para chats multi-turno de longitud media donde el coste de inferencia en local es prioritario.
- Generacion y revision de codigo en local: el modelo conserva un 88 % de acuerdo con el original en siguiente token, por lo que es una opcion para desarrollo sin conexion.
- Prototipado de pipelines de razonamiento con thinking mode: permite experimentar con el comportamiento del modelo base sin necesidad de GPU de datacenter.
- Investigacion sobre cuantizacion: el repositorio publica `tensor_types.txt` y el metodo, util para reproducir o comparar estrategias de cuantizacion por matriz en modelos MoE.
- Despliegue en entornos con poca memoria de GPU pero amplia RAM: la separacion entre tabla n-gram (Q5_0) y pesos cuantizados permite configurar offload parcial.
- Evaluacion comparativa de modelos MoE comprimidos: util como referencia para medir perplejidad y acuerdo frente a q4_k_m de llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

La model card publica acuerdo (proporcion de posiciones con el mismo siguiente token que el modelo original bf16, 200 secuencias de 128 tokens no usadas en calibracion) y perplejidad:

| Modelo | Tamano (GB) | Acuerdo | Perplejidad |
|---|---:|---:|---:|
| Original sin comprimir (bf16) | 111,09 | 100 % | 14,26 |
| Este archivo | 34,45 | 88,0 % | 14,27 |
| llama.cpp Q4_K_M con imatrix | 35,52 | 86,7 % | 14,21 |

Frente a Q4_K_M con la misma imatrix, este archivo es un 3 % mas pequeno y coincide con el original un 1,3 puntos mas a menudo (error estandar 0,2). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor indica que razonamiento, codigo y seguimiento de instrucciones no fueron medidos.

## Requisitos de hardware

- VRAM para inferencia: el archivo total es de 34,45 GB. La tabla de embeddings n-gram ocupa 14,1 GB en Q5_0 y solo se consulta, por lo que puede permanecer en RAM del sistema; los 20,4 GB restantes son los que se benefician de estar en GPU.
- GPU recomendadas: no disponibles de forma explicita. Para cargar los 34,45 GB completos en GPU se necesitarian GPUs con 40-48 GB (A100 40 GB, A100 80 GB, H100, RTX A6000); con el esquema de la model card basta una RTX 3060 de 12 GB con 64 GB de RAM, dejando la mayor parte del modelo en memoria del sistema.
- Caben en GPU de consumo: si, con offload parcial; la RTX 3060 12 GB esta verificada en la model card.
- Opciones de despliegue: llama.cpp (`llama-cli -m Qwen4-35B-A3B-SensiLLM-95.gguf`), Ollama (`ollama create qwen4-sensillm -f Modelfile` y `ollama run qwen4-sensillm`). Requiere una version de llama.cpp u Ollama que soporte la arquitectura Qwen4. El archivo incluye el tag `endpoints_compatible`.
- Latencia y throughput: aproximadamente 20 tokens por segundo en RTX 3060 12 GB con 64 GB de RAM, Ollama 0.40.26 y contexto de 8192 tokens, con la mayor parte del modelo en RAM del sistema.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Acuerdo / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (bf16) | 111,09 GB | no disponible | 100 % de acuerdo (referencia); perplejidad 14,26 | Apache 2.0 | Hugging Face |
| Este archivo (SensiLLM GGUF) | 34,45 GB | 8192 en uso | 88,0 % acuerdo; perplejidad 14,27 | Apache 2.0 | Hugging Face (0 descargas) |
| llama.cpp Q4_K_M con imatrix | 35,52 GB | no disponible | 86,7 % acuerdo; perplejidad 14,21 | Apache 2.0 | generable con llama.cpp |

No se compara con otras cuantizaciones publicadas del mismo modelo ni con la modalidad automatica `--target-size` de llama.cpp, segun el propio autor.

## Limitaciones y advertencias

- No es una version oficial: es una conversion no afiliada ni respaldada por Qwen ni Alibaba Cloud.
- No incluye vision ni el bloque de prediccion multi-token (MTP) del modelo original; es solo texto.
- No se ha comparado contra la modalidad automatica por tensor de llama.cpp (`--target-size`) ni contra otras cuantizaciones publicadas.
- El ahorro frente a Q4_K_M con imatrix es pequeno (3 % de tamano, 1,3 puntos de acuerdo), porque la tabla n-gram no se comprime mas.
- Calibracion y pruebas provienen de las mismas fuentes textuales (ciencia en ingles y espanol, codigo, enciclopedia y novelas en espanol), por lo que pueden no representar todos los dominios.
- El acuerdo y la perplejidad miden cercania al modelo original, no calidad de razonamiento, codigo o seguimiento de instrucciones; no hay benchmarks de esas tareas.
- Se han observado palabras en chino ocasionales en conversaciones largas en espanol con temperature 1; no se comprobo si el modelo original hace lo mismo. Se recomienda un system prompt que fije el idioma y una temperatura mas baja.
- Requiere versiones recientes de llama.cpp u Ollama compatibles con la arquitectura Qwen4.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones de la licencia (atribucion y conservacion del aviso); el aviso de modificacion corresponde a conversion GGUF y cuantizacion por tensor.

## Enlaces

- Hugging Face: https://huggingface.co/wecvte/Qwen4-35B-A3B-SensiLLM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Implementacion original de SensiLLM: https://github.com/Andres-PC3901/SensiLLM
- Version GGUF para modelos densos: https://github.com/Andres-PC3901/SensiLLM-GGUF
- llama.cpp (requerido para la conversion y la ejecucion): no se proporciona URL en la informacion disponible.
