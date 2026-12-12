# seoan1024/Hanok-LLN-Beta

## Resumen

Hanok LLN Beta es un modelo de lenguaje de tipo decoder-only Transformer, desarrollado por el autor independiente seoan1024 en el contexto del proyecto Hanok LLM, una pila modular de investigacion centrada en el idioma coreano. Se presenta como una version beta experimental de un modelo de aproximadamente 1.000 millones de parametros, con una arquitectura nativa en PyTorch que incorpora RMSNorm, RoPE, SwiGLU y embeddings atados, disenada para flujos de trabajo de entrenamiento, inferencia y exportacion sobre Windows 11 y CUDA.

El modelo aborda la necesidad de contar con una base de investigacion en coreano que sea inspeccionable y reproducible, con separacion estricta de responsabilidades entre modelo, datos, entrenamiento, evaluacion y exportacion. Su entrenamiento combina datos web coreanos, Wikipedia, conversaciones de AI Hub, instrucciones de KoAlpaca y un conjunto de matematicas en coreano (gsm8k-ko), lo que apunta a un uso orientado a generacion de texto y ajuste supervisado en dicho idioma.

Es relevante ahora porque el autor ha publicado pesos en formato safetensors bajo licencia MIT, con 251 descargas en Hugging Face, aunque la propia model card advierte de que se trata de una version experimental con respuestas potencialmente inexactas o inestables. La ficha se basa exclusivamente en la informacion disponible en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only nativo (`KoreanLLM`) con RMSNorm, RoPE, SwiGLU, embeddings atados y KV cache |
| Parametros totales | 1.000.000.000 (aproximado, embeddings atados, vocabulario 30.004) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud de secuencia de entrenamiento por defecto: 1.024 tokens) |
| Tipos de cuantizacion | no disponible (se menciona exportacion a GGUF y Ollama, sin detallar cuantizaciones) |
| Idiomas soportados | coreano (ko); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo); exportacion a `.pth`, GGUF y Ollama segun la model card |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con 33 bloques, dimension oculta de 1.280, 10 cabezas de atencion con dimension de cabeza de 128, capa intermedia SwiGLU de 5.881 y vocabulario de 30.004 tokens. Usa normalizacion RMSNorm con epsilon 1e-6, codificacion posicional rotatoria RoPE con theta de 10.000, estilo residual pre-norm y embeddings de entrada y salida atados. Soporta KV cache por capa y una longitud de secuencia de entrenamiento por defecto de 1.024 tokens. El stack incluye carga de datasets de Hugging Face, cache en Parquet, enmascaramiento de tipo response-only para SFT, orquestacion pretrain a SFT, acumulacion de gradientes y schedule coseno.

Los datos de entrenamiento declarados incluyen `eliceai/korean-webtext-edu`, `wikimedia/wikipedia`, `kuotient/gsm8k-ko`, `BCCard/gemma-4-31B-korean-on-policy-150k`, `beomi/KoAlpaca-v1.1a` y `mkd-chanwoo/aihub_conversation`. No se especifica el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los pesos principales se publicaran a medida que avance el entrenamiento y que las tres repositorios asociados (Hanok-LLM, Hanok-LLM-Base y Hanok-LLM-Beta) contenian inicialmente solo documentacion; el repositorio Beta ya dispone de safetensors segun los metadatos de Hugging Face.

## Capacidades

- Generacion de texto en coreano, con soporte de temperatura, top-k, top-p y penalizacion por repeticion en la inferencia nativa.
- Ajuste supervisado (SFT) sobre instrucciones y conversaciones en coreano.
- Razonamiento matematico basico en coreano, segun la inclusion de gsm8k-ko en el dataset.
- Capacidad de exportacion a formato estandar de Transformers tipo Llama, GGUF para llama.cpp y modelo Ollama.
- Soporte de KV cache para generacion autoregresiva.
- Evaluacion reproducible mediante perplejidad y un benchmark de eleccion multiple en coreano.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo coreano confirmado; el resto no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion academica en modelos de lenguaje coreanos: el stack modular permite inspeccionar y sustituir subsistemas de modelo, datos y entrenamiento de forma independiente, lo que facilita experimentos controlados de ablacion.
- Prototipado de asistentes conversacionales en coreano: el modelo se ha ajustado con KoAlpaca y conversaciones de AI Hub, por lo que puede emplearse en dialogos multi-turno de baja exigencia con contexto de hasta 1.024 tokens.
- Generacion de texto educativo: el dataset `korean-webtext-edu` sugiere utilidad para redaccion y explicaciones en coreano, siempre con revision humana por tratarse de una beta.
- Evaluacion comparativa de tecnicas de exportacion: el pipeline de exportacion a GGUF y Ollama permite medir latencia y calidad en distintos formatos sobre un mismo checkpoint.
- Fines docentes: el codigo nativo en PyTorch y la documentacion explicita de hiperparametros lo hacen adecuado para ensenar el ciclo completo pretrain-SFT-inferencia.
- Pruebas de integracion en pipelines de CI: dado su tamano de 1.000 millones de parametros, puede ejecutarse en entornos con GPU consumer para pruebas de regresion de generacion de texto.
- Experimentacion con datos sinteticos en coreano: el conjunto `gemma-4-31B-korean-on-policy-150k` sugiere que el modelo puede usarse para estudiar el efecto de datos generados por modelos mayores en el ajuste de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para 1.000 millones de parametros en FP16 se estiman aproximadamente 2 GB de pesos, y en cuantizacion de 8 bits o 4 bits el requisito seria menor, aunque no se confirman cuantizaciones soportadas.
- GPU recomendadas: no disponible en la model card; por tamano, una GPU consumer moderna con al menos 8 GB de VRAM seria suficiente en FP16.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1.000 millones de parametros, aunque el autor no lo confirma.
- Opciones de despliegue: carga nativa de `.pth`, exportacion a Transformers tipo Llama, llama.cpp (GGUF) y Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanok LLN Beta | 1.000 millones | no disponible (entrenamiento a 1.024) | coreano | MIT | Pesos safetensors en HF |
| Alternativas de ~1B en coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos concretos de la misma categoria; los datos de rendimiento y contexto de este modelo no estan publicados.

## Limitaciones y advertencias

- Version beta experimental: el autor advierte explicitamente de que las respuestas pueden ser inexactas o inestables y de que la calidad puede variar.
- Riesgo de alucinacion: inherente a un modelo de 1.000 millones de parametros entrenado con datos web y conversacionales, sin datos publicados sobre mitigacion.
- Contexto limitado: la longitud de secuencia de entrenamiento por defecto es de 1.024 tokens, lo que restringe tareas de contexto largo.
- Cobertura idiomatica: solo se confirma coreano; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no disponible; los datasets web y conversacionales pueden introducir sesgos no documentados.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el autor no ofrece garantias sobre el modelo.
- Caveat para produccion: la model card indica que los pesos principales se publicarian tras completar el entrenamiento; conviene verificar el estado real del checkpoint antes de desplegar.
- Documentacion incompleta: no se detallan cuantizaciones, benchmarks ni composicion exacta del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/seoan1024/Hanok-LLN-Beta
- Repositorio principal Hanok-LLM: https://github.com/seoan1024/Hanok-LLM.git
- Base de investigacion Korean-llm: https://github.com/seoan1024/Korean-llm.git
- Repositorio Hanok-LLM en Hugging Face: https://huggingface.co/seoan1024/Hanok-LLM
- Repositorio Hanok-LLM-Base en Hugging Face: https://huggingface.co/seoan1024/Hanok-LLM-Base
- Repositorio Hanok-LLM-Beta en Hugging Face: https://huggingface.co/seoan1024/Hanok-LLM-Beta
- Dataset eliceai/korean-webtext-edu: https://huggingface.co/datasets/eliceai/korean-webtext-edu
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset kuotient/gsm8k-ko: https://huggingface.co/datasets/kuotient/gsm8k-ko
- Dataset BCCard/gemma-4-31B-korean-on-policy-150k: https://huggingface.co/datasets/BCCard/gemma-4-31B-korean-on-policy-150k
- Dataset beomi/KoAlpaca-v1.1a: https://huggingface.co/datasets/beomi/KoAlpaca-v1.1a
- Dataset mkd-chanwoo/aihub_conversation: https://huggingface.co/datasets/mkd-chanwoo/aihub_conversation
