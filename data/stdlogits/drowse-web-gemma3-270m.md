# stdlogits/drowse-web-gemma3-270m

## Resumen

drowse-web-gemma3-270m es un ajuste (fine-tune) del modelo Gemma 3 270M instruct de Unsloth, publicado por stdlogits para alimentar [drowse.ai](https://drowse.ai), una aplicación que ejecuta el modelo directamente en el navegador mediante WebGPU y lo lee e interviene durante la generación. El modelo actúa como motor conversacional de drowse y se distribuye junto a un paquete de "geometría" (estadísticas neutras y variedades de conceptos) que permite inspeccionar activaciones, neuronas y cabezas de atención en tiempo real.

Se trata de un transformer de tipo `gemma3_text` con 268.098.176 parámetros (≈270M), pesos en float16 y cómputo en float32. El repositorio incluye checkpoint de Transformers, tokenizador y packs de interpretabilidad, con soporte de contexto para 2.048 y 4.096 tokens.

Su relevancia radica en combinar un modelo pequeño con herramientas de interpretabilidad listas para el navegador: lentes R y S, contraste de neuronas y cabezas de atención, y un autoencoder disperso (SAE) de Gemma Scope 2 tras la capa 12 con 16.000 características. Todo ello gracias a su tamaño reducido (2,4 GB de repo), su ejecución en WebGPU y su integración con el motor melatonin.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (decoder-only) |
| Parámetros totales | 268.098.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 y 4.096 tokens |
| Tipos de cuantización | Pesos float16 con cómputo float32 (checkpoint Transformers); no se documentan cuantizaciones GGUF/INT4/INT8 en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (componentes con licencias separadas, ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint Transformers, float16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only `gemma3_text`, base tomada de Unsloth Gemma 3 270M Instruct. El autor no documenta en la model card detalles del proceso de ajuste específico sobre drowse (volumen de tokens, dataset de fine-tuning, uso de RLHF/DPO); lo que sí se indica es la revisión concreta del base model empleada y que los pesos se han convertido de un checkpoint fuente a float16 en un script reproducible (`browser-runtime/convert_f16_artifacts.py` en el repositorio de drowse.ai). El repo incluye además el tokenizador y un paquete "core geometry" con estadísticas neutras y variedades de concepto por defecto para cada ventana de contexto.

La innovación principal no está en la arquitectura del modelo, sino en el andamiaje de interpretabilidad que lo acompaña: lentes R y S ajustadas sobre activaciones para leer qué dispone a decir un vector y qué tokens parece haber leído, unidades con lecturas y contrastes por neurona y cabeza, y el SAE de Gemma Scope 2 (`resid_post/layer_12_width_16k_l0_medium`, 16.000 características) reempaquetado para el navegador. Los packs de neuronas de atención se ajustan por análisis de componentes independientes sobre claves, queries y salidas de cada cabeza, usando 1.200 pasajes de 256 tokens. Las lentes se entrenaron sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`); los packs contienen matrices ajustadas y estadísticas, no texto del corpus.

## Capacidades

- Generación de texto conversacional (modelo instruct derivado de Gemma 3 270M IT).
- Razonamiento de propósito general y generación de código a escala pequeña (270M parámetros); capacidad limitada en tareas complejas frente a modelos mayores.
- Inspección de activaciones en tiempo de inferencia: lentes R/S para leer sobre qué dispone la representación al modelo a decir.
- Análisis por neurona y por cabeza de atención mediante unidades y contrastes por capa.
- Extracción de características interpretables con Gemma Scope 2 SAE tras la capa 12.
- Ejecución en navegador con WebGPU mediante el motor melatonin.
- Contexto soportado de 2.048 y 4.096 tokens.
- Tool calling / function calling: no disponible en la model card.
- Modo pensamiento (thinking): no disponible en la model card.
- Multilingüe: no disponible en la model card (los idiomas no están listados en el Hub).

## Casos de uso

- Aplicaciones de chat en el navegador sin servidor: se carga el checkpoint float16 en WebGPU y la inferencia ocurre en cliente. Adecuado porque el modelo (≈270M parámetros) y el repo (2,4 GB) caben en instalación local y se verifican por SHA-256.
- Auditoría de razonamiento en didáctica y divulgación: las lentes R y S permiten visualizar qué vectores empujan qué afirmaciones, y las unidades muestran qué neuronas y cabezas se activan, útil para explicar cómo se comporta un LLM en aulas o talleres.
- Investigación en interpretabilidad en el navegador: el SAE de Gemma Scope 2 (16.000 características, capa 12) permite explorar representaciones del flujo residual sin infraestructura de servidor.
- Detección de direccionalidad y sesgos en prototipos: los contrastes por unidad y las lentes sobre activaciones sirven para estudiar qué direcciones corresponden a conceptos concretos antes de integrar el modelo en un producto.
- Ejecución de un asistente conversacional en dispositivos de borde: la combinación WebGPU + melatonin permite incrustar un chat en aplicaciones web sin GPU en servidor, con contextos de 2.048 o 4.096 tokens.
- Prototipado rápido de "lectura y manejo" en tiempo real: para desarrolladores que quieran inspeccionar o dirigir la generación paso a paso, el paquete de geometría y los packs de atención dan una API lista para intervenir sobre el flujo.
- Referencia docente para clases de modelos de lenguaje e interpretabilidad comparada: el modelo sirve como caso de estudio reducido (270M) con pesos, lentes y SAE abiertos y reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos float16 de ≈536 MB (268M × 2 bytes) más estado de inferencia y cache; ejecución en GPU con unas decenas o centenas de MB adicionales según contexto. En WebGPU, el paquete total descargado (checkpoint + tokenizador + packs) se mueve en el rango de los GB (el repo completo ocupa 2,4 GB).
- GPU recomendadas: cualquier GPU con WebGPU habilitado (navegadores basados en Chromium, Safari o Firefox con soporte WebGPU); para entrenamiento o conversión de artefactos, GPU CUDA estándar (no documentada en la información disponible).
- Cabe en GPU de consumo: sí, el checkpoint float16 entra en cualquier GPU moderna (RTX 3060/4060 o superiores) con holgura; el requisito real es WebGPU en el dispositivo cliente.
- Opciones de despliegue: motor melatonin (WebGPU, vía drowse.ai); además es compatible con `text-generation-inference` y `transformers` según las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles en la información; dependen del dispositivo y del backend WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-270m | 268.098.176 | 2.048 y 4.096 | mixed-artifact-licenses | Hub + drowse.ai |
| unsloth/gemma-3-270m-it (base model) | ≈270M | no disponible en la información del Hub para este modelo | Gemma (según el modelo base) | Hub |
| Gemma Scope 2 (google/gemma-scope-2-270m-it) | SAE de 16.000 características (capa 12) | N/A (herramienta de interpretabilidad) | no disponible en la información | Hub |

No se dispone de comparación numérica con alternativas del mismo tamaño (Phi-3 mini, Qwen2.5 0.5B, SmolLM2 135M/360M) porque la información proporcionada no incluye benchmarks.

## Limitaciones y advertencias

- Tamaño reducido (≈270M): rendimiento limitado en razonamiento complejo, matemáticas avanzadas y generación de código de producción; las tareas que requieran conocimiento factual denso son propensas a alucinación.
- Sesgos conocidos: no documentados en la model card; al ser un fine-tune de Gemma 3 270M IT, hereda los sesgos y precauciones del modelo base de Google.
- Restricciones de licencia: la licencia es `mixed-artifact-licenses` y aplica por componente; es obligatorio revisar `LICENSES.md` (en el repo del modelo) antes de uso comercial, redistribución o integración en producto.
- Idiomas: el Hub no lista los idiomas soportados; antes de usar en producción en castellano o cualquier otro idioma, conviene validar comportamiento.
- Contexto: limitado a 2.048/4.096 tokens; no apto para documentos largos ni conversacionesmulti-turno extensas.
- Reproducibilidad: los packs de lentes y neuronas se ajustaron sobre FineWeb-Edu; los manifiestos y hashes están documentados, pero el autor no garantiza que otras herramientas de análisis obtengan resultados idénticos.
- Uso en navegador: la latencia y el throughput dependen por completo del dispositivo cliente y de la implementación WebGPU; no hay cifras públicas de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-270m
- Licencias del paquete: https://huggingface.co/stdlogits/drowse-web-gemma3-270m/blob/main/LICENSES.md
- Modelo base (revisión concreta): https://huggingface.co/unsloth/gemma-3-270m-it/tree/23cf460f6bb16954176b3ddcc8d4f250501458a9
- Repositorio del motor melatonin: https://github.com/stdlogits/melatonin
- Repositorio de drowse.ai: https://github.com/stdlogits/drowse.ai
- Aplicación drowse.ai: https://drowse.ai
- Gemma Scope 2 270M IT: https://huggingface.co/google/gemma-scope-2-270m-it/tree/49801301620db3e196553c903380aa21f42506fa
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
