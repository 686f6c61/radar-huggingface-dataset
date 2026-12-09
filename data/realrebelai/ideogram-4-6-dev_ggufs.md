# realrebelai/Ideogram-4.6-Dev_GGUFs

## Resumen

Ideogram 4.6 Dev es un modelo unificado de generación y edición de imágenes desarrollado por Ideogram, presentado como la siguiente iteración de su arquitectura de imagen. Combina en un único modelo la generación texto-a-imagen y la edición de imágenes con condicionamiento por imagen de referencia, y destaca por su calidad tipográfica, fotorrealismo, diseño gráfico y adherencia a prompts estructurados en formato JSON. El transformer cuenta con 9.280 millones de parámetros, 34 bloques, dimensión oculta de 4608 y 18 cabezas de atención, con un codificador de texto basado en Qwen3-VL-8B.

Este repositorio concreto, publicado por realrebelai (Rebel AI), no contiene los pesos originales sino una escalera completa de cuantizaciones: GGUFs, safetensors nativos INT8 ConvRot, W6A8 y W4A8. El objetivo declarado es hacer accesible el modelo a hardware de consumo con poca VRAM. La licencia es "other" y el modelo base es ideogram-ai/Ideogram-4.6-dev.

La relevancia actual reside en que permite ejecutar un modelo de imagen de casi 9.300 millones de parámetros en equipos con recursos limitados, manteniendo los pesos de condicionamiento por imagen de referencia para edición. La generación recomendada es de 12 pasos con guiado de una sola pasada (equivalente a CFG 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ideogram 4.6 Dev (transformer de difusion) |
| Parametros totales | 9,28 mil millones (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (escalera completa), safetensors INT8 ConvRot, W6A8 GS32, W4A8 GS16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors y GGUF |
| Bloques del transformer | 34 |
| Dimension oculta | 4608 |
| Cabezas de atencion | 18 |
| Dimension por cabeza | 256 |
| Precision original | BF16 |
| Codificador de texto | Qwen3-VL-8B |
| Dimension de condicionamiento de texto | 53248 |
| Pasos de inferencia recomendados | 12 |
| Guiado | single-pass (equivalente a CFG 1.0) |
| Matrices cuantizadas | 170 |
| Cobertura de parametros cuantizados | aproximadamente 93,34% |
| Tamano del repo | 6,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion con 34 bloques, dimension oculta de 4608, 18 cabezas de atencion de dimension 256 y un total de 9,28 mil millones de parametros en BF16. Usa un codificador de texto Qwen3-VL-8B que produce un condicionamiento de dimension 53248, lo que permite prompts estructurados y complejos. La generacion se realiza en 12 pasos con guiado de una sola pasada, sin CFG clasico.

Las cuantizaciones de este repositorio actuan sobre 170 matrices de pesos, cubriendo aproximadamente el 93,34% de los parametros. Las variantes nativas en safetensors (INT8 ConvRot, W6A8 GS32 y W4A8 GS16) estan pensadas para ejecucion mixta en ComfyUI, mientras que las GGUFs ofrecen una alternativa de dequantizacion clasica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes (image-to-image) con condicionamiento por imagen de referencia.
- Fotorrealismo de alta calidad, orientado a fotografia de producto comercial.
- Tipografia avanzada y renderizado de texto dentro de la imagen.
- Diseno grafico y publicidad.
- Prompts estructurados en JSON para composiciones complejas.
- Seguimiento de instrucciones complejas y composicion elaborada.
- Generacion acelerada en 12 pasos.
- No se documentan capacidades de tool calling, agentes ni audio.

## Casos de uso

- Fotografia de producto comercial: el modelo genera imagenes fotorrealistas de productos con tipografia integrada, adecuado para catalogos y e-commerce donde se necesita coherencia visual y texto legible.
- Diseno grafico y publicidad: creacion de carteles, banners y piezas publicitarias con texto renderizado de forma nitida, aprovechando su capacidad tipografica.
- Edicion de imagenes con referencia: sustituir fondos, modificar elementos o aplicar estilos manteniendo una imagen de referencia, gracias a los pesos de condicionamiento por imagen de referencia conservados en las cuantizaciones.
- Prototipado rapido en estudio de diseno: iteracion sobre conceptos visuales con 12 pasos de inferencia, lo que reduce el tiempo por muestra frente a configuraciones de mas pasos.
- Despliegue en hardware de consumo: las variantes W4A8 y GGUF permiten ejecutar el modelo en equipos con poca VRAM dentro de ComfyUI, habilitando flujos locales sin dependencia de la nube.
- Generacion de material grafico con prompts estructurados: el soporte de JSON permite controlar con precision la composicion, los textos y el estilo en pipelines automatizados.
- Investigacion en cuantizacion: el repositorio sirve como referencia para comparar INT8 ConvRot, W6A8, W4A8 y GGUF sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio esta orientado a "low-VRAM" y el tamano total del repo es de 6,1 GB, lo que sugiere que las variantes mas agresivas (W4A8, GGUF) caben en GPUs de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabida en GPU de consumo: si, segun el autor, que comercializa estas cuantizaciones precisamente para hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: ComfyUI (libreria declarada), con ejecucion mixta nativa para safetensors INT8 ConvRot, W6A8 y W4A8, y GGUFs para dequantizacion clasica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables.

## Limitaciones y advertencias

- La licencia es "other"; no se detallan los terminos, por lo que es imprescindible revisar las condiciones del modelo base antes de un uso comercial.
- La edicion de imagenes requiere una implementacion de inferencia que soporte la ruta de condicionamiento por imagen de referencia de Ideogram 4.6; su disponibilidad en ComfyUI depende de la implementacion instalada, no del formato de cuantizacion.
- Las cuantizaciones introducen perdida de calidad respecto al BF16 original; INT8 ConvRot es la opcion recomendada para priorizar calidad y W4A8 la de mayor ahorro de memoria.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- No hay informacion sobre el numero de pasos minimos, resoluciones soportadas ni limites de longitud de prompt.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/realrebelai/Ideogram-4.6-Dev_GGUFs
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
