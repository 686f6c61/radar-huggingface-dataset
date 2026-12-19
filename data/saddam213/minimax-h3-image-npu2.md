# saddam213/MiniMax-H3-Image-NPU2

## Resumen

MiniMax-H3-Image-NPU2 es una conversión del modelo de generación de imágenes MiniMax-H3-Image, publicada por el usuario saddam213, para ejecutarse sobre las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. No se trata de un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan a su lado.

La conversión está pensada para el paquete .NET `TensorStack.FastFlowLM`, que se encarga de cargar el modelo y ejecutarlo en la NPU. El repositorio ocupa 32,3 GB (8 archivos, 30,0 GB de pesos según la model card) e incluye `model.config` con los ajustes y tablas pequeñas, los archivos de pesos y el tokenizador. La cadena de modelos base incluye MiniMaxAI/MiniMax-H3-Image, NicoLab28/ClipProj-MiniMax-H3 y Qwen/Qwen3-VL-4B-Instruct, lo que sugiere que el pipeline combina un codificador de texto tipo Qwen3-VL-4B con un modelo de difusión de imágenes y una proyección CLIP.

Su relevancia es acotada pero específica: permite ejecutar generación texto-a-imagen de forma local en hardware AMD con NPU, sin depender de GPU dedicada ni de servicios en la nube, aunque con la restricción de que solo funciona en ese runtime y bajo una licencia comunitaria con limitaciones geográficas importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conversión de un pipeline texto-a-imagen; modelos base MiniMax-H3-Image, ClipProj-MiniMax-H3 y Qwen3-VL-4B-Instruct) |
| Parametros totales | No disponible (el codificador de texto base es Qwen3-VL-4B-Instruct, 4B; el resto no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formatos de bloque propietarios para kernels NPU XDNA2 (no se detalla el esquema exacto) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax-H3-Image Community License Agreement |
| Formato de pesos | Formatos de bloque para NPU AMD XDNA2, cargados por `TensorStack.FastFlowLM` (.NET) |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna del modelo original en la documentación proporcionada. Por la cadena de modelos base se deduce que el pipeline integra un codificador de texto multimodal Qwen3-VL-4B-Instruct, un modelo de generación de imágenes MiniMax-H3-Image y una proyección CLIP (ClipProj-MiniMax-H3), típica de los pipelines de difusión texto-a-imagen que alinean representaciones de texto e imagen.

Esta publicación concreta no entrena nada: reempaqueta los pesos originales en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2 y añade los pesos del codificador de texto y del decodificador que corren junto a ellos. No se han publicado datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo original en la información disponible.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), según la model card.
- Ejecución en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el paquete .NET `TensorStack.FastFlowLM`.
- Codificación de prompts de texto mediante el componente Qwen3-VL-4B-Instruct incluido en la cadena de modelos base.
- Proyección CLIP para alinear texto e imagen (componente ClipProj-MiniMax-H3).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específico.
- No se documentan modos especiales (thinking, visión, audio) más allá del codificador de texto multimodal del modelo base.

## Casos de uso

- Generación de imágenes local en portátiles y mini-PC con Ryzen AI 300: el modelo se ejecuta en la NPU integrada, lo que permite crear ilustraciones o conceptos visuales sin GPU dedicada ni conexión a servicios externos.
- Prototipado de assets para desarrollo de aplicaciones: generar iconos, fondos o placeholders directamente en la máquina del desarrollador usando `FastFlowLMOptions.ModelPath` apuntando a la carpeta del repositorio.
- Flujos creativos offline en entornos con requisitos de privacidad: al no requerir nube, los prompts y las imágenes generadas permanecen en el equipo local.
- Integración en aplicaciones .NET de escritorio: el paquete `TensorStack.FastFlowLM` permite incrustar la generación de imágenes en herramientas Windows existentes sin añadir dependencias de Python.
- Evaluación de pipelines de difusión en hardware NPU: útil para investigadores que quieran medir latencia y consumo de energía de la generación texto-a-imagen en XDNA2 frente a GPU.
- Demostraciones y pruebas de concepto en dispositivos Ryzen AI: validar la viabilidad de experiencias creativas locales antes de invertir en infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: Ryzen AI 300 series o posteriores (según la model card).
- Tamaño del repositorio: 32,3 GB en disco (30,0 GB de pesos), por lo que se necesita espacio libre equivalente para descargar y cargar el modelo.
- No funciona en otros runtimes ni en GPU: la conversión está empaquetada específicamente para los kernels de NPU de `TensorStack.FastFlowLM`.
- Despliegue: exclusivamente mediante el paquete .NET `TensorStack.FastFlowLM`, configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- VRAM, latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-NPU2 (esta conversión) | Texto-a-imagen en NPU AMD XDNA2 | No disponible (codificador Qwen3-VL-4B) | No disponible | MiniMax-H3-Image Community License Agreement | Hugging Face, solo runtime `TensorStack.FastFlowLM` |
| MiniMaxAI/MiniMax-H3-Image (original) | Texto-a-imagen | No disponible | No disponible | MiniMax-H3-Image Community License Agreement | Hugging Face (modelo base) |
| NicoLab28/ClipProj-MiniMax-H3 | Proyección CLIP para MiniMax-H3 | No disponible | No disponible | No disponible | Hugging Face (componente) |
| Qwen/Qwen3-VL-4B-Instruct | Modelo multimodal de texto/visión | 4B | No disponible | No disponible | Hugging Face (codificador de texto) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Restricción geográfica de licencia: la licencia comunitaria de MiniMax-H3-Image no concede derechos en Estados Unidos, la Unión Europea, Reino Unido ni Corea del Sur sin aprobación de MiniMax. Es un caveat crítico para uso comercial en España y la UE.
- Solo funciona en el runtime `TensorStack.FastFlowLM` sobre NPU AMD XDNA2; no es portable a otros motores ni a GPU.
- Es una conversión de pesos, no un modelo nuevo: la calidad de generación depende íntegramente del modelo original MiniMax-H3-Image.
- No se documentan idiomas soportados, longitud de contexto ni esquema exacto de cuantización.
- Riesgo de alucinación visual y sesgos heredados del modelo original: no se han publicado análisis al respecto en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria conocida.
- El autor de la conversión no es MiniMax; los derechos permanecen en los autores originales.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/saddam213/MiniMax-H3-Image-NPU2
- Modelo base MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Componente ClipProj: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Codificador de texto Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
