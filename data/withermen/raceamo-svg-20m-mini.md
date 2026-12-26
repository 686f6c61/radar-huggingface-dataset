# Withermen/Raceamo-SVG-20M-Mini

## Resumen

Raceamo SVG 20M Mini es un modelo autoregresivo compacto de 20,36 millones de parámetros desarrollado por WitherStudio, especializado en la generación directa de iconos SVG vectoriales para interfaces de usuario a partir de una descripción textual. A diferencia de los modelos de imagen que producen trazas ruidosas de entre 150 y 400 paths, este modelo emite entre 1 y 6 paths SVG limpios sobre una rejilla de coordenadas de 256x256 con `stroke="currentColor"` o `fill="currentColor"` y `fill-rule="evenodd"`, listos para su uso directo en Figma, React, Tailwind CSS o Next.js.

Su relevancia reside en el enfoque vector-nativo: genera el SVG directamente sin pasar por un pipeline de rasterizado y vectorizado, lo que evita artefactos de trazado y reduce el consumo de recursos. Con un tokenizador propio (`AbsSVGTokenizer`, vocabulario de 320 tokens con rejilla absoluta 0-255) y un tamaño de checkpoint de unos 40 MB en FP16, está pensado para despliegues ligeros en entornos de desarrollo frontend.

La arquitectura es un Transformer denso con GQA, RoPE, QK-Norm y activación SwiGLU. El modelo se ha entrenado sobre un corpus curado de 14.263 iconos de producción del conjunto `icons-d2` y se publica bajo licencia CC BY 4.0 con atribución obligatoria. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso con GQA, RoPE, QK-Norm y SwiGLU |
| Parametros totales | 20.358.656 (20,36 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint se publica en FP16 |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 (atribucion obligatoria a WitherStudio y `icons-d2` / 480 Design) |
| Formato de pesos | safetensors (FP16, ~40 MB) |
| Tokenizador | AbsSVGTokenizer (vocabulario de 320 tokens, rejilla absoluta 0-255) |
| Estilos soportados | `solar` (`linear`, `bold`, `broken`, `line duotone`), `vadivam`, `pixel`, `sticker` |
| Corpus de entrenamiento | 14.263 iconos UI curados (`icons-d2`) |
| Tamano del repositorio | 0.0 GB (segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo es un Transformer autoregresivo denso de 20,36 millones de parámetros con Grouped Query Attention (GQA), codificación posicional rotatoria (RoPE), QK-Norm y activación SwiGLU. La salida se genera como una secuencia de tokens SVG usando el tokenizador propio `AbsSVGTokenizer`, que opera sobre un vocabulario de 320 tokens y una rejilla de coordenadas absoluta de 0 a 255, lo que permite emitir paths vectoriales con coordenadas directas sin post-procesado de rasterizado.

El entrenamiento se ha realizado sobre `icons-d2`, un corpus curado de 14.263 iconos de producción obtenido vía Iconify y compuesto por cuatro conjuntos: Solar Icons (480 Design, CC BY 4.0, etiqueta `solar`), Vadivam (Praveen Juge, MIT, etiqueta `vadivam`), Pixelarticons (Gerrit Halfmann, MIT, etiqueta `pixel`) y withicons Sticker (Evergrow, MIT, etiqueta `sticker`). No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto a SVG: produce iconos vectoriales directamente como paths SVG sobre rejilla 256x256.
- Estilos múltiples: soporta `solar` (con variantes `linear`, `bold`, `broken`, `line duotone`), `vadivam`, `pixel` y `sticker`.
- Salida limpia: emite entre 1 y 6 paths por icono con `currentColor` y `fill-rule="evenodd"`, sin trazas ruidosas.
- Integración frontend: los SVG generados son directamente compatibles con Figma, React, Tailwind CSS y Next.js.
- Control por prompt: la generación se guía mediante cadenas como `"solar shield check bold"` o `"solar rocket linear"`.
- Control de muestreo: soporta parámetros de generación como `temperature` (ejemplo documentado con 0.25).
- Generación en formato vectorial nativo, sin etapa intermedia de rasterizado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Generación de iconos de interfaz en pipelines de diseño: el modelo recibe una descripción textual con estilo (por ejemplo, `"solar shield check bold"`) y devuelve un SVG de 1 a 6 paths listo para incorporar a Figma o a un sistema de diseño, eliminando la necesidad de vectorizar imágenes raster.
- Integración en librerías de componentes React o Next.js: los SVG generados usan `currentColor`, lo que permite que hereden el color del tema directamente y se rendericen como componentes inline sin assets externos.
- Sistemas de diseño con Tailwind CSS: al emitir paths limpios y ligeros, los iconos pueden clases utilitarias de color y tamaño sin sobrecarga de trazado ni ficheros pesados.
- Prototipado rápido de conjuntos de iconos: dado que el modelo es de 20,36 M de parámetros y ~40 MB en FP16, puede ejecutarse en local para generar variantes de iconos en exploraciones de diseño con control de temperatura y estilo.
- Automatización de catálogos de iconos: el modelo permite generar y regenerar iconos por lotes a partir de una lista de prompts con etiquetas de estilo consistentes, manteniendo la coherencia estilística del conjunto.
- Aplicaciones de edición vectorial en navegador: los SVG generados, ligeros y con paths mínimos, son adecuados para renderizado en cliente y manipulación directa del DOM en herramientas de edición.
- Generación asistida en documentación técnica y guías de producto: permite crear iconos de ejemplo con estilos concretos (line, bold, duotone) para ilustrar secciones sin depender de bancos de iconos externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20,36 M de parámetros y un checkpoint FP16 de ~40 MB, el peso del modelo es muy reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se documentan GPU específicas; por tamaño, cualquier GPU con al menos ~1-2 GB de VRAM disponible debería ser suficiente para cargar el modelo en FP16.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (RTX 20/30/40, integradas con suficiente memoria) dado el tamaño de ~40 MB.
- Opciones de despliegue: carga directa con `torch` y `safetensors` mediante el script `inference.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raceamo SVG 20M Mini | 20,36 M | no disponible | Texto a SVG vector-nativo, 1-6 paths | CC BY 4.0 | Hub de Hugging Face |
| Modelos texto-a-imagen raster (p. ej. difusion) | variable, cientos de millones a miles de millones | no aplica | Raster con vectorizacion posterior (150-400 paths) | variable | no disponible como comparativa concreta |
| Trazadores raster-a-vector (p. ej. potrace, vtracer) | no aplica | no aplica | Vectorizacion de imagenes existentes | variable | herramientas de proposito general |

No se dispone de información sobre modelos comparables de generación texto-a-SVG con parámetros y benchmarks publicados en la información proporcionada; la comparativa anterior se limita a categorías generales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a cuatro conjuntos de iconos concretos, por lo que el estilo y el vocabulario visual están restringidos a esos corpus.
- Riesgo de alucinacion: al ser un modelo autoregresivo que genera coordenadas, puede producir paths mal formados o iconos incoherentes con el prompt, especialmente fuera de los estilos y etiquetas entrenados.
- Limitaciones de contexto e idioma: solo se documenta inglés (`en`) como idioma soportado; la longitud de contexto no está disponible. El vocabulario del tokenizador es de 320 tokens, muy restringido al dominio SVG.
- Restricciones de licencia: CC BY 4.0 exige atribución a WitherStudio y a los autores del dataset upstream (`icons-d2` / 480 Design); el uso comercial está permitido siempre que se cumpla la atribución.
- Caveats para producción: el modelo no documenta benchmarks, VRAM, latencia ni soporte de frameworks de despliegue como vLLM o TGI; la integración se plantea mediante el script `inference.py` con PyTorch y safetensors. No se documenta soporte de tool calling ni de agentes. El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Withermen/Raceamo-SVG-20M-Mini
- Dataset `icons-d2`: https://icons.d2studio.dev
- Repositorio `godwin159/icons-d2`: https://github.com/godwin159/icons-d2
- Iconify: https://iconify.design
