# orcarouter/Hy-MT3-30B-A3B-abliterated-GGUF

## Resumen

Hy-MT3-30B-A3B-abliterated-GGUF es una cuantización en formato GGUF del modelo de traducción Hy-MT3-30B-A3B desarrollado originalmente por Tencent, publicada por el usuario orcarouter. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parámetros totales, especializado en traducción automática multilingüe y distribuido en cuantizaciones de precisión mixta generadas con imatrix para su uso en llama.cpp y entornos locales. La variante "abliterated" indica que se ha aplicado una modificación de los pesos orientada a eliminar mecanismos de rechazo, lo que la convierte en una versión sin censura del modelo original.

El modelo cubre más de 90 idiomas, entre ellos el castellano, el catalán, el gallego y el euskera, además de lenguas de bajos recursos como el quechua, el guaraní o el tibetano. Su pipeline declarado es translation y su licencia es Apache 2.0, lo que facilita su integración en productos comerciales. El acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de la descarga.

La relevancia de esta ficha radica en que combina un modelo base de traducción de gran escala con un formato de despliegue local eficiente (GGUF + llama.cpp), lo que permite ejecutar traducción multilingüe de calidad en hardware propio sin depender de APIs externas. El tamaño del repositorio es de 28,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetas hy-mt3 / hy_v3 |
| Parametros totales | 30.064.725.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precisión mixta (mixed-precision) e imatrix; niveles concretos no disponibles |
| Idiomas soportados | Más de 90, entre ellos zh, en, es, ca, gl, eu, fr, de, it, pt, ru, ar, hi, ja, ko, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, tal como indican las etiquetas hy-mt3 y hy_v3 y la designación A3B en el nombre (que en la convención habitual de Tencent alude a parámetros activos por token, aunque el valor exacto no se detalla en la información disponible). El modelo está especializado en traducción y se distribuye en formato GGUF con cuantización de precisión mixta generada mediante imatrix, una técnica que asigna distintos niveles de bits a distintas capas según su importancia para preservar la calidad bajo compresión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante abliterated implica una modificación post-entrenamiento de los pesos para eliminar direcciones de rechazo, un procedimiento que puede alterar ligeramente el comportamiento del modelo respecto al original. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, incluidos pares de bajos recursos.
- Soporte de castellano, catalán, gallego y euskera, además de las principales lenguas europeas y asiáticas.
- Generación de texto conversacional (etiqueta conversational en el repositorio).
- Ejecución local mediante llama.cpp, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que permite servir el modelo tras una API compatible con OpenAI.
- Comportamiento sin censura (abliterated), orientado a evitar rechazos en contenidos legítimos.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre castellano e inglés u otros idiomas manteniendo terminología especializada, gracias a su especialización en traducción y su cobertura de más de 90 lenguas.
- Localización de productos de software: integrado en pipelines de CI/CD mediante llama.cpp o un endpoint compatible, permite generar cadenas traducidas para interfaces en decenas de idiomas de forma automatizada.
- Traducción de contenido para comunidades lingüísticas minorizadas: su soporte de catalán, gallego, euskera y lenguas de bajos recursos lo hace adecuado para digitalizar y traducir materiales en estos idiomas.
- Atención al cliente multilingüe: puede gestionar conversaciones multi-turno traduciendo mensajes de usuario y respuestas del sistema en tiempo real, desplegado en local para preservar la privacidad de los datos.
- Procesamiento de corpus y datasets de investigación: permite traducir grandes volúmenes de texto para construir corpus paralelos o evaluar sistemas de traducción, ejecutándose en hardware propio sin costes por token.
- Traducción de documentación legal o administrativa: con la cautela de revisión humana, puede pre-traducir contratos y formularios en múltiples idiomas antes de la validación por traductores profesionales.
- Despliegue en entornos aislados (air-gapped): al ser GGUF y ejecutarse con llama.cpp, puede operar en infraestructuras sin conexión a internet, útil en organismos públicos o entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 28,0 GB en cuantizaciones de precisión mixta; una cuantización de ~4 bits de un modelo de 30B requiere aproximadamente 16-18 GB de VRAM o memoria unificada, mientras que las variantes de mayor precisión se acercan a los 28 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para las cuantizaciones de mayor precisión; RTX 4090 (24 GB) para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizaciones agresivas, así como en Mac con memoria unificada de 32 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama (el autor publica modelos en Ollama), servidores compatibles con la API de OpenAI y cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-abliterated (este) | 30,06 B (MoE) | no disponible | Apache 2.0 | GGUF | Traducción, >90 idiomas, sin censura |
| tencent/Hy-MT3-30B-A3B (base) | 30,06 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original con censura |
| Qwen3.8-27B-Uncensored (orcarouter) | 27 B | 262K | no disponible | Ollama | Modelo general sin censura, con visión y tool calling |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La modificación abliterated puede degradar la calidad de traducción o la coherencia respecto al modelo original, y elimina los mecanismos de rechazo, lo que traslada al operador la responsabilidad sobre el contenido generado.
- Riesgo de alucinación inherente a los modelos generativos; en traducción puede producir omisiones, adiciones o invenciones, especialmente en idiomas de bajos recursos.
- No se documentan la longitud de contexto ni los parámetros activos, lo que dificulta planificar el despliegue con precisión.
- El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Tencent y las obligaciones de atribución.
- El formato GGUF está pensado para llama.cpp; para servir el modelo a gran escala con vLLM o TGI sería preferible el modelo base en safetensors.
- La información sobre benchmarks, contexto y datos de entrenamiento es escasa, por lo que se recomienda una evaluación propia antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Hy-MT3-30B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- Documentación de OrcaRouter: https://docs.orcarouter.ai/introduction
- Obtención de API key de OrcaRouter: https://docs.orcarouter.ai/getting-started/get-api-key
- Modelo relacionado en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
