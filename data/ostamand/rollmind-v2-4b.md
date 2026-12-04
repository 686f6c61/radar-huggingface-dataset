# ostamand/RollMind-v2-4b

## Resumen

RollMind v2 · 4B es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario independiente ostamand, especializado en asistencia para la quinta edición de Dungeons & Dragons según el Manual del Jugador de 2024. El modelo resuelve un problema muy concreto: interpretar acciones de juego (lanzamiento de conjuros, ataques con armas, tiradas de salvación) aplicando las estadísticas exactas de la ficha de personaje del usuario y devolviendo fórmulas de dados listas para tirar, además de responder dudas de reglas sin necesidad de recuperación externa.

Técnicamente es un transformer multimodal de tipo imagen-texto-a-texto con 7.941.100.874 parámetros totales según los pesos en safetensors (aunque el nombre comercial lo etiqueta como "4B"), derivado de la familia Gemma 4 E4B. El autor lo distribuye en tres formatos: BF16 nativo, GGUF de 8 bits y ONNX WebGPU para ejecución local en navegador. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

Su relevancia radica en que incrusta el contenido del Manual del Jugador de 2024 directamente en los pesos, eliminando la necesidad de sistemas RAG o prompts de sistema extensos, y en que demuestra que un ajuste fino pequeño y especializado puede superar a un modelo base tres veces mayor en tareas mecánicas deterministas de su dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 E4B |
| Parametros totales | 7.941.100.874 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo, GGUF Q8_0 (8 bits), ONNX q4f16 con proyecciones PLE en FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 con capacidad de entrada de imagen y texto. El ajuste fino se orienta a tres comportamientos: cálculo determinista de dados de conjuros y armas, aplicación de reglas de legalidad del Manual del Jugador de 2024 (niveles de espacio de conjuro, clase, modificadores) y un estilo de respuesta conciso de una frase por línea. La model card menciona que el conocimiento del manual está embebido en los pesos, sin recuperación externa ni prompt de sistema, y que el modelo incorpora 85 proyecciones estrechas de Per-Layer Embedding (PLE) propias de la arquitectura Gemma 4 E4B.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor reporta evaluaciones deterministas a temperatura 0.0 en modo closed-book sobre conjuntos de pruebas propios (237 tests de matemática de dados, 240 de legalidad y rechazo, 96 de conjuros y armas no vistos, y una auditoría de 382 entradas del manual), pero no se especifican los hiperparámetros ni el procedimiento de ajuste.

## Capacidades

- Generación de texto conversacional orientada a mesa de rol, con formato de una frase por línea.
- Resolución de mecánicas de D&D 2024: lanzamiento de conjuros con upcasting, ataques con armas, tiradas de salvación y habilidades, aplicando los modificadores de la ficha de personaje.
- Emisión de fórmulas de dados en el formato `[ROLL]XdY+Z[/ROLL]` listas para tirar.
- Aplicación de reglas de legalidad: rechaza lanzamientos imposibles (clase incorrecta, espacio de conjuro insuficiente, conjuros inexistentes) y explica el motivo.
- Respuesta a preguntas de reglas del Manual del Jugador de 2024 sin cabecera de personaje.
- Procesamiento de entrada multimodal imagen-texto (heredado de la base Gemma 4 E4B), aunque la model card no detalla casos de uso de visión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés declarado.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de mesa en tiempo real: el máster o el jugador introduce la ficha de personaje en una cabecera de dos líneas y consulta acciones; el modelo devuelve la tirada exacta con el modificador correcto, lo que agiliza el combate sin cálculos manuales.
- Verificación de legalidad de acciones: antes de permitir un lanzamiento, el modelo comprueba clase, nivel y espacios de conjuro disponibles y rechaza jugadas ilegales con una explicación, útil como árbitro automatizado en partidas online.
- Consulta de reglas del Manual del Jugador de 2024: preguntas directas sobre tiempos de lanzamiento, rangos, tablas de clase o diferencias entre 2024 y 2014, respondidas sin búsqueda externa en el manual.
- Aplicación de personaje en VTT (virtual tabletop): integración vía API con plataformas de rol para precalcular tiradas de conjuros upcast y ataques, reduciendo errores de mesa.
- Despliegue local y privado: el formato ONNX WebGPU permite ejecutar el modelo en el navegador (Chrome, Edge, Safari) sin enviar datos de la partida a servidores externos, adecuado para grupos que priorizan privacidad.
- Generación de fichas de PNJ y encuentros: el modelo puede redactar descripciones y estadísticas coherentes con las reglas de 2024 para preparación de sesiones.
- Educación y onboarding de nuevos jugadores: respuestas concisas de una frase por línea que explican por qué una acción es válida o no, útiles para aprender el sistema.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, evaluados a temperatura 0.0 y en modo closed-book:

| Prueba | Gemma 4 E4B base | RollMind v1 (12B) | RollMind v2 · 4B (BF16) |
|---|---|---|---|
| Matemática de dados de conjuros y armas (237 tests) | 10,5 % | 42,1 % | 100,0 % (237/237) |
| Legalidad, rechazo y guardarraíles (240 tests) | 74,4 % | 44,2 % | 99,6 % (239/240) |
| Suite de mesa de cola larga no vista (96 tests) | no disponible | no disponible | 94,8 % (91/96) |
| Precisión de actualización de conjuros 2024 | no disponible | no disponible | 72,0 % |
| Auditoría de 382 entradas del Manual del Jugador 2024 | 1,0× baseline | 1,5× (slice v1) | 2,1× recall · 9,2× full-pass |
| Voz de una frase por línea (955 salidas) | 88,0 % | 21,1 % | 100,0 % (955/955) |

Rendimiento por cuantización según el autor: Q8_0 GGUF conserva aproximadamente el 99 % de la precisión mecánica de BF16 (99,2 % en dados, 98,8 % en rechazos, 92,7 % en suite no vista); el formato ONNX q4f16 con PLE en FP16 supera 6/6 comprobaciones end-to-end de verificación D&D 2024.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y contexto; se recomienda GPU con 24 GB o más.
- VRAM estimada para GGUF Q8_0: aproximadamente 8 GB de pesos, viable en GPUs de 12-16 GB.
- VRAM estimada para ONNX q4f16: aproximadamente 5 GB, ejecutable en navegador con WebGPU.
- GPUs recomendadas: L4 o A100 para BF16 según el autor; RTX 4090 (24 GB) para BF16; RTX 3060/4060 Ti (12-16 GB) para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 y en GPUs de 12 GB o más con Q8_0.
- Opciones de despliegue: vLLM y PyTorch para BF16; llama.cpp, Ollama y LM Studio para GGUF; @huggingface/transformers con WebGPU para ONNX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RollMind v2 · 4B | 7.941.100.874 | no disponible | D&D 2024, mecánicas y reglas | Apache 2.0 | Hugging Face (BF16, GGUF, ONNX) |
| Gemma 4 E4B base | no disponible | no disponible | Multimodal generalista | Gemma (términos propios) | Hugging Face |
| RollMind v1 (12B) | 12B (según model card) | no disponible | D&D, versión previa | no disponible | Hugging Face |

La comparación con alternativas especializadas en rol de mesa fuera del ecosistema RollMind no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Está especializado en D&D 2024; su rendimiento en otras ediciones, otros juegos de rol o dominios generales no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en reglas no cubiertas por el manual o en conjuros poco comunes; la suite de cola larga no vista reporta 94,8 %, lo que implica un margen de error.
- La precisión de actualización de conjuros 2024 es del 72,0 %, inferior al resto de métricas, lo que indica que las diferencias respecto a 2014 son un punto débil relativo.
- Requiere una cabecera de perfil de personaje con formato específico para acciones de juego; sin ella, el modelo responde como consulta de reglas y no aplica estadísticas.
- Los benchmarks son internos del autor, con conjuntos de prueba propios y sin validación independiente; deben interpretarse con cautela.
- El número de parámetros reales (7.941.100.874) no coincide con la etiqueta comercial "4B", lo que puede confundir en el dimensionamiento de hardware.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 E4B puede estar sujeto a los términos de Google; conviene revisar la licencia de la base antes de un despliegue comercial.
- No hay información sobre sesgos, tool calling, agentes ni longitud de contexto, lo que limita la evaluación para producción fuera del caso de uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ostamand/RollMind-v2-4b
- Versión GGUF Q8_0: https://huggingface.co/ostamand/RollMind-v2-4b-GGUF
- Versión ONNX WebGPU: https://huggingface.co/ostamand/RollMind-v2-4b-ONNX
- Demo en Spaces: https://huggingface.co/spaces/ostamand/RollMind
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
