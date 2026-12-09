# Qaadir/LoRA-Llama-3.2-1B-SQL

## Resumen

LoRA-Llama-3.2-1B-SQL es un adaptador LoRA de bajo rango publicado por el desarrollador independiente Qaadir sobre el modelo base unsloth/Llama-3.2-1B-Instruct. Su proposito es especializar un modelo de lenguaje de 1.236 mil millones de parametros en la tarea de traduccion de lenguaje natural a SQL (NL2SQL), de modo que genere consultas SQLite validas a partir de un esquema de base de datos y una pregunta en ingles. El adaptador forma parte de una replicacion empirica completa del articulo original de LoRA (Hu et al., 2021, arXiv:2106.09685v2) y se entrena de forma nativa en Apple Silicon (M5 Pro, PyTorch MPS en bfloat16).

El adaptador principal emplea rango r=8 y alpha=16 sobre las proyecciones q_proj y v_proj de las 16 capas del transformer, con 851.968 parametros entrenables, lo que representa el 0.0689% del modelo base. El repositorio incluye ademas un segundo adaptador de rango r=32 orientado a reproducir el analisis de similitud de subespacios de Grassmann de la seccion 7.2 del paper. El resultado es un artefacto de 3.258 MB que se puede fusionar con el modelo base mediante merge_and_unload para obtener latencia de inferencia identica a la del modelo original.

La relevancia de esta ficha es doble: por un lado demuestra que un ajuste fino eficiente en parametros (PEFT) con un dataset pequeno (1.000 muestras) puede elevar la coincidencia exacta de SQL normalizado del 14% al 64% en un modelo de 1B; por otro, sirve como caso de estudio reproducible de la metodologia LoRA, con artefactos, telemetria y checksums publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct) con adaptadores LoRA |
| Parametros totales | 1.236 mil millones (modelo base) + 851.968 entrenables en el adaptador r=8 (0.0689%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | Entrenamiento en bf16 sin cuantizacion de 4 bits; el adaptador se distribuye en safetensors bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json, tokenizer) |
| Rango LoRA | r=8, alpha=16 (adaptador principal); r=32, alpha=16 (adaptador secundario en adapters/r32/) |
| Modulos objetivo | q_proj, v_proj en las 16 capas |
| Dropout LoRA | 0.05 |
| Tamano del adaptador | 3.258 MB (frente a 2.302 GB del base en bf16) |
| Dataset de entrenamiento | b-mc2/sql-create-context, 1.000 muestras (seed=42) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.2 en su variante de 1B parametros, con atencion de consultas agrupadas (GQA). El autor verifica el conteo exacto de parametros del adaptador mediante la formula 16 x 8 x ((2048 + 2048) + (2048 + 512)) = 851.968, lo que confirma la configuracion de cabezas y dimensiones del modelo base. Sobre esta arquitectura se aplica la reparametrizacion de bajo rango de LoRA (ecuacion 3 del paper): h = W0 x + (alpha/r) B A x, con inicializacion B0 = 0, verificada con una diferencia maxima de logits en el paso 0 de 0.0.

El entrenamiento se realizo en precision 16-bit (bf16) sobre Apple M5 Pro con PyTorch MPS, sin cuantizacion de 4 bits. Se usaron 1.000 muestras barajadas del dataset b-mc2/sql-create-context con semilla 42, optimizador AdamW con learning rate 2e-4, decaimiento lineal con 6% de warmup, 2 epocas, tamano de lote efectivo 16 y completion_only_loss=True. La perdida convergio de 0.2708 a 0.0616 en 126 pasos, con un tiempo total de 236.5 segundos. El adaptador secundario r=32 se entreno sobre la misma particion y semilla para reproducir la similitud de subespacios de Grassmann phi(B_r=8, B_r=32, i, j) de la Figura 3 del paper. La fusion zero-latency se realiza con merge_and_unload(), que pliega W0 + (alpha/r) B A en los pesos base.

## Capacidades

- Generacion de consultas SQL (SQLite) a partir de un esquema DDL y una pregunta en lenguaje natural.
- Cumplimiento estricto de formato SQL: el adaptador alcanza 100% de cumplimiento de formato SQL crudo frente al 72% del modelo base.
- Generacion de SQL que compila contra el esquema: 98% de validez de esquema SQLite frente al 72% del base.
- Coincidencia exacta de SQL normalizado: 64% frente al 14% del base (mejora de 4.6x).
- Conversacional: hereda la interfaz de chat del modelo base (apply_chat_template) con roles system y user.
- Despliegue con latencia cero tras fusion: 20.48 ms fusionado frente a 22.13 ms sin fusionar en lote 1 y longitud de secuencia 128.
- Capacidades generales del modelo base Llama 3.2 1B Instruct (generacion de texto, razonamiento basico) parcialmente preservadas, aunque el ajuste esta orientado a NL2SQL.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Generacion de consultas de analitica ad hoc: un analista escribe una pregunta en ingles sobre un esquema SQLite y el modelo devuelve la consulta SQL lista para ejecutar, aprovechando el 98% de validez de esquema para reducir errores de sintaxis en produccion.
- Asistentes de BI embebidos: integracion en cuadros de mando o notebooks donde el usuario formula preguntas en lenguaje natural y el adaptador genera la consulta contra el catalogo de tablas, con el modelo fusionado para latencia de ~20 ms por consulta.
- Automatizacion de pipelines ETL: generacion de sentencias SELECT y agregaciones a partir de descripciones de negocio, con el adaptador desplegado en un servicio Python que carga PeftModel.from_pretrained sobre el base en bf16.
- Reproduccion de investigacion en PEFT: el repositorio incluye los adaptadores r=8 y r=32, checksums SHA256SUMS.txt y telemetria, lo que permite replicar la seccion 7.2 del paper de LoRA y el analisis de subespacios de Grassmann en entornos academicos.
- Prototipado en Apple Silicon: entrenamiento e inferencia nativos en MPS con bf16, util para equipos que desarrollan en portatiles Mac sin GPU dedicada y necesitan validar rapidamente un flujo NL2SQL.
- Educacion y demos interactivas: el HF Space Qaadir/LoRA permite explorar el comportamiento del adaptador y comparar base frente a LoRA en consultas de ejemplo, adecuado para talleres sobre fine-tuning eficiente.
- Pruebas de regresion de SQL: generacion de consultas candidatas para comparar contra un conjunto de referencia normalizado, usando la metrica de coincidencia exacta (64%) como umbral de calidad.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre n=50 consultas NL-to-SQL retenidas:

| Metrica | Base Llama-3.2-1B-Instruct | LoRA r=8 (este adaptador) | Ganancia |
|---|---|---|---|
| Cumplimiento de formato SQL crudo | 72.0% | 100.0% | +28.0 pp |
| Validez de esquema SQLite (compila) | 72.0% | 98.0% | +26.0 pp |
| Coincidencia exacta de SQL normalizado | 14.0% | 64.0% | +50.0 pp (4.6x) |
| Tamano en disco del adaptador vs. base bf16 | 2.302 GB | 3.258 MB | 723.5x menor |
| Latencia online (batch=1, seq=128) | 20.61 ms | 20.48 ms (fusionado) / 22.13 ms (sin fusionar) | -0.65% (sin sobrecarga) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 ocupa aproximadamente 2.302 GB de pesos; con overhead de activaciones y cache KV, se estima un consumo en torno a 3-4 GB para secuencias cortas (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 y RTX 4090 son sobredimensionadas para este tamano y utiles solo por throughput agregado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; tambien en Apple Silicon via MPS, como demuestra el entrenamiento en M5 Pro.
- Opciones de despliegue: transformers + peft (ruta oficial del autor), vLLM y TGI tras fusionar el adaptador con merge_and_unload(); llama.cpp y Ollama requeririan conversion del modelo fusionado a GGUF, no documentada en la informacion proporcionada.
- Latencia y throughput: 20.48 ms por generacion en batch=1 y seq=128 tras fusion (medido por el autor en M5 Pro); sin datos de throughput agregado ni de latencia en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoRA-Llama-3.2-1B-SQL (este) | 1.236B base + 851.968 adaptador | No disponible | NL2SQL via LoRA r=8 | MIT | Hugging Face (adaptador) |
| Llama-3.2-1B-Instruct (base) | 1.236B | No disponible | Instruccion general | Llama 3.2 Community License | Hugging Face |
| Adaptadores NL2SQL genericos sobre modelos 1B-3B | Variable | Variable | NL2SQL | Variable | No disponible en la informacion proporcionada |
| Modelos dedicados tipo SQLCoder | No disponible | No disponible | NL2SQL | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la unica comparacion publicada es contra el modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Especializado en SQLite: el 98% de validez de esquema se midio contra SQLite, por lo que el rendimiento en PostgreSQL, MySQL u otros dialectos no esta verificado.
- Dataset de entrenamiento pequeno (1.000 muestras) y de un unico origen (b-mc2/sql-create-context), lo que limita la generalizacion a esquemas complejos, multiples tablas o consultas con subconsultas anidadas.
- La coincidencia exacta de SQL normalizado es del 64%, de modo que aproximadamente una de cada tres consultas generadas no coincide con la referencia; no debe usarse sin validacion en produccion.
- Riesgo de alucinacion de tablas o columnas no presentes en el esquema, aunque la validez de compilacion del 98% reduce este riesgo en esquemas bien definidos.
- El adaptador no fusionado introduce una sobrecarga de latencia (22.13 ms frente a 20.48 ms fusionado); se recomienda fusionar para produccion.
- Licencia MIT en el adaptador, pero el uso del modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License de Meta, con sus propias restricciones de uso comercial y de atribucion.
- Sin datos publicados sobre sesgos, evaluaciones de seguridad ni comportamiento fuera del dominio NL2SQL.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qaadir/LoRA-Llama-3.2-1B-SQL
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Space interactivo de replicacion: https://huggingface.co/spaces/Qaadir/LoRA
- Dataset de artefactos y telemetria: https://huggingface.co/datasets/Qaadir/LoRA-repro-artifacts
- Codigo y reportes tecnicos (GitHub): https://github.com/AbQaadir/LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Paper LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
