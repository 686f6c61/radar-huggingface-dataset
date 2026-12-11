# urakozz/d1-Omni-2B-W8A8-AutoRound

## Resumen

d1-Omni-2B-W8A8-AutoRound es una cuantización int8 de pesos y activaciones (W8A8) del modelo de texto de LiquidAI/d1-Omni-2B, un modelo de decisión de 2B parámetros desarrollado por Liquid AI sobre la arquitectura Liquid Foundation Model 3 (LFM3). La cuantización la firma el usuario urakozz y está empaquetada en un formato propietario que solo lee el motor intel-arc-inference-server sobre tarjetas Intel Arc Pro B70, no siendo compatible con Transformers, vLLM ni llama.cpp.

El modelo base resuelve tareas de decisión estructurada: recibe estados en JSON o texto con entre 1 y 16 preguntas de distinto tipo y produce respuestas, según se deduce del conjunto de calibración empleado. La variante cuantizada conserva únicamente las 24 capas de texto (convoluciones cortas, atención y feed-forward), y descarta las torres de visión y audio del modelo original.

Es relevante ahora porque ejemplifica la tendencia a publicar artefactos de cuantización específicos para aceleradores no NVIDIA, en este caso con soporte VNNI-4 y rotación Hadamard para eliminar canales atípicos. Sin embargo, el propio autor advierte de que el soporte de d1 en el motor está en desarrollo y de que el checkpoint no es portable fuera de ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model 3 (LFM3), 24 capas de texto con convolución corta, atención y feed-forward; modelo de decisión |
| Parametros totales | 2B (heredados de LiquidAI/d1-Omni-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8: pesos int8 simétricos (una escala fp32 por canal de salida) y activaciones int8 simétricas (una escala por fila, calculada en tiempo de ejecución); atención y slot head en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial no licenciado para organizaciones con ingresos anuales de 10 millones de USD o más |
| Formato de pesos | safetensors con layout propio del motor intel-arc-inference-server (VNNI-4, K y N con padding a múltiplos de 1024); no compatible con Transformers, vLLM ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base d1-Omni-2B pertenece a la familia LFM3 de Liquid AI, una arquitectura híbrida que combina convoluciones cortas con atención en lugar de un transformer puro. La cuantización conserva las 24 capas de texto: los `in_proj`/`out_proj` de la convolución corta, las proyecciones q, k, v y gate fusionadas de la atención, la `o_proj` y las capas feed-forward w1 y w3 fusionadas junto con w2. La embedding (atada con la cabeza de salida), las normas, los taps de convolución y el tokenizador se leen del checkpoint original, que el motor descarga junto a este.

El proceso de cuantización usó AutoRound 0.18 con su esquema `INT8_W8A8` sobre el modelo rotado: 200 iteraciones por bloque, 128 muestras de calibración de 2048 tokens (149.240 tokens de peticiones sintéticas de d1 con estados JSON y de texto con entre 1 y 16 preguntas de todos los tipos), en fp32 y sobre una única Arc Pro B70. Antes de cuantizar, la entrada de cada capa lineal se rota mediante una Hadamard por bloques de 1024 con signo, la misma rotación que el motor aplica a las activaciones, de modo que las filas int8 no contienen canales atípicos. El redondeo de activaciones durante el ajuste es el propio del motor. El script de cuantización es `tools/quantize/quantize_d1.sh` del repositorio del motor, y los metadatos `b70` del fichero registran el commit de AutoRound, la rotación, las formas de cada tensor y el sha256 del conjunto de calibración.

## Capacidades

- Generación de decisiones estructuradas sobre estados en JSON o texto con múltiples preguntas (1 a 16 según el conjunto de calibración).
- Razonamiento de tipo decision-model orientado a selección de opciones y respuestas cerradas.
- Procesamiento de texto exclusivamente: las capacidades de visión y audio del modelo base Omni no están incluidas en esta cuantización.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no incluidos en esta variante.

## Casos de uso

- Clasificación y enrutado de peticiones en producción: el modelo recibe un estado JSON y devuelve una decisión entre opciones, aprovechando el formato de calibración con preguntas de todo tipo; encaja en pipelines de triaje previos a un LLM mayor.
- Extracción de campos estructurados de documentos: dado un texto y un conjunto de preguntas, el modelo genera las respuestas en formato cerrado, lo que facilita el parseo posterior sin postprocesado complejo.
- Despliegue en hardware Intel Arc: al estar empaquetado para intel-arc-inference-server, permite servir el modelo en estaciones con Arc Pro B70 sin depender de GPUs NVIDIA, reduciendo coste de infraestructura en entornos ya estandarizados en Intel.
- Evaluación de calidad de cuantización: sirve como artefacto de referencia para comparar W8A8 con el modelo base en tareas de decisión, midiendo la degradación introducida por la rotación Hadamard y el redondeo int8.
- Sistemas de decisión de baja latencia en el borde: con 1,5 GB de pesos int8, el modelo cabe en memoria de aceleradores modestos y puede ejecutarse en entornos con restricciones de VRAM.
- Investigación sobre aceleradores alternativos: útil para estudiar el rendimiento de VNNI-4 y layouts con padding a múltiplos de 1024 frente a esquemas estándar como GPTQ o AWQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB solo para los pesos cuantizados; hay que añadir la embedding, las normas y el tokenizador del checkpoint original, además de las activaciones y el estado de atención en bf16.
- GPU recomendadas: Intel Arc Pro B70, única plataforma soportada por el motor intel-arc-inference-server para este layout.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el formato VNNI-4 y el layout propietario impiden su uso en llama.cpp u Ollama.
- Opciones de despliegue: exclusivamente intel-arc-inference-server; no es compatible con vLLM, TGI, llama.cpp ni Transformers.
- Latencia y throughput: no disponibles; el autor señala que el soporte de d1 en el motor está en desarrollo y aún no se ha anunciado la versión desde la que funciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urakozz/d1-Omni-2B-W8A8-AutoRound | 2B | no disponible | W8A8 int8, layout propio | LFM Open License v1.0 | Solo motor intel-arc-inference-server |
| LiquidAI/d1-Omni-2B (base) | 2B | no disponible | bf16/fp16 original | LFM Open License v1.0 | Transformers y ecosistema estándar |
| Cuantizaciones GGUF/AWQ de modelos 2B comparables | 2B | variable | GGUF Q4/Q8, AWQ, GPTQ | variable | llama.cpp, vLLM, Ollama |

La diferencia principal frente a cuantizaciones convencionales es la portabilidad: mientras que un GGUF o un AWQ se ejecutan en múltiples motores, este artefacto queda atado a un único runtime y a un único acelerador.

## Limitaciones y advertencias

- No es un checkpoint portable: solo lo lee intel-arc-inference-server y no funciona en Transformers, vLLM ni llama.cpp.
- El soporte de d1 en el motor está en desarrollo; la página no indica todavía desde qué versión se ejecuta.
- Excluye visión y audio del modelo Omni original, por lo que no puede usarse en tareas multimodales.
- Licencia LFM Open License v1.0: el uso comercial por organizaciones con ingresos anuales de 10 millones de USD o más no está licenciado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta ficha por ausencia de benchmarks.
- La cuantización int8 introduce degradación respecto al modelo en bf16; no se han publicado métricas de la pérdida.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- El conjunto de calibración es sintético y específico de peticiones de decisión, lo que puede limitar la fidelidad en dominios alejados de ese formato.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/urakozz/d1-Omni-2B-W8A8-AutoRound
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Motor de inferencia: https://github.com/urakozz/intel-arc-inference-server
- AutoRound: https://github.com/intel/auto-round
- Licencia LFM Open License v1.0: https://huggingface.co/urakozz/d1-Omni-2B-W8A8-AutoRound/blob/main/LICENSE
