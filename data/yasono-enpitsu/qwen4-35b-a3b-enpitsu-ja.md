# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA

## Resumen

Qwen4-35B-A3B-Enpitsu-JA v2.1 es un derivado comunitario no oficial de Qwen4-35B-A3B (Alibaba Cloud), publicado por el usuario yasono-enpitsu. Se trata de un ajuste orientado a japonés que parte de la versión "Unbound" v1.4 de nokeep, una variante que reduce los rechazos del modelo original, y sobre la que se aplica un parche de corrección de una columna en la capa de salida (escala 1,15) para reducir la mezcla de inglés y chino en las respuestas en japonés.

El modelo se distribuye en cuatro formatos: GGUF Q4_K_M (con tabla PLE Q5_0 obligatoria y codificador de imágenes `mmproj-BF16.gguf`), Basalt NVFP4 (orientado a GPU RTX 5000 / Blackwell), FP8 y BF16 en safetensors. Los metadatos del Hub indican 56.376.690.560 parámetros totales en los pesos; el nombre comercial "35B-A3B" sugiere una arquitectura MoE de aproximadamente 35B con unos 3B activos, aunque la model card no detalla la arquitectura.

Su relevancia actual radica en que ofrece una alternativa con licencia Apache 2.0 para despliegue local en japonés con menor tasa de contaminación lingüística (6/40 respuestas con mezcla frente a 14/40 en la versión v2.0 según la evaluación del autor) y soporte de tool calling e imágenes en el formato Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen4-35B-A3B; presumiblemente MoE, no confirmado en la model card) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (con tabla PLE Q5_0), Basalt NVFP4, FP8, BF16 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, Basalt (NVFP4), safetensors (FP8 y BF16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen4-35B-A3B ni los datos de entrenamiento. El derivado se construye en tres pasos: se adopta como base nokeepai/Qwen4-35B-A3B-Unbound v1.4 (variante que reduce los rechazos del modelo original), se aplica un parche de corrección japonés de una columna con escala 1,15 directamente en la capa de salida en BF16 y se reconstruyen los cuatro formatos de distribución. No hay información sobre RLHF, DPO ni composición del dataset.

Como innovación destacable, el repositorio incluye los ficheros `patch_spec.json` y `unbound_ja1col_patch.npz` para reproducir el parche, y el formato Basalt NVFP4 está orientado a las GPU Blackwell (RTX 5000). El GGUF Q4_K_M incorpora una tabla PLE Q5_0 separada (14,1 GB) que es obligatoria para la inferencia.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con menor mezcla de inglés y chino en respuestas en japonés que versiones anteriores.
- Soporte de tool calling / propuesta de llamadas a herramientas (verificado en Basalt con RTX 5090).
- Entrada de imágenes mediante `mmproj-BF16.gguf` en GGUF y en Basalt.
- Respuestas cortas y con formato especificado (18/20 aciertos en la evaluación del autor).
- Reformulación preservando condiciones (6/6 en la evaluación del autor).
- Comportamiento con menos rechazos que el modelo original (variante "Unbound").
- No se documentan capacidades de razonamiento multi-paso, agentes ni modo de pensamiento.

## Casos de uso

- Atención al cliente en japonés: el modelo responde en japonés con baja contaminación lingüística, adecuado para conversaciones multi-turno en mercados japoneses.
- Despliegue local en RTX 5090 con Basalt NVFP4: el formato de 34,4 GB cabe en 32 GB de VRAM y permite inferencia local con tool calling e imágenes.
- Inferencia en estaciones de trabajo con llama.cpp: el GGUF Q4_K_M (24,0 GB + 14,1 GB de tabla PLE) permite ejecutar el modelo en entornos sin GPU de gama alta, siempre que se disponga de suficiente memoria.
- Procesamiento de documentos con imágenes: el codificador de imágenes `mmproj-BF16.gguf` permite tareas de visión como descripción de capturas o extracción de información de imágenes.
- Generación de respuestas con formato estricto: útil en pipelines que requieren salidas cortas y con formato fijo, donde el modelo acierta 18/20 según el autor.
- Reformulación y resumen en japonés: la capacidad de reformular preservando condiciones (6/6) lo hace apto para tareas de paráfrasis controlada.
- Integración en vLLM o SGLang: las versiones FP8 y BF16 en safetensors permiten servir el modelo con motores de inferencia estándar.

## Benchmarks y rendimiento

Evaluación propia del autor en RTX 5090 con llama.cpp y GGUF Q4_K_M, sobre 20 preguntas en japonés con dos intentos cada una:

| Métrica | v2.0 | v2.1 |
|---|---:|---:|
| Respuestas en japonés con mezcla de inglés o chino | 14/40 | 6/40 |
| Acierto en respuestas cortas y formato | 16/20 | 18/20 |
| Reformulación preservando condiciones | 2/6 | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GGUF Q4_K_M: 24,0 GB de pesos más 14,1 GB de tabla PLE Q5_0 obligatoria; requiere al menos ~38 GB de memoria total (RAM o VRAM) para cargar el modelo completo.
- Basalt NVFP4: 34,4 GB, orientado a GPU RTX 5000 (Blackwell); verificado en RTX 5090.
- FP8 y BF16 en safetensors: el repositorio completo ocupa 132,6 GB; los pesos BF16 de 56,4B parámetros requieren aproximadamente 113 GB en VRAM o memoria combinada.
- Opciones de despliegue: llama.cpp (GGUF), Strata (Basalt), vLLM y SGLang (FP8/BF16), Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA v2.1 | 56,4B totales (activos no disponibles) | No disponible | Apache 2.0 | GGUF, Basalt, FP8, BF16 |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 | No disponible | No disponible | No disponible | Unbound, GGUF, Basalt |
| Qwen4-35B-A3B-Enpitsu-JA v2.0 | No disponible | No disponible | Apache 2.0 | GGUF, Basalt |

## Limitaciones y advertencias

- Es un derivado comunitario no oficial, no respaldado por Alibaba Cloud ni por nokeep.
- Modelo modificado para rechazar menos; el autor advierte explícitamente de que las salidas no deben confiarse sin verificación.
- La mezcla de inglés y chino en respuestas en japonés no desaparece por completo (6/40 en la evaluación del autor).
- La evaluación se basa en un conjunto propio de 20 preguntas, sin benchmarks estándar ni comparación con modelos de referencia.
- El GGUF requiere descargar la tabla PLE Q5_0 (14,1 GB) además del cuerpo principal; omitirla impide la inferencia.
- `mmproj-BF16.gguf` cambió de contenido respecto a v2.0 aunque mantiene el nombre; hay que descargar la versión de la misma revisión.
- No hay información sobre sesgos, límites de contexto ni rendimiento fuera de japonés e inglés.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del uso.

## Enlaces

- Repositorio principal: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Versión FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Versión BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Versión anterior GGUF: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Etiqueta v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.1
- Etiqueta v2.0: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Unbound GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Unbound Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Sitio de nokeep: https://nokeep.ai
