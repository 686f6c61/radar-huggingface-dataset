# Plateule/harrier-270m-MLC

## Resumen

Harrier 270M para WebLLM es una conversión no oficial del modelo de embeddings de texto `microsoft/harrier-oss-v1-270m` de Microsoft, cuantizado a 4 bits y compilado con MLC-LLM para ejecutarse en el navegador mediante WebGPU a través de WebLLM. El objetivo es llevar un modelo de feature extraction de 270 millones de parámetros a entornos cliente sin servidor, aprovechando la aceleración gráfica del navegador.

El repositorio incluye dos variantes de cuantización: `q4f16_1` para GPU con soporte de `shader-f16` y `q4f32_1` para GPU sin esa capacidad, junto con las bibliotecas WebGPU compiladas en formato `.wasm`. Está pensado para WebLLM 0.2.89, con textos de hasta 256 tokens y lotes de 16.

La relevancia de esta conversión radica en que permite calcular embeddings semánticos localmente en el navegador, sin enviar datos a un servidor, lo que resulta útil para aplicaciones de búsqueda semántica, recuperación y clasificación en cliente. El autor advierte que la conversión no está hecha ni respaldada por Microsoft.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de embeddings de texto) |
| Parámetros totales | 270M (según el nombre del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (máximo de texto en la conversión WebLLM) |
| Tipos de cuantización | 4 bits (`q4f16_1` y `q4f32_1`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLC-LLM compilado para WebGPU (bibliotecas `.wasm` y pesos cuantizados) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `microsoft/harrier-oss-v1-270m` en la información proporcionada. Se trata de un modelo de embeddings de texto (pipeline `feature-extraction`) con 270 millones de parámetros según la nomenclatura del identificador.

La conversión realizada por el autor aplica cuantización a 4 bits y compilación con MLC-LLM para WebGPU. Según la model card, en 200 textos cortos los vectores de la variante `q4f16_1` alcanzaron una similitud coseno media de 0,999 con los pesos originales redondeados a 4 bits de la misma forma, y de aproximadamente 0,97 con el modelo sin comprimir. La evaluación se limitó a textos cortos. No se detallan datos de entrenamiento, composición del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación semántica y similitud.
- Ejecución en navegador mediante WebGPU a través de WebLLM.
- Procesamiento por lotes de hasta 16 textos.
- Textos de hasta 256 tokens por entrada.
- Requiere que el usuario añada manualmente los tokens `<bos>` y `<eos>`, ya que WebLLM no los inserta.
- Soporte de dos variantes según la capacidad de la GPU (`shader-f16` presente o ausente).
- No se han documentado capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica en cliente: el modelo puede indexar y consultar documentos directamente en el navegador, evitando el envío de datos a un servidor y reduciendo la latencia de red.
- Clasificación de texto en aplicaciones web: los embeddings permiten agrupar o etiquetar contenidos sin infraestructura backend, gracias a la ejecución local con WebGPU.
- Sistemas de recomendación ligeros: la similitud coseno entre embeddings de ítems y consultas permite ordenar resultados en tiempo real dentro de la propia página.
- Detección de duplicados y similitud entre documentos: el procesamiento por lotes de 16 textos facilita comparar conjuntos pequeños de documentos directamente en el cliente.
- Filtrado de contenido y moderación previa: los embeddings pueden alimentar un clasificador local que marque textos potencialmente relevantes antes de enviarlos al servidor.
- Recuperación aumentada en aplicaciones offline-first: integrado en una PWA, el modelo permite mantener un índice vectorial local que funciona sin conexión una vez descargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada por el autor es la similitud coseno entre los vectores de la variante `q4f16_1` y el modelo original: 0,999 frente a los pesos redondeados a 4 bits y aproximadamente 0,97 frente al modelo sin comprimir, medida sobre 200 textos cortos.

## Requisitos de hardware

- Ejecución en navegador con WebGPU; requiere un navegador compatible (Chrome, Edge u otros con soporte WebGPU).
- Variante `q4f16_1`: GPU con soporte de `shader-f16`.
- Variante `q4f32_1`: GPU sin soporte de `shader-f16`.
- Tamaño del repositorio: 0,3 GB, que incluye pesos cuantizados y bibliotecas `.wasm`.
- No se especifican GPU concretas (A100, H100, RTX 4090, etc.) ni estimaciones de VRAM para inferencia.
- Despliegue mediante WebLLM 0.2.89 con `CreateMLCEngine` y `ModelType.embedding`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Microsoft.
- Evaluación limitada a 200 textos cortos; el comportamiento con textos largos o dominios específicos no está verificado.
- Límite de 256 tokens por texto y lotes de 16, lo que restringe el tamaño de las entradas.
- El usuario debe añadir manualmente los tokens `<bos>` y `<eos>`; omitirlos puede degradar la calidad de los embeddings.
- Idiomas soportados no disponibles.
- Dependencia de WebGPU y de la versión 0.2.89 de WebLLM; cambios de versión pueden romper la compatibilidad.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero sujeta a las condiciones del modelo base.
- Riesgo de sesgos y alucinaciones del modelo base no evaluado en esta conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Plateule/harrier-270m-MLC
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- WebLLM: https://github.com/mlc-ai/web-llm
