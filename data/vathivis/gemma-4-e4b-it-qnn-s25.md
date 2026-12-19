# Vathivis/gemma-4-e4b-it-qnn-s25

## Resumen

`Vathivis/gemma-4-e4b-it-qnn-s25` es una distribución empaquetada para Android del modelo `google/gemma-4-E4B-it`, compilada con el SDK de Qualcomm (QNN / QAIRT) para ejecutarse en la NPU Hexagon HTP v79 del Snapdragon 8 Elite (SM8750). No es un modelo entrenado desde cero: es una conversión y recompilación de los grafos de inferencia del modelo base de Google en formato W4A16, orientada al motor local de resumen de reuniones SimpleScribe en Android arm64.

El paquete incluye cuatro particiones del decodificador, dos tablas de embedding, tokenizador y avisos legales, pero no incluye el runtime ejecutable, que debe aportarse por separado. Está configurado con una ventana de contexto de 6.144 tokens (prefill de 128 tokens y decodificación token a token) y requiere un runtime que soporte embeddings rotatorios proporcionales con 64 pares de frecuencias activos.

Su relevancia es acotada pero concreta: demuestra un flujo reproducible de despliegue de un LLM de Google en NPU móvil de Qualcomm con cuantización W4A16, licencia Apache 2.0 y verificación limitada a un dispositivo concreto (Galaxy S25 Ultra SM-S938B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base google/gemma-4-E4B-it); grafos compilados para Qualcomm Hexagon HTP v79 |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del base model indica E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | 6.144 tokens (prefill de 128 tokens, decodificacion de un token) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos QNN compilados (QAIRT 2.53 y 2.52) empaquetados en ZIP; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E4B-it`, un transformer decoder-only de la familia Gemma 4 de Google, del que este repositorio no modifica pesos ni realiza entrenamiento adicional. La aportación del autor es la conversión a W4A16 mediante Qualcomm AI Hub y la compilación de ocho grafos (cuatro de prompt y cuatro de decode) con QAIRT 2.53.0.261127142438, más una variante previa compilada con QAIRT 2.52.

La conversión usa las tablas de embedding de la versión v0.64.0 y la exportación calibrada v4, con una tokenización basada en el planificador de LiteRT Community (documentada en el fichero NOTICE). El runtime debe implementar embeddings rotatorios proporcionales con 64 pares de frecuencias activas y raíz cuadrada recíproca nativa. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en inglés y checo, orientada a resumen de reuniones y listas estructuradas.
- Ejecución en NPU Hexagon HTP v79 mediante grafos QNN precompilados.
- Prefill de 128 tokens y decodificación token a token dentro de una ventana de 6.144 tokens.
- Resumen de transcripciones de reuniones con regeneración de resúmenes y listas estructuradas (validado en dos transcripciones en inglés).
- Modelo solo texto: no se declaran capacidades de visión ni audio.
- No se documenta soporte de tool calling, function calling, modo agente ni modo de razonamiento extendido en la información disponible.
- Fallback en GPU mediante el modelo LiteRT-LM E4B separado, no incluido en este repositorio.

## Casos de uso

- Resumen local de reuniones en Android: el modelo está empaquetado específicamente para el motor SimpleScribe, que consume transcripciones y genera resúmenes y listas estructuradas sin salir del dispositivo, con una ventana de 6.144 tokens suficiente para actas de duración media.
- Asistentes de voz o texto en movilidad con requisitos de privacidad: al ejecutarse en la NPU del propio teléfono, evita el envío de transcripciones a la nube, lo que encaja en entornos corporativos con datos sensibles.
- Generación de notas estructuradas a partir de audio transcrito: el modelo produce listas de decisiones, nombres y compromisos, útiles en herramientas de productividad tipo bloc de notas o gestores de tareas.
- Integración en aplicaciones Android arm64 con NPU Qualcomm: sirve como componente de inferencia para desarrolladores que ya dispongan de un runtime QNN compatible y quieran incorporar un LLM pequeño sin dependencias de servidor.
- Prototipado de pipelines de resumen en checo e inglés: los dos idiomas declarados permiten probar flujos bilingües en dispositivos Snapdragon 8 Elite.
- Evaluación de cuantización W4A16 en NPU: el repositorio publica dos builds (QAIRT 2.52 y 2.53) con hashes SHA-256, lo que facilita comparar el efecto de la versión del compilador sobre la salida del modelo.
- Fallback controlado: en dispositivos sin NPU compatible, el autor remite al modelo LiteRT-LM E4B en GPU, lo que permite diseñar una estrategia de despliegue con dos rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única validación reportada es cualitativa: en un Galaxy S25 Ultra SM-S938B con Android 17, los grafos de QAIRT 2.53 generaron el mismo resumen y las mismas listas estructuradas que los grafos de 2.52 sobre dos transcripciones de reuniones en inglés revisadas. No se aportan métricas de latencia, throughput ni calidad numérica.

## Requisitos de hardware

- Dispositivo objetivo: Samsung Galaxy S25 Ultra SM-S938B con Snapdragon 8 Elite (SM8750, SoC 69) y NPU Hexagon HTP v79.
- Tamaño del paquete QAIRT 2.53: 9.976.414.713 bytes de descarga y 19.952.827.106 bytes con los ficheros extraídos.
- Tamaño del paquete QAIRT 2.52: 9.976.263.161 bytes de descarga y 19.952.524.002 bytes extraídos.
- Tamaño total del repositorio en Hugging Face: 20,0 GB.
- VRAM/RAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en NPU móvil, no en GPU de escritorio.
- GPU recomendadas: no aplica; el fallback documentado es el modelo LiteRT-LM E4B en GPU del dispositivo.
- Cabe en GPU de consumo: no disponible; no se distribuyen pesos en formato estándar (safetensors/GGUF) para ese escenario.
- Opciones de despliegue: runtime QNN compatible con QAIRT 2.53.0 y embeddings rotatorios proporcionales de 64 pares de frecuencias activas; el ejecutable no se incluye y debe aportarse por separado.
- Latencia y throughput: no disponibles; solo se indica el esquema de prefill de 128 tokens y decodificación de un token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vathivis/gemma-4-e4b-it-qnn-s25 | No disponible (base E4B) | 6.144 tokens | Grafos QNN W4A16 | Apache 2.0 | Repositorio HF con 0 descargas y 0 likes |
| google/gemma-4-E4B-it | No disponible | No disponible en la informacion proporcionada | Pesos del modelo base | Apache 2.0 | Modelo base en Hugging Face |
| LiteRT-LM E4B | No disponible | No disponible | LiteRT-LM | No disponible | Fallback en GPU citado por el autor |

La comparación con otras distribuciones QNN de modelos equivalentes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Validación muy limitada: solo se probó la regeneración de resúmenes en dos transcripciones en inglés sobre un Galaxy S25 Ultra SM-S938B con Android 17; otros dispositivos (Galaxy S25 y S25+) quedan sin verificar.
- Riesgo de omisiones en resúmenes: el propio autor advierte de que deben revisarse las transcripciones originales para detectar decisiones, nombres, citas y compromisos ausentes.
- Contexto reducido a 6.144 tokens, insuficiente para reuniones muy largas o documentos extensos.
- Solo texto y solo checo e inglés; no hay soporte declarado de otros idiomas ni de modalidades adicionales.
- Requiere un runtime externo no incluido, con soporte específico de embeddings rotatorios proporcionales de 64 pares de frecuencias activas; sin él, el paquete no es utilizable.
- Dependencia fuerte de hardware: los grafos están compilados para Hexagon HTP v79 del SM8750; no son portables a otras NPU sin recompilación.
- Licencia Apache 2.0 en el modelo base y en el repositorio, pero la conversión de Qualcomm AI Hub remite a sus propios términos de uso de IA generativa, que deben revisarse antes de uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vathivis/gemma-4-e4b-it-qnn-s25
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Conversión W4A16 en Qualcomm AI Hub: https://aihub.qualcomm.com/mobile/models/gemma_4_e4b_it
- Términos de uso de IA generativa de Qualcomm AI Hub: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/GenerativeAIUsageTerms.txt
