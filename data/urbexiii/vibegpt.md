# urbexiii/vibegpt

## Resumen

VibeGPT es un modelo de lenguaje de tipo GPT entrenado desde cero por el usuario urbexiii, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer decoder-only de pequeno tamano (15,2 millones de parametros, 8 capas y 8 cabezas de atencion) con una ventana de contexto de 256 caracteres y un tokenizador a nivel de caracter de 1151 tokens que cubre ruso e ingles. El modelo fue entrenado integramente en una GPU de consumo RTX 3050, lo que lo situa como un experimento de referencia para quienes quieren reproducir el ciclo completo de preentrenamiento y ajuste supervisado en hardware asequible.

El modelo resuelve un problema acotado: ofrecer un chatbot minimo capaz de mantener conversaciones sencillas, presentarse, responder a hechos basicos en ruso e ingles, traducir palabras frecuentes y resolver aritmetica simple. No compite con modelos de proposito general; su interes es didactico y de prototipado. El repositorio ocupa 0,1 GB e incluye un checkpoint PyTorch, una version ONNX cuantizada a int8 de 15 MB y el vocabulario en JSON.

La relevancia actual del modelo es limitada pero concreta: demuestra que es posible entrenar un GPT funcional desde cero en una sola GPU de consumo, con un pipeline de preentrenamiento (8000 pasos, val loss 0,973) seguido de SFT sobre dialogos (1000 pasos, loss 0,17), y desplegarlo en local mediante ONNX Runtime sin dependencias de nube. Es, por tanto, una pieza util para aprender, para pruebas de concepto offline y para entornos con recursos muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (8 capas, 8 cabezas de atencion) |
| Parametros totales | 15,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | int8 (ONNX); checkpoint PyTorch en precision original |
| Idiomas soportados | Ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`vibegpt.pt`, state_dict + configuracion) y ONNX (`model_int8.onnx`, 15 MB) |

## Arquitectura y entrenamiento

VibeGPT es un transformer decoder-only clasico de escala reducida: 8 capas, 8 cabezas de atencion y 15,2 millones de parametros, con un tokenizador a nivel de caracter de 1151 tokens que cubre alfabeto ruso e ingles. La ventana de contexto es de 256 caracteres, no de tokens, lo que limita la longitud efectiva de las conversaciones y de cualquier documento procesado. El formato de prompt documentado por el autor es `"\x00" + pregunta + "\x01"`, con generacion hasta que el modelo emite `"\x00"`, `"\x01"` o `"\x02"`, un esquema de delimitadores propio que sustituye a los tokens especiales habituales.

El entrenamiento se realizo desde cero en una RTX 3050. El corpus, de aproximadamente 28 MB, combina clasicos de Project Gutenberg, Wikipedia, dialogos y aritmetica. El pipeline tuvo dos fases: un preentrenamiento de 8000 pasos que alcanzo una perdida de validacion de 0,973, seguido de un ajuste supervisado (SFT) sobre dialogos de 1000 pasos con perdida de 0,17. No se documenta el uso de RLHF, DPO ni de tecnicas de decodificacion especulativa o atencion lineal; la innovacion principal es la reproducibilidad del proceso completo en hardware de consumo.

## Capacidades

- Generacion de texto conversacional de corta longitud en ruso e ingles.
- Presentacion y autodescripcion: el modelo puede hablar de si mismo.
- Respuesta a hechos basicos en ruso e ingles.
- Traduccion de palabras frecuentes entre ruso e ingles.
- Aritmetica simple.
- Inferencia offline mediante ONNX Runtime con el modelo int8.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Prototipado educativo de LLM: sirve para recorrer el ciclo completo de preentrenamiento y SFT en una sola GPU de consumo y entender el efecto de cada fase sobre la perdida.
- Chat offline de demostracion: la version ONNX int8 de 15 MB permite empaquetar un chatbot que funciona sin conexion, como hace la aplicacion VibeGPT-Chat.exe del autor.
- Pruebas de integracion con ONNX Runtime: util para validar pipelines de inferencia, gestion de vocabulario y delimitadores de prompt en entornos embebidos.
- Generacion de texto muy corto en ruso o ingles para tareas de relleno o plantillas donde no se requiere coherencia larga.
- Traduccion de palabras frecuentes en aplicaciones de vocabulario o fichas de aprendizaje de idiomas.
- Ejercicios de aritmetica simple en herramientas didacticas o demos interactivas.
- Base para experimentos de ajuste fino a nivel de caracter en dominios muy acotados, dado el bajo coste de reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento: val loss 0,973 tras el preentrenamiento y loss 0,17 tras el SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo int8 ONNX ocupa 15 MB y el checkpoint PyTorch es del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entreno en una RTX 3050, por lo que tarjetas de gama de entrada como GTX 1650, RTX 3050 o superiores son suficientes.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (documentado por el autor); llama.cpp, vLLM, Ollama y TGI no estan documentados para este modelo y requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VibeGPT | 15,2 M | 256 caracteres | ru, en | Apache 2.0 | Hugging Face, ONNX int8 |
| GPT-2 small | 124 M | 1024 tokens | en (principalmente) | MIT | Hugging Face, ampliamente soportado |
| TinyLlama | 1,1 B | 2048 tokens | en (principalmente) | Apache 2.0 | Hugging Face, GGUF y vLLM |
| Modelos comparables en ruso a escala minima | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con GPT-2 small y TinyLlama es orientativa por escala y categoria (modelos pequenos ejecutables en local); no se dispone de resultados de benchmarks de VibeGPT que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Escala muy reducida (15,2 M de parametros): la coherencia se limita a respuestas cortas y temas simples.
- Contexto de 256 caracteres, insuficiente para conversaciones multi-turno largas o documentos.
- Tokenizador a nivel de caracter: mayor coste por token y menor eficiencia que tokenizadores BPE.
- Riesgo elevado de alucinacion en hechos, traducciones y aritmetica fuera de los patrones vistos en entrenamiento.
- Cobertura limitada a ruso e ingles; no se documenta soporte de castellano.
- Sesgos no evaluados: no se publica ninguna evaluacion de sesgos ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion.
- El esquema de prompt con delimitadores `\x00`, `\x01` y `\x02` es propio del autor y debe respetarse para obtener resultados correctos.
- No se documentan versiones GGUF ni soporte en frameworks de inferencia estandar distintos de ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/urbexiii/vibegpt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
