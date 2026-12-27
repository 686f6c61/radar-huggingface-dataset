# stfkdr/Nexa-1-Nano

## Resumen
Nexa-1 Nano es un asistente conversacional en francés desarrollado por Nexia Group (Burkina Faso), afinado mediante LoRA sobre el modelo base Qwen/Qwen3.5-4B. Su propósito declarado es asistir a usuarios burkineses en su idioma y contexto cultural, cubriendo temas como historia, lenguas nacionales, la AES (Alianza de Estados del Sahel) y la vida cotidiana, además de redacción de correspondencia administrativa.

El modelo se publica en dos formatos cuantizados de aproximadamente 2,7 GB cada uno: GGUF con cuantización Q4_K_M, orientado a móviles (PocketPal) y escritorio (LM Studio, Jan, llama.cpp), y LiteRT-LM en int4, destinado a Android con Google AI Edge Gallery. Está diseñado para funcionar completamente sin conexión una vez descargado.

Su relevancia actual radica en la existencia de un modelo pequeño (4B parámetros según la model card) especializado en un dominio y una comunidad lingüística concreta, con licencia Apache 2.0 heredada del modelo base y un proceso de evaluación propio documentado por el autor (1.180 preguntas y un test de invención).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B, ajustado con LoRA); detalles internos no disponibles |
| Parametros totales | 4 mil millones (según model card); recuento sin verificar |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) e int4 con GPTQ (LiteRT-LM); cálculos en fp32 en LiteRT-LM |
| Idiomas soportados | Francés (principal); lenguas nacionales y otros idiomas con menor fiabilidad según el autor |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA en bf16 durante dos pasadas. El conjunto de entrenamiento combina 733 ejemplos escritos y revisados por Nexia Group (sobre Burkina Faso, identidad del asistente, mentalidad y conversación) con 4.333 conversaciones generales en francés procedentes del dataset kurakurai/Luth-2-Post-Training-SFT (CC BY 4.0). Se emplea el gabinete de conversación de Luth-2.

La variante LiteRT-LM se obtiene comprimiendo los pesos a int4 con GPTQ, calibrando sobre los datos de entrenamiento, manteniendo cálculos en fp32 y convirtiendo al formato LiteRT-LM. El autor indica que la pérdida de calidad respecto al modelo sin comprimir es equivalente en ambas variantes.

## Capacidades
- Generación de texto en francés con estilo conversacional cercano (tuteo natural, respuestas breves o detalladas según petición).
- Formato de planes, listas y secuencias de pasos.
- Conversación multi-turno con memoria del contexto reciente.
- Conocimiento contextualizado sobre Burkina Faso: historia, lenguas, AES y vida cotidiana.
- Redacción de correspondencia administrativa burkinesa con fórmulas de tratamiento locales.
- Mensajes de apoyo y motivación con pasos concretos.
- Funcionamiento offline sin conexión a internet.
- Uso en móvil (PocketPal, Google AI Edge Gallery) y escritorio (LM Studio, Jan, llama.cpp).

## Casos de uso
- Atención y orientación administrativa: redacción de solicitudes y cartas oficiales con fórmulas burkinesas, útil para ciudadanos que necesitan plantillas correctas sin conexión.
- Asistente educativo offline en zonas con conectividad limitada: al ejecutarse en móvil con GGUF o LiteRT-LM permite consultar dudas en francés sin red.
- Apoyo conversacional y motivacional: acompañamiento de usuarios que dudan de sí mismos con pasos concretos, adecuado por su estilo de conversación ajustado.
- Consultas sobre contexto local (historia, lenguas, AES) para estudiantes y curiosos, con la advertencia de verificar datos sensibles.
- Integración en aplicaciones Android mediante LiteRT-LM y Google AI Edge Gallery para asistentes embebidos en GPU o CPU móvil.
- Prototipado en escritorio con llama.cpp, LM Studio o Jan para desarrolladores que quieran evaluar un modelo francófono pequeño con especialización regional.
- Entrenamiento de base evaluable: al estar bajo Apache 2.0 y derivar de Qwen3.5-4B, sirve como punto de partida para otros ajustes LoRA en dominios locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor menciona una evaluación interna de 1.180 preguntas (1.721 respuestas, incluyendo conversaciones) y un test de invención, pero no se aportan cifras comparativas.

## Requisitos de hardware
- VRAM estimada: no disponible con precisión; los archivos publicados pesan 2,7 GB (Q4_K_M y int4).
- GPU recomendadas: no disponibles en la información. El formato LiteRT-LM está orientado a Android (GPU o CPU); GGUF es compatible con llama.cpp y equivalentes.
- Cabida en GPU de consumo: no especificada por el autor.
- Opciones de despliegue: PocketPal, Google AI Edge Gallery (Android), LM Studio, Jan y llama.cpp.
- Latencia y throughput: no disponibles.
- Temperatura recomendada por el autor: 0,7. Prompt de sistema vacío para mejores resultados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nexa-1 Nano (Qwen3.5-4B + LoRA) | 4B (según model card) | No disponible | Apache 2.0 | Especializado en francés y Burkina Faso |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache 2.0 | Modelo base sin especialización regional |
| Luth-2-Post-Training-SFT (dataset) | No aplica | No aplica | CC BY 4.0 | Fuente de 4.333 conversaciones en francés |
| Otros modelos francófonos pequeños | No disponible | No disponible | No disponible | No se dispone de comparativa directa en la información |

## Limitaciones y advertencias
- Riesgo de alucinación: el autor advierte que puede inventar nombres, lugares, fechas, cifras o tradiciones locales poco conocidas.
- Información potencialmente desactualizada; no tiene acceso a internet.
- No sustituye a profesionales sanitarios, jurídicos ni servicios de emergencia.
- Rendimiento inferior en lenguas nacionales y otros idiomas distintos del francés.
- Solo texto; no procesa imágenes.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias sobre verificación de información sensible deben tenerse en cuenta en producción.
- El recuento de parámetros está sin verificar y no debe inferirse tamaño de pesos ni VRAM a partir de datos de la plataforma.

## Enlaces
- Hugging Face: https://huggingface.co/stfkdr/Nexa-1-Nano
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-SFT
