# stdlogits/rs-lenses-gemma-4

## Resumen

R-lens y S-lens para Gemma 4 12B es un conjunto de lentes lineales de interpretabilidad publicadas por stdlogits para el modelo Gemma 4 12B de Google, tanto en su variante base como en la instruida. El repositorio contiene matrices que transforman un vector interno del modelo en un ranking sobre el vocabulario de tokens, lo que permite leer qué "dice" una activación intermedia sin necesidad de generar texto. Se distribuyen dos familias de lentes: la R-lens, que lee lo que un vector del flujo residual en la capa L hace decir al modelo tras las capas posteriores, y la S-lens, que lee qué entradas colocan un vector en la capa L a partir de los embeddings.

El modelo base es Gemma 4 12B, un transformer de 48 capas con anchura 3.840, atención con cabeceras clave-valor de 256 dimensiones y una capa global cada seis, además de módulos lineales que aceptan imágenes y sonido. Las lentes se ajustaron con un único estimador sobre 1.000 documentos web, y también sobre imágenes de validación de COCO 2014 y clips de ESC-50 para las modalidades visual y auditiva.

La relevancia de este repositorio es práctica: ofrece un instrumento listo para usar en análisis de mecanismos internos (neuronas MLP, cabeceras de atención, direcciones de lectura y escritura) del modelo Gemma 4 12B, con archivos organizados por capa en fp32 y un formato compatible con el layout de workspace-lenses. No es un modelo generativo, sino un conjunto de artefactos de interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices lineales de interpretabilidad (R-lens y S-lens) ajustadas sobre un transformer Gemma 4 12B de 48 capas y anchura 3.840 |
| Parametros totales | No disponible (el repositorio contiene lentes, no pesos del modelo; tamaño del repo: 26,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los archivos se distribuyen en fp32) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Archivos `.pt` (PyTorch) con diccionarios de matrices fp32 por capa; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Las lentes son transformaciones lineales ajustadas con un único estimador sobre el mismo corpus de 1.000 documentos web. La R-lens mapea la salida de la capa L al flujo residual que entra en el último bloque (la salida de la penúltima capa), con matrices de tamaño [d, d] donde d es la anchura del modelo; las matrices J[n−2] y J[n−1] son la identidad. La S-lens mapea los embeddings de tokens a la entrada del MLP de la capa L o a la salida de esa capa, según el archivo. Además se incluye un archivo `scale.pt` con la desviación típica por coordenada en la entrada de cada normalización, lo que refleja que las escalas por coordenada de Gemma 4 abarcan un rango de 80 a 1.600 veces, muy superior al de otros modelos como Qwen3-8B (3 a 6 veces).

El ajuste incorpora particularidades del modelo base: el softcap de logits `30 · tanh(x / 30)`, la entrada de los embeddings al residual multiplicada por √d, el token `<bos>` como sumidero de atención (las lentes se siembran desde la posición 16 para no verlo) y la estructura de capas con ventana deslizante y una capa global cada seis. Para las modalidades no textuales, Gemma 4 no tiene codificador de visión ni de audio: una imagen son 64 ranuras de parches de 48 × 48 píxeles y un sonido son 64 ranuras de 40 ms a 16 kHz, cada una entrando al residual mediante unas pocas normalizaciones y un mapa lineal; las lentes se ajustaron también sobre imágenes de COCO 2014 y clips de ESC-50, sembrándose en esas ranuras, con bases de dimensión k = 2048 para imagen y k = 640 para audio.

## Capacidades

- Lectura de la salida de una capa concreta: la R-lens (`lens.pt`) transforma un vector de la capa L en una distribución sobre tokens que refleja lo que el modelo diría tras aplicar las capas posteriores.
- Lectura de la entrada del MLP: la R-lens (`mid.pt`) lee la entrada del MLP de la capa L, incluyendo la entrada del MLP del último bloque que lee el logit lens.
- Lectura hacia atrás de los embeddings: la S-lens (`out.pt`) identifica qué tokens de entrada producen un vector en la salida de la capa L.
- Lectura hacia atrás de la entrada del MLP: la S-lens (`mid.pt`) identifica qué tokens de entrada producen un vector en la entrada del MLP de la capa L.
- Análisis de neuronas MLP y cabeceras de atención: el repositorio documenta qué archivo leer para cada componente (escritura de neurona, dirección de lectura, claves y valores de atención, consultas tardías y escritura de atención).
- Soporte de modalidad visual: lentes ajustadas sobre imágenes de COCO 2014, con lectura y siembra en las 64 ranuras de imagen.
- Soporte de modalidad auditiva: lentes ajustadas sobre clips de ESC-50, con lectura y siembra en las 64 ranuras de audio.
- Compatibilidad de formato: `lens.pt` sigue el layout de workspace-lenses con campos `J`, `n_prompts`, `source_layers`, `d_model` y `provenance`.

## Casos de uso

- Auditoría de mecanismos internos en investigación: un equipo de interpretabilidad puede usar la R-lens para inspeccionar qué tokens se activan en cada capa del flujo residual de Gemma 4 12B y comparar la evolución de la representación a lo largo de las 48 capas.
- Análisis de neuronas MLP: con `r-lens/lens.pt` y `s-lens/out.pt` se puede leer la escritura de una neurona concreta y su dirección de lectura, lo que permite identificar neuronas asociadas a conceptos específicos en el corpus de 1.000 documentos web.
- Estudio de cabeceras de atención: usando `s-lens/out.pt` sobre la salida de la capa L−1 se pueden analizar las claves y valores que lee una cabecera, y con `r-lens/lens.pt` las consultas tardías, útil para estudiar el comportamiento de las capas globales cada seis capas.
- Investigación multimodal: las lentes de imagen (COCO 2014) y audio (ESC-50) permiten estudiar cómo el modelo representa parches de 48 × 48 píxeles y ventanas de 40 ms, y qué ranuras activan qué conceptos en las modalidades no textuales.
- Validación de hipótesis sobre el softcap y las normalizaciones: el archivo `scale.pt` y la inclusión del softcap en las probabilidades de la R-lens permiten reproducir con precisión el efecto de la normalización final y del recorte de logits en experimentos controlados.
- Desarrollo de herramientas de interpretabilidad: al seguir el layout de workspace-lenses y documentar el campo `provenance` (corpus, reglas y diferencia split-half por capa), el repositorio sirve como base para construir pipelines de análisis reutilizables en otras familias de modelos (Qwen3, Qwen3.5, OLMo 3 7B, Pythia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente, ya que el repositorio contiene lentes y no pesos del modelo; los archivos de lentes ocupan 2,8 GB por archivo y 59 MB por capa para Gemma 4 12B.
- GPU recomendadas: no disponible para las lentes; para el modelo base Gemma 4 12B se requiere hardware capaz de alojar un transformer de 12B parámetros, no especificado en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: los archivos son `.pt` de PyTorch y se cargan con el código del repositorio GitHub de neuron-lens; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/rs-lenses-gemma-4 | Lentes de interpretabilidad para Gemma 4 12B | No aplica (lentes; repo de 26,7 GB) | No disponible | CC-BY-4.0 | Hugging Face |
| stdlogits/rs-lenses-qwen3 | Lentes de interpretabilidad para Qwen3 | No aplica | No disponible | No disponible | Hugging Face |
| stdlogits/rs-lenses-qwen3.5 | Lentes de interpretabilidad para Qwen3.5 | No aplica | No disponible | No disponible | Hugging Face |
| stdlogits/rs-lenses-olmo-3 | Lentes de interpretabilidad para OLMo 3 7B | No aplica | No disponible | No disponible | Hugging Face |
| stdlogits/rs-lenses-pythia | Lentes de interpretabilidad para Pythia | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo Gemma 4 12B, sino únicamente lentes lineales; no puede usarse para generar texto ni para inferencia directa.
- La model card advierte de que el repositorio está en proceso de publicación y que el texto describe la familia completa; algunos archivos podrían no estar disponibles todavía.
- Las lentes se ajustaron sobre un corpus concreto de 1.000 documentos web, por lo que su fiabilidad fuera de esa distribución no está garantizada.
- La diferencia split-half por capa es de 0,01 a 0,08 en la R-lens y de 0,01 a 0,11 en la S-lens, lo que indica una variabilidad no despreciable en algunas capas.
- Las escalas por coordenada de Gemma 4 abarcan de 80 a 1.600 veces, de modo que un covector alimentado a la R-lens sin normalizar se concentra en pocas coordenadas; es necesario aplicar la escala adecuada.
- Las lentes de imagen y audio se ajustaron sobre COCO 2014 y ESC-50 respectivamente, con bases de dimensión k = 2048 y k = 640; su validez fuera de esos conjuntos no está documentada.
- No se especifican sesgos conocidos, riesgos de alucinación ni restricciones de uso comercial más allá de la licencia CC-BY-4.0 del repositorio de lentes.
- La licencia CC-BY-4.0 se aplica a las lentes, no necesariamente al modelo base Gemma 4 12B, cuyos términos de uso no se detallan en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo base (sin instruir): https://huggingface.co/google/gemma-4-12B
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-gemma-4
- Código y métodos: https://github.com/stdlogits/neuron-lens
- Lentes para Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes para Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes para OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes para Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia workspace-lenses: https://huggingface.co/camilablank/workspace-lenses
- Paper citado en los tags: arXiv:2508.21258
