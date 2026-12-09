# WiTi4Bit/LFM3-1.7B-qnm

## Resumen

LFM3-1.7B-qnm es una distribucion cuantizada del modelo LiquidAI/LFM3-1.7B, publicada por el usuario WiTi4Bit (tambien identificado como POKDARTIK) en formato propietario `model.qnm`. El objetivo declarado es permitir inferencia local exclusivamente en CPU, orientada a entornos edge y equipos sin GPU. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetadura del modelo base de Liquid AI en un contenedor de pesos optimizado para su propio runtime.

El modelo base LFM3-1.7B emplea la arquitectura `Lfm3ForCausalLM`, descrita como un transformer denso "tri-hybrid" de 1,73 mil millones de parametros distribuidos en 24 capas: 13 capas de convolucion, 6 de atencion completa y 5 de atencion deslizante. Declara una longitud de contexto de 262.144 tokens (256K) y un vocabulario de 128.000 tokens. El modelo base esta publicado bajo la LFM Open License v1.0 y soporta 16 idiomas.

La relevancia de esta ficha es acotada: la publicacion tiene cero descargas y cero likes en el momento de la consulta, el repositorio ocupa 1,0 GB y no incluye informacion verificable sobre el proceso de cuantizacion, la tasa de compresion ni los resultados de calidad. Los campos de benchmark de la propia model card aparecen como plantillas sin rellenar, y el runtime necesario es externo y especifico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` (lfm3), transformer denso tri-hybrid: 24 capas (13 conv, 6 full_attention, 5 sliding_attention) |
| Parametros totales | 1,73 mil millones (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | cuantizacion propietaria en formato `model.qnm`; nivel de bits no disponible |
| Idiomas soportados | en, id, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, hi, ru, pl |
| Licencia | lfm1.0 (LFM Open License v1.0), heredada del modelo base |
| Formato de pesos | `model.qnm` (formato propietario, no safetensors ni GGUF) |
| Vocabulario | 128.000 tokens |
| Tamano del repositorio | 1,0 GB |
| Runtime requerido | WiTi4Bit/runtime-LiquidAI-LFM3-1.7B-qnm (GitHub) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas convolucionales con capas de atencion completa y de atencion deslizante. Este diseno busca reducir el coste computacional del mecanismo de atencion en contextos largos, manteniendo capacidad de modelado global mediante las seis capas de atencion completa. La ventana declarada de 256K tokens es coherente con esta mezcla de atencion deslizante y completa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF o DPO. Tampoco se documenta el procedimiento de cuantizacion aplicado en esta distribucion: se desconoce el esquema (por ejemplo, int8, int4 o mixto), la calibracion empleada y la perdida de calidad resultante. La model card del autor incluye unicamente instrucciones de uso del runtime externo y parametros de muestreo recomendados por Liquid AI.

## Capacidades

- Generacion de texto en 16 idiomas, incluidos espanol, ingles, chino, arabe, hindi, japones y coreano.
- Razonamiento y matemáticas: la model card recomienda parametros de muestreo especificos para matemáticas y STEM (`temperature=1.0`, `top_p=0.95`, `top_k=20`).
- Uso en modo chat, tool use y agentes: la model card cita estos escenarios con parametros recomendados (`temperature=0.1`, `top_k=50`, `repetition_penalty=1.1`), lo que sugiere soporte previsto de function calling en el modelo base.
- Contexto largo: ventana de 256K tokens apta para documentos extensos y conversaciones multi-turno prolongadas.
- Inferencia en CPU: el formato `model.qnm` y el runtime asociado estan disenados para ejecucion sin GPU.
- Capacidades multimodales, de audio o de vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio sin GPU: desplegar el modelo con el runtime de WiTi4Bit en un portatil o mini-PC para tareas de redaccion y resumen, aprovechando que no requiere acelerador grafico.
- Procesamiento de documentos largos en local: la ventana de 256K tokens permite cargar contratos, informes o transcripciones extensas en una sola pasada para extraccion de datos y resumen.
- Clasificacion y etiquetado de texto por lotes en servidores CPU: ejecutar pipelines nocturnos de categorizacion multilingue sin coste de GPU, siempre que el rendimiento del runtime resulte aceptable.
- Prototipado de agentes y tool calling en entornos de desarrollo: usar los parametros de muestreo recomendados para chat y agentes y validar flujos de llamadas a funciones antes de migrar a un despliegue mayor.
- Atencion al cliente multilingue en mercados con idiomas no europeos: el soporte de indonesio, tailandes, vietnamita, arabe e hindi cubre casos que muchos modelos pequenos no atienden.
- Educacion y tutoria en matematicas: con los parametros recomendados para STEM, el modelo puede resolver y explicar problemas paso a paso en un equipo de bajo coste.
- Investigacion sobre cuantizacion: util como referencia para estudiar el impacto de formatos propietarios frente a GGUF o cuantizaciones estandar en modelos de ~1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de evaluacion con los campos de hardware, velocidad de prefill y decode, y uso de RAM como marcadores sin rellenar. Tampoco se ofrecen resultados del modelo base en MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU.
- RAM: el repositorio ocupa 1,0 GB, por lo que se puede estimar un consumo de memoria en el entorno de 1-2 GB, aunque la cifra exacta de pico de RAM no esta disponible.
- GPU recomendadas: no aplica para este formato; el runtime documentado es de CPU. Para el modelo base en otros formatos, seria necesario consultar la model card de Liquid AI.
- Compatibilidad con GPU de consumo: no disponible para este formato propietario.
- Opciones de despliegue: exclusivamente el runtime `WiTi4Bit/runtime-LiquidAI-LFM3-1.7B-qnm` publicado en GitHub. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `model.qnm` no es estandar.
- Latencia y throughput: no disponibles; los campos correspondientes de la model card estan sin completar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| LFM3-1.7B-qnm (esta ficha) | 1,73B | 256K | `model.qnm` propietario | lfm1.0 | Runtime propio de CPU |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 256K | safetensors | lfm1.0 | vLLM, TGI, transformers |
| Modelos GGUF de ~1,7B (p. ej. Qwen o Llama de talla similar) | ~1,5-2B | variable | GGUF | variable | llama.cpp, Ollama |

La comparacion directa con alternativas cuantizadas estandar es desfavorable en interoperabilidad: frente a GGUF, el formato `model.qnm` ata al usuario a un unico runtime mantenido por el autor. No hay datos de rendimiento que permitan comparar calidad o velocidad con esas alternativas.

## Limitaciones y advertencias

- Formato propietario: `model.qnm` no es compatible con herramientas estandar de inferencia; la dependencia del runtime de un unico autor supone un riesgo de mantenimiento y de continuidad.
- Sin datos de calidad: no se documenta el esquema de cuantizacion ni la degradacion esperada respecto al modelo base, lo que impide evaluar si la perdida de precision es aceptable.
- Sin benchmarks ni pruebas de velocidad: los campos de evaluacion de la model card estan vacios; no hay evidencia publica de rendimiento en CPU.
- Madurez nula: cero descargas y cero likes en el momento de la consulta, repositorio creado recientemente y sin historial de uso.
- Licencia heredada: la LFM Open License v1.0 puede imponer condiciones al uso comercial; debe revisarse el texto completo antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a un modelo de 1,7B; no hay evaluaciones de fidelidad publicadas.
- Idiomas: aunque se listan 16 idiomas, el nivel real de competencia por idioma no esta documentado; el espanol figura en la lista pero sin evaluacion especifica.
- Contenido de la model card incompleto: incluye marcadores de plantilla sin rellenar y fragmentos en indonesio, lo que sugiere una publicacion apresurada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WiTi4Bit/LFM3-1.7B-qnm
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Runtime de CPU: https://github.com/WiTi4Bit/runtime-LiquidAI-LFM3-1.7B-qnm
- Anuncio y resultados de prueba: https://x.com/PokDar_TIK/status/2130645783188034003
- Perfil del autor: https://github.com/WiTi4Bit
- POKDARTIK: https://pokdartik.or.id
