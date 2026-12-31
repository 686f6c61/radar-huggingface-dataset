# nonameplease/UADFuse

## Resumen

UADFuse (Uncertainty-Aware Distillation Learning of Generative Priors for Robust Multi-Modal Image Fusion) es un modelo de fusión de imágenes visibles e infrarrojas desarrollado por Yiming Sun, Shengmin Song y Xin Li, presentado en AAAI 2027. El modelo recibe un par de imágenes alineadas —una RGB visible y una escala de grises infrarroja del mismo tamano— y las restaura y fusiona en una única imagen RGB.

Técnicamente, UADFuse es un sistema de destilación de conocimiento con dos componentes: un estudiante de 36,88 millones de parámetros con arquitectura Restormer de doble codificador (141 MiB, `student.pth`), que es el checkpoint para inferencia, y un profesor de difusión de 7,29 GiB (`teacher.pt`) que genera imágenes candidatas y supervisión durante el entrenamiento. La innovación principal es un mecanismo de incertidumbre: donde las múltiples muestras del profesor coinciden, el estudiante aprende más del profesor; donde discrepan, el estudiante se apoya más en el par de entrada original.

Es relevante para tareas de visión por computador que requieren combinar información térmica y visual (vigilancia, conducción nocturna, inspección), con la ventaja de que la inferencia puede ejecutarse en CPU con el estudiante, mientras que el profesor solo es necesario para generar supervisión o reproducir el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Estudiante: Restormer de doble codificador; profesor: modelo de difusión |
| Parámetros totales | Estudiante: 36,88 millones; profesor: no disponible (checkpoint de 7,29 GiB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de imagen; la interfaz de código está en inglés) |
| Licencia | Obra original MIT; profesor con componentes de terceros (Qwen Apache 2.0, UniPic MIT, Stability AI Community License) |
| Formato de pesos | PyTorch (.pth para el estudiante, .pt para el profesor) |

## Arquitectura y entrenamiento

El estudiante es un Restormer de doble codificador con 36,88 millones de parámetros que toma un par visible/infrarrojo alineado y produce una imagen fusionada RGB. El profesor es un modelo de difusión que, en cada paso de entrenamiento, genera varias imágenes candidatas (el ejemplo de inferencia usa `--seeds 4 --steps 4`). A partir de la dispersión entre candidatas se estima la incertidumbre del profesor y se pondera la destilación: alta coincidencia implica mayor peso del profesor, baja coincidencia implica mayor peso del par de entrada.

El profesor se apoya en componentes de terceros: Qwen3.5-0.8B (Apache 2.0) y UniPic2-SD3.5M-Kontext-2B (MIT), además de la Stability AI Community License. El checkpoint del profesor contiene únicamente tensores de inferencia. No se proporcionan en la información disponible detalles sobre el volumen de tokens/imágenes de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO (no aplica a un modelo de imagen).

## Capacidades

- Fusión visible-infrarrojo: combina una imagen RGB y una infrarroja alineadas en una única imagen RGB.
- Restauración de imágenes: el pipeline está etiquetado como `image-to-image` y la destilación se plantea como restauración más fusión.
- Generación de supervisión mediante el profesor de difusión con múltiples semillas.
- Destilación con conciencia de incertidumbre mediante ponderación dinámica profesor/entrada.
- Inferencia en CPU (`--device cpu`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio, ni modo de pensamiento.

## Casos de uso

- Vigilancia y seguridad: fusionar cámaras térmicas y RGB para detectar personas y objetos con iluminación deficiente, aprovechando que el estudiante ejecuta inferencia en CPU para despliegues en dispositivos sin GPU.
- Conducción nocturna o asistencia a la conducción: generar una imagen fusionada que resalta obstáculos térmicos sobre la escena visible, útil para modelos de percepción posteriores.
- Inspección industrial: combinar cámaras visibles e infrarrojas para detectar anomalías térmicas superpuestas sobre la imagen real, usando el estudiante de 141 MiB como etapa de preprocesado.
- Restauración de imágenes degradadas en pares multimodal: el pipeline de restauración permite limpiar artefactos de la entrada infrarroja o visible antes de la fusión, escenario común en datasets de baja calidad.
- Generación de datasets aumentados: usar el profesor de difusión (`--seeds 4 --steps 4`) para producir varias fusiones candidatas por par y filtrar o aumentar datos de entrenamiento de otros modelos.
- Investigación en destilación sensible a incertidumbre: reutilizar el esquema de ponderación profesor/entrada como referencia para entrenar estudiantes en otras tareas de fusión multimodal.
- Preprocesado para pipelines de visión en robótica: fusionar pares visibles/infrarrojos a bordo con latencia reducida gracias a que la inferencia del estudiante no requiere GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Estudiante: checkpoint de 141 MiB con 36,88 millones de parámetros; cabe en cualquier GPU consumer (RTX 3060/4070/4090) y funciona en CPU con `--device cpu`.
- Profesor: 7,29 GiB de pesos más los modelos Qwen3.5-0.8B y UniPic2-SD3.5M-Kontext-2B; requiere GPU con VRAM suficiente, aunque no se especifica la VRAM mínima (no disponible).
- Opciones de despliegue: inferencia vía el paquete `uadfuse` (comandos `uadfuse.student.infer` y `uadfuse.teacher.infer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UADFuse (estudiante) | 36,88 M | No aplica | No disponible | MIT (+ componentes de terceros en el profesor) | Hugging Face, repo GitHub |
| Alternativas de fusión visible-infrarrojo | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que la desalineación entre imágenes puede producir dobles bordes en la salida.
- Los detalles generados pueden diferir de la escena original (riesgo de información inventada en la fusión).
- El artículo y la galería usan checkpoints experimentales, por lo que los resultados con estos pesos pueden variar.
- El profesor incorpora componentes de terceros con licencias distintas: Qwen Apache 2.0, UniPic MIT y Stability AI Community License; es necesario revisar NOTICE.txt y las licencias antes de usar o redistribuir.
- No se documentan sesgos conocidos, rendimiento por idioma (no aplica), ni datos de benchmarks que permitan una comparación objetiva.
- Modelo de cero descargas y cero likes en el momento de la consulta, lo que implica poca validación comunitaria.
- No se especifica cuantización ni requisitos exactos de VRAM para el profesor.

## Enlaces

- Hugging Face: https://huggingface.co/nonameplease/UADFuse
- Repositorio GitHub: https://github.com/ggamaz/UADFuse
- Paper: https://github.com/ggamaz/UADFuse/blob/main/docs/assets/UADFuse.pdf
- README en chino: https://github.com/ggamaz/UADFuse/blob/main/docs/README_zh.md
- Checksums: https://huggingface.co/nonameplease/UADFuse/blob/main/SHA256SUMS
- Guía de entrenamiento: https://github.com/ggamaz/UADFuse/blob/main/docs/training.md
- Licencia MIT: https://huggingface.co/nonameplease/UADFuse/blob/main/LICENSE
- Stability AI Community License: https://huggingface.co/nonameplease/UADFuse/blob/main/LICENSES/Stability-AI-Community.txt
- Licencia Qwen Apache 2.0: https://huggingface.co/nonameplease/UADFuse/blob/main/LICENSES/Qwen-Apache-2.0.txt
- Licencia UniPic MIT: https://huggingface.co/nonameplease/UADFuse/blob/main/LICENSES/UniPic-MIT.txt
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- UniPic2-SD3.5M-Kontext-2B: https://huggingface.co/Skywork/UniPic2-SD3.5M-Kontext-2B
