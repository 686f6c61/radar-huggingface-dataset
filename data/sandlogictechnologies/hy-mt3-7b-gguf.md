# SandLogicTechnologies/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B es un modelo de traducción automática multilingüe desarrollado por Tencent Hunyuan Team como parte de la tercera generación de su familia de modelos de traducción Hy. Este repositorio concreto, publicado por SandLogicTechnologies, ofrece versiones cuantizadas en formato GGUF del modelo original `tencent/Hy-MT3-7B`, convertidas desde un intermedio BF16 mediante llama.cpp para permitir la inferencia local con requisitos reducidos de almacenamiento y memoria.

El modelo resuelve el problema de la traducción automática de calidad en un amplio abanico de idiomas (102 lenguas, frente a las 38 de la generación Hy-MT2), preservando el significado, el contexto, la terminología, el formato y las instrucciones de traducción especificadas por el usuario. Está diseñado tanto para traducción general como para traducción con control de terminología, control de estilo y traducción de datos estructurados.

La relevancia actual del modelo radica en su combinación de cobertura lingüística amplia, seguimiento de instrucciones de traducción y disponibilidad en cuantizaciones GGUF que permiten ejecutarlo en hardware de consumo. La arquitectura es Hunyuan V1 Dense, con aproximadamente 7.500 millones de parámetros (7.504.568.320 según los safetensors) y una longitud de contexto máxima de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan V1 Dense (transformer denso) |
| Parametros totales | 7.504.568.320 (~7,5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ3_M, IQ4_NL, IQ4_XS, Q6_K (GGUF); BF16 como referencia |
| Idiomas soportados | 102 idiomas (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); BF16 en el modelo base |

## Arquitectura y entrenamiento

Hy-MT3-7B emplea una arquitectura Hunyuan V1 Dense, es decir, un transformer denso de aproximadamente 7.500 millones de parámetros, sin mezcla de expertos. Forma parte de la familia Hy-MT3, que incluye tres variantes: Hy-MT3-1.8B (ligera), Hy-MT3-7B (densa, la que nos ocupa) y Hy-MT3-30B-A3B (MoE con unos 3B de parámetros activados). La generación Hy-MT3 amplía la cobertura de la generación anterior, Hy-MT2, de 38 a 102 idiomas.

Tencent reporta mejoras frente a Hy-MT2 en escenarios de traducción reales, con menos errores de traducción, omisiones o adiciones, y menos fallos de seguimiento de instrucciones. El modelo está específicamente entrenado para seguir instrucciones de traducción: idioma destino, consistencia terminológica con traducciones de referencia, control de estilo, preferencias personalizadas, preservación de delimitadores y placeholders, traducción de datos estructurados manteniendo claves y jerarquía, y traducción con información de contexto adicional. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Traducción multilingüe en 102 idiomas, incluyendo lenguas de amplio uso y lenguas de bajos recursos.
- Traducción sensible al contexto, usando el texto y la información de fondo proporcionados para preservar el significado y el contexto previstos.
- Consistencia terminológica mediante traducciones de referencia e instrucciones de terminología, para mantener una redacción uniforme a lo largo de documentos.
- Traducción con control de estilo, adaptando la salida a distintos contextos comunicativos.
- Traducción de datos estructurados, preservando claves, propiedades, placeholders, jerarquía e indentación cuando se le instruye.
- Preservación de formato y delimitadores, sin traducir, escapar ni eliminar los elementos indicados.
- Seguimiento de instrucciones de traducción: idioma destino explícito, personalización, contexto de fondo y restricciones de formato de salida.
- Inferencia local mediante las variantes GGUF con builds compatibles de llama.cpp.
- Capacidades de generación de texto propias de un modelo de la familia (etiqueta `text-generation`), si bien su tarea principal es la traducción.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías manteniendo la terminología consistente mediante traducciones de referencia, lo que resulta adecuado para corpus extensos donde la uniformidad de términos es crítica.
- Localización de aplicaciones con datos estructurados: al preservar claves, propiedades y jerarquía, puede traducir únicamente los textos visibles de ficheros JSON, YAML o recursos de internacionalización sin romper la estructura.
- Atención al cliente multilingüe: con 8.192 tokens de contexto y 102 idiomas, puede gestionar conversaciones multi-turno y traducir respuestas preservando placeholders y datos variables.
- Traducción de contenido editorial con control de estilo: permite adaptar el tono (formal, informal, técnico) según el canal, útil para marketing y comunicación corporativa.
- Procesamiento local y privado de traducciones: las cuantizaciones GGUF (desde 3,31 GB en IQ3_M hasta 5,74 GB en Q6_K) permiten desplegar el modelo en equipos sin conexión, adecuado para datos sensibles que no deben salir de la infraestructura.
- Traducción de código y elementos técnicos: puede seguir instrucciones para no traducir fragmentos de código, delimitadores y placeholders, lo que lo hace útil en pipelines de documentación de software.
- Traducción de lenguas de bajos recursos: la cobertura de 102 idiomas facilita atender mercados o comunidades con poca representación en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,31 GB con IQ3_M, 3,92 GB con IQ4_XS, 4,11 GB con IQ4_NL y 5,74 GB con Q6_K (tamaños de fichero GGUF; la VRAM real añade overhead de contexto y caché KV).
- GPU recomendadas: no disponible de forma explícita; por tamaño, tarjetas consumer con 6-8 GB de VRAM o más pueden alojar las cuantizaciones de 3-4 bits, y 8 GB o más para Q6_K.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6 GB o más de VRAM para las variantes de 3-4 bits; no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (builds compatibles), y por extensión herramientas que consuman GGUF como Ollama o servidores compatibles con llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B (este repo, GGUF) | ~7,5B | 8.192 | 102 | Apache 2.0 | GGUF |
| Hy-MT3-1.8B | ~1,8B | no disponible | 102 | Apache 2.0 (familia) | no disponible |
| Hy-MT3-30B-A3B | 30B totales / ~3B activos (MoE) | no disponible | 102 | Apache 2.0 (familia) | no disponible |

No se dispone en la información proporcionada de datos de rendimiento comparativo entre estas variantes ni frente a modelos de traducción de otros proveedores.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks ni evaluaciones cuantitativas en la información disponible, por lo que el rendimiento real frente a alternativas no está verificado.
- Riesgo de alucinación y de errores de traducción (omisiones, adiciones o mistraducciones) inherente a los modelos generativos; Tencent reporta mejoras frente a Hy-MT2, pero no elimina el riesgo.
- Las cuantizaciones de 3 y 4 bits (IQ3_M, IQ4_XS, IQ4_NL) implican una pérdida de precisión mayor que Q6_K; para máxima calidad conviene Q6_K o el modelo base en BF16.
- El contexto máximo es de 8.192 tokens; documentos más largos requieren segmentación.
- Aunque cubre 102 idiomas, la calidad puede variar entre lenguas, especialmente en las de bajos recursos; no se detalla el reparto en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base `tencent/Hy-MT3-7B` y las condiciones de la conversión GGUF realizada por SandLogicTechnologies.
- El repositorio tiene pocas descargas (991) y ningún "like", lo que sugiere una adopción limitada y poca validación comunitaria de estas conversiones concretas.
- Es un modelo especializado en traducción; no está pensado como modelo generalista de razonamiento o código, y no se documentan capacidades de tool calling ni agentes.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SandLogicTechnologies/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs o demos.
