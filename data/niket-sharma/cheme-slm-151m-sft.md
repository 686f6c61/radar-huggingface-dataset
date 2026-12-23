# niket-sharma/ChemE-SLM-151M-SFT

## Resumen

ChemE-SLM-151M-SFT es un modelo de lenguaje de 151 millones de parametros especializado en ingenieria quimica, desarrollado por niket-sharma como proyecto de aprendizaje desde cero. Se trata de un transformer decoder-only de 20 capas y anchura 768 con atencion GQA (12 cabezas de consulta, 4 de clave/valor), preentrenado con 3.500 millones de tokens sobre fuentes abiertas (FineWeb-Edu, peS2o, Wikipedia filtrada por quimica, BIGPATENT seccion C, OpenWebMath y librerias Python de ingenieria quimica) y posteriormente ajustado con SFT completo sobre 3.900 conversaciones verificadas.

El modelo esta disenado para integrarse en una aplicacion que separa el razonamiento del calculo: en modo "calculate" el modelo solicita herramientas verificadas (`chemverify`) para conversiones de presion, temperatura, masa molar, fracciones molares, mezcladores, divisores, conversion de reactores y reactivo limitante, y el modelo se limita a explicar el resultado. Su relevancia radica en ser un artefacto de investigacion reproducible que demuestra el flujo completo (tokenizador, entrenamiento, pipeline de datos, fine-tuning, herramientas y evaluacion) para un dominio cientifico concreto con un presupuesto de computo muy reducido (unas 12 horas en una A100 de Colab Pro).

Es importante senalar que el propio autor lo etiqueta como "research artifact" con resultados de evaluacion provisionales (preguntas generadas por agente y no revisadas por humanos), y advierte explicitamente que no debe usarse para decisiones de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 20 capas, anchura 768, 12 cabezas de consulta / 4 de clave-valor (GQA), dimension de cabeza 64, FFN SwiGLU de 2048, RoPE, QK-norm, RMSNorm, embeddings compartidos |
| Parametros totales | 151.028.992 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 20 capas, anchura 768, atencion con query grouping (12 cabezas de consulta y 4 de clave/valor, dimension de cabeza 64), FFN SwiGLU de 2048, RoPE, QK-norm, RMSNorm y embeddings compartidos entre entrada y salida. El tokenizador es un BPE a nivel de byte de 32.768 tokens con los digitos separados individualmente, congelado (SHA-256 `877fa75f…`).

El preentrenamiento se realizo desde pesos aleatorios sobre 3.500 millones de tokens (13.352 actualizaciones de 262.144 tokens), con LR pico de 3,125e-4, en aproximadamente 12 horas sobre una A100 de Colab Pro (~82.000 tokens/s). La perdida de validacion final fue de 2,745 nats/token (frente a 7,234 de la linea base unigrama), inferior a la del modelo de 50M (3,087) en todos los buckets de datos. El ajuste fino fue un SFT completo de 54 actualizaciones sobre 3.900 conversaciones verificadas (`cheme-chat-v1`), con perdida solo en tokens del asistente. Los datos de SFT son generados por plantilla con cada numero verificado por `chemverify`, mas 22 conversaciones semilla redactadas por agente pendientes de revision humana. Se intento RL con GRPO sobre este modelo y no mejoro los resultados (validacion 64 → 63 / 73; desarrollo 13 → 12 / 52 con LR 1e-6, peor con 5e-6), por lo que se publica el checkpoint SFT.

## Capacidades

- Generacion de texto en ingles con formato de chat.
- Solicitud de herramientas verificadas (`chemverify`) para calculos de ingenieria quimica: conversiones de presion y temperatura, masa molar, fracciones molares y masicas, mezclador, divisor, conversion de reactor y reactivo limitante.
- Modo "direct": respuestas libres sin herramientas.
- Modo "grounded": respuestas basadas en pasajes recuperados de Wikipedia con obligacion de citar.
- Peticion de datos faltantes en lugar de inventar entradas.
- Definiciones cortas vistas en el ajuste fino (balance de materia, presion manometrica frente a absoluta, reactivo limitante).
- Rechazo a inventar datos de planta.
- Decodificacion greedy con no-repeat de 20-gramas configurada en `generation_config.json`.
- No soporta tool calling generico fuera del esquema de `chemverify`, ni vision, audio, ni modo de razonamiento extendido.

## Casos de uso

- Conversion de unidades en calculo de procesos: el modelo solicita `chemverify` para convertir presion manometrica a absoluta o grados Fahrenheit a Celsius y explica el resultado; funciona bien en estos casos segun la evaluacion cualitativa del autor.
- Calculo de masa molar y reactivo limitante en ejercicios docentes: el modelo pide la herramienta con las entradas exactas y devuelve la explicacion, evitando que el modelo haga aritmetica por su cuenta.
- Asistente de documentacion tecnica con modo grounded: recupera pasajes de Wikipedia y exige citas, util para consultas conceptuales sobre balances de materia o presion manometrica frente a absoluta.
- Deteccion de datos faltantes en enunciados de problemas: el modelo pide la entrada que falta en lugar de suponerla, comportamiento verificado en la evaluacion del autor.
- Prototipo de investigacion sobre modelos de dominio pequenos: sirve como referencia reproducible de pipeline completo (tokenizador, preentrenamiento, SFT, herramientas y evaluacion) con 151M de parametros y 3,5B tokens.
- Filtro de primera pasada en tutoria de ingenieria quimica: puede generar borradores de respuesta y derivar los calculos a la herramienta, aunque las explicaciones libres suelen ser fluidas pero incorrectas, por lo que requiere revision humana.
- Evaluacion comparativa de metodos de alineacion: el autor documento que GRPO no mejoro el SFT, lo que lo convierte en un caso de estudio util para investigacion en RL sobre modelos pequenos.

## Benchmarks y rendimiento

Conjunto de test congelado de 69 items en 12 familias de problemas (57 numericos, 12 con respuesta `missing_data`, `infeasible` o `inconsistent`), decodificacion greedy, mismo grader para todas las filas, intervalos bootstrap del 95% por familia. Resultados provisionales (items redactados por agente, sin revision humana):

| Sistema | Aciertos (de 69) |
|---|---:|
| Este modelo, aplicacion en modo calculate | 6 |
| ChemE-SLM-50M, aplicacion en modo calculate | 8 |
| Este modelo solo (sin herramientas) | 1 |
| Base preentrenada de este modelo (prompt simple) | 3 |
| Qwen3-0.6B (referencia, sin thinking) | 9 |
| Herramientas solas con entradas oraculo | 12 |

Preguntas de desarrollo (52 items, 15 familias, ambos turnos evaluados): 13 correctas; con herramienta disponible 11 de 26, sin herramienta 2 de 26. El modelo usa mejor las herramientas que el de 50M (40 frente a 24 de 69 solicitudes aceptadas), pero mas de sus solicitudes terminan en error de herramienta. Los intervalos de confianza (~0-30%) del modelo de 50M y del de 151M se solapan casi por completo: la menor perdida de preentrenamiento no se tradujo en mejor puntuacion. La mayoria de familias de test no tienen herramienta, por lo que el modo calculate esta limitado por el techo de 12/69 de las herramientas solas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en float32 (el repo pesa 0,6 GB); en cuantizacion a 8 bits o 4 bits rondaria los 150-300 MB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria. El autor lo entreno en una A100 de Colab Pro.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: el autor indica que se ejecuta con el codigo `cheme-slm`, no con `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El codigo necesario para cargar y ejecutar el modelo no esta publicado.
- Latencia y throughput: no disponible para inferencia; durante el entrenamiento se registraron ~82.000 tokens/s en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aciertos test (69) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemE-SLM-151M-SFT | 151M | 2.048 | 6 (calculate) / 1 (solo) | Apache-2.0 | Pesos en HF; codigo no publicado |
| ChemE-SLM-50M | ~50M | No disponible | 8 (calculate) | No disponible | Mencionado por el autor |
| Qwen3-0.6B (referencia) | ~600M | No disponible | 9 (sin thinking) | No disponible | Referencia usada en la evaluacion |
| Herramientas solas (oraculo) | No aplica | No aplica | 12 | No disponible | Referencia de techo |

El modelo de 151M empata estadisticamente con el de 50M pese a tener el triple de parametros y menor perdida de preentrenamiento. Qwen3-0.6B, con cuatro veces mas parametros y proposito general, obtiene 9 aciertos frente a los 6 del modo calculate, lo que sugiere que el cuello de botella esta en la cobertura de herramientas y en la calidad de las preguntas de evaluacion mas que en el tamano del modelo.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente y advierte que no debe usarse para decisiones de ingenieria.
- Evaluacion provisional: las preguntas del benchmark fueron redactadas por agente y no han sido revisadas por humanos.
- Alucinacion alta en texto libre: el autor afirma que las respuestas libres son a menudo fluidas pero incorrectas; solo 1 de 69 aciertos sin herramientas.
- Fallos documentados: lecturas de vacuometro (signo), diferencias de temperatura en Fahrenheit, preguntas de mezclador/divisor/fraccion en texto libre (inventa entradas), lectura del campo correcto en resultados de herramienta con multiples valores.
- Modo grounded: a menudo cita pasajes fuera de tema por recuperacion lexica.
- Contexto limitado a 2.048 tokens.
- Solo ingles.
- Evaluacion con muestra unica y decodificacion greedy; sin aislamiento de documentos en el preentrenamiento; comprobacion de contaminacion solo por coincidencia exacta normalizada.
- El codigo para cargar y ejecutar el modelo no esta publicado, lo que limita su reproducibilidad practica.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero el autor no ofrece garantias de correccion.

## Enlaces

- Hugging Face: https://huggingface.co/niket-sharma/ChemE-SLM-151M-SFT
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
