# yeider07/train-llm-from-scratch

## Resumen

Marketing LLM 13M es un modelo de lenguaje de tipo transformer decoder entrenado desde cero por yeider07, orientado a la generacion de texto en espanol dentro del dominio del marketing digital. Con 12.989.760 parametros, un vocabulario SentencePiece BPE de 16.000 tokens y una ventana de contexto maxima de 1.024 tokens, se posiciona como un modelo educativo y de investigacion, no como una alternativa de produccion a modelos de gran escala. El checkpoint publicado corresponde a la etapa de SFT (supervised fine-tuning) de marketing, en el paso 123, con una perdida de validacion de 3,1828.

El modelo emplea componentes modernos dentro de su escala: RoPE para codificacion posicional, RMSNorm, atencion con GQA (5 cabezas de consulta y 1 cabeza KV) y activacion SwiGLU, distribuidos en 8 bloques con dimension oculta de 320. Su interes principal es didactico: documenta el ciclo completo de entrenamiento desde cero (tokenizacion, preentrenamiento, SFT y una interfaz RAG con recuperacion de evidencia) y sirve como referencia reproducible para quien quiera entender el pipeline completo de un LLM pequeno.

El uso previsto por el autor es la generacion aumentada por recuperacion (RAG) sobre una base de conocimiento de marketing, de modo que las respuestas se fundamenten en fuentes citables. El checkpoint por si solo no garantiza la restriccion tematica: esta se aplica en la interfaz, no en los pesos, por lo que el modelo puede responder fuera de dominio y producir texto incorrecto o inventado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con RoPE, RMSNorm, GQA/SDPA y SwiGLU |
| Parametros totales | 12.989.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | CC BY-SA 4.0 (pesos); el codigo fuente conserva licencia MIT |
| Formato de pesos | checkpoint personalizado de PyTorch (no es un paquete Transformers) |

Detalles adicionales de arquitectura: 8 bloques, dimension 320, 5 cabezas de consulta y 1 cabeza KV, vocabulario SentencePiece BPE de 16.000 tokens. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 8 capas con dimension de modelo 320. Incorpora RoPE como codificacion posicional rotatoria, RMSNorm en lugar de LayerNorm, atencion con grouped-query attention (5 cabezas de consulta compartiendo una unica cabeza KV, lo que reduce el coste de memoria del KV cache) y SwiGLU como funcion de activacion en el bloque feed-forward. El tokenizador es SentencePiece con BPE y un vocabulario de 16.000 tokens, entrenado especificamente para espanol.

El entrenamiento se realizo desde cero en dos etapas documentadas: preentrenamiento y SFT de marketing. El corpus procede de contenido en espanol y documentos de marketing obtenidos de Wikipedia; el tokenizador registra las fuentes exactas y el proyecto conserva los manifiestos de preparacion. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint publicado corresponde al paso 123 del SFT, con perdida de validacion de 3,1828. La configuracion completa esta en `configs/13m/` y el manifiesto `sft_inference.json` recoge dimensiones, paso, metricas y el numero exacto de parametros.

## Capacidades

- Generacion de texto en espanol dentro del dominio de marketing digital.
- Respuestas fundamentadas con citas de fuentes cuando se usa junto al recuperador RAG del proyecto.
- Tokenizacion especifica para espanol mediante SentencePiece BPE de 16.000 tokens.
- Integracion con una interfaz de chat basada en Streamlit (`ui/chat_13m.py`).
- Ejecucion local en CPU o GPU mediante el script `huggingface/run_local.py`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del espanol.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Aprendizaje y docencia sobre LLM: el repositorio documenta el pipeline completo (tokenizacion, preentrenamiento, SFT y evaluacion), lo que permite reproducir cada etapa en `configs/13m/` y estudiar decisiones de arquitectura como GQA o SwiGLU en un modelo manejable.
- Prototipado de RAG en dominio de marketing: combinado con el recuperador incluido, el modelo responde consultas como "Que es el ROAS?" citando las fuentes recuperadas, lo que sirve para validar un pipeline de recuperacion antes de escalar a un modelo mayor.
- Experimentacion con tecnicas de atencion eficiente: su configuracion GQA (5 cabezas de consulta, 1 KV) permite medir el ahorro de memoria del KV cache en un entorno de 1.024 tokens de contexto.
- Generacion de borradores de contenido de marketing para revision humana: el modelo puede producir texto inicial sobre conceptos del dominio, siempre que un revisor valide exactitud y tono antes de publicar.
- Base para fine-tuning posterior: al ser un checkpoint pequeno (0,1 GB) y con licencia CC BY-SA 4.0, puede servir como punto de partida para experimentos de ajuste en dominios adyacentes.
- Evaluacion de tokenizadores en espanol: el vocabulario SentencePiece de 16.000 tokens permite comparar tasas de compresion y cobertura frente a tokenizadores multilingues de mayor tamano.
- Despliegue educativo en local: el script `run_local.py` y la interfaz Streamlit permiten demostrar inferencia de un LLM sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion proporcionado es la perdida de validacion del SFT (3,1828 en el paso 123), que no es comparable directamente con metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 12,99 M de parametros, los pesos en FP32 ocupan aproximadamente 52 MB y en FP16 unos 26 MB, cantidades despreciables para cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente por memoria; no se especifican modelos concretos en la documentacion.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPU de gama baja.
- Opciones de despliegue: el proyecto proporciona `huggingface/run_local.py` para inferencia y una interfaz Streamlit (`ui/chat_13m.py`). Al ser un checkpoint personalizado de PyTorch y no un paquete Transformers, no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, este modelo se situa en la categoria de LLM educativos de menos de 50 M de parametros entrenados desde cero, un segmento en el que las alternativas habituales son proyectos didacticos con arquitecturas y licencias diversas; no se ofrece comparacion de rendimiento por falta de datos verificables.

## Limitaciones y advertencias

- Modelo pequeno de investigacion y aprendizaje: puede producir texto incorrecto, repetitivo o inventado, especialmente si se usa sin RAG.
- No debe emplearse como unica fuente para decisiones financieras, legales o medicas.
- No debe usarse para publicar campanas sin revision humana.
- La restriccion tematica a marketing se aplica en la interfaz, no es una garantia matematica del checkpoint: los pesos pueden generar contenido fuera de dominio.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta espanol; no se documenta cobertura de otros idiomas.
- Licencia CC BY-SA 4.0 en los pesos: el uso comercial exige cumplir las condiciones de atribucion y compartir igual, lo que puede ser restrictivo para productos propietarios.
- El repositorio no incluye corpus ni checkpoints con estado del optimizador, lo que limita la reproducibilidad completa del preentrenamiento.
- No es un paquete Transformers: requiere el codigo del proyecto para cargar el checkpoint.
- Riesgo de sesgos derivado del corpus de Wikipedia y de documentos de marketing, sin que se documenten evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeider07/train-llm-from-scratch
- Repositorio de codigo: https://github.com/yeda07/train-llm-from-scratch
