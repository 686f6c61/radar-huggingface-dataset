# Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix

## Resumen

LemonDecider-4B-preview-Tenstorrent-Tensix es un export cuantizado de inclusionAI/LemonDecider-4B-preview, un modelo de clasificación de decisiones de 4B parámetros basado en Qwen3.5-4B. Los pesos han sido reempaquetados por Xylolabs en los formatos propietarios de Tenstorrent para sus aceleradores Tensix y Blackhole, usando cuantización calibrada en `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4).

El modelo no genera texto libre: recibe un estado (texto o JSON estructurado) y un conjunto de 1 a 256 preguntas tipadas (elección entre opciones, sí/no o puntuación ordinal) y devuelve probabilidades calibradas en un único forward pass. Está pensado para pipelines de decisión deterministas (enrutamiento, clasificación de intenciones, triaje, etc.) donde se necesita reproducibilidad y baja latencia en hardware Tenstorrent.

La ficha técnica se centra en la versión para Tenstorrent: los bundles `bfp8/` (5,07 GB) y `bfp4/` (3,28 GB) mantienen una coincidencia top-1 con el modelo original en BF16 del 100% y 98,67% respectivamente, lo que permite desplegar el modelo en un único chip Blackhole p300c a 43 W con 17,7 decisiones por segundo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B híbrido (atención lineal + atención completa periódica) con cabeza lineal de lectura sobre el estado oculto final, hasta 255 opciones |
| Parametros totales | 4B (backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) calibrados |
| Idiomas soportados | Evaluado en inglés, chino y coreano (75 solicitudes retenidas con 248 matrices por idioma); no se detalla la lista completa |
| Licencia | Apache 2.0 (pesos backbone, Qwen3.5, Copyright 2026 Alibaba Cloud); componentes del protocolo de decisión bajo MIT (Copyright 2026 Denis Yarats) |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp8/`, `bfp4/`) con `quant4.json` |
| Tamano del repositorio | 16,8 GB |
| Condiciones de ejecucion | `transformers>=5.8,<6`, `torch>=2.9`, `safetensors>=0.8`, o `ttnn` / `tensix-runner` de Tenstorrent |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B, un transformer híbrido que alterna capas de atención lineal eficiente con capas de atención completa no causal; la cabeza de decisión es una proyección lineal sobre el estado oculto del último token no relleno que produce logits sobre hasta 255 opciones. En la versión para GPU las lecturas y normas se mantienen en FP32/BF16, mientras que solo las 248 matrices de atención y MLP se cuantizan en `bfloat8_b` o `bfloat4_b` calibrado (GPTQ-like, según el repositorio de origen). El protocolo de decisión (plantilla, resolución de preguntas con nombre y postprocesado de probabilidades) es parte integrante del modelo y se licencia bajo MIT.

No se publican en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO. La documentación menciona únicamente que la versión cuantizada fue calibrada frente a BF16 sobre 75 solicitudes de decisión retenidas en inglés, chino y coreano, con métricas de divergencia KL y coincidencia top-1. Las innovaciones destacadas son: inferencia sin decodificación autoregresiva (un solo forward), capacidad de hasta 255 opciones, y el empaquetado específico para el formato `bfloat8_b`/`bfloat4_b` de Tensix.

## Capacidades

- Clasificación de decisión tipada: preguntas `choice` (probabilidad sobre 1–255 opciones), `noul` (sí/no con probabilidad calibrada) y `score` (puntuación ordinal sobre una lista ordenada de 2–255 niveles).
- Resolución de hasta 256 preguntas sobre el mismo estado en una única pasada, con la plantilla oficial.
- Estado de entrada en texto plano, listas o JSON estructurado; los datos nunca se truncan: si supera el límite de 262.144 tokens se lanza un error.
- Sin generación de texto ni bucle de chat: salida determinista en forma de JSON con probabilidades y confianza.
- Multilingüe evaluado en inglés, chino y coreano para la versión cuantizada.
- No soporta visión, audio, ni tool calling generativo (el modelo no produce texto ni llamadas a herramientas).

## Casos de uso

- Enrutamiento de tickets y atención al cliente: el modelo recibe el texto del ticket como `state` y devuelve probabilidades sobre categorías (`intent`), flag de daño (`noul`) y urgencia (`score`), lo que permite triaje determinista con umbrales auditables.
- Clasificación de intención en asistentes conversacionales: en lugar de generar una respuesta, se lanza una pregunta `choice` con las intenciones del sistema para decidir el siguiente paso del flujo con baja latencia (17,7 decisiones/s en un chip Blackhole a 128 tokens de prompt).
- Extracción de flags binarios sobre documentos JSON: el campo `noul` responde "¿contiene este registro un incumplimiento contractual?" con probabilidad calibrada, aprovechable como filtro en pipelines de compliance.
- Puntuación ordinal de riesgo: con preguntas `score` sobre 3 o más niveles (bajo/medio/alto), sirve para priorizar colas o alertas sin necesidad de un modelo generativo.
- Evaluación de múltiples hipótesis sobre el mismo estado: dado un JSON de ticket, se pueden lanzar 20–50 preguntas `choice`/`noul` en el mismo `questions` para obtener todas las etiquetas de golpe, reduciendo costes frente a 50 llamadas separadas.
- Inferencia en dispositivo de borde con aceleradores Tenstorrent: los bundles `bfp8/` y `bfp4/` corren en un único Blackhole p300c con 43 W reales, útil en despliegues con restricciones térmicas o de consumo.
- Evaluación comparativa de modelos de decisión: como referencia de calibración frente al original en BF16 (KL de 0,000112 en bfp8), sirve para validar que una cuantización agresiva no degrada decisiones críticas.

## Benchmarks y rendimiento

Rendimiento en una sola chip Blackhole p300c (180 W nominales, batch 1, 8 opciones, prefill en modo eager, `ttnn 0.83.0`, `tensix-runner` de 2026-12-21):

| Carpeta | Tokens de prompt | Mediana (ms) | Decisiones/s | Consumo (W) |
|---|---:|---:|---:|---:|
| `bfp8/` | 128 | 56,42 | 17,72 | 43,0 |
| `bfp8/` | 512 | 103,98 | 9,62 | 43,0 |
| `bfp4/` | 128 | 56,35 | 17,75 | 43,0 |
| `bfp4/` | 512 | 103,26 | 9,68 | 43,0 |

Precisión frente a PyTorch BF16 en 75 solicitudes retenidas en inglés, chino y coreano (248 matrices cuantizadas; lectura, embeddings, normas y parámetros SSM en BF16/FP32):

| Cuantización | Subcarpeta | Payload empaquetado | Divergencia KL de decisión | Coincidencia top-1 | PCC de logits válidos | Suite de ejemplos | Notas |
|---|---|---:|---:|---:|---:|---:|---|
| Xylolabs bfp8 | `bfp8/` | 5,07 GB | 0,000112 | 100,00% (75/75) | 0,999963 | 3/3 | 248 matrices en `bfloat8_b` |
| Xylolabs bfp4 | `bfp4/` | 3,28 GB | 0,007082 | 98,67% (74/75) | 0,997890 | 3/3 | < 4,5 bpw, limitado por memoria |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole p300c (180 W nominales, 43 W medidos en las pruebas); los pesos se empaquetan en formato Tensix (`bfloat8_b` / `bfloat4_b`), por lo que no son directamente cargables en GPUs NVIDIA/AMD sin reconversión.
- Huella de memoria: 5,07 GB (bfp8) o 3,28 GB (bfp4) por copia de pesos; cabe en una única decena de GB de memoria del chip.
- Opciones de despliegue: `ttnn` 0.83.0 con el repositorio `XylolabsInc/tensix-runner` (lectura de `quant4.json`); también se incluye un `model.py` con la clase `DecisionModel` para ejecutarlo sobre `cuda:0` en GPUs NVIDIA dentro del ecosistema `transformers`.
- Consumo y latencia: ~43 W reales en Blackhole p300c con 17,7 decisiones/s a prompt de 128 tokens y 9,6–9,7 decisiones/s a 512 tokens.
- No se publican estimaciones de VRAM ni de throughput en GPUs de consumo (RTX 4090, etc.) para esta versión cuantizada; se requiere evaluar la versión original en BF16 para ese perfil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix | 4B (cuantizado bfp8/bfp4) | 262.144 tokens | Clasificación de decisión tipada (choice/noul/score) | Apache 2.0 + MIT (protocolo) | Hugging Face + tensix-runner |
| inclusionAI/LemonDecider-4B-preview | 4B (BF16) | 262.144 tokens | Igual que el anterior, sin cuantizar | Apache 2.0 + MIT | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible en esta búsqueda | Generación de texto general | Apache 2.0 (según nota de licencia) | Hugging Face |

No se dispone de resultados comparativos de benchmarks entre LemonDecider y otros modelos de clasificación de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; la evaluación de precisión solo cubre inglés, chino y coreano, y no se detalla el comportamiento en castellano ni en otras lenguas.
- Riesgo de alucinación conceptual: el modelo no genera texto, por lo que no puede "alucinar" texto literalmente, pero sí puede asignar probabilidades erróneas o miscalibradas a una opción; la precisión en bfp4 baja al 98,67% de coincidencia top-1 con un caso discrepante sobre 75, por lo que conviene validar en producción.
- Límite de contexto: 262.144 tokens por pregunta; el modelo lanza error en lugar de truncar, lo que obliga a preparar los estados dentro del límite.
- Restricciones de licencia: pesos bajo Apache 2.0 y protocolo de decisión bajo MIT; se debe conservar el archivo `NOTICE` del modelo base inclusionAI.
- Exigencia de versiones: requiere `transformers>=5.8,<6`, `torch>=2.9` y `safetensors>=0.8`; el código utiliza `trust_remote_code=True`, lo que implica revisar el código cargado por seguridad.
- Empaquetado específico: los bundles `bfp8/` y `bfp4/` están calibrados y formateados para Tenstorrent; usarlos fuera de Tensix exige rehacer la cuantización a partir de los pesos BF16 originales.
- Advertencia de marcas: proyecto comunitario no afiliado a Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas registradas de Tenstorrent Inc.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Repositorio de cuantización Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime para Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-tenstorrent-tensix/
- Documentación de benchmarks del modelo: `BENCHMARKS.md` y `accuracy-by-size.csv` dentro del repositorio de Hugging Face
