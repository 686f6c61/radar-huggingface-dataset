# ramonges/rafis1.0

## Resumen

Rafis 1.0 es una aplicación local para generar presentaciones de PowerPoint editables a partir de notas, datos y una plantilla corporativa, distribuida por el usuario de Hugging Face ramonges bajo licencia MIT. No se trata de un modelo de lenguaje en sí, sino de un paquete que combina un modelo de decisión de diseño (un árbol de decisión entrenado sobre 4.000 vectores sintéticos) con pesos generativos descargados por separado para la redacción automática y la revisión de contenido.

El componente incluido en el repositorio es un árbol de decisión de pequeño tamaño que predice el tipo de layout (sección, narrativa, gráfico o tabla) para cada diapositiva. Para las funciones de escritura y revisión, la aplicación descarga aproximadamente 2,3 GB de pesos cuantizados a 4 bits del modelo Qwen3 4B Instruct 2507 (formato MLX), lo que requiere al menos 6 GB de espacio libre en disco. En Windows utiliza Ollama como backend.

Su relevancia radica en que ofrece un flujo de trabajo completamente local, sin endpoint de inferencia alojado, orientado a la creación de presentaciones con control de privacidad y edición posterior en formato PPTX. La versión online (Rafis Studio) y la versión offline en navegador (Rafis.html) permiten probar el flujo sin instalación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árbol de decisión para predicción de layouts; pesos generativos Qwen3 4B Instruct 2507 (transformador) para redacción y revisión |
| Parametros totales | No disponible para el árbol de decisión; aproximadamente 4B para el modelo generativo auxiliar (Qwen3 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) para los pesos generativos de Qwen3 4B |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | model.json (árbol de decisión) y pesos MLX cuantizados a 4 bits para Qwen3; instalador con Ollama en Windows |

## Arquitectura y entrenamiento

El componente propio de Rafis 1.0 es un árbol de decisión entrenado sobre 4.000 vectores de características sintéticos. Su función es clasificar cada diapositiva en uno de cuatro tipos de layout: sección, narrativa, gráfico o tabla. El archivo que contiene este modelo es `model.json`, incluido directamente en el repositorio.

La parte generativa no forma parte del repositorio principal: la aplicación descarga por separado aproximadamente 2,3 GB de pesos de Qwen3 4B Instruct 2507 cuantizados a 4 bits en formato MLX (para macOS con Apple Silicon) o utiliza Ollama en Windows. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo auxiliar. El árbol de decisión se entrenó exclusivamente con datos sintéticos, según indica la model card.

## Capacidades

- Generación de presentaciones editables en formato PPTX a partir de notas y datos.
- Predicción automática de layouts de diapositiva (sección, narrativa, gráfico y tabla) mediante el árbol de decisión.
- Importación de plantillas de PowerPoint de confianza.
- Creación de gráficos editables a partir de valores introducidos en las notas (por ejemplo, pares etiqueta-valor separados por líneas).
- Redacción automática y revisión de contenido mediante el modelo generativo local (Qwen3 4B).
- Modo de agentes ("Autonomous") para ejecutar tareas de escritura y revisión.
- Lectura de PDF, herramientas SEC e integración con Keynote (requieren la instalación de escritorio).
- Investigación online opcional (envía términos de búsqueda a servicios externos).
- Ejecución completamente local sin endpoint de inferencia alojado.
- Versión online (Rafis Studio) y versión offline en navegador (Rafis.html para Chrome).
- Soporte de instalación en macOS con Apple Silicon y vista previa para Windows x64 mediante Ollama.

## Casos de uso

- Generación de presentaciones corporativas desde notas: el usuario pega notas separadas por líneas en blanco, el árbol de decisión asigna el layout a cada diapositiva y la aplicación exporta un PPTX editable con la plantilla de la empresa.
- Creación de gráficos editables sin herramientas externas: a partir de valores como "North | 45" y "South | 52", la aplicación construye gráficos cuyos valores pueden modificarse antes de exportar.
- Redacción automática de contenido confidencial: el modelo generativo local (Qwen3 4B) permite escribir y revisar diapositivas sin enviar datos a servicios en la nube, adecuado para temas sensibles con la investigación online desactivada.
- Automatización de informes financieros: la integración con herramientas SEC y el lector de PDF permiten importar datos de informes y convertirlos en diapositivas con tablas y gráficos.
- Integración con Keynote en macOS: la aplicación de escritorio permite exportar y trabajar con Keynote como parte del flujo de producción de presentaciones.
- Uso offline en entornos sin conectividad: la versión Rafis.html funciona en Chrome sin instalación ni conexión, útil para entornos aislados o con restricciones de red.
- Prototipado rápido de presentaciones técnicas: la versión online (Rafis Studio) permite probar el flujo completo con una presentación de ejemplo sin instalar nada.
- Flujos con agentes: el modo "Autonomous" permite que los bots de la aplicación ejecuten tareas de escritura y revisión a partir de notas o fuentes proporcionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: al menos 6 GB de espacio libre para la instalación en macOS con Apple Silicon (incluye aproximadamente 2,3 GB de pesos de Qwen3 4B cuantizados a 4 bits y el entorno Python local).
- Memoria y VRAM: no se especifican requisitos de VRAM o memoria RAM en la información disponible.
- GPU recomendadas: no disponible. El flujo principal está orientado a Apple Silicon (formato MLX) en macOS; en Windows x64 la vista previa utiliza Ollama, cuya aceleración depende del hardware disponible.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos).
- Opciones de despliegue: aplicación de escritorio local con Python en macOS (comando `zsh "Start Rafis.command"`), Ollama en Windows x64 (`Start Rafis.cmd`), versión offline en navegador (Rafis.html en Chrome) y versión online en Hugging Face Spaces (Rafis Studio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rafis 1.0 | Aplicación local con árbol de decisión + Qwen3 4B auxiliar | Árbol de decisión (sin datos) + ~4B | No disponible | MIT | Hugging Face (repo, Space y ZIP) |
| Qwen3 4B Instruct 2507 | Modelo de lenguaje generativo | ~4B | No disponible | No disponible en la información proporcionada | Hugging Face (mlx-community) |
| Otras herramientas de generación de presentaciones con IA | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoría (herramientas de generación automática de presentaciones) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El árbol de decisión incluido se entrenó únicamente con 4.000 vectores sintéticos, lo que puede limitar su generalización a layouts y contenidos reales diversos.
- El modelo generativo auxiliar (Qwen3 4B) no está incluido en el repositorio y debe descargarse por separado; su comportamiento y limitaciones dependen de ese modelo.
- La investigación online envía términos de búsqueda a servicios externos; debe mantenerse desactivada para temas confidenciales.
- Es necesario comprobar las citas de fuentes, las cifras financieras y el formato antes de compartir las presentaciones generadas.
- La instalación en Windows x64 es una vista previa y no se ha probado en una máquina Windows real, según indica la model card.
- El idioma soportado es únicamente inglés.
- La versión offline en navegador no dispone de las funciones de lector de PDF, herramientas SEC ni integración con Keynote, que requieren la instalación de escritorio.
- Conviene guardar el trabajo antes de cerrar la pestaña del navegador.
- La licencia MIT permite uso comercial, pero el modelo generativo auxiliar (Qwen3 4B) tiene su propia licencia, que debe verificarse por separado.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación del componente generativo ni rendimiento medido en benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ramonges/rafis1.0
- Rafis Studio (Space online): https://huggingface.co/spaces/ramonges/rafis-studio
- Descarga de la versión offline para navegador (ZIP): https://huggingface.co/spaces/ramonges/rafis-studio/resolve/main/Rafis-1.0-browser.zip?download=true
- Carpeta de la aplicación de escritorio: https://huggingface.co/ramonges/rafis1.0/tree/main/Rafis-1.0
- Modelo de layout (árbol de decisión): https://huggingface.co/ramonges/rafis1.0/blob/main/Rafis-1.0/src/model.json
- Notas completas de instalación, entrenamiento y limitaciones: https://huggingface.co/ramonges/rafis1.0/blob/main/Rafis-1.0/README.md
- Pesos generativos auxiliares (Qwen3 4B Instruct 2507, 4 bits MLX): https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
