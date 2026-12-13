# will-taggart/AFFECTOR-ARC

## Resumen

AFFECTOR-ARC es un proyecto de investigación de *activation steering* desarrollado por will-taggart en colaboración con Virginia Tech ARC. No se trata de un modelo de lenguaje entrenado desde cero, sino de un motor de reescritura de texto que manipula las activaciones internas de un modelo base (Qwen3.5-0.8B) para modificar la "forma emocional" de un documento: valencia, dirección e intensidad. El repositorio incluye el código fuente del motor, controles de línea de comandos, scripts de configuración y pruebas de humo para Slurm en nodos CUDA del clúster ARC.

El proyecto es relevante porque propone una aproximación práctica y reproducible al control de estilo mediante desplazamientos de activaciones en lugar de fine-tuning o prompting. El usuario puede especificar parámetros como la fuerza del desplazamiento, el presupuesto de magnitud y la inercia, y el motor aplica estas coordenadas a los estados ocultos durante la generación. Incluye además un cliente de escritorio nativo para macOS 15+ (Apple Silicon), firmado y notarizado por Apple, que actúa como interfaz gráfica del sistema.

El repositorio tiene un tamaño de 0,1 GB, no expone pipeline de inferencia en Hugging Face y está etiquetado como investigación. Los pesos del modelo base no se distribuyen en este repositorio: se descargan por separado en una revisión fijada dentro del clúster ARC, y la inferencia GPU se ejecuta en nodos de cómputo asignados, no en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de activation steering sobre Qwen3.5-0.8B (transformer decoder-only) |
| Parámetros totales | No disponible (modelo base Qwen3.5-0.8B: aproximadamente 0,8 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos se descargan por separado en el clúster ARC; el repositorio contiene código fuente, paper y cliente macOS) |

## Arquitectura y entrenamiento

AFFECTOR-ARC no entrena un modelo nuevo. Es un motor de inferencia que intercepta y modifica los estados ocultos de Qwen3.5-0.8B mediante *hooks* de PyTorch durante la generación. Las coordenadas de una "geometría emocional" importada (valencia en el eje X de −1 a +1, dirección en el eje Y de −1 a +1 e intensidad de 0 a 1) se aplican directamente a los estados ocultos, no se insertan en el prompt de reescritura. El proceso de calibración se realiza de nuevo en CUDA en cada ejecución.

El motor procesa el documento en fragmentos conscientes de las frases de hasta aproximadamente 700 caracteres, con un objetivo de longitud original y un techo del 125 % de caracteres por párrafo original, arrastrando el margen no usado dentro de ese mismo párrafo. La detención en límites de frase comienza al 85 % de la longitud del fragmento de entrada y se amplía con un margen de seguridad de tokens hasta un máximo de 2.048. Los controles de activación incluyen `--strength` (escala del desplazamiento, por defecto 0,12), `--budget` (RMS máximo del desplazamiento relativo al RMS del estado oculto, por defecto 0,2), `--inertia` (peso del desplazamiento previo durante la generación, por defecto 0,2), `--axis-top-k` (número de ejes emocionales retenidos, por defecto 3), `--axis-mass` (magnitud acumulada de ejes retenida, por defecto 1) y `--axis-temperature` (exponente de control de magnitud de ejes, por defecto 1). La decodificación usa temperatura 0 (greedy) por defecto, con top-p 0,95 y top-k 40, que quedan inactivos a temperatura 0.

El repositorio incluye cuatro perfiles de prompt (Minimal, Restrained, Balanced y Creative), con Restrained como predeterminado. Los valores extremos de strength, budget e inertia pueden provocar fallos de generación, y el motor nunca reduce ni reintenta silenciosamente los valores solicitados. Un fallo en un fragmento no detiene los fragmentos posteriores: se conserva el fragmento original y se marca en el informe. El motor incluye guardas de repetición y límites de tiempo (120 segundos por generación por defecto) para detener generaciones desbocadas.

## Capacidades

- Reescritura de documentos con control de forma emocional mediante desplazamiento de activaciones sobre Qwen3.5-0.8B.
- Modos de prompt predefinidos: Minimal, Restrained (predeterminado), Balanced y Creative.
- Procesamiento por fragmentos conscientes de frases de hasta aproximadamente 700 caracteres con preservación de longitud (techo del 125 % por párrafo).
- Detención en límites de frase con margen de seguridad de tokens ampliable hasta 2.048 tokens.
- Guardas de repetición y límites de tiempo configurables para evitar generaciones desbocadas.
- Modo smoke para verificación de equivalencia texto/token a fuerza cero, inyecciones no nulas, restauración normal de hooks, restauración de texto base y gradientes de parámetros desactivados.
- Cliente de escritorio nativo para macOS 15+ (Apple Silicon) con previsualización 3D de la forma emocional (valencia, dirección e intensidad), rejilla de suelo y aristas de caja, rotación de vista y restauración de orientación con doble clic.
- Explorador y editor de ficheros ARC en el cliente de escritorio, además de generación de geometría a partir del texto fuente.
- Control por línea de comandos con salida incremental a un informe JSON y su fichero `.txt` correspondiente.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Reescritura editorial con control de tono: el motor permite transformar un documento hacia una valencia más positiva o negativa con una intensidad concreta, usando los perfiles Restrained o Balanced para ajustar el grado de intervención sin reentrenar el modelo.
- Investigación en interpretabilidad y steering: los parámetros `--axis-top-k`, `--axis-mass` y `--axis-temperature` permiten estudiar qué ejes emocionales concentran la magnitud del desplazamiento y cómo afecta cada uno al texto generado.
- Preprocesado de corpus para análisis de sentimiento: se puede reescribir un conjunto de documentos hacia una forma emocional controlada para generar variantes con valencia conocida y entrenar o evaluar clasificadores con datos aumentados.
- Prototipado de interfaces creativas: el cliente macOS con previsualización 3D permite a diseñadores explorar visualmente el espacio valencia-dirección-intensidad y ajustar la geometría antes de lanzar un trabajo remoto.
- Docencia y experimentación en clústeres académicos: el script de configuración, el test de humo de Slurm y el modo smoke facilitan reproducir el entorno en nodos CUDA asignados y verificar la integridad del motor antes de ejecutar reescrituras.
- Automatización por lotes de reescritura estilística: la CLI con salida incremental a JSON y `.txt` permite procesar documentos de forma desatendida dentro de una asignación GPU, con límites de tiempo y guardas de repetición que evitan ejecuciones runaway.
- Auditoría de robustez del motor: el modo smoke comprueba equivalencia a fuerza cero, inyecciones no nulas y restauración de hooks, útil como test de regresión en CI antes de desplegar cambios en el motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta que siete pruebas de política de CPU y comprobaciones de sintaxis de Python y shell pasaron para esta actualización, y que el modo smoke verifica equivalencia texto/token a fuerza cero, inyecciones no nulas, restauración normal de hooks, restauración de texto base y gradientes de parámetros desactivados. No se aportan métricas de calidad de reescritura, latencia ni throughput.

## Requisitos de hardware

- Inferencia GPU en nodos de cómputo asignados del clúster Virginia Tech ARC; el cliente de escritorio no ejecuta inferencia local.
- El cliente de escritorio requiere macOS 15+ sobre Apple Silicon (firmado por Developer ID y notarizado por Apple, build 2026112202 del 22 de noviembre de 2026).
- Se requiere cuenta ARC y acceso SSH para usar el cliente de escritorio; los pesos del modelo se obtienen en ARC, separados de la descarga de escritorio.
- El motor usa CUDA y PyTorch; la calibración se realiza de nuevo en CUDA en cada ejecución.
- Despliegue mediante `python run_arc.py` dentro de una asignación GPU o mediante `sbatch --account=YOUR_ALLOCATION smoke.sbatch` para el test de humo de Slurm.
- No se especifican VRAM mínima, GPU recomendadas, latencia ni throughput en la información disponible.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. AFFECTOR-ARC no es un modelo de lenguaje comparable por parámetros o benchmarks, sino un motor de activation steering sobre Qwen3.5-0.8B. La información proporcionada no incluye alternativas comparables de la misma categoría ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los valores extremos de `--strength`, `--budget` y `--inertia` pueden provocar fallos de generación; el motor no reduce ni reintenta silenciosamente los valores solicitados.
- El motor no reanuda informes previos: cada ejecución debe usar un nombre de salida distinto.
- El modo smoke no aplica la recuperación de longitud de documento, por lo que sus comprobaciones de equivalencia comparan generaciones en bruto.
- El modo rewrite con guardas de repetición y topes de documento es opt-in; el modo smoke sigue siendo el predeterminado por compatibilidad.
- Solo se declara soporte de inglés (`en`); no se documentan capacidades multilingües.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- No se distribuyen pesos en el repositorio; la inferencia depende de acceso a la infraestructura ARC y de una revisión fijada del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere un proyecto de investigación incipiente sin validación externa publicada.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de calidad de la reescritura.
- El cliente de escritorio está limitado a macOS 15+ en Apple Silicon; no se mencionan builds para Linux o Windows.

## Enlaces

- [Hugging Face: will-taggart/AFFECTOR-ARC](https://huggingface.co/will-taggart/AFFECTOR-ARC)
- [Paper técnico (PDF)](https://huggingface.co/will-taggart/AFFECTOR-ARC/resolve/main/paper/AFFECTOR-ARC.pdf?download=true)
- [Fuente LaTeX del paper](https://huggingface.co/will-taggart/AFFECTOR-ARC/blob/main/paper/AFFECTOR-ARC.tex)
- [ZIP completo del código fuente del paper](https://huggingface.co/will-taggart/AFFECTOR-ARC/resolve/main/paper/AFFECTOR-ARC-source.zip?download=true)
- [Paper en Markdown](https://huggingface.co/will-taggart/AFFECTOR-ARC/blob/main/paper/TECHNICAL_PAPER.md)
- [Figuras y fuente del paper](https://huggingface.co/will-taggart/AFFECTOR-ARC/tree/main/paper)
- [Descarga del cliente macOS (Apple Silicon)](https://huggingface.co/will-taggart/AFFECTOR-ARC/resolve/main/macos/AFFECTOR-ARC-macOS15.zip?download=true)
- [Estado de la release de Apple](https://huggingface.co/will-taggart/AFFECTOR-ARC/blob/main/RELEASE_STATUS.md)
- [Sumas de verificación SHA256](https://huggingface.co/will-taggart/AFFECTOR-ARC/blob/main/SHA256SUMS.txt)
- [Fuente del cliente de escritorio](https://huggingface.co/will-taggart/AFFECTOR-ARC/blob/main/macos/AFFECTOR-ARC-Desktop-source.zip)
- [Manifiesto del motor (ENGINE_MANIFEST.json)](https://huggingface.co/will-taggart/AFFECTOR-ARC/blob/main/ENGINE_MANIFEST.json)
