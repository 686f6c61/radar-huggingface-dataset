# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_40_o4-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino por supervisión (SFT) del modelo Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213 bajo el identificador `Qwen2.5-VL-3B-Instruct-v7_tx_F12s_40_o4-lr5e-6-letter-full_SFT`. El modelo base es un modelo multimodal de Qwen (familia Qwen2.5-VL, arquitectura `qwen2_5_vl`) de aproximadamente 3.000 millones de parámetros, orientado a tareas de imagen-texto-a-texto (image-text-to-text) y conversación.

El ajuste se ha realizado con la librería TRL (versión 1.3.0) sobre Transformers 4.57.6 y PyTorch 2.8.0+cu128, según se indica en la model card. El nombre técnico del experimento (`v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F12s_40_o4_cfalse_g1_lr5e-6_letter@full_SFT`) sugiere un entrenamiento experimental sobre bloques concretos con tasa de aprendizaje 5e-6, pero la model card no documenta los detalles del procedimiento ni el conjunto de datos.

La relevancia de esta ficha es limitada: se trata de un experimento personal con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada explícitamente (apenas el campo `licence: license` sin valor concreto) y sin idiomas especificados en los metadatos. Se recomienda evaluar con cautela antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (`qwen2_5_vl`), modelo multimodal imagen-texto-a-texto |
| Parámetros totales | No disponible en la información proporcionada (el modelo base se denomina 3B) |
| Parámetros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors en el repositorio; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica `licence: license` sin especificar términos) |
| Formato de pesos | safetensors |
| Librería | transformers |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 15,0 GB |
| Framework de entrenamiento | TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5, Tokenizers 0.22.2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen2_5_vl` del modelo base Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa entradas de imagen y texto y genera texto. No se documentan en la información disponible cambios arquitectónicos respecto al modelo base: el ajuste se ha realizado sobre los pesos del modelo original mediante SFT.

El entrenamiento se ha llevado a cabo con TRL en modo SFT (supervised fine-tuning). La model card referencia una ejecución de Weights & Biases bajo el proyecto `spatial_reasoning` y el run `2sbvgdud`, lo que apunta a un ajuste orientado a razonamiento espacial, aunque no se detallan ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO. El nombre del experimento incluye indicios de configuración (`lr5e-6`, `F12s_40_o4`, `letter`, `only_blocks`), pero no se proporciona documentación que los interprete. El tamaño del repositorio (15,0 GB) es considerablemente mayor que el de un checkpoint de 3B en precisión de 16 bits, lo que sugiere la presencia de artefactos adicionales (por ejemplo, optimizador o múltiples checkpoints), pero no se especifica su composición.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Conversación multi-turno en formato de chat (etiqueta `conversational`).
- Capacidades inherentes al modelo base Qwen2.5-VL-3B-Instruct, que no se detallan en la model card de este ajuste.
- El proyecto de entrenamiento referenciado (`spatial_reasoning`) sugiere un enfoque en razonamiento espacial sobre imágenes, aunque no se documenta explícitamente.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Experimentación en razonamiento espacial sobre imágenes: el modelo parece ajustado específicamente para este dominio (según el nombre del proyecto de W&B), por lo que sería adecuado como punto de partida para prototipos de preguntas y respuestas visuales con relaciones espaciales.
- Investigación académica en ajuste fino multimodal: al estar entrenado con TRL y publicarse el run de W&B, sirve como referencia reproducible para estudiar el efecto de hiperparámetros concretos (lr 5e-6, configuración de bloques) en un modelo de 3B.
- Generación de descripciones de imagen en entornos de prototipado: el pipeline image-text-to-text permite obtener texto descriptivo a partir de imágenes mediante `transformers`.
- Asistente conversacional con entrada visual en pruebas de concepto: la etiqueta `conversational` y el formato de chat permiten integrarlo en demos locales con `pipeline("text-generation")`.
- Evaluación comparativa frente al modelo base: útil para medir la degradación o mejora que introduce el SFT sobre Qwen2.5-VL-3B-Instruct en tareas generales de visión-lenguaje.
- Base para posteriores ajustes (continuar el SFT o aplicar DPO): al estar en formato transformers/safetensors, puede cargarse directamente con TRL para nuevas fases de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base se denomina 3B, pero las instrucciones indican no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar; además, el repositorio ocupa 15,0 GB, por lo que el requisito real depende de los artefactos descargados y del tipo de carga.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` y `pipeline("text-generation", device="cuda")`. Los metadatos incluyen las etiquetas `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad declarada con TGI y endpoints. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-VL-3B-Instruct-v7_tx_F12s_40_o4-lr5e-6-letter-full_SFT) | No verificado (base 3B) | No disponible | No disponible | Hugging Face, 0 descargas | Ajuste SFT experimental con TRL |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3B (según denominación) | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, modelo oficial | Modelo oficial de Qwen; referencia directa |
| Otras alternativas multimodales de ~3B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La única comparación fiable es frente al modelo base Qwen/Qwen2.5-VL-3B-Instruct, del que este repositorio es un ajuste fino. No se aportan métricas que permitan cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica `licence: license` sin términos concretos, por lo que no se puede confirmar el uso comercial permitido.
- Idiomas no declarados en los metadatos; no se garantiza el comportamiento multilingüe.
- Modelo experimental de un autor individual, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.
- No se documentan el dataset de entrenamiento ni los benchmarks, por lo que el riesgo de sobreajuste al conjunto de SFT (especialmente en razonamiento espacial) no puede descartarse.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje de 3B; sin evaluación publicada no puede acotarse.
- El repositorio ocupa 15,0 GB, muy por encima de lo esperable para un único checkpoint de 3B: conviene inspeccionar los archivos antes de descargar.
- La ventana de contexto no está documentada; no debe asumirse la del modelo base sin verificarla.
- El ejemplo de la model card usa `model="None"`, lo que indica que la propia tarjeta no está completamente actualizada; habrá que sustituir el identificador del repositorio al cargarlo.
- El nombre del experimento sugiere ajustes sobre bloques concretos (`only_blocks`) que podrían alterar el comportamiento general del modelo base; no hay documentación de qué bloques se modificaron.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_40_o4-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Librería TRL: https://github.com/huggingface/trl
- Run de Weights & Biases (referenciado en la model card): https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/2sbvgdud
