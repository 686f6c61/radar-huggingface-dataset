# scomb2/colipri-onnx

## Resumen

COLIPRI Lite es una conversión a INT8 de solo pesos del codificador visual de tomografía computarizada (TC) de tórax del modelo Microsoft COLIPRI, empaquetada en formato ONNX para su ejecución local en el navegador dentro de la demo de investigación no clínica RadarCT. El modelo original COLIPRI, presentado en el paper "Comprehensive language-image pre-training for 3D medical image understanding" (ECCV 2026), es un modelo de preentrenamiento imagen-lenguaje para comprensión de imágenes médicas 3D. Esta conversión concreta no incluye el codificador de texto ni el tokenizador: únicamente el grafo de visión, junto con embeddings de prompt fijos precalculados.

El paquete está pensado para un caso de uso muy acotado: calcular puntuaciones de similitud entre un volumen de TC y 18 hallazgos radiológicos predefinidos (protocolo `ct-rate-short-v1`), todo localmente en el navegador sin subir escaneos a ningún servidor. El autor declara explícitamente que es una demo de investigación, no una herramienta clínica, y que las puntuaciones no son probabilidades clínicas ni diagnósticos.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de despliegue (inferencia INT8 en navegador) más que de un modelo entrenado de novo, con licencia MIT heredada del modelo base y un tamaño de repositorio de 0,2 GB. No hay datos publicados de benchmarks, idiomas soportados ni parámetros totales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual (vision encoder) de COLIPRI, grafo ONNX con atención query-tiled; modelo base de preentrenamiento imagen-lenguaje 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa volúmenes de TC 3D, no secuencias de texto) |
| Tipos de cuantizacion | INT8 de solo pesos con bloques de 128 (`MatMulNBits`, `int8-weight-only-nbits8-b128`), activaciones en FP32 |
| Idiomas soportados | no disponible (el bundle no incluye codificador de texto ni tokenizador) |
| Licencia | MIT (heredada del modelo base `microsoft/colipri`) |
| Formato de pesos | ONNX (`vision.onnx`), más `manifest.json`, `findings.json` y `prompts.f32` |

## Arquitectura y entrenamiento

El modelo base COLIPRI es un modelo de preentrenamiento imagen-lenguaje para comprensión de imágenes médicas 3D, descrito en el paper de Wald, Hamamci, Gao et al. (ECCV 2026). El bundle aquí publicado contiene únicamente el codificador visual convertido a ONNX, con atención query-tiled exacta, cuantizado a INT8 de solo pesos mediante `MatMulNBits` con bloques de 128 y activaciones FP32. No se incluyen los pesos FP32 originales, el tokenizador ni el codificador de texto.

Los embeddings de prompt fijos (18 pares positivo/negativo) se generaron con el codificador de texto y tokenizador pineados `microsoft/BiomedVLP-CXR-BERT-specialized` (revisión `5157bdba1437a3aed316dacb1a5b68edf96b9902`). Las etiquetas de hallazgos y el protocolo `ct-rate-short-v1` siguen las columnas de etiquetas multi-anomalía del dataset CT-RATE (CC BY-NC-SA 4.0), en su orden original; solo se usan nombres y orden de etiquetas, sin escaneos ni valores del dataset. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Extracción de características visuales de volúmenes de TC de tórax en 3D mediante el codificador visual de COLIPRI.
- Cálculo de puntuaciones de similitud imagen-texto contra 18 descriptores de hallazgos radiológicos predefinidos (pares de prompt positivo/negativo fijos).
- Inferencia local en navegador: el bundle está empaquetado para ejecutarse en el navegador del usuario, sin subir escaneos a servidores.
- Ejecución en INT8 de solo pesos con activaciones FP32, orientada a reducir el uso de memoria frente al modelo FP32 de referencia.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente, visión general ni audio.
- No incluye capacidades multilingües: el codificador de texto y el tokenizador no forman parte del bundle.

## Casos de uso

- Demo de investigación en navegador: ejecutar el grafo ONNX localmente para obtener puntuaciones de similitud entre un volumen de TC y los 18 hallazgos del protocolo `ct-rate-short-v1`, sin transmitir datos del paciente.
- Prototipado de interfaces radiológicas: integrar el modelo en una aplicación web de investigación para explorar la respuesta del codificador visual ante distintos volúmenes de TC.
- Evaluación de cuantización INT8 en dominios médicos: comparar el comportamiento del grafo INT8 frente al FP32 de referencia usando tensores de ingeniería guardados, como hizo el autor.
- Reproducibilidad de pipelines imagen-lenguaje: reutilizar los embeddings de prompt fijos y el manifiesto pineado para replicar exactamente las puntuaciones de la demo RadarCT.
- Investigación educativa sobre preentrenamiento imagen-lenguaje 3D: estudiar cómo un codificador visual tipo CLIP adaptado a volúmenes médicos responde a descriptores textuales fijos.
- Despliegue de bajo consumo en entornos sin GPU: el formato ONNX con pesos INT8 permite ejecutar el codificador en hardware modesto dentro del navegador, aunque el autor no reclama paridad numérica en dispositivos físicos de baja memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que la paridad numérica con la referencia FP32 se midió sobre tensores de ingeniería guardados, sin reclamar cualificación en dispositivos físicos de baja memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y los pesos son INT8 con activaciones FP32, por lo que el pico de memoria dependerá del tamaño del volumen de TC de entrada y del grafo ONNX.
- GPU recomendadas: no disponible; el bundle está orientado a ejecución en navegador (ONNX Runtime Web u equivalente), no a GPUs de centro de datos.
- ¿Cabe en GPU de consumo? No hay datos publicados; el diseño apunta a ejecución local en el navegador del usuario, lo que sugiere requisitos modestos, pero el autor no aporta cifras.
- Opciones de despliegue: ONNX Runtime (incluida la variante web), dado el formato `vision.onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scomb2/colipri-onnx | no disponible | no aplica | ONNX INT8 | MIT | Hugging Face |
| microsoft/colipri (base) | no disponible | no aplica | no disponible | MIT (uso solo investigación según su model card) | Hugging Face |
| microsoft/BiomedVLP-CXR-BERT-specialized | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es una herramienta clínica y las puntuaciones no son probabilidades clínicas ni diagnósticos.
- La paridad numérica con FP32 se midió solo sobre tensores de ingeniería guardados; no hay cualificación en dispositivos físicos de baja memoria.
- El bundle no incluye los pesos FP32 originales, el tokenizador ni el codificador de texto, por lo que no puede usarse para inferencia texto-imagen completa sin esos componentes.
- Solo cubre 18 hallazgos predefinidos del protocolo `ct-rate-short-v1`; no es un modelo general de visión médica.
- Riesgo de sesgo y alucinación: no evaluado en la información disponible; al tratarse de un codificador de similitud, el riesgo se manifiesta como puntuaciones engañosas más que como texto generado.
- Las etiquetas derivan de CT-RATE (CC BY-NC-SA 4.0); solo se usan nombres y orden, pero conviene revisar las condiciones de esa licencia si se redistribuyen derivados.
- La licencia MIT se hereda del modelo base, cuya model card restringe el uso a investigación y declara que no está pensado para práctica clínica; esa restricción debe respetarse en producción.
- No hay información sobre idiomas soportados ni sobre el rendimiento en poblaciones o equipos de TC distintos de los del dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/scomb2/colipri-onnx
- Modelo base: https://huggingface.co/microsoft/colipri
- Codificador de texto y tokenizador: https://huggingface.co/microsoft/BiomedVLP-CXR-BERT-specialized
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
- Paper: https://doi.org/10.1007/978-3-032-37624-4_24
- Demo RadarCT: https://radarct.org/chest/
