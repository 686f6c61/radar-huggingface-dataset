# ramithuh/dyna1-webgpu

## Resumen

Dyna-1 browser inference bundles es un conjunto de pesos derivados del modelo Dyna-1 de gelnesr, orientado a predecir la dinámica de proteínas a partir de secuencias y estructuras. El modelo base se apoya en ESM-3 small de EvolutionaryScale (un transformer de proteínas de 840 millones de parámetros aproximadamente) y se ha reempaquetado en un formato propio (`dyna1-safetensors-v1`) para ejecutarse en el navegador mediante WebGPU a través del runtime JavaScript `dyna1-webgpu`.

El repositorio incluye dos variantes de precisión (F16 con vectores F32 y clasificadores en F32, e INT8 simétrico por filas con escalas F32) más un codificador estructural opcional basado en un VQ-VAE de ESM-3 (`StructureTokenEncoder`, 36,9 M de parámetros) que permite condicionar la inferencia por estructura 3D. La salida es una probabilidad de intercambio por residuo (`sigmoid(logit - log(0.05/0.95))`) junto con logits del clasificador, no una tasa física calibrada.

Es relevante porque permite ejecutar inferencia de un modelo de proteínas de ~840 M de parámetros directamente en el navegador del cliente sin servidor, lo que abre la puerta a herramientas interactivas de análisis proteico. El modelo se distribuye bajo licencia MIT y el repositorio ocupa 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de proteínas (base: EvolutionaryScale ESM-3 small) con clasificador de intercambio; codificador estructural opcional VQ-VAE de 2 capas |
| Parametros totales | 840.417.793 (backbone + clasificador principal) + 36.939.648 (codificador estructural opcional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (matrices F16, vectores F32, dos primeros bloques del clasificador en F32); INT8 simétrico por filas con escalas F32; F32 |
| Idiomas soportados | No disponible (modelo de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `dyna1-safetensors-v1` (safetensors personalizado, ficheros de como máximo 25.000.000 bytes, con manifiesto y shards) |

## Arquitectura y entrenamiento

El backbone es ESM-3 small de EvolutionaryScale, un transformer de proteínas que opera sobre secuencias de aminoácidos. Sobre él se añade un clasificador que produce, por residuo, un logit de intercambio convertido a probabilidad mediante `sigmoid(logit - log(0.05/0.95))`. El modelo Dyna-1 original proviene de Wayment-Steele et al. (*Learning millisecond protein dynamics from what is missing in NMR spectra*, Nature, 2026) y se entrenó para predecir dinámica de proteínas a partir de lo que falta en espectros de RMN.

El bundle incluye además un `StructureTokenEncoder` opcional (VQ-VAE de ESM-3, transformer geométrico de 2 capas) que tokeniza coordenadas 3D en tokens discretos; según la model card, logra coincidencia exacta del 100 % en tokens discretos frente al BF16/FP32 original. Se añade un delta de embedding estructural `[4101, 1536]` en F32 (`struct_embed[t] - struct_embed[4096]`) para condicionar por estructura sin romper los shards existentes. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Predicción de probabilidad de intercambio por residuo en proteínas (salida tipo clasificador, no tasa física calibrada).
- Inferencia solo por secuencia.
- Inferencia por secuencia más estructura (`dyna1.py --pdb ... --use_pdb_seq`).
- Inferencia solo por estructura (`dyna1.py --pdb ...`).
- Codificación de estructura 3D en tokens discretos mediante VQ-VAE (coincidencia exacta del 100 % con el original BF16/FP32).
- Ejecución en navegador vía WebGPU con el runtime JavaScript `dyna1-webgpu`.
- Selección de precisión en tiempo de ejecución entre `int8`, `fp16` y `fp32` para backbone y clasificador.
- Carga perezosa del codificador estructural solo cuando se aportan coordenadas 3D o tokens de estructura.
- No es un modelo de lenguaje: no soporta tool calling, agentes, generación de texto ni capacidades multilingües.

## Casos de uso

- Herramienta web interactiva de análisis proteico: el usuario introduce una secuencia y obtiene un mapa de probabilidades de intercambio por residuo directamente en el navegador, sin enviar datos a un servidor, gracias al runtime WebGPU y a los shards INT8/F16.
- Predicción de dinámica a partir de estructura PDB: cargando el codificador estructural opcional de forma perezosa, se puede condicionar la predicción con coordenadas 3D de un fichero PDB para obtener el perfil de intercambio por residuo.
- Filtrado previo en pipelines de diseño de proteínas: usar la probabilidad por residuo como señal para descartar candidatos con regiones de intercambio anómalo antes de pasar a simulaciones de dinámica molecular más costosas.
- Análisis de regiones flexibles en proteínas de interés: identificar residuos con alta probabilidad de intercambio para priorizar mutaciones o experimentos de RMN.
- Integración en cuadernos o visores web: el runtime JavaScript permite incrustar la inferencia en visores de estructura (por ejemplo, visores 3D en el navegador) y resaltar residuos según su probabilidad de intercambio.
- Reproducción de resultados de Dyna-1 en entornos sin GPU dedicada: los shards INT8 (843 MB, 43 ficheros) permiten ejecutar el modelo en portátiles con WebGPU, útil para docencia o validación rápida.
- Comparación de secuencias variantes: ejecutar el modelo sobre variantes de una misma proteína para observar cómo cambia el perfil de intercambio por residuo y priorizar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia, los shards INT8 suman 843.626.504 bytes (~0,84 GB) y los F16 suman 1.744.615.172 bytes (~1,74 GB), más el codificador estructural opcional (~37 M de parámetros).
- GPU recomendadas: no disponible; el runtime está diseñado para WebGPU, por lo que se ejecuta en GPU integradas o dedicadas compatibles con WebGPU en el navegador.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño de los shards INT8 y F16; no se especifican modelos concretos.
- Opciones de despliegue: runtime JavaScript `dyna1-webgpu` sobre WebGPU en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dyna-1 browser inference bundles (este) | 840,4 M + 36,9 M opcional | No disponible | MIT | Hugging Face (ramithuh/dyna1-webgpu) |
| Dyna-1 (gelnesr/Dyna-1) | No disponible en la información | No disponible | No disponible | Hugging Face (gelnesr/Dyna-1) |
| ESM-3 small (EvolutionaryScale/esm3-sm-open-v1) | No disponible en la información | No disponible | No disponible | Hugging Face (EvolutionaryScale/esm3-sm-open-v1) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La salida es una probabilidad de intercambio por residuo (`sigmoid(logit - log(0.05/0.95))`), no una tasa física calibrada; no debe interpretarse como una medida experimental de dinámica.
- No es un checkpoint de Transformers: requiere el manifiesto y todos los shards del formato `dyna1-safetensors-v1` y el runtime `dyna1-webgpu`; no es directamente cargable con bibliotecas estándar.
- Los ficheros safetensors están limitados a 25.000.000 bytes cada uno, con matrices grandes divididas en entradas de manifiesto; la carga debe respetar el manifiesto.
- El codificador estructural es opcional y solo se descarga de forma perezosa cuando se aportan coordenadas 3D o tokens de estructura.
- Licencia MIT: permite uso comercial, pero se recomienda citar el artículo original (Wayment-Steele et al., Nature, 2026, doi:10.1038/s41586-026-10989-4).
- No hay información sobre sesgos, idiomas ni contexto; el modelo es específico de proteínas y no debe usarse para tareas de lenguaje natural.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- El rendimiento real depende del soporte WebGPU del navegador y de la GPU del cliente; no se han publicado cifras de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/ramithuh/dyna1-webgpu
- Repositorio Dyna-1: https://github.com/WaymentSteeleLab/Dyna-1
- Clasificador oficial Dyna-1: https://huggingface.co/gelnesr/Dyna-1
- ESM-3 small: https://huggingface.co/EvolutionaryScale/esm3-sm-open-v1
- Artículo: Wayment-Steele et al., *Learning millisecond protein dynamics from what is missing in NMR spectra*, Nature (2026), doi:10.1038/s41586-026-10989-4
