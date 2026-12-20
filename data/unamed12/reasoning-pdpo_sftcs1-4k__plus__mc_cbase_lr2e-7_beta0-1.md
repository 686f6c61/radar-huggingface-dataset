# unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.1

## Resumen

`reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.1` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un experimento de entrenamiento orientado al razonamiento, cuyo nombre indica una combinación de SFT sobre un conjunto de aproximadamente 1.400 ejemplos (`sftcs1.4k`) y una fase de optimización de preferencias tipo DPO con parámetro beta 0.1 (`pdpo`, `beta0.1`), ejecutado con Llama-Factory y una tasa de aprendizaje de 2e-7.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original: 1.720.574.976 parámetros, lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia en GPU de consumo. Su relevancia es limitada y de carácter experimental: no tiene descargas ni likes, el repositorio está restringido (gated) y no incluye información sobre idiomas, cuantizaciones ni resultados de evaluación. Es útil como referencia para quienes investigan recetas de SFT + DPO sobre modelos Qwen3 pequeños, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base Qwen3; condiciones no detalladas en la ficha) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.720 millones de parámetros. El ajuste se realizó con Llama-Factory en modalidad `full` (actualización de todos los pesos, no LoRA ni QLoRA), según los tags del repositorio. El nombre del checkpoint sugiere una primera etapa de SFT supervisado sobre un conjunto de unos 1.400 ejemplos y una segunda etapa de optimización de preferencias con beta 0.1 y tasa de aprendizaje 2e-7, probablemente DPO o una variante (PD-PO). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF adicional ni innovaciones técnicas específicas.

El repositorio ocupa 34,4 GB, un tamaño muy superior al esperado para un modelo de 1,7 mil millones de parámetros en precisión bfloat16 (aproximadamente 3,4 GB), lo que sugiere la presencia de múltiples checkpoints intermedios o estados del optimizador incluidos en el espacio de almacenamiento. Esta circunstancia debe tenerse en cuenta al descargar el modelo.

## Capacidades

- Generación de texto conversacional, heredada de la base Qwen3-1.7B y del formato `conversational` declarado en los tags.
- Razonamiento en modo extendido: el nombre del checkpoint (`reasoning`) indica que se ha entrenado para tareas de razonamiento, presumiblemente con etiquetas think, aunque no se documenta el formato exacto.
- Capacidad multilingüe: no disponible; no se declaran idiomas en la ficha.
- Soporte de tool calling y function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades de visión o audio: no disponibles; es un modelo exclusivamente de texto.
- Compatibilidad con text-generation-inference y endpoints, según los tags del Hub.

## Casos de uso

- Experimentación con recetas de SFT + DPO: el checkpoint sirve como referencia reproducible para investigar cómo afecta una fase de optimización de preferencias con beta 0.1 sobre un modelo Qwen3 de 1,7 mil millones de parámetros.
- Evaluación comparativa de ajustes finos: al estar construido sobre Qwen3-1.7B, permite comparar directamente el efecto del ajuste frente al modelo base en tareas de razonamiento, siempre que se disponga de un conjunto de evaluación propio.
- Generación de texto en entornos con recursos limitados: con 1,7 mil millones de parámetros, puede ejecutarse en GPU de consumo de gama media-alta si se convierte a formatos cuantizados, aunque el autor no publica dichas versiones.
- Prototipado de asistentes conversacionales: el formato conversacional y la compatibilidad con text-generation-inference permiten desplegarlo en endpoints para pruebas internas.
- Investigación sobre el efecto de la tasa de aprendizaje en ajustes completos: el valor 2e-7 es inusualmente bajo para full fine-tuning, por lo que el modelo puede utilizarse para estudiar estabilidad y olvido catastrófico.
- Base para futuros ajustes: al conservar la arquitectura Qwen3-1.7B, puede emplearse como punto de partida para nuevos experimentos de alineación o instrucción.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene una entrada con la lista de resultados vacía. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según la longitud de contexto.
- VRAM estimada con cuantización de 8 bits: alrededor de 2 GB de pesos; con 4 bits, alrededor de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en precisión nativa; en tarjetas de 6 GB requeriría cuantización.
- Opciones de despliegue: transformers, text-generation-inference (declarado en los tags), vLLM y llama.cpp tras conversión a GGUF (no se proporcionan pesos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.1 | 1,72 B | No disponible | other | Gated en Hugging Face |
| Qwen/Qwen3-1.7B (modelo base) | 1,72 B | No disponible en esta ficha | Apache 2.0 (según el modelo base) | Público en Hugging Face |
| Llama 3.2 1B Instruct | 1,24 B | 128 K | Llama 3.2 Community License | Público en Hugging Face |
| Gemma 3 1B | 1 B | 32 K | Gemma Terms of Use | Público en Hugging Face |

El checkpoint analizado no aporta mejoras documentadas frente al Qwen3-1.7B base y su disponibilidad es más restrictiva (gated), por lo que el modelo base resulta preferible salvo para experimentación específica.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card descriptiva, idiomas declarados, benchmarks ni instrucciones de uso.
- Licencia `other`: las condiciones exactas no se detallan; es necesario revisar la licencia del modelo base Qwen3-1.7B antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado.
- Riesgo de alucinación: inherente a un modelo de 1,7 mil millones de parámetros sin evaluación publicada; no hay evidencia de mitigación mediante RLHF.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- Tamaño del repositorio (34,4 GB): probablemente incluye checkpoints intermedios o estados del optimizador; la descarga completa es costosa y puede contener archivos innecesarios para inferencia.
- Sin datos de sesgo ni de seguridad: no se ha publicado ninguna evaluación de sesgos, toxicidad o robustez.
- Tasa de aprendizaje muy baja (2e-7) en full fine-tuning: el efecto real del ajuste sobre el modelo base es incierto sin métricas.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Llama-Factory (herramienta de entrenamiento citada en los tags): https://github.com/hiyouga/LLaMA-Factory
