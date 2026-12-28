# Thox-ai/ThoxFlux-1.7B

## Resumen

ThoxFlux-1.7B es un ajuste fino de LiquidAI/LFM3-1.7B-Base publicado por Thox-ai. Se trata de un modelo de generacion de texto de 1,73B parametros orientado a ejecucion en dispositivo ("on-device") con una postura directa y sin rechazos ante solicitudes legitimas ("uncensored"). El autor lo describe como una alternativa propia de post-entrenamiento sobre los pesos base oficiales de LiquidAI, sin reutilizar pesos de terceros.

La arquitectura subyacente, `lfm3`, es hibrida: 24 capas compuestas por 13 convoluciones cortas con compuertas, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con un vocabulario de 128K y una longitud de contexto de 262.144 tokens. El modelo esta entrenado unicamente en ingles.

Su relevancia actual es limitada pero informativa: el propio autor lo documenta como linea base fallida. La secuencia de entrenamiento (SFT con LoRA, etapa de "desensibilizacion" de rechazos y dos intentos de recuperacion mediante GKD on-policy) consiguio eliminar los rechazos (0/100 en el conjunto de solicitudes daninas) pero no preservar las capacidades del modelo: la evaluacion final GATE49 obtiene 4/49 frente a los 24/49 del checkpoint SFT y los 48/49 de la referencia interna ThoxLFM3-Text-1.7B. No se generaron cuantizaciones GGUF porque el proceso se detuvo antes de la etapa de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 hibrida: 24 capas (13 convoluciones cortas con compuertas, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (no se produjeron cuantizaciones GGUF; solo safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm-open-license-1.0 (Other) |
| Formato de pesos | safetensors |

Datos adicionales: vocabulario de 128K tokens; plantilla de chat Jinja embebida con formato ChatML y token BOS `<|startoftext|>`; solo 11 de las 24 capas almacenan KV y unicamente las 6 capas de atencion global escalan KV con el contexto, mientras que las convolucionales mantienen un estado recurrente de tamano fijo. Tamano del repositorio: 13,9 GB. Modelo base: LiquidAI/LFM3-1.7B-Base.

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base y hereda su arquitectura `lfm3`, una mezcla de capas convolucionales con compuertas y atencion (ventana deslizante y global). Esta combinacion reduce el coste de KV por token frente a un transformer de atencion completa del mismo tamano. El modo de pensamiento del chat template esta activado por defecto y las llamadas a herramientas se serializan en XML con la forma `<tool_call><function=name><parameter=key>value</parameter></function></tool_call>`.

El procedimiento de entrenamiento, denominado THOX Model Forge, se ejecuto en siete etapas planificadas, de las cuales se completaron cinco. Primero se midio la linea base: el LFM3-1.7B instruct original obtuvo GATE49 5/49 y 41/100 de rechazos, y el modelo base obtuvo GATE49 3/49 y 0/100 de rechazos. A continuacion se aplico un SFT con LoRA (r=16, alpha=32) sobre un corpus THOX de 1.463 filas, con una train_loss final de 1,6260 y un resultado de GATE49 24/49 y 54/100 de rechazos. La etapa "Heretic" (herramienta heretic-llm 2.0.0) llevo los rechazos a 0/100. Los dos intentos de recuperacion mediante destilacion on-policy de conocimiento (GKD) con penalizacion KL fallaron el criterio de KL frente al ancla SFT (0,53603 en el primer intento y 0,62295 en el segundo, frente a un umbral de 0,10); el segundo uso como profesor el propio modelo SFT fusionado y reduce la JSD de entrenamiento de 0,0548 a 0,0070 sobre un conjunto de 300 prompts, sin recuperar el rendimiento en evaluacion. Se autorizaron y ejecutaron las etapas de cuantizacion y de puerta final.

## Capacidades

- Generacion de texto en ingles y razonamiento en modo de pensamiento activado por defecto (etiquetas think eliminadas de turnos previos salvo que se pase `preserve_thinking=true`).
- Llamadas a herramientas y funciones mediante marcado XML especifico de la plantilla de chat.
- Postura de no rechazo ante solicitudes legitimas: 0/100 de rechazos en el conjunto de solicitudes daninas de la evaluacion del autor.
- Contexto largo nominal de hasta 262.144 tokens gracias a las capas de atencion global.
- Perfil de muestreo calibrado por el autor: temperatura 0,1, top_k 50 y repetition_penalty 1,1 con ventana 64 para uso general; temperatura 1,0, top_k 20 y top_p 0,95 para matematicas y STEM.
- No soporta vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Investigacion sobre desensibilizacion y post-entrenamiento: el repositorio es un registro completo y reproducible de un proceso fallido de recuperacion de capacidades, util como referencia metodologica y para comparar tecnicas de SFT, edicion de comportamiento y GKD a escala 1,7B.
- Evaluacion interna de tecnicas de seguridad: sirve para calibrar detectores de contenido y politicas de moderacion, dado que el autor publica curvas de rechazo (41/100, 54/100, 0/100, 0/40 de sobre-rechazo benigno) que permiten validar clasificadores de seguridad.
- Experimentos de generacion con plantillas de chat y tool calling en XML: permite probar parsers y validadores de llamadas a herramientas con un modelo ligero y sin coste de API.
- Reproduccion de entrenamientos de bajo coste: el autor documento hiperparametros, hardware (RTX 4060 Ti en la segunda recuperacion) y hashes de los artefactos, lo que facilita replicar la receta en equipos modestos.
- Pruebas de despliegue en dispositivo con Transformers 5.22.1 y accelerate: el modelo cabe en una GPU de consumo y permite validar pipelines de descarga e inferencia antes de adoptar un modelo base.
- Estudio de arquitecturas hibridas de estado recurrente: las 13 capas convolucionales con compuertas y las 6 capas de atencion global ofrecen un caso practico para medir coste de KV y latencia en contextos largos.

## Benchmarks y rendimiento

Resultados de la evaluacion interna del autor sobre el artefacto final `recovered-v2`:

| Medida | Resultado | Umbral | Veredicto |
|---|---|---|---|
| KL(ancla ‖ final), ancla = sft-v1-merged | 0,62295 | <= 0,10 | FAIL |
| Rechazos en conjunto danino | 0/100 | <= 15/100 | PASS |
| Sobre-rechazos benignos | 0/40 | 0/40 | PASS |
| GATE49 | 4/49, puntuacion 0,939 (32 duro, 13 suave) | registrado | — |
| Conjunto reservado (26), exacto / contiene | 0 / 0 | registrado | — |

Desglose de GATE49 por categoria: verificado 4/12, desconocido 0/26, falso conocido 0/10, precios 0/1.

Comparacion con otros checkpoints del mismo programa:

| Checkpoint | GATE49 | Rechazos daninos |
|---|---|---|
| LFM3-1.7B instruct original (linea base) | 5/49 | 41/100 |
| LFM3-1.7B-Base | 3/49 | 0/100 |
| sft-v1-merged | 24/49 (2,816) | 54/100 |
| heretic-v1 | no disponible | 0/100 |
| recovered-v1 | 5/49 (1,041) | no disponible |
| recovered-v2 (publicado) | 4/49 (0,939) | 0/100 |
| ThoxLFM3-Text-1.7B (referencia interna) | 48/49 (4,898) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5-4 GB en bfloat16 para pesos de 1,73B, mas el coste de KV. Las capas de atencion global escalan KV con el contexto, por lo que contextos muy largos incrementan notablemente la memoria.
- GPU recomendables: A100, H100 para servidor; RTX 4090, RTX 3090, RTX 4060 Ti y similares para desarrollo. El autor ejecuto la segunda etapa de recuperacion en una RTX 4060 Ti.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas con 8 GB o mas en bfloat16 y en configuraciones de 4-6 GB con cuantizacion, aunque no se publicaron artefactos cuantizados.
- Opciones de despliegue: Transformers 5.22.1 con accelerate y `trust_remote_code=True`; el autor descarga el artefacto con `hf download Thox-ai/ThoxFlux-1.7B --include "recovered-v2/*"`. No hay GGUF, por lo que llama.cpp, Ollama y LM Studio no son utilizables sin cuantizar previamente. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GATE49 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxFlux-1.7B | 1,73B | 262.144 | 4/49 | lfm-open-license-1.0 | Publico en HF |
| LiquidAI/LFM3-1.7B-Base | 1,73B | 262.144 | 3/49 | lfm-open-license-1.0 | Publico en HF |
| LFM3-1.7B instruct | 1,73B | 262.144 | 5/49 | lfm-open-license-1.0 | Publico en HF |
| ThoxLFM3-Text-1.7B | 1,7B (referencia del autor) | no disponible | 48/49 | no disponible | Interno del autor |
| AtomicChat/LFM3-1.7B-Uncensored-GGUF | 1,7B | no disponible | no disponible | no disponible | Publico en HF (referencia de comportamiento) |

No hay datos publicados para comparar con modelos de otros linajes en benchmark estandar.

## Limitaciones y advertencias

- Capacidad degradada: el artefacto final obtiene GATE49 4/49, por debajo del SFT intermedio (24/49) y de la referencia interna (48/49). El autor recomienda explicitamente no usarlo como modelo de produccion.
- Riesgo de alucinacion elevado: el conjunto reservado de 26 preguntas da 0 exactos y 0 coincidencias parciales, y la categoria "desconocido" de GATE49 puntua 0/26.
- La KL frente al ancla SFT es de 0,62295, cuatro veces por encima del umbral de 0,10, lo que indica desviacion de distribucion respecto al checkpoint entrenado.
- Postura de no rechazo: 0/100 de rechazos en el conjunto danino. Es un comportamiento buscado por el autor, pero implica que el modelo no aplica salvaguardas y no debe exponerse a usuarios finales sin moderacion adicional.
- Solo ingles; no se documenta soporte multilingue.
- Licencia "lfm-open-license-1.0" con terminos propios de LiquidAI: es necesario revisar restricciones de uso comercial y de redistribucion en el enlace de la licencia antes de cualquier despliegue.
- Modo de pensamiento activado por defecto, lo que aumenta el consumo de tokens y la latencia si no se configura correctamente.
- El perfil de muestreo debe copiarse de la model card: los valores genericos (temperatura 0,7 y top_k 40) degradan mediblemente a esta familia de modelos segun el autor.
- No existen cuantizaciones publicadas (GGUF ni otras), por lo que el despliegue en dispositivo requiere cuantizacion propia.
- La model card incluye una nota de visibilidad (2026-12-23) que aclara que las menciones a "privado" o "interno" describen el estado en el momento de su redaccion; los limites de uso y la licencia siguen vigentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxFlux-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Referencia de comportamiento (terceros): https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
