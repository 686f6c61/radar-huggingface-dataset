# XCalibuR5678/avritti-checkpoints

## Resumen

Avritti (`dense_300m_v1`) es un modelo base de razonamiento autorregresivo (AR) de tipo denso desarrollado por el usuario XCalibuR5678. Con 304,14 M de parámetros, arquitectura de 24 capas, dimensión de modelo d=1024 y atención GQA (16 cabezas de consulta y 4 de clave-valor), el modelo es compatible con `Qwen3ForCausalLM`. Este repositorio no contiene un modelo finalizado, sino los checkpoints de la fase 1 de entrenamiento y los registros de ablaciones en abierto.

La relevancia de este lanzamiento es de tipo investigación: se publican checkpoints intermedios de preentrenamiento junto con los logs de ablaciones, lo que permite reproducir y auditar el proceso de entrenamiento. El tamaño del repositorio (88,5 GB) refleja la acumulación de múltiples checkpoints en formato safetensors. La licencia es MITNC-1.0, una licencia personalizada del autor.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados, la longitud de contexto ni los idiomas soportados más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso autorregresivo (AR), compatible con Qwen3ForCausalLM; 24 capas, d=1024, GQA 16Q/4KV |
| Parametros totales | 304,14 M |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (SPDX-License-Identifier: LicenseRef-MITNC-1.0); la model card indica `license: other` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Avritti `dense_300m_v1` es un transformer denso de 304,14 M de parámetros con 24 capas y dimensión d=1024. Utiliza atención por grupos de consultas (GQA) con 16 cabezas de consulta y 4 de clave-valor, una configuración que reduce el coste de memoria de la caché KV respecto a la atención multi-cabeza completa. La arquitectura es compatible con la clase `Qwen3ForCausalLM`, lo que facilita su carga con bibliotecas de la familia Transformers y herramientas estándar de inferencia.

Este repositorio corresponde a la fase 1 de preentrenamiento y contiene checkpoints intermedios junto con registros de ablaciones. No se ha publicado información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales. El tamaño del repositorio (88,5 GB) es consistente con la publicación de varios checkpoints en precisión completa o mixta.

## Capacidades

- Generación de texto autorregresiva como modelo base (no ajustado por instrucciones, según la información disponible).
- Razonamiento de tipo base, al estar descrito como modelo de razonamiento AR; no se detallan capacidades específicas verificadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso

- Investigación en preentrenamiento: utilizar los checkpoints de la fase 1 para estudiar la evolución de las métricas de pérdida y las ablaciones registradas, reproduciendo el proceso de entrenamiento en un entorno de laboratorio.
- Experimentación con arquitecturas GQA de escala ~300M: servir de base para comparar configuraciones 16Q/4KV frente a alternativas de atención en modelos pequeños.
- Desarrollo de modelos ajustados (fine-tuning) a partir de un checkpoint intermedio: emplear un checkpoint concreto como punto de partida para tareas posteriores de ajuste supervisado.
- Compatibilidad con el ecosistema Qwen3: cargar el modelo mediante `Qwen3ForCausalLM` en pipelines de Transformers para validar la interoperabilidad de la arquitectura.
- Evaluación de licencias personalizadas: caso de estudio para equipos que necesitan analizar el impacto de una licencia MITNC-1.0 en su cadena de herramientas.
- Reproducibilidad de ablaciones: auditar los registros de ablaciones publicados para verificar hipótesis sobre hiperparámetros de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (304,14 M de parámetros), en FP16 serían aproximadamente 0,6 GB de pesos más la caché KV, pero no es un dato confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el tamaño de parámetros sería plausible en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (la compatibilidad con `Qwen3ForCausalLM` sugiere que podría cargarse con Transformers, sin confirmación del autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Avritti dense_300m_v1 | 304,14 M | no disponible | MITNC-1.0 | Hugging Face (checkpoints) |
| Alternativas de ~300M | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la búsqueda para identificar modelos comparables con datos verificados de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado por el autor; al tratarse de un modelo base de preentrenamiento, el riesgo de generar contenido incorrecto es relevante en uso directo.
- Limitaciones de contexto o idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas cubiertos.
- Restricciones de licencia: la licencia es MITNC-1.0, una licencia personalizada cuyo texto está en `https://git.nullbit.in/abhi/avritti/src/branch/main/LICENSE`. Es necesario revisar sus términos antes de cualquier uso comercial, ya que no es una licencia estándar reconocida por la OSI. La model card declara `license: other` con `license_name: mitnc-1.0`.
- Los checkpoints son intermedios de la fase 1 de entrenamiento, no un modelo final; su calidad y estabilidad no están garantizadas.
- El repositorio ocupa 88,5 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- No hay información sobre el pipeline de inferencia ni sobre el formato de cuantización soportado.

## Enlaces

- Hugging Face: https://huggingface.co/XCalibuR5678/avritti-checkpoints
- Licencia (MITNC-1.0): https://git.nullbit.in/abhi/avritti/src/branch/main/LICENSE
