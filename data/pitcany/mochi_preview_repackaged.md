# pitcany/mochi_preview_repackaged

## Resumen

Mochi Preview (repackaged) es un reempaquetado de los pesos del modelo de generación de vídeo Mochi 1 Preview, desarrollado originalmente por Genmo. Este repositorio, publicado por el usuario pitcany, reorganiza los archivos del modelo en el formato de archivo único que espera ComfyUI, de modo que los usuarios puedan cargarlos directamente sin tener que convertir ni renombrar los checkpoints originales. No se trata de un modelo nuevo ni de un fine-tuning: es una redistribución de los pesos de `genmo/mochi-1-preview` con los nombres y la estructura de carpetas que requiere el nodo de ComfyUI.

El modelo subyacente es un modelo de difusión para texto-a-vídeo, no un modelo de lenguaje. Por tanto, no genera texto ni código, sino secuencias de vídeo a partir de una descripción textual. El repositorio incluye los pesos en bf16 y en fp8 escalado, el VAE específico del modelo y las dependencias del codificador de texto T5-XXL en fp16 y fp8, todo ello empaquetado para su uso directo en ComfyUI.

La relevancia de este repositorio es práctica: reduce la fricción de despliegue de Mochi 1 en flujos ComfyUI, un entorno muy extendido entre creadores e investigadores que trabajan con modelos generativos. Al estar bajo licencia Apache 2.0, los pesos pueden reutilizarse y redistribuirse, aunque conviene verificar las condiciones del repositorio original de Genmo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-vídeo (no es un LLM; arquitectura interna del modelo original no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (no aplica en el sentido de contexto textual de un LLM; el condicionamiento se realiza mediante codificador T5-XXL) |
| Tipos de cuantizacion | bf16 y fp8 escalado (archivos `mochi_preview_bf16.safetensors` y `mochi_preview_fp8_scaled.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único para ComfyUI); incluye VAE y codificador de texto T5-XXL en fp16/fp8 |
| Tamano del repositorio | 61,8 GB |
| Modelo base | genmo/mochi-1-preview |
| Libreria | diffusion-single-file |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo original más allá de identificarlo como un modelo de difusión para generación de vídeo. La model card se limita a indicar que se trata de un reempaquetado de `genmo/mochi-1-preview` para ComfyUI y a especificar la ubicación de cada archivo dentro del árbol de directorios de ComfyUI. No se aportan datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o frames vistos, ni sobre si hubo etapas de ajuste fino con preferencias humanas.

Lo que sí se detalla es la estructura de despliegue: un checkpoint principal en bf16 y otro en fp8 escalado para el nodo de checkpoints, los mismos archivos en la carpeta de diffusion_models, el VAE del modelo (`mochi_vae.safetensors`) y el codificador de texto T5-XXL en fp16 y fp8 escalado. Esta separación refleja la arquitectura típica de los pipelines de difusión texto-a-vídeo, donde un codificador de texto condiciona el proceso de difusión y un VAE decodifica las latentes en frames de vídeo.

## Capacidades

- Generación de vídeo a partir de texto (texto-a-vídeo): el modelo produce secuencias de vídeo condicionadas por una descripción textual procesada por T5-XXL.
- Integración directa con ComfyUI: los archivos están empaquetados para cargarse como checkpoint o diffusion model de archivo único.
- Dos precisiones disponibles: bf16 para máxima calidad y fp8 escalado para reducir requisitos de memoria.
- Codificador de texto T5-XXL incluido en fp16 y fp8, lo que facilita el despliegue completo sin dependencias externas adicionales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de texto o código, al no ser un modelo de lenguaje.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Creación de vídeo generativo en ComfyUI: cargar el checkpoint fp8 o bf16 en el nodo correspondiente y generar clips a partir de prompts de texto, aprovechando el flujo de nodos para encadenar preprocesado y postprocesado.
- Prototipado rápido de ideas audiovisuales: usar la versión fp8 para iterar sobre prompts con menor consumo de VRAM antes de renderizar la versión final en bf16.
- Investigación en generación de vídeo: servir como punto de partida reproducible para experimentos con el modelo Mochi 1 sin tener que gestionar la conversión de pesos.
- Integración en pipelines de producción de contenido: automatizar la generación de clips cortos a partir de guiones o descripciones, siempre que se respete la licencia Apache 2.0 y las condiciones del modelo original.
- Educación y demostraciones: mostrar el funcionamiento de un modelo de difusión texto-a-vídeo en talleres o cursos usando ComfyUI como interfaz visual.
- Benchmarking comparativo de modelos de vídeo: emplear los pesos reempaquetados para comparar Mochi 1 con otros modelos de vídeo en el mismo entorno de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 61,8 GB y ofrece variantes bf16 y fp8, lo que sugiere que la versión fp8 reduce el consumo frente a bf16, pero no se especifican cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo y el formato fp8, es previsible que requiera GPU de gama alta con suficiente memoria, aunque no se confirma.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: ComfyUI (formato nativo del reempaquetado). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (generación de vídeo texto-a-vídeo).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; cualquier uso en ese sentido es inadecuado.
- La información técnica del modelo original (parámetros, dataset, benchmarks) no está incluida en este repositorio, por lo que la evaluación rigurosa requiere consultar la model card de Genmo.
- Al ser un reempaquetado, la calidad y el comportamiento dependen íntegramente de los pesos originales de `genmo/mochi-1-preview`; no hay mejoras ni ajustes propios.
- Licencia Apache 2.0 declarada en el repositorio, pero conviene verificar las condiciones del modelo original de Genmo para uso comercial y redistribución.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión: pueden generarse contenido inexacto, artefactos o representaciones sesgadas según los datos de entrenamiento originales, no documentados aquí.
- Sin datos sobre idiomas soportados ni sobre el comportamiento del codificador de texto en lenguas distintas del inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pitcany/mochi_preview_repackaged
- Modelo original: https://huggingface.co/genmo/mochi-1-preview
- Ejemplos de ComfyUI para Mochi: https://comfyanonymous.github.io/ComfyUI_examples/mochi/
- Repositorio de ComfyUI: https://github.com/comfyanonymous/ComfyUI
