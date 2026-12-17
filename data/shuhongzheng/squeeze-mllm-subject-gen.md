# ShuhongZheng/squeeze-mllm-subject-gen

## Resumen

`squeeze-mllm-subject-gen` es un adaptador de doble LAP (double-LAP adapter) entrenado sobre el modelo multimodal de lenguaje `OpenGVLab/InternVL3-8B-hf` para la tarea de generación de imágenes guiada por sujeto (subject-driven generation). Forma parte del trabajo "Squeezing Capacity from Multimodal Large Language Models for Subject-driven Generation", cuyo objetivo es aprovechar la capacidad de representación de un MLLM de 8B parámetros como codificador de condición para un modelo de difusión generativo.

El adaptador se publica en formato `safetensors` y depende de tres modelos base: `black-forest-labs/FLUX.1-dev` (generador de imágenes), `OpenGVLab/InternVL3-8B-hf` (MLLM que aporta las representaciones del sujeto) y `openai/clip-vit-large-patch14` (codificador de texto). La relevancia actual reside en la línea de investigación que busca reutilizar MLLMs preentrenados como "backbones" de condición para difusión, en lugar de entrenar codificadores específicos desde cero.

El repositorio de Hugging Face no incluye model card detallada ni resultados de evaluación; el checkpoint principal se distribuye a través de GitHub Releases y el código asociado está en el repositorio `zsh2000/mllm_dit`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador double-LAP sobre MLLM InternVL3-8B como codificador de condición; pipeline con FLUX.1-dev como generador y CLIP ViT-L/14 como codificador de texto |
| Parametros totales | No disponible para el adaptador; el MLLM base InternVL3-8B tiene 8B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se acopla a `OpenGVLab/InternVL3-8B-hf`, un modelo multimodal de lenguaje de 8B parámetros, y transforma sus representaciones internas mediante un mecanismo denominado double-LAP para producir condiciones adecuadas para la generación de imágenes con `black-forest-labs/FLUX.1-dev`. El codificador de texto del pipeline es `openai/clip-vit-large-patch14`. La combinación de estos tres componentes sugiere un esquema en el que el MLLM procesa la imagen de referencia del sujeto y el prompt textual, y sus estados se proyectan hacia el espacio de condición del modelo de difusión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones concretas más allá del propio mecanismo double-LAP mencionado en la model card.

## Capacidades

- Generación de imágenes guiada por sujeto (subject-driven generation) a partir de una o varias imágenes de referencia.
- Codificación de condición multimodal mediante un MLLM de 8B parámetros (InternVL3-8B).
- Integración con el pipeline de difusión de FLUX.1-dev para la síntesis final de la imagen.
- Uso de CLIP ViT-L/14 para la parte textual de la condición.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- **Generación de producto personalizada**: el adaptador permite condicionar FLUX.1-dev con imágenes de un producto concreto (por ejemplo, una zapatilla o un bolso) para generar variaciones en distintos escenarios o fondos, manteniendo la identidad visual del sujeto.
- **Creación de avatares y retratos consistentes**: a partir de unas pocas fotos de una persona, el pipeline puede generar retratos en estilos o contextos nuevos, aprovechando la capacidad del MLLM para extraer rasgos identitarios.
- **Prototipado de assets para videojuegos o animación**: generación de variantes de un personaje manteniendo su apariencia entre escenas, útil en fases de preproducción.
- **Publicidad y marketing**: producción de imágenes de campaña con un modelo o mascota de marca recurrente, reduciendo la necesidad de sesiones fotográficas adicionales.
- **Investigación en generación condicionada**: el checkpoint sirve como punto de partida para experimentar con adaptadores double-LAP sobre MLLMs y comparar con codificadores específicos como IP-Adapter.
- **Generación de datasets sintéticos**: creación de imágenes etiquetadas de un sujeto concreto para aumentar datos de entrenamiento en tareas de visión por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Como referencia, el pipeline completo requiere cargar InternVL3-8B (aproximadamente 16 GB en fp16), FLUX.1-dev (aproximadamente 24 GB en fp16) y CLIP ViT-L/14 (aproximadamente 1,7 GB), por lo que se estima un requisito agregado superior a 40 GB en precisión completa.
- **GPU recomendadas**: A100 80 GB o H100 para ejecutar el pipeline completo sin cuantización; en configuraciones con cuantización o descarga secuencial de componentes podría reducirse el pico de memoria.
- **Consumer GPU**: no es viable en GPUs de consumo (RTX 4090 24 GB) sin cuantización agresiva y gestión explícita de memoria entre etapas del pipeline.
- **Opciones de despliegue**: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI. El código de referencia está en el repositorio `zsh2000/mllm_dit`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| squeeze-mllm-subject-gen | Adaptador sobre MLLM 8B | No disponible | Subject-driven generation con double-LAP sobre InternVL3-8B + FLUX.1-dev | No disponible | Hugging Face + GitHub Releases |
| IP-Adapter (variantes) | Adaptador ligero sobre modelos de difusión | No aplica | Subject-driven generation con adaptadores sobre SD/FLUX | Varía por variante | Hugging Face |
| Subject-Diffusion | No disponible | No disponible | Generación guiada por sujeto con codificadores dedicados | No disponible | Repositorios de investigación |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos.
- El riesgo de alucinación en la generación de imágenes (deriva de identidad del sujeto, artefactos) no está cuantificado.
- No se especifica la licencia del adaptador; debe verificarse antes de cualquier uso comercial, especialmente por la dependencia de FLUX.1-dev (licencia no comercial en su versión dev) y de InternVL3-8B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un estado experimental y sin validación comunitaria.
- No hay información sobre idiomas soportados ni sobre el comportamiento del adaptador con prompts en castellano.
- El checkpoint principal se distribuye fuera de Hugging Face (GitHub Releases), lo que añade una dependencia externa para la reproducibilidad.
- La fecha de creación del repositorio (2026-12-04) debe contrastarse con la disponibilidad real del checkpoint antes de su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ShuhongZheng/squeeze-mllm-subject-gen
- Checkpoint en GitHub Releases: https://github.com/zsh2000/squeeze-mllm-subject-gen/releases/tag/checkpoint-v1.0
- Código (README de la release): https://github.com/zsh2000/mllm_dit/blob/code-release-review/README.md
- Modelo base MLLM: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Modelo base de difusión: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Codificador de texto: https://huggingface.co/openai/clip-vit-large-patch14
