# nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-SoloSpec

## Resumen

NVIDIA Nemotron 3.5 Lightning 30B-A3B SoloSpec es un adaptador LoRA (formato PEFT) publicado por NVIDIA que implementa decodificación especulativa autocontenida sobre el modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B en su variante cuantizada NVFP4. La idea central es que el mismo modelo congelado actúa como drafter y como verificador: en la pasada de borrador el LoRA modifica las proyecciones de atención y Mamba para proponer varios tokens en paralelo, y en la pasada de verificación el LoRA se desactiva y el modelo comprueba causalmente las propuestas, corrigiendo el primer token rechazado.

El adaptador no es un modelo autónomo: requiere el target NVFP4 y su tokenizador, y comparte con él embeddings, cabeza de salida, pesos de mezcla de expertos y estado de prefijo. El checkpoint liberado corresponde al paso de entrenamiento 125.000, con rango 512 y alpha 1.024, y va acompañado de un cabezal LiteTree específico que puntúa las continuaciones candidatas.

Es relevante porque propone una vía de aceleración de inferencia sin necesidad de un modelo borrador separado, manteniendo la distribución de muestreo autorregresiva del target. Está orientado a desarrolladores e investigadores que sirven el modelo compatible con lotes pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido (Mamba-2 + atención + MoE) de 52 capas |
| Parámetros totales | 292.651.008 en el adaptador (140 tensores FP32); 297.156.184 incluyendo el cabezal LiteTree |
| Parámetros activos | Adaptador: no aplica; modelo base: aproximadamente 3B activos por token sobre 30B totales |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Target en NVFP4; adaptador en FP32; se menciona un adaptador derivado de rango 256 por SVD como configuración separada |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (PEFT LoRA); `adapter_model.safetensors`, `tree_head/model.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un híbrido de 52 capas que combina capas de espacio de estados Mamba-2, bloques de atención y bloques de mezcla de expertos, con aproximadamente 30B parámetros totales y 3B activos por token. El adaptador aplica LoRA a las proyecciones query, key, value y output de las seis capas de atención, y a las proyecciones de entrada y salida de las 23 capas Mamba: en total, 70 proyecciones. El rango es 512 con alpha 1.024, y el checkpoint publicado corresponde al paso 125.000 de entrenamiento.

NVIDIA entrenó el adaptador contra la dequantización BF16 del target NVFP4. Los ficheros públicos en FP32 contienen los dos factores LoRA de cada proyección; un runtime de dos pasadas puede aplicarlos durante el borrador o fusionarlos en un conjunto de pesos de borrador, mientras que el verificador debe conservar las proyecciones originales del target. El cabezal LiteTree (4.505.176 parámetros aprendidos, 19 tensores) usa los estados ocultos del borrador y los embeddings del target para clasificar continuaciones candidatas en siete posiciones de borrador, con hasta 20 candidatos por posición. La configuración de servicio usa siete posiciones de borrador y 20 candidatos por posición.

## Capacidades

- Generación de texto verificada: la interfaz evaluada acepta texto tokenizado y devuelve texto verificado por el target.
- Decodificación especulativa autocontenida: borrador y verificación con el mismo modelo congelado, preservando la distribución de muestreo autorregresiva del target con la regla de aceptación y los ajustes de decodificación correspondientes.
- Seguimiento de instrucciones, razonamiento, código, resumen y respuesta a preguntas, heredados del modelo base Nemotron.
- Puntuación de continuaciones mediante el cabezal LiteTree, que permite proponer alternativas cuando una rama anterior falla.
- Compatibilidad con plantilla de prompt, tokenizador y condiciones de parada del target.
- No se documentan en la información disponible capacidades de visión, audio ni tool calling específicas del adaptador.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar el par adaptador más target en un runtime de dos pasadas para acelerar la generación en lotes pequeños, que es el escenario declarado por NVIDIA.
- Investigación en decodificación especulativa: usar el checkpoint y el cabezal LiteTree como referencia reproducible para estudiar reglas de aceptación y árboles de candidatos.
- Generación de código asistida: aprovechar las capacidades del modelo base en código con la verificación causal del target para reducir tokens inválidos en pipelines de desarrollo.
- Resumen y respuesta a preguntas sobre documentos: el modelo base cubre estas tareas y el esquema de verificación mantiene la fidelidad al muestreo del target.
- Evaluación comparativa de runtimes: medir tasas de aceptación y rondas de borrador en distintos motores (el ejemplo publicado usa vLLM de investigación sobre una GB200).
- Ajuste fino de políticas de decodificación: variar temperatura, top-k y top-p y observar el impacto en la aceptación, como en la validación publicada con temperatura 1, top-k 20 y top-p 0,95.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación de un único prompt en una GB200: una continuación de 28 tokens con decodificación greedy usó cuatro rondas de borrador y aceptó 24 de 28 tokens propuestos; con temperatura 1, top-k 20, top-p 0,95 y semilla 1246 usó seis rondas y aceptó 21 de 42 propuestas. Son resultados de un solo prompt y no deben generalizarse.

## Requisitos de hardware

- El adaptador y el cabezal suman unos 1,2 GB en FP32, pero requieren el target NVFP4 de aproximadamente 30B parámetros para funcionar.
- La validación publicada se realizó en una NVIDIA GB200 con un runtime vLLM de investigación.
- VRAM estimada para el target en NVFP4: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; la única referencia explícita es GB200.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: runtime vLLM de investigación con soporte de dos pasadas; otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles más allá del recuento de rondas y aceptación del ejemplo publicado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores de decodificación especulativa ni con modelos de tamaño equivalente.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el target NVFP4 compatible y su tokenizador no puede ejecutarse.
- Los resultados de rendimiento publicados corresponden a un único prompt y a un runtime de investigación; no hay evidencia de generalización.
- El adaptador se entrenó contra la dequantización BF16 del target NVFP4; usar otras variantes o cuantizaciones puede invalidar el comportamiento esperado.
- El verificador debe conservar las proyecciones originales del target; fusionar el LoRA en el verificador rompería el esquema.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible, aunque el esquema de verificación preserva la distribución del target, no la veracidad factual.
- Licencia openmdw-1.1: deben revisarse sus términos antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopción muy temprana.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-SoloSpec
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Paper: https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- GitHub: https://github.com/NVlabs/SoloSpec
- Página del proyecto: https://nvlabs.github.io/SoloSpec/
- Licencia: https://openmdw.ai/license/1-1/
- Instrucciones de uso: USAGE.md (en el repositorio)
- Manifiesto de release: manifest.json (en el repositorio)
