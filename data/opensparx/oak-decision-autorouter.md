# OpenSparX/OAK-Decision-AutoRouter

## Resumen

OAK-Decision-AutoRouter es un modelo de clasificación de intenciones y enrutamiento de comandos de voz en mandarín para asistentes de cabina de automóvil, desarrollado por OpenSparX. Su función es decidir, a partir de una transcripción de voz ya aceptada, si una petición debe ejecutarse directamente en el vehículo (control directo de climatización, ventanillas, etc.), delegarse a un agente maestro, requerir aclaración, ignorarse o bloquearse por tratarse de una operación restringida.

La versión v0.2 se distribuye en dos variantes independientes: un modelo Compact de 436.992 parámetros en formato ONNX (1,76 MB) basado en una CNN de caracteres con cuatro cabezas de clasificación JEV (ruta, dominio, operación y zona), y un adaptador LoRA opcional sobre Qwen3.5-0.8B con 1.081.856 parámetros entrenables. El objetivo es evitar llamadas a un modelo generativo en peticiones simples y de baja latencia, reservando el LLM para flujos complejos.

Es relevante porque propone un enfoque determinista y verificable (umbral de confianza de 0,99 en las cuatro cabezas más gramática de frase completa) para el control por voz en automoción, un dominio donde la latencia, la seguridad y la previsibilidad importan más que la fluidez generativa. El autor lo posiciona explícitamente para simulación offline y evaluación en sombra, no para producción en vehículo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compact: CNN de caracteres con 4 cabezas de clasificación JEV (ruta, dominio, operación, zona). Referencia: LoRA en última capa sobre Qwen3.5-0.8B |
| Parametros totales | Compact: 436.992. Referencia Qwen: 1.081.856 entrenables (sobre base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación por frase, vocabulario de 64 IDs de entrada) |
| Tipos de cuantizacion | No disponible (ONNX opset 17 y safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (router.onnx), safetensors (PyTorch), vocab.json, config.json |

## Arquitectura y entrenamiento

El modelo Compact es una red convolucional de caracteres independiente con 64 IDs de entrada y cuatro cabezas de clasificación que predicen de forma conjunta la ruta (`direct`, `master`, `clarify`, `ignore`, `block`), el dominio o función, la operación y la zona. Una gramática de frase completa extrae además el valor numérico o el color exacto. La decisión de control directo exige que las cuatro predicciones coincidan con la gramática y que la confianza mínima de las cuatro cabezas alcance 0,99. El wrapper de Python implementa el vocabulario, la decodificación y las comprobaciones de política alrededor del grafo ONNX.

La variante de referencia aplica LoRA en la última capa de Qwen3.5-0.8B más cabezas de clasificación, con un cargador PyTorch propio. El catálogo cubre 60 clases de función, 177 operaciones y 1.676 combinaciones válidas: 1.032 combinaciones ordinarias requieren autorización del host y 644 combinaciones de movimiento exigen confirmación independiente, vehículo aparcado, velocidad cero, ausencia de obstáculos y estado del vehículo fresco. El mapeo por defecto asume vehículo con volante a la izquierda. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de intención y enrutamiento de transcripciones de voz en mandarín hacia cinco rutas: control directo, agente maestro, aclaración, ignorar y bloqueo.
- Extracción estructurada de parámetros: zona (conductor, acompañante, asientos), operación, valor numérico (temperatura) y color.
- Detección de peticiones compuestas o secuenciales ("abre el aire y luego navega a la oficina") para delegar la frase completa al agente maestro sin ejecutar la primera acción.
- Detección de negaciones ("no enciendas el aire") para suprimir la ejecución.
- Bloqueo de operaciones restringidas (por ejemplo, desbloqueo de puertas).
- Gestión de duplicados de transcripción final y de permisos insuficientes mediante la pasarela (`Gateway`).
- Comprobación de estado del vehículo: la pasarela rechaza el control directo si falta una instantánea de seguridad fresca.
- No dispone de generación de texto, visión, audio, tool calling genérico ni razonamiento multi-paso; es un clasificador especializado.

## Casos de uso

- Control directo de climatización en cabina: el modelo identifica zona, operación y valor ("temperatura del acompañante a 24 grados") y, tras autorización del host, actualiza el estado sin invocar un LLM, lo que reduce latencia y coste en peticiones frecuentes.
- Enrutamiento de peticiones compuestas a un agente maestro: frases con dos acciones encadenadas se delegan íntegras para evitar ejecuciones parciales prematuras, algo crítico en flujos de navegación más climatización.
- Desambiguación mediante preguntas de aclaración: cuando falta un parámetro obligatorio (por ejemplo, "enciende el calefactor de asiento" sin especificar asiento), el modelo emite la ruta `clarify` para que el sistema pregunte.
- Supresión de falsos positivos por negación: detecta peticiones negativas y las marca como `ignore`, evitando activaciones accidentales en ruido de cabina.
- Bloqueo de operaciones sensibles: intercepta comandos como desbloqueo de puertas y los deriva a un flujo con autenticación adicional.
- Evaluación en sombra de asistentes de voz: el modelo puede ejecutarse en paralelo al sistema de producción para comparar decisiones sin afectar al vehículo, útil para validar catálogos de intenciones antes de desplegar.
- Simulación offline de flujos de cabina: el repositorio incluye un simulador en memoria (`SimulatedCabin`) y una pasarela (`Gateway`) para probar las cinco rutas, siete dominios maestros, duplicados y permisos denegados sin hardware real.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Resultado |
|---|---|
| 120 peticiones directas escritas de forma independiente | 59 coincidencias exactas |
| 80 peticiones de otro tipo | 0 falsos positivos hacia control directo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son las reportadas por el autor en la model card sobre un conjunto propio de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo Compact (1,76 MB de pesos ONNX más vocabulario y runtime); la variante Qwen3.5-0.8B requiere aproximadamente 1,6 GB en FP16 o menos en cuantización de 4 bits.
- GPU recomendadas: el modelo Compact funciona en CPU sin GPU; la variante Qwen puede ejecutarse en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) o en A100/H100 si se integra en un servicio compartido.
- Cabe en GPU consumer: sí, ambas variantes; el Compact está diseñado para ejecución en dispositivo (on-device).
- Opciones de despliegue: ONNX Runtime para el modelo Compact; PyTorch con el cargador propio del repositorio para la variante Qwen; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica que el modelo Compact permite control directo sin llamada a un modelo generativo, lo que implica latencia muy inferior a la de un LLM, pero no aporta cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de enrutamiento de intenciones para cabina de automóvil en mandarín con los que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El autor indica explícitamente que esta versión es adecuada solo para simulación offline y evaluación en sombra; la integración con vehículo real y con ASR en vivo no se ha probado.
- La tasa de acierto exacto en peticiones directas es de 59 sobre 120 (49,2 %) en el conjunto de evaluación propio, lo que limita su uso en producción sin más entrenamiento o ajuste.
- Solo soporta chino mandarín; no hay soporte multilingüe documentado.
- El ejecutor incluido solo modifica estado en memoria; no se conecta a hardware del vehículo ni a un sistema ASR real.
- El modelo no gestiona autorización, capacidades del vehículo ni comprobaciones en tiempo de ejecución: esas responsabilidades recaen en el host.
- El mapeo de zonas asume por defecto vehículo con volante a la izquierda; en vehículos con volante a la derecha puede requerir reconfiguración.
- Las combinaciones de movimiento (644 de 1.676) exigen confirmación independiente, vehículo aparcado, velocidad cero, ausencia de obstáculos y estado del vehículo fresco; el modelo por sí solo no garantiza esas condiciones.
- Riesgo de alucinación bajo en sentido generativo (es un clasificador), pero existe riesgo de clasificación errónea en frases ambiguas o fuera de dominio; el umbral de 0,99 en las cuatro cabezas mitiga parcialmente este riesgo.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece garantías de idoneidad para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción nula y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenSparX/OAK-Decision-AutoRouter
- Base Qwen3.5-0.8B (variante de referencia): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guía de integración: docs/usage.md (en el repositorio)
- Guía de ajuste con datos propios: docs/finetune.md (en el repositorio)
- Catálogo de funciones: docs/catalog.md (en el repositorio)
- Resultados originales: reports/RESULTS.md (en el repositorio)
- Contrato legible por máquina: reports/catalog.json (en el repositorio)
- Licencia: LICENSE (Apache 2.0, en el repositorio)
- Demo de sesión completa: examples/demo.py (en el repositorio)
