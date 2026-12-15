# tyzhu/sc_backup

## Resumen

`tyzhu/sc_backup` es un repositorio de Hugging Face que actúa como copia de seguridad de checkpoints de investigación procedentes de experimentos con modelos de lenguaje "looped" (con bucles recurrentes en capas), según indica su model card. Los pesos exportados derivan de los modelos Ouro-1.4B y Ouro-2.6B, cuyas licencias y términos originales deben consultarse en sus respectivas model cards.

El repositorio no es un modelo publicable ni mantenido: contiene checkpoints de entrenamiento en formato verl FSDP (modelo, optimizador y estado extra por paso), modelos exportados en formato Hugging Face y modelos con fine-tuning. El autor advierte explícitamente de que no se mantiene.

Su relevancia es limitada para uso en producción. Resulta útil únicamente como referencia para investigadores interesados en arquitecturas con bucles y en el formato de checkpoints de verl, pero no ofrece garantías de licencia, idiomas, pipeline ni rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (looped language model), derivada de Ouro-1.4B / Ouro-2.6B |
| Parametros totales | no disponible (los modelos base son de 1.4B y 2.6B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (remite a las licencias de Ouro-1.4B / Ouro-2.6B) |
| Formato de pesos | safetensors (formato Hugging Face); checkpoints de entrenamiento en verl FSDP |

## Arquitectura y entrenamiento

El repositorio agrupa artefactos de experimentos con modelos de lenguaje "looped", una variante de transformer en la que ciertas capas se aplican de forma recurrente (reutilizando pesos en varios pasos) para aumentar la profundidad efectiva sin incrementar el número de parámetros. Los modelos exportados derivan de Ouro-1.4B y Ouro-2.6B, por lo que heredan su arquitectura base y sus condiciones de licencia.

La estructura del repositorio distingue tres tipos de artefactos: `outputs/<run>/` contiene checkpoints de entrenamiento en formato verl FSDP (modelo, optimizador y estado extra por paso); `merged/<name>/` contiene modelos exportados en formato Hugging Face; e `instruct/<name>/` contiene modelos con fine-tuning. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Al derivar de Ouro-1.4B / Ouro-2.6B, podría heredar las capacidades de generación de texto de esos modelos base, pero no se confirma en este repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas looped: el repositorio permite inspeccionar checkpoints intermedios de entrenamiento en formato verl FSDP para estudiar la evolución del entrenamiento de modelos con capas recurrentes.
- Reproducción de experimentos: los directorios `outputs/<run>/` conservan modelo, optimizador y estado extra por paso, lo que facilita reanudar o auditar runs de entrenamiento.
- Evaluación de modelos exportados: los directorios `merged/<name>/` permiten cargar modelos en formato Hugging Face para comparar variantes exportadas frente a los checkpoints originales.
- Estudio de fine-tuning: los directorios `instruct/<name>/` sirven para analizar el efecto de ajustes supervisados sobre los modelos base Ouro.
- Referencia de formato verl FSDP: útil como ejemplo práctico de cómo se organizan checkpoints distribuidos con FSDP en proyectos de investigación.
- Auditoría de licencias y trazabilidad: permite rastrear qué artefactos derivan de Ouro-1.4B y Ouro-2.6B y remitir a sus términos originales antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 37.3 GB, lo que sugiere múltiples checkpoints y modelos; la VRAM dependerá del artefacto concreto que se cargue.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; dependerá del tamaño del modelo exportado (los modelos base son de 1.4B y 2.6B parámetros).
- Opciones de despliegue: no se documentan; al estar en formato Hugging Face (safetensors), sería compatible con frameworks estándar como transformers, pero no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tyzhu/sc_backup | no disponible (base 1.4B / 2.6B) | no disponible | no disponible | no disponible | Repositorio de backup no mantenido |
| Ouro-1.4B | 1.4B | no disponible | no disponible | según model card original | Modelo base de referencia |
| Ouro-2.6B | 2.6B | no disponible | no disponible | según model card original | Modelo base de referencia |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no está mantenido, según indica el propio autor.
- No se especifica licencia; cualquier uso comercial requiere consultar las licencias de Ouro-1.4B y Ouro-2.6B.
- No se declaran idiomas soportados ni pipeline.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto.
- Los checkpoints de entrenamiento en verl FSDP no son directamente cargables con frameworks de inferencia estándar; requieren conversión o exportación previa.
- El tamaño del repositorio (37.3 GB) implica costes de almacenamiento y descarga considerables para un uso meramente exploratorio.
- Al tratarse de artefactos de investigación sin evaluación publicada, no es recomendable su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tyzhu/sc_backup
