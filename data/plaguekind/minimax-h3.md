# Plaguekind/Minimax-H3

## Resumen

Minimax-H3 es un modelo de generación de vídeo a partir de imagen (image-to-video, i2v) publicado por el usuario Plaguekind en Hugging Face. Se trata de un fine-tune y empaquetado de trabajo sobre el modelo base MiniMax-H3, distribuido por MiniMaxAI y adaptado para su uso en ComfyUI mediante un nodepack propio. El repositorio no contiene pesos de un modelo de lenguaje, sino un workflow y una configuración de inferencia orientada a la generación de vídeo con audio, referencias visuales y control fino del muestreo.

La relevancia de esta ficha es acotada: el modelo está pensado para usuarios de ComfyUI que quieran generar vídeo con audio sincronizado, referencias de identidad (FaceID), compatibilidad con LoRAs de estilo (Eros, Sulphur) y control de sparsity para reducir consumo de VRAM. No es un modelo de propósito general para texto, razonamiento o código, y la información disponible no permite caracterizar sus capacidades lingüísticas ni sus benchmarks.

El autor mantiene una cadencia de versiones muy alta (de V5.5 a V14 documentadas en la model card), con cambios frecuentes en nodepack, versiones de ComfyUI y PyTorch, lo que implica una dependencia fuerte de un stack concreto y un riesgo de rotura entre versiones. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de generación de vídeo MiniMax-H3; el repositorio distribuye workflow y configuración de inferencia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona kernels int8 y una cuantización propia de "pika singularity prism beta7" descrita como un 0,5 % por debajo de int8HQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio se describe como workflow para ComfyUI; no se detalla el formato de los pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base MiniMax-H3 en la documentación proporcionada. El repositorio de Plaguekind se presenta como un fine-tune sobre `Comfy-Org/MiniMax-H3` y `MiniMaxAI/MiniMax-H3`, con un workflow de ComfyUI que orquesta la generación de vídeo y audio. La model card describe componentes de inferencia más que de entrenamiento: nodos propios (H3 master node, H3 Combo node), soporte de referencias (refmods), atención dispersa (sparse attention con densidades configurables entre 0,5 y 0,95), kernels int8, caché H3, upscaling por tiles y un sampler con shift configurable.

En cuanto a innovaciones técnicas documentadas, destacan el uso de Spark-attn en el nodo SLA a partir de la versión V14, la gestión de memoria equiparable a un nodo nativo, el aumento de tokens ("Token Aug") para mejorar la calidad visual con impacto mínimo en velocidad, y el sesgo/boost de referencias sin coste de velocidad para referencias potenciadas. También se menciona un encoder de texto (Lokken Text encoder) y un VAE ligero (lynnreal light vae). No se especifican volúmenes de datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (i2v) con audio asociado.
- Soporte de hasta tres vídeos con audio y tres ranuras de audio adicionales en el nodo H3 (a partir de V12).
- Referencias de identidad y estilo (FaceID), con compatibilidad con LoRAs Eros y Sulphur.
- Creación y uso de refmods (referencias modulares) dentro de un subgrafo.
- Recorte de vídeo y adición de referencias de audio extra.
- Control de muestreo con shift ajustable y pasos recomendados entre 5 y 12 (6-8 en V14).
- Atención dispersa configurable con distintas densidades para equilibrar calidad y velocidad.
- Upscaling por tiles y upscaler propio con corrección de errores en V12.
- Modo de referencia VLM con opción de omisión directa a codificación de texto.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen de producto: el workflow permite fijar la imagen inicial, aplicar referencias de estilo y generar un clip con audio, útil para prototipos rápidos de campañas.
- Creación de contenido para redes sociales con personajes recurrentes: el soporte de FaceID y refmods facilita mantener la coherencia de identidad entre tomas.
- Iteración de storyboards animados: con pasos recomendados de 6 a 8 y shift ajustable, se pueden generar versiones rápidas de baja calidad para validar encuadres antes de renders finales.
- Producción de vídeo con audio sincronizado en un solo pipeline: las ranuras de audio adicionales y el control de shift de audio (3 para voz limpia, 5 para música y efectos) permiten ajustar la mezcla sin herramientas externas.
- Integración en flujos de ComfyUI para artistas técnicos: el nodepack y los nodos propios permiten encadenar generación, upscaling por tiles y recorte dentro del mismo grafo.
- Experimentación con cuantizaciones y kernels int8 en hardware de gama alta: la cuantización propia del autor y el soporte de kernels int8 permiten reducir VRAM a costa de una pérdida mínima declarada (0,5 % frente a int8HQ).
- Evaluación de LoRAs de estilo en pipelines de vídeo: la compatibilidad con Eros y Sulphur y el boost de referencias facilitan probar estilos sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica. La model card menciona reducción de VRAM pico en V11 y que la cuantización propia ahorra 5 GB frente a int8HQ, pero no da cifras absolutas.
- GPU recomendadas: el autor menciona una RTX 5090 como equipo de desarrollo; no se detallan otras GPU compatibles.
- ¿Cabe en GPU de consumo? No confirmado. El uso de kernels int8, atención dispersa y cuantizaciones sugiere que el objetivo es hardware de gama alta de consumo, pero no se especifica el mínimo.
- Stack de despliegue: ComfyUI (versión 0.44.0 o superior desde V12), nodepack propio en versión 1.7.4 (V14) y PyTorch 2.13cu130 o superior.
- Latencia y throughput: no disponibles. Solo se indican comparativas relativas (por ejemplo, densidad de sparsity 0,9 es un 15-20 % más rápida que 0,85 con degradación mínima).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de generación de vídeo comparables (parámetros, contexto, benchmarks o licencia) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dependencia estricta de versiones: el workflow exige versiones concretas de ComfyUI, nodepack y PyTorch; saltarse una actualización puede romper el grafo.
- Cadencia de cambios muy alta: entre V5.5 y V14 se han modificado nodos, samplers y valores por defecto, lo que dificulta la reproducibilidad a medio plazo.
- Documentación orientada a usuarios de ComfyUI: no hay información sobre arquitectura, datos de entrenamiento ni evaluación objetiva.
- Riesgo de artefactos audiovisuales: el propio autor advierte de "rareza en el audio" al subir el boost de referencias por encima de 1.
- El modo turbo se eliminó en V11 por degradar vídeo y audio, lo que indica sensibilidad del pipeline a configuraciones agresivas.
- El upscaling se describe como trabajo en progreso (WIP) en varias versiones.
- Licencia MIT declarada, pero al ser un fine-tune sobre MiniMax-H3 conviene verificar las condiciones del modelo base antes de uso comercial.
- No se documentan sesgos, cobertura idiomática ni evaluación de alucinación, por lo que no pueden evaluarse.
- El repositorio incluye enlaces de donación y una dirección de Monero; no afectan al uso técnico pero conviene tenerlos en cuenta al auditar el contenido.

## Enlaces

- Hugging Face: https://huggingface.co/Plaguekind/Minimax-H3
- Modelo base (MiniMaxAI): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
- Enlace de apoyo al autor: https://throne.com/plaguekind/item/073bace1-2e1a-4492-95e6-024b4da6459b
