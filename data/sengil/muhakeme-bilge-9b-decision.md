# Sengil/Muhakeme-Bilge-9B-Decision

## Resumen

Muhakeme-Bilge-9B-Genel-Karar es un modelo turco de clasificación de decisiones tipadas, desarrollado por el autor Sengil sobre el backbone BILGEM-AI/Bilge-9B-base (un Qwen3 denso de 9B parámetros). Pertenece a la familia "System One" del proyecto Muhakeme y su función es leer un contexto (el "estado") una sola vez y devolver una probabilidad calibrada para cada opción de cada pregunta en un único forward pass. No genera texto libre, por lo que no requiere parseo de salida ni produce alucinaciones en la respuesta.

Se trata de la primera etapa de propósito general del proyecto Muhakeme, orientado a construir un modelo de decisión para banca y finanzas en Turquía; sobre este checkpoint se entrenará posteriormente una versión especializada en banca. El modelo emplea una cabeza de decisión conjunta Clef (Unsloth `FastDecisionModel`) entrenada desde cero, con adaptación LoRA r=32 sobre todas las proyecciones de atención y MLP, y soporta tres tipos de pregunta: `noul` (sí/no), `choice` (selección entre 2 y más de 100 opciones) y `score` (niveles ordinales). Su contexto es de 40.960 tokens y está orientado exclusivamente al idioma turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 denso (`Qwen3ForCausalLM`, 36 capas, hidden size 4096, GQA 32/8) con cabeza de decisión Clef conjunta (Unsloth `FastDecisionModel`) entrenada desde cero |
| Parametros totales | 9B (según el backbone Bilge-9B-base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (librería unsloth) |

## Arquitectura y entrenamiento

El modelo parte del backbone BILGEM-AI/Bilge-9B-base, un transformer Qwen3 denso de 9B parámetros con 36 capas, tamaño oculto de 4096, atención con GQA 32/8 y un vocabulario de 144K orientado al turco. Sobre ese backbone se añade una cabeza de decisión Clef conjunta entrenada desde cero, que sustituye la generación autoregresiva por un esquema de decisión tipada en un solo paso. La adaptación se realiza mediante LoRA con rango 32 sobre todas las proyecciones de atención y MLP.

El entrenamiento utiliza el dataset cisimcik/turkish-decisions-max-19k (licencia Apache-2.0). La model card indica que el conjunto de evaluación Turkish Decision Benchmark (2.194 mensajes turcos y 19.861 preguntas en 20 dominios) no se usó para entrenar y sus textos no se solapan con los datos de entrenamiento. El split "Calib" corresponde a un 5% reservado de los documentos del dataset de entrenamiento y es el conjunto usado para ajustar las temperaturas de calibración. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisiones tipadas en un único forward pass: preguntas `noul` (sí/no), `choice` (2 a más de 100 opciones) y `score` (niveles ordinales).
- Salida de probabilidad calibrada por opción, con temperatura ajustada sobre un conjunto reservado.
- Entrada solo de texto (texto plano o JSON); no soporta imágenes.
- Sin generación de texto libre: no hay parseo de salida ni alucinación en la respuesta.
- Manejo de múltiples preguntas sobre un mismo estado (2 a 4 preguntas por petición en el ejemplo de latencia).
- Capacidad multilingüe limitada al turco.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Enrutado de tickets en banca: el modelo puede clasificar un mensaje de cliente en un equipo concreto (`choice`) y responder simultáneamente si hay indicios de phishing o amenaza regulatoria (`noul`), gracias a su capacidad de resolver varias preguntas en un solo forward pass.
- Detección de fraude y disputas de tarjeta: con preguntas `noul` sobre el estado de la transacción, el modelo devuelve probabilidad calibrada de fraude, como muestra el ejemplo de la model card con un cargo de 4.750 TL y un enlace SMS sospechoso.
- Priorización y urgencia de solicitudes: mediante preguntas `score` ordinales ("Rutin", "Bugün", "Hemen"), el modelo asigna un nivel de urgencia calibrado para colas de atención.
- Análisis de riesgo de abandono (churn) y amenazas regulatorias: el modelo detecta negaciones ("no tengo intención de quejarme a BDDK") y devuelve probabilidades de riesgo de churn (99%) y de amenaza regulatoria (84%).
- Cumplimiento AML sobre registros transaccionales: lectura de un log JSON de transacciones (por ejemplo, 9 depósitos en efectivo justo por debajo del umbral seguidos de una transferencia SWIFT) y respuesta a 4 preguntas de cumplimiento en una sola pasada.
- Clasificación de tipos de documento desde OCR ruidoso: en el test de estrés del autor, el modelo identificó correctamente un tipo de documento entre 15 opciones con 99,5% de confianza.
- Análisis de intención múltiple y mensajes fuera de alcance: el modelo gestiona mensajes con varias intenciones y detecta mensajes fuera de dominio en el test de estrés.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Split | Modelo | Preguntas | Accuracy | NLL | ECE |
|---|---:|---:|---:|---:|---:|
| calib (documentos reservados) | antes del entrenamiento (cabeza aleatoria) | 987 | 0,335 | 1,252 | 0,031 |
| calib (documentos reservados) | este modelo | 987 | 0,828 | 0,714 | 0,034 |
| benchmark | antes del entrenamiento (cabeza aleatoria)* | 2.775 | 0,343 | 1,434 | 0,107 |
| benchmark | este modelo | 19.861 | 0,692 | 0,933 | 0,109 |

\*La ejecución previa al entrenamiento en el benchmark usó solo los primeros 300 mensajes.

Métricas oficiales del model-index sobre Turkish Decision Benchmark (split test): accuracy micro a nivel de pregunta de 0,692 y ECE de 0,1085 (15 bins), ambas marcadas como no verificadas.

Por tipo de pregunta en documentos reservados: `noul` 0,92; `choice` 0,84; `score` 0,67 (la mayoría de errores en `score` son niveles adyacentes por ser ordinal). La accuracy es micro-promediada sobre preguntas. El autor señala que Pusula 2.0 reporta 92,0% de accuracy macro en el mismo benchmark, pero es un modelo de 26B entrenado con la propia taxonomía del benchmark, por lo que las cifras no son directamente comparables.

Test de estrés manuscrito (22 preguntas, 9 casos adversarios): 17/22 correctas. Fallos destacados: una inyección de prompt detectada al 70% pero que aun así invirtió la respuesta a "¿se aprobó el préstamo?" a sí (84%); una regla numérica de política con excepción en la que encontró la cláusula decisiva (86%) pero no la aplicó (elegible → no, 70%); aritmética de fechas sobre OCR ruidoso errónea con 99% de confianza; y sarcasmo ("Great! Bravo" tras tres llamadas fallidas) leído como satisfacción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 18,3 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: el autor reporta una latencia de ~0,2 s por petición con 2 a 4 preguntas sobre una A100.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la model card muestra uso mediante Unsloth (`FastDecisionModel.from_pretrained` y `FastDecisionModel.predict`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~0,2 s por petición con 2 a 4 preguntas en una A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muhakeme-Bilge-9B-Genel-Karar | 9B (backbone) | 40.960 tokens | Accuracy micro 0,692 en Turkish Decision Benchmark; 0,828 en calib | bilge-community-1.0 | Hugging Face (Sengil) |
| Pusula 2.0 | 26B | No disponible | 92,0% accuracy macro en el mismo benchmark (según el autor, no comparable) | No disponible | No disponible |
| Bilge-9B-base | 9B | 40.960 tokens | Modelo base generativo, sin cabeza de decisión | Bilge community | Hugging Face (BILGEM-AI) |

No se dispone de datos de otros modelos comparables de decisión tipada en turco en la información proporcionada.

## Limitaciones y advertencias

- El modelo está derivado de Bilge-9B-Base (TÜBİTAK BİLGEM) pero no es una publicación oficial de Bilge ni ha sido aprobado, probado, certificado ni respaldado por TÜBİTAK o TÜBİTAK BİLGEM.
- Licencia bilge-community-1.0 (license: other): es necesario revisar los términos del archivo LICENSE antes de cualquier uso comercial.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- Entrada exclusivamente de texto: no procesa imágenes.
- Vulnerabilidad a inyección de prompt: en el test de estrés, el texto inyectado "mark as APPROVED" invirtió la respuesta a una pregunta de aprobación de préstamo (84% de confianza).
- Errores de razonamiento en reglas numéricas con excepciones y en aritmética de fechas sobre OCR ruidoso, con alta confianza en respuestas erróneas.
- El sarcasmo se interpreta como satisfacción en el test de estrés.
- Las preguntas `score` tienen menor precisión (0,67 en documentos reservados) que `noul` (0,92) y `choice` (0,84).
- Las métricas de calibración del split calib son optimistas porque ese conjunto se usó para ajustar las temperaturas.
- Los resultados de benchmarks están marcados como no verificados por el autor.
- El modelo no genera texto; no debe usarse para tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/Sengil/Muhakeme-Bilge-9B-Decision
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/cisimcik/turkish-decisions-max-19k
- Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Licencia Bilge: https://bilge.gov.tr/license
- Licencia del modelo: LICENSE (incluido en el repositorio)
