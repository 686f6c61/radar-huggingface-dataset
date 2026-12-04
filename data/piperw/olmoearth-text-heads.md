# piperw/olmoearth-text-heads

## Resumen

OlmoEarth text heads es un conjunto de cabezas de clasificación textual (text heads) publicado por el usuario piperw en Hugging Face, asociado al ecosistema OlmoEarth para teledetección (remote sensing). No se trata de un modelo generativo completo, sino de artefactos ligeros en formato JSON que Studio labs carga en el navegador para puntuar embeddings de OlmoEarth v1.3 frente a nombres de clase. El repositorio incluye al menos el fichero `textHeadV6p-523d372b.json`, correspondiente a la cabeza v6p, que opera con el lado textual de EmbeddingGemma-300m y aplica calibración.

La relevancia de este artefacto es acotada: sirve como componente auxiliar dentro de un flujo de trabajo de anotación asistida por texto sobre imágenes de satélite, no como modelo independiente. La información pública disponible es muy escasa: el repositorio tiene un tamaño de 0.0 GB, cero descargas y cero likes, y la model card se limita a describir el propósito de los ficheros. No se especifican arquitectura, parámetros, contexto ni licencia.

Por tanto, esta ficha documenta lo que se puede verificar y marca explícitamente como "no disponible" todo aquello que la información proporcionada no cubre. Cualquier evaluación de rendimiento, requisitos de hardware o comparativa con alternativas queda condicionada a esa falta de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (cabeza de clasificación textual sobre embeddings de OlmoEarth v1.3; lado textual basado en EmbeddingGemma-300m según la model card) |
| Parámetros totales | no disponible para la cabeza; el componente textual de referencia es EmbeddingGemma-300m |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | JSON (`textHeadV6p-523d372b.json`) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna de la cabeza más allá de su función: puntuar embeddings de OlmoEarth v1.3 contra un nombre de clase. El nombre del fichero indica una variante "v6p" que emplea el lado textual de EmbeddingGemma-300m e incorpora calibración. El sufijo `523d372b` corresponde a los primeros caracteres del sha256 del fichero, un mecanismo de identificación por contenido.

No se dispone de datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas asociadas a la cabeza. El artefacto se distribuye como JSON, lo que sugiere que se carga directamente en el navegador dentro de Studio labs en lugar de ejecutarse como un modelo de pesos convencional.

## Capacidades

- Puntuación de embeddings: evalúa embeddings de OlmoEarth v1.3 frente a nombres de clase textuales.
- Anotación asistida por texto: alimenta la funcionalidad "Annotate with Text" de Studio labs.
- Ejecución en navegador: el formato JSON permite su carga del lado del cliente.
- Integración con el lado textual de EmbeddingGemma-300m y calibración asociada a la variante v6p.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Anotación de imágenes de satélite por nombre de clase: la cabeza puntúa embeddings de OlmoEarth v1.3 contra etiquetas textuales, de modo que un usuario puede describir una clase con texto y obtener una puntuación de afinidad para cada región de la imagen.
- Etiquetado asistido en flujos de teledetección: dentro de Studio labs, permite preetiquetar parcelas o coberturas del suelo antes de la revisión humana.
- Prototipado rápido en el navegador: al ser un JSON ligero, se puede cargar en una demo web sin infraestructura de GPU dedicada.
- Búsqueda semántica sobre catálogos de clases: comparar un nombre de clase nuevo con los embeddings existentes para decidir si encaja en una taxonomía ya definida.
- Validación de taxonomías de cobertura terrestre: puntuar la coherencia entre las etiquetas definidas y los embeddings reales de las imágenes para detectar clases mal definidas.
- Integración en pipelines de anotación existentes sobre OlmoEarth v1.3: como componente de scoring dentro de una herramienta de etiquetado ya desplegada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es un JSON y la model card indica que se carga en el navegador, por lo que no requiere GPU dedicada para la cabeza en sí.
- GPU recomendadas: no disponible; el coste computacional relevante recae en el modelo que genera los embeddings de OlmoEarth v1.3 y en el lado textual de EmbeddingGemma-300m.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga en navegador dentro de Studio labs; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cabezas de clasificación textual sobre embeddings de teledetección) ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- Información pública mínima: la model card no documenta arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en un producto.
- Dependencia de OlmoEarth v1.3: la cabeza está diseñada para puntuar embeddings de esa versión concreta; cambios en el modelo de embeddings pueden invalidar su calibración.
- Dependencia del lado textual de EmbeddingGemma-300m: el comportamiento del scoring está ligado a ese componente, cuyas condiciones de uso no se detallan aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones poco fiables si los nombres de clase quedan fuera de la distribución de entrenamiento de la cabeza.
- Sin métricas publicadas: no hay evidencia cuantitativa de precisión o robustez.
- Cero adopción visible: sin descargas ni likes, no hay señal de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/piperw/olmoearth-text-heads
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
