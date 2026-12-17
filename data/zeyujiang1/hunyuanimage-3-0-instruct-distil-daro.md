# ZeyuJiang1/HunyuanImage-3.0-Instruct-Distil-DaRo

## Resumen

HunyuanImage-3.0-Instruct-Distil-DaRo es un conjunto de pesos post-entrenados mediante la técnica DaRo (Data-aligned Rollout Distribution Matching) sobre el modelo base tencent/HunyuanImage-3.0-Instruct-Distil, un modelo de generación de texto a imagen de tipo MoE con 80.000 millones de parámetros y destilado para generar imágenes en 8 pasos. Lo publica el autor ZeyuJiang1 en Hugging Face bajo licencia Apache 2.0, con fecha de creación en diciembre de 2026.

El modelo resuelve el problema de ajustar la distribución de las trayectorias de difusión (rollouts) a la distribución real de los datos, en lugar de depender únicamente del modelo profesor destilado. El repositorio contiene únicamente los pesos actualizados (`daro_weights.safetensors`, unos 5,5 GB en bf16, con aproximadamente 2.600 millones de parámetros modificados en atención, MLP compartido, LayerNorm y módulos de imagen/condicionamiento), que se aplican directamente sobre el modelo base sin sobrecarga adicional en inferencia.

Es relevante porque permite obtener una mejora de calidad sobre el modelo base destilado de 8 pasos sin cambiar la arquitectura ni el coste de inferencia, manteniendo los mismos requisitos de hardware del modelo original (múltiples GPU de 80 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de difusión para texto a imagen, destilada a 8 pasos |
| Parametros totales | 80.000 millones (modelo base); pesos DaRo actualizados: aproximadamente 2.600 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`daro_weights.safetensors`, bf16, no es LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base tencent/HunyuanImage-3.0-Instruct-Distil: un modelo de difusión con mezcla de expertos (MoE) de 80.000 millones de parámetros, destilado para realizar generación texto a imagen en 8 pasos de inferencia. Sobre esta base, el post-entrenamiento DaRo (Data-aligned Rollout Distribution Matching) ajusta la distribución de las trayectorias de difusión generadas para alinearlas con la distribución de los datos reales, según el artículo "The True Teacher Is Data: Matching Diffusion Rollouts to Data Distributions" (arXiv:2612.05783).

Los pesos DaRo modifican in-place los módulos de atención, el MLP compartido, las capas LayerNorm y los módulos de imagen y condicionamiento (aproximadamente 2.600 millones de parámetros), y se cargan directamente sobre el modelo base copiando los tensores sobre los parámetros existentes. No se trata de un adaptador LoRA ni añade parámetros extra en inferencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto a imagen en 8 pasos de difusión (`diff_infer_steps=8`).
- Resoluciones nativas de 1 megapíxel: 1024x1024, 896x1152, 1152x896, 768x1280, 1280x768, o modo `"auto"`.
- Soporte de tareas de bot mediante `bot_task="image"` y control de prompt de sistema (`use_system_prompt="None"`).
- Generación reproducible con semilla (`seed`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específico.

## Casos de uso

- Generación de imágenes fotorrealistas bajo demanda: el modelo produce retratos y escenas fotorrealistas con prompts detallados en 8 pasos, lo que reduce la latencia frente a modelos de difusión de decenas de pasos.
- Prototipado de assets para diseño gráfico: con resoluciones nativas de 1 MP (1024x1024, 896x1152, etc.) se pueden generar borradores de ilustraciones o composiciones para iterar rápidamente antes de un acabado manual.
- Generación de imágenes para marketing y redes sociales: el control de resolución (`1280x720`, `768x1280`) permite producir formatos horizontales y verticales adaptados a distintos canales.
- Investigación en destilación de modelos de difusión: al ser pesos DaRo aplicables sobre el base, sirve como referencia reproducible para estudiar el alineamiento de rollouts con la distribución de datos.
- Evaluación comparativa en arenas ciegas: el modelo se emplea en el espacio `ZeyuJiang1/daro-arena` para comparaciones ciegas de calidad frente a otras variantes.
- Integración en pipelines de generación con `transformers`: el script de inferencia (`infer_hunyuan3_daro.py`) permite incorporar la generación en flujos automatizados con `device_map="auto"` y carga de pesos desde Hugging Face Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la misma que el modelo base de 80.000 millones de parámetros; se recomienda el uso de múltiples GPU (por ejemplo, 3 o más GPU de 80 GB) con `device_map="auto"`.
- GPU recomendadas: GPU de 80 GB (A100, H100) en configuración multi-GPU; no se documenta ejecución en GPU de consumo.
- No cabe en GPU de consumo (RTX 4090, etc.) según los requisitos indicados por el autor.
- Opciones de despliegue: `transformers==4.57.1` con `AutoModelForCausalLM`, `attn_implementation="sdpa"`, `trust_remote_code=True`, `moe_impl="eager"` (o `"flashinfer"` si está instalado FlashInfer) y `moe_drop_tokens=True`.
- Latencia y throughput: no disponibles; el modelo está destilado a 8 pasos de inferencia, lo que reduce el coste frente a modelos de difusión de más pasos, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanImage-3.0-Instruct-Distil-DaRo | 80B (base MoE); 2,6B actualizados | no disponible | no disponible | Apache 2.0 | Hugging Face |
| tencent/HunyuanImage-3.0-Instruct-Distil | 80B MoE, destilado 8 pasos | no disponible | no disponible | no disponible | Hugging Face |
| HunyuanImage-3.0-Instruct (base no destilado) | 80B MoE (según el autor) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo ni del conjunto de datos de entrenamiento.
- Riesgo de alucinación visual: como modelo de difusión texto a imagen, puede generar detalles inconsistentes con el prompt; no se aportan métricas de fidelidad.
- Limitaciones de idioma: no se especifican los idiomas soportados; los prompts de ejemplo están en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tencent/HunyuanImage-3.0-Instruct-Distil debe verificarse por separado, ya que sus términos pueden diferir.
- Caveat de producción: los pesos DaRo no son un modelo autónomo; requieren descargar el base de 80B y aplicar los tensores sobre él. El nombre de la carpeta local del base no debe contener puntos.
- Requisitos de hardware elevados (múltiples GPU de 80 GB), lo que limita su despliegue en entornos con recursos reducidos.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ZeyuJiang1/HunyuanImage-3.0-Instruct-Distil-DaRo
- Modelo base: https://huggingface.co/tencent/HunyuanImage-3.0-Instruct-Distil
- Paper (arXiv): https://arxiv.org/abs/2612.05783
- Project Page: https://baojudezeze.github.io/DaRo/
- GitHub: https://github.com/baojudezeze/DaRo
- Live Blind Arena: https://huggingface.co/spaces/ZeyuJiang1/daro-arena
- Dataset: https://huggingface.co/datasets/ZeyuJiang1/DaRo-MD
