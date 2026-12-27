# tevkan/Qwen3.5-0.8B-GEC-KAZ-RUS-ENG-NPU2

## Resumen

Qwen3.5-0.8B-GEC-KAZ-RUS-ENG-NPU2 es una conversión experimental en formato Q4NX del modelo Qwen3.5-0.8B-GEC-KAZ-RUS-ENG de loqira, orientada a la corrección gramatical (GEC) y el formateo de texto dictado en kazajo, ruso e inglés. La publica el usuario tevkan y su propósito es hacer funcionar el modelo base en la NPU AMD XDNA 2 a través de FastFlowLM, con un fichero de pesos de aproximadamente 535 MiB.

El modelo conserva la arquitectura Qwen3.5 de 0.8B parámetros y el pipeline de text-generation del checkpoint original, pero adapta los layouts de tensores al motor Qwen3.5 de FastFlowLM 1.0.13 mediante un parche al convertidor FLM_Q4NX_Converter. No se trata de un nuevo entrenamiento, sino de una reempaquetado de pesos desde un GGUF Q4_0 para su ejecución local en hardware AMD Ryzen AI.

Su relevancia es acotada pero práctica: permite correr corrección gramatical trilingüe completamente en local sobre NPU, sin depender de GPU dedicada. No obstante, la propia model card reconoce que el rendimiento del camino NPU fue inferior al del GGUF original en CPU en las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia Qwen3.5, text-only) |
| Parametros totales | 0.8B (según nombre del modelo base) |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4NX (derivado de GGUF Q4_0); bloques Q4_K y variantes Q8NX/BF16 en la conversión |
| Idiomas soportados | kk (kazajo), ru (ruso), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX para FastFlowLM (modelo origen en GGUF Q4_0) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.5-0.8B, un transformer de 0.8B parámetros en modo solo texto. El modelo original Qwen3.5-0.8B-GEC-KAZ-RUS-ENG fue afinado por loqira para formateo de dictado y corrección de ortografía, mayúsculas y puntuación en kazajo, ruso e inglés. Esta variante NPU2 no aplica entrenamiento adicional: parte del checkpoint GGUF Q4_0 del modelo base, revisión `ced469768d40dffc899fe459efb66a4a07aeabee`, y reempaqueta los tensores para el motor Qwen3.5 de FastFlowLM 1.0.13.

La innovación técnica principal es el parche a FLM_Q4NX_Converter (revisión `19f74589ca6bf756f81eea1818f9aecaf70109c4`), incluido en el directorio `src/`. Dicho parche corrige el mapeo Q4_0 a bloques Q4_K y a variantes de tensor Q8NX/BF16 que espera FastFlowLM, y se conservan el tokenizer y la plantilla de chat del modelo propietario requeridos por el motor.

## Capacidades

- Corrección gramatical (GEC) y proofreading en kazajo, ruso e inglés.
- Formateo de texto dictado: corrección de ortografía, mayúsculas y puntuación.
- Generación de texto conversacional en modo single-turn.
- No incluye vision, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento activado; la model card recomienda ejecutar con "thinking disabled".
- No se documenta razonamiento multi-paso ni uso como agente.

## Casos de uso

- Corrección de dictado en offi­mática: el modelo recibe transcripciones de voz y devuelve texto corregido en kazajo, ruso o inglés; es adecuado para integrarlo en utilidades de escritorio de transcripción.
- Corrección local en portátiles AMD Ryzen AI: al ejecutarse vía FastFlowLM sobre XDNA 2, permite proofreading sin GPU dedicada ni conexión a la nube.
- Procesamiento de documentos trilingües en local: útil para flujos con requisitos de privacidad donde no se permite enviar texto a servicios externos.
- Asistente de escritura en editores o IDEs: integración como servidor local de text-generation single-turn para revisar ortografía y puntuación del texto redactado.
- Herramientas de accesibilidad para dictado: corrección automática de texto dictado antes de insertarlo en el campo destino.
- Evaluación e investigación de despliegue en NPU: sirve como caso de estudio de conversión de GGUF a Q4NX para comparar rendimiento y consumo entre CPU y NPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye, en cambio, una evaluación empírica de formato con 30 ejemplos por idioma:

| Metrica | CPU (GGUF original) | NPU (esta variante) |
|---|---|---|
| Ruso restaurado exactamente | 18/30 | 13/30 |
| Inglés restaurado exactamente | 17/30 | 14/30 |
| Kazajo restaurado exactamente | 17/30 | 17/30 |
| Ejemplos de ortografía restaurados | 20/30 | 20/30 |
| Energía por corrección (prueba corta, un prompt ruso repetido, ASUS Performance) | 15.9 J | 24.8 J (NPU Turbo, mínimo observado) |

La model card indica explícitamente que, en el portátil probado, el GGUF original en CPU fue más rápido que la ruta NPU.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero de pesos ocupa aproximadamente 535 MiB; el repo total es de 0.6 GB.
- Hardware objetivo: NPU AMD XDNA 2 en procesadores AMD Ryzen AI, con driver compatible.
- No requiere GPU dedicada; el camino NPU está pensado para equipos Ryzen AI con acelerador XDNA 2.
- Motor de ejecución: FastFlowLM 1.0.13 (repositorio en github.com/ROCm/FastFlowLM), con el parche FLM_Q4NX_Converter incluido en `src/`.
- Opción alternativa: el modelo base original está disponible como GGUF Q4_0 y puede ejecutarse en CPU; las pruebas del autor muestran mejor rendimiento en CPU que en NPU.
- Latencia y throughput: no disponibles. La model card reporta únicamente tiempo de energía estimada (15.9 J en CPU, 24.8 J en NPU Turbo) y menciones cualitativas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tevkan/Qwen3.5-0.8B-GEC-KAZ-RUS-ENG-NPU2 | 0.8B | no disponible | 13-17/30 restauración exacta en ruso/inglés/kazajo (prueba propia) | Apache 2.0 | NPU XDNA 2, FastFlowLM |
| loqira/Qwen3.5-0.8B-GEC-KAZ-RUS-ENG | 0.8B | no disponible | 17-18/30 restauración exacta (prueba del autor) | Apache 2.0 | GGUF Q4_0, CPU/GPU |
| Qwen3.5-0.8B base | 0.8B | no disponible | no disponible | Apache 2.0 (según familia Qwen) | formato original |

La variante NPU2 es esencialmente un reempaquetado del modelo de loqira; la comparación relevante es frente a ese mismo modelo base. No se encontraron otras alternativas específicas de GEC trilingüe (kk/ru/en) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión experimental, sin señales de uso en producción ni descargas (0 descargas, 0 likes en el momento del registro).
- El rendimiento en NPU fue inferior al del GGUF original en CPU: restauración exacta en ruso de 13/30 frente a 18/30, y energía por corrección mayor (24.8 J frente a 15.9 J).
- Requiere FastFlowLM y driver NPU AMD XDNA 2 compatibles; no es portable a otras plataformas sin reinstalar runtime.
- Está pensado para peticiones single-turn independientes; no se garantiza buen comportamiento en conversaciones multi-turno ni en tareas de agente.
- Recomendación explícita de usar el system prompt ruso exacto del modelo fuente, "thinking disabled" y temperatura 0; desviarse de esta configuración puede degradar resultados.
- Riesgo de alucinación no cuantificado; no hay evaluación en benchmarks estándar publicada.
- Limitaciones de cobertura idiomática: solo kazajo, ruso e inglés; otros idiomas pueden degradarse severamente.
- Licencia Apache 2.0 permite uso comercial, pero el convertidor FLM_Q4NX_Converter y FastFlowLM tienen licencias propias que deben revisarse por separado.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tevkan/Qwen3.5-0.8B-GEC-KAZ-RUS-ENG-NPU2
- Modelo base: https://huggingface.co/loqira/Qwen3.5-0.8B-GEC-KAZ-RUS-ENG
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Repositorio convertidor Q4NX: https://github.com/ROCm/FLM_Q4NX_Converter
- Metodología y resultados de benchmark del autor: `docs/benchmarks.md` (referenciado en la model card)
- Instrucciones de setup: `docs/setup.md` (referenciado en la model card)
