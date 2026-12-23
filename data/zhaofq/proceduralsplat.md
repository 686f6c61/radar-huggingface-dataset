# zhaofq/ProceduralSplat

## Resumen

ProceduralSplat es un conjunto de activos 3D renderizables en formato Gaussian Splatting (SPZ v2) publicado por Fuqiang Zhao (usuario `zhaofq` en Hugging Face). No es un modelo de lenguaje ni una red neuronal entrenada con pesos descargables: es la exportación renderizable de una escena residencial completa, compuesta por una casa generada mediante un programa procedural editable, objetos individuales generados y escenario reconstruido, todo unificado en una única escena de Gaussianas 3D.

El repositorio contiene dos ficheros `.spz`: una versión de vista previa (`house-preview.spz`, 3.298.119 gaussianas, 34,9 MB) pensada para navegación interactiva, y una versión de detalle completo (`house.spz`, 16.656.338 gaussianas, 162,2 MB). El tamaño total del repositorio es de 0,3 GB. La escena se acompaña de un informe técnico y de un visor interactivo en la web del autor.

Su relevancia radica en que demuestra un flujo híbrido de modelado procedural y reconstrucción 3D: la geometría de las 22 capas visibles se aplana a coordenadas de mundo en la exportación completa, mientras que la vista previa fusiona gaussianas cercanas dentro de cada capa para reducir tiempos de carga. El repositorio no incluye los programas fuente, las fotografías, el historial del editor ni los pesos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal con pesos publicados; exportación de escena Gaussian Splatting 3D en formato SPZ v2 |
| Parametros totales | No disponible (no aplica; el activo se caracteriza por número de gaussianas: 16.656.338 en detalle completo, 3.298.119 en vista previa) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta de idioma de la model card: `en`) |
| Licencia | No disponible |
| Formato de pesos | SPZ v2 (dos ficheros: `house.spz` y `house-preview.spz`) |

## Arquitectura y entrenamiento

El activo no es un transformer ni un modelo de lenguaje: es una representación de escena basada en Gaussian Splatting 3D. La escena combina tres fuentes: un programa de casa editable generado proceduralmente, objetos individuales generados de forma independiente y un escenario reconstruido. La exportación completa aplana las 22 capas visibles a coordenadas de mundo; la exportación de vista previa fusiona gaussianas cercanas dentro de cada capa, lo que reduce el tiempo de carga a costa de suavizar detalles finos.

Ambos ficheros emplean SPZ v2 con sistema de coordenadas dextrógiro y eje Y hacia arriba, color de grado cero con ajustes por capa y transformada de visualización neutra ya aplicada. La iluminación está horneada en los datos y la geometría en regiones ocluidas se infiere. No se dispone de información sobre el proceso de entrenamiento, número de iteraciones, dataset de fotografías ni pesos del modelo; la model card indica explícitamente que los programas fuente, las fotografías, el historial del editor y los pesos de entrenamiento quedan excluidos del repositorio.

## Capacidades

- Renderizado 3D en tiempo real de una escena residencial completa mediante Gaussian Splatting.
- Navegación interactiva de la escena con la versión de vista previa (`house-preview.spz`).
- Visualización de detalle completo con la versión de alta densidad (`house.spz`), con 16,6 millones de gaussianas.
- Representación de una casa generada mediante modelado procedural editable, junto con objetos individuales y escenario reconstruido.
- Compatibilidad con visores SPZ que soporten SPZ v2 en coordenadas dextrógiras con eje Y hacia arriba y transformada de visualización neutra.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión por computador sobre imágenes 2D, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Exploración visual de escenas residenciales: cargar `house-preview.spz` en un visor SPZ compatible para recorrer la casa de forma interactiva con tiempos de carga reducidos, gracias a la fusión de gaussianas por capa de la versión de vista previa.
- Investigación en Gaussian Splatting y modelado procedural: usar la escena como referencia reproducible para comparar técnicas de fusión de gaussianas, aplanado de capas a coordenadas de mundo o representación de escenas híbridas (procedural más reconstrucción).
- Docencia y demostraciones de renderizado 3D: emplear `house.spz` como ejemplo de escena de alta densidad (16,6 millones de gaussianas) para ilustrar el equilibrio entre número de gaussianas, tamaño de fichero y calidad visual.
- Integración en visores web o aplicaciones de visualización: el formato SPZ v2 con transformada de visualización neutra ya aplicada simplifica la integración en visores que no requieran tone mapping adicional.
- Evaluación de pipelines de carga y streaming de activos 3D: comparar el rendimiento de carga y la fidelidad visual entre las dos exportaciones (34,9 MB frente a 162,2 MB) para calibrar estrategias de nivel de detalle.
- Prototipado de experiencias de recorrido arquitectónico: usar la escena como base para pruebas de navegación interactiva en entornos residenciales, teniendo en cuenta que las dimensiones no son aptas para levantamientos topográficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de tamaño y número de gaussianas por fichero:

| Fichero | Gaussianas | Tamano | Uso previsto |
|---|---:|---:|---|
| `house-preview.spz` | 3.298.119 | 34,9 MB | Navegación interactiva |
| `house.spz` | 16.656.338 | 162,2 MB | Detalle completo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño de activo, la versión de detalle completo ocupa 162,2 MB en disco y la de vista previa 34,9 MB, pero el consumo en GPU depende del visor y de la representación interna de las gaussianas.
- GPU recomendadas: no disponible. Al tratarse de un activo de Gaussian Splatting, el rendimiento depende del visor empleado y de la GPU; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; no se indica compatibilidad con GPU de consumo concretas.
- Opciones de despliegue: visor interactivo del autor en `https://zhaofuq.github.io/ProceduralSplat/#demo` y cualquier visor compatible con SPZ v2 sin tone mapping adicional. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de activo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros activos de Gaussian Splatting ni escenas comparables con los que contrastar parámetros, tamaño, licencia o rendimiento.

## Limitaciones y advertencias

- La geometría en regiones ocluidas se infiere; no es una reconstrucción fiel de esas zonas.
- La iluminación está horneada en los datos, por lo que no se puede reiluminar la escena de forma dinámica.
- Las dimensiones de la escena no deben usarse como levantamiento topográfico ni como referencia métrica fiable.
- La versión de vista previa fusiona gaussianas cercanas dentro de cada capa, lo que puede suavizar detalles finos; las imágenes y mediciones del informe usan la escena fuente a resolución completa.
- Los ficheros usan SPZ v2 con transformada de visualización neutra ya aplicada; requieren un visor SPZ compatible y no deben aplicarse tone mapping adicional.
- El repositorio excluye los programas fuente, las fotografías, el historial del editor y los pesos de entrenamiento, por lo que no es posible reproducir el proceso de generación a partir de los ficheros publicados.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción por la comunidad.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/zhaofq/ProceduralSplat
- Página del proyecto: https://zhaofuq.github.io/ProceduralSplat/
- Informe técnico (PDF): https://zhaofuq.github.io/ProceduralSplat/ProceduralSplat.pdf
- Visor interactivo: https://zhaofuq.github.io/ProceduralSplat/#demo
- Fichero de vista previa: https://huggingface.co/zhaofq/ProceduralSplat/blob/main/house-preview.spz
- Fichero de detalle completo: https://huggingface.co/zhaofq/ProceduralSplat/blob/main/house.spz
