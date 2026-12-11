# ShoggothAnalytics/Qwen4-35B-A3B-variable-GGUF

## Resumen

Qwen4-35B-A3B-variable-GGUF es una cuantización GGUF de precisión variable del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por ShoggothAnalytics. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parámetros totales (unos 35,9 mil millones) y, según la nomenclatura "A3B", aproximadamente 3 mil millones de parámetros activos por token. Esta publicación ofrece los pesos ya convertidos y cuantizados para su uso con llama.cpp.

La propuesta diferencial de este repositorio no es un modelo nuevo, sino un conjunto de recetas de cuantización mixta: el "esqueleto" de los tensores se guarda en Q6_K u Q8_0, mientras que los expertos se comprimen agresivamente (Q2_K, Q4_K o IQ1). Esto permite obtener ficheros de entre 10,8 GB y 22,1 GB a partir de un modelo original mucho mayor, con distintas curvas de fidelidad frente al original. El autor acompaña cada fichero con una verificación de seguridad byte a byte y con métricas de coincidencia de tokens y de tests de código.

Es relevante ahora porque demuestra una práctica creciente en el ecosistema open source: cuantizaciones "quirúrgicas" que preservan la calidad del modelo base a la vez que reducen drásticamente los requisitos de memoria, junto con un esfuerzo explícito de transparencia y escaneo de seguridad de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 (~35,9 mil millones) |
| Parametros activos | ~3 mil millones (por la designación A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta: Q6_K + Q2_K (expertos), Q8_0 + Q4_K (expertos), Q6_K + IQ1 (expertos), Q8_0 (tabla), IQ4_NL (tabla); incluye fichero imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros de 10,81 GB, 13,72 GB, 21,76 GB, 22,06 GB y 11,52 GB, más imatrix de 0,39 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos, según indican las etiquetas del repositorio (`moe`) y la designación de parámetros activos (~3B) frente a los totales (~35,9B). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento; esos datos corresponden a la model card del modelo base de Qwen, que no se incluye aquí.

La innovación técnica de esta publicación es la cuantización de precisión variable: se mantiene un "esqueleto" de tensores en alta precisión (Q6_K u Q8_0) y se comprimen los expertos con esquemas más agresivos (Q2_K, Q4_K o IQ1). El autor genera además una matriz de importancia (`imatrix-qwen4-35b-a3b.gguf`, 0,39 GB) usada por llama.cpp para guiar la cuantización. Todos los ficheros fueron escaneados byte a byte con `tools/check_gguf.py`: no hay bytes tras los datos del modelo, el relleno y los huecos entre tensores son cero, no hay NaN/Inf en escalas ni pesos flotantes, y la plantilla de chat es idéntica byte a byte a la del repositorio de Qwen.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: los tests del autor incluyen una batería de coding con 100 pruebas, con 81 a 88 aciertos según el fichero.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo TGI o servidores compatibles.
- Uso con llama.cpp y ecosistema GGUF (Ollama, LM Studio, etc., por compatibilidad de formato).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el fichero Q6+Q2_K (13,7 GB) cabe entero en una tarjeta de 16 GB y ofrece 44-46 tokens/s de escritura en una Quadro RTX 5000 de 2019, lo que permite servir un MoE de 35B en hardware modesto.
- Estaciones de trabajo Mac: el fichero de 4 bits (22,1 GB) corre en un M1 Max de 64 GB a 45-46 tokens/s de escritura, adecuado para asistentes de código locales y prototipado sin GPU dedicada.
- Generación de código en local: con un 88% de coincidencia de token frente al original en código y 81 de 100 tests superados, el fichero recomendado sirve para autocompletado y revisión en entornos donde no se puede enviar código a la nube.
- Atención al cliente y chat multi-turno: la etiqueta `conversational` y la compatibilidad con endpoints permiten integrarlo en backends de conversación; conviene verificar la longitud de contexto real del modelo base antes de fijar políticas de retención.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye imatrix, tabla SHA-256 y scripts de verificación, lo que lo hace útil como caso de estudio reproducible de cuantización mixta y de auditoría de seguridad de pesos.
- Investigación sobre seguridad de modelos: los scripts `check_gguf.py` y `precheck_hub.py` permiten auditar ficheros GGUF antes de descargarlos, aplicable a pipelines de aprovisionamiento de modelos en organizaciones con requisitos de cadena de suministro.

## Benchmarks y rendimiento

Datos publicados por el autor (el original de referencia es Qwen4-35B-A3B en Q8_0, no BF16):

| Fichero | Tamano | Coincidencia de palabra (chat) | Coincidencia de token (codigo) | Tests de codigo superados |
|---|---|---|---|---|
| Q6 skeleton + Q2_K experts (recomendado) | 13,7 GB | 80% | 88% | 81 de 100 (94% del original: 86) |
| Q8 skeleton + Q4_K experts (seguro) | 22,1 GB | 91% | 95% | 88 de 100 (igual que el original) |
| Q6 skeleton + IQ1 experts (experimento) | 10,8 GB | 70% | 82% | 7 de 10 en una sola ejecucion (original: 9) |

Rendimiento medido por el autor (tokens por segundo, lectura/escritura):

| Hardware | Fichero | Lectura | Escritura |
|---|---|---|---|
| Quadro RTX 5000 16 GB (2019) | 2 bits, entero en GPU | 808-946 | 44-46 |
| Quadro RTX 5000 16 GB (2019) | 4 bits, parte en CPU | 420-478 | 32-33 |
| Mac M1 Max 64 GB | 4 bits | 480-632 | 45-46 |
| Mac M1 Max 64 GB | 2 bits | no medido limpiamente | 47-48 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,7 GB para el fichero recomendado Q6+Q2_K; 22,1 GB para el Q8+Q4_K; 10,8 GB para el IQ1; 21,76 GB y 11,52 GB para los ficheros de tabla.
- GPU recomendadas: Quadro RTX 5000 de 16 GB (verificado por el autor); cualquier GPU con 16 GB o más para el fichero de 2 bits; 24 GB (RTX 3090/4090) para el de 4 bits entero en GPU; A100/H100 para mayor concurrencia.
- Cabe en GPU de consumo: sí, el fichero de 13,7 GB en tarjetas de 16 GB; el de 22,1 GB requiere 24 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y LM Studio por compatibilidad GGUF, y servidores compatibles con endpoints.
- Latencia y throughput: 44-46 tok/s de escritura en Quadro RTX 5000 con el fichero de 2 bits; 45-46 tok/s en M1 Max con el de 4 bits; 32-33 tok/s con el de 4 bits parcialmente en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, Q8_0) | ~35,9B (MoE) | no disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere mucha más memoria |
| Qwen4-35B-A3B-variable-GGUF (Q6+Q2_K) | ~35,9B (MoE) | no disponible | Apache 2.0 | GGUF | 80% coincidencia chat, 81/100 tests de codigo |
| Qwen4-35B-A3B-variable-GGUF (Q8+Q4_K) | ~35,9B (MoE) | no disponible | Apache 2.0 | GGUF | 91% coincidencia chat, 88/100 tests, casi paridad con el original |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (MoE de ~35B) para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Publicación marcada como "early release": el propio autor indica que son sus primeros tests y que falta más evaluación.
- El fichero IQ1 (10,8 GB) degrada notablemente la calidad: 70% de coincidencia en chat y 7 de 10 tests frente a 9 del original; no recomendado para producción.
- Las métricas de "misma palabra" y "mismo token" no son benchmarks estándar y deben interpretarse como similitud con el original, no como calidad absoluta.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta publicación.
- Sesgos conocidos: no disponibles en la información proporcionada; dependen del dataset de entrenamiento del modelo base.
- Limitaciones de contexto e idioma: no disponibles; conviene consultar la model card de Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base mantiene la misma licencia y condiciones.
- La verificación de seguridad cubre los ficheros publicados, no el comportamiento del modelo; el autor recomienda ejecutar siempre con la plantilla de chat original de Qwen mediante `--chat-template-file`.
- El rendimiento medido corresponde a hardware concreto (Quadro RTX 5000, M1 Max) y no debe extrapolarse sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShoggothAnalytics/Qwen4-35B-A3B-variable-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Análisis completo del autor: https://shoggothanalytics.com/ml/qwen4-variable-quants/
- Guía de verificación de modelos: https://shoggothanalytics.com/check-your-models/
