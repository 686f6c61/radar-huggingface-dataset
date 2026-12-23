# tuhoiisa/Muse-Glimmer-1.5-30B-Unbound-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-Unbound-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por el usuario tuhoiisa mediante la herramienta `mlx-vlm`. El modelo base es un modelo de visión-lenguaje de 30.000 millones de parámetros (según la nomenclatura del identificador), orientado a tareas de image-text-to-text, con soporte declarado de visión, vídeo, razonamiento agéntico, programación, roleplay y conversación multilingüe.

La relevancia de esta ficha reside en que es una variante optimizada para Apple Silicon: el modelo de lenguaje se cuantiza con cuantización afín de 6 bits (`group_size=64`), mientras que el codificador de visión y el proyector se mantienen en BF16 completo dentro del propio checkpoint, sin necesidad de un archivo `mmproj` separado. El resultado ocupa aproximadamente 24,7 GiB repartidos en 5 shards de safetensors, lo que permite ejecutar un modelo de 30B con capacidades visuales en equipos Mac con memoria unificada de 32 GB o más.

Se distribuye bajo licencia Apache 2.0, heredada del modelo base. El repositorio no presenta descargas ni likes en el momento de la consulta, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de visión-lenguaje; el identificador sugiere 30B de parámetros) |
| Parametros totales | 30B (según nomenclatura del identificador; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine quantization (group_size=64) para el modelo de lenguaje; codificador de visión y proyector en BF16 |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, ~24,7 GiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, número de capas o dimensión de los estados ocultos). Lo que sí se especifica es que se trata de un modelo multimodal de tipo image-text-to-text con un codificador de visión y un proyector que, en esta conversión MLX, se mantienen en precisión BF16 completa y se empaquetan dentro del checkpoint principal, de modo que no hace falta cargar un `mmproj` externo.

Respecto al entrenamiento, no se han publicado en la información proporcionada datos sobre número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La etiqueta "unbound" y "uncensored" del modelo base sugiere un ajuste orientado a reducir restricciones de contenido, pero no se documenta el procedimiento concreto. La conversión a MLX se realizó con `mlx-vlm` y aplica cuantización afín de 6 bits con `group_size=64` únicamente al modelo de lenguaje.

## Capacidades

- Generación de texto y conversación multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el codificador de visión en BF16.
- Soporte declarado de vídeo en las etiquetas del repositorio.
- Razonamiento agéntico y flujos multi-paso (etiqueta "agentic").
- Programación y generación de código (etiqueta "coding").
- Roleplay y conversación creativa (etiquetas "roleplay", "rp", "conversational").
- Capacidades multilingües (etiqueta "multilingual", aunque el idioma principal declarado es inglés).
- Modo "uncensored" heredado del modelo base, con menor filtrado de contenido.
- No se documenta en la información disponible el soporte explícito de tool calling ni function calling.

## Casos de uso

- Asistente visual local en Mac: el modelo puede describir imágenes y responder preguntas sobre ellas ejecutándose íntegramente en Apple Silicon con memoria unificada de 32 GB o más, sin depender de servicios en la nube.
- Análisis de capturas y documentos escaneados: al aceptar image-text-to-text, se puede usar para extraer información de capturas de pantalla, diagramas o páginas escaneadas en flujos de trabajo personales o de oficina.
- Generación de código asistida en local: las etiquetas de coding y agentic permiten integrarlo en editores o scripts de desarrollo que necesiten sugerencias de código sin enviar datos a terceros.
- Roleplay y escritura creativa: el ajuste "unbound/uncensored" lo hace adecuado para proyectos de narrativa interactiva o personajes conversacionales con menos restricciones de contenido.
- Prototipado de agentes multimodales: para investigadores que quieran experimentar con pipelines agénticos que combinen texto e imagen en un entorno MLX, sin coste de GPU en la nube.
- Evaluación de cuantización en Apple Silicon: útil como referencia práctica para medir el impacto de la cuantización 6-bit con `group_size=64` frente al modelo base en BF16.
- Traducción y conversación multilingüe: la etiqueta multilingual permite usarlo en tareas básicas de traducción o chat en varios idiomas, aunque el inglés es el idioma principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa ~24,7 GiB; el autor recomienda 32 GB+ de memoria unificada y 48 GB+ para contextos largos.
- GPU recomendadas: equipos Apple Silicon (M-series) con memoria unificada suficiente; no está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Mac con 32 GB o más de memoria unificada; no aplica a GPUs de consumo convencionales por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (CLI y librería), LM Studio (modo MLX) y oMLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-MLX-6bit | 30B (según identificador) | no disponible | MLX safetensors 6-bit | Apache 2.0 | Hugging Face (tuhoiisa) |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (base) | 30B (según identificador) | no disponible | no disponible | Apache 2.0 | Hugging Face (nokeepai) |
| Alternativas de visión-lenguaje de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con modelos de la misma categoría; la única comparación directa posible es con el modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo "uncensored", puede producir contenido sensible sin filtros, lo que exige supervisión en producción.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede inventar detalles, especialmente en descripciones de imágenes o vídeo.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el idioma principal es inglés y el soporte multilingüe no está detallado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y el origen de los datos de entrenamiento.
- Caveats para producción: el formato MLX solo es ejecutable en Apple Silicon; la cuantización 6-bit puede degradar la calidad frente al modelo base en BF16; el repositorio no tiene descargas ni validación comunitaria; el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-Unbound-MLX-6bit
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Herramienta de conversión: `mlx-vlm` (instalable con `pip install -U mlx-vlm`)
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
