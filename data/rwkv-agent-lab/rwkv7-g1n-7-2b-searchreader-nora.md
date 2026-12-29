# RWKV-Agent-Lab/RWKV7-G1n-7.2B-SearchReader-NoRA

## Resumen

RWKV7-G1n-7.2B-SearchReader-NoRA (denominado "SearchStudio NoRA" en la model card) es un paquete de adaptadores NoRA de rango 64 publicados por RWKV-Agent-Lab sobre el modelo base RWKV-7 G1N de 7.200 millones de parámetros con ventana de contexto de 65.536 tokens. No es un modelo completo, sino un conjunto de proyecciones lineales en BF16 (192 proyecciones repartidas en las 32 capas) que se fusionan sobre el checkpoint base `rwkv7-g1n-7.2b-20261212-ctx65536.pth` para especializarlo en tareas de recuperación web, grounding, verificación cruzada de fuentes y síntesis estructurada.

El adaptador está diseñado para el proyecto RWKV-SearchReader y su modo "SearchStudio", orientado a agentes de búsqueda y fact-checking con citas verbatim. Según la model card, el entrenamiento se realizó por continuación pura ("0% world-knowledge memorization"), de modo que el modelo no memoriza conocimiento del mundo sino que aprende a enlazar, citar y verificar información recuperada. La relevancia actual reside en que demuestra que un adaptador ligero (288 MiB) sobre una arquitectura de atención lineal puede alcanzar un 77,31 % de F-score en Chinese-SimpleQA frente al 30,50 % del base en modo closed-book, lo que supone una mejora de 46,81 puntos porcentuales.

El repositorio incluye dos variantes: `SearchStudio NoRA` (predeterminada en la rama `main`) y `SearchReader v3 NoRA` como archivo heredado compatible. La licencia es Apache 2.0 y los idiomas declarados son chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (atención lineal / RNN lineal, no transformer clásico) |
| Parámetros totales | 7.200 millones (modelo base RWKV7-G1n-7.2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (ctx65536) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (adaptador NoRA de 288,13 MiB; base `.pth` de 13,41 GiB); conversión a safetensors vía `transformers-rwkv` |
| Rango del adaptador | r=64, alpha=64, scale=1.0 (192 proyecciones BF16 en 32 capas) |
| Librería | rwkv-lightning-cuda |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | BlinkDL/rwkv7-g1; RWKV/RWKV7-G1n-7.2B-20261212 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia RWKV-7 G1N, una arquitectura de atención lineal recurrente (RNN lineal) que sustituye la atención cuadrática de los transformers por un mecanismo de estado lineal, lo que permite una inferencia con coste de memoria constante respecto a la longitud de secuencia. El adaptador NoRA se compone de 192 proyecciones lineales en BF16 distribuidas en las 32 capas del modelo, con rango 64 y factor de escala 1.0, empaquetadas en un único archivo `.pth` con verificación SHA-256 del base embebida en `archive/nora.json`.

Según la model card, el entrenamiento se realizó "por continuación pura" (pure continuation), con un 0 % de memorización de conocimiento del mundo y un 100 % de foco en recuperación, grounding, enlace de citas, verificación cruzada entre fuentes y síntesis estructurada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los tags indican integración con un "deepseek-harness" y flujos de tool-use, RAG y fact-checking.

## Capacidades

- Recuperación web y grounding: el adaptador está especializado en enlazar respuestas con fuentes recuperadas y mantener citas verbatim.
- Verificación cruzada de fuentes y fact-checking en tres vías (3-way Claim Fact-Check) con citas literales.
- Síntesis estructurada: generación de matrices de comparación, informes ejecutivos de cuatro secciones y briefings multi-versión.
- Soporte de tool calling y uso de herramientas en el contexto de agentes de búsqueda (SearchStudio / SearchReader).
- Razonamiento multi-paso y multi-hop: la model card reporta evaluación en Bamboogle (125 casos, 2 saltos) y en una suite de routing DSH de 594 casos.
- Ejecución concurrente de agentes: la demo muestra un grafo de 7 nodos con pico de 4 ejecuciones concurrentes.
- Capacidades multilingües limitadas a chino e inglés.
- Modo de razonamiento con etiquetas think (la model card muestra trazas de razonamiento en las demos).
- No se declaran capacidades de visión, audio ni generación de imagen.

## Casos de uso

- **Agentes de búsqueda web con citas verificables**: el adaptador fuerza que cada afirmación quede ligada a una fuente recuperada y a una cita verbatim, lo que resulta adecuado para asistentes de investigación que deben mostrar procedencia. Su contexto de 65.536 tokens permite arrastrar varios documentos largos en una misma conversación.
- **Fact-checking automatizado de afirmaciones**: el modo Parallel Studio de tres vías compara una afirmación contra varias fuentes y emite un veredicto con citas literales; encaja en redacciones, verificadores de medios o pipelines de control de calidad documental.
- **Cuadernos de investigación centrados en fuentes (Source-Centric Research Notebook)**: el modelo puede mantener un cuaderno donde cada nota enlaza con su documento de origen, útil para analistas que consolidan información de múltiples fuentes en un único espacio de trabajo.
- **Matrices de comparación multi-documento**: la demo de 12 slots en 1,8 s sugiere que el modelo puede extraer campos de varios documentos y alinearlos en una tabla comparativa, aplicable a licitaciones, comparativas de productos o revisión de literatura.
- **Informes ejecutivos automáticos**: la generación de briefings de cuatro secciones a partir de fuentes recuperadas encaja en flujos de business intelligence donde se necesita un resumen estructurado y trazable.
- **RAG con control de especificidad**: la model card reporta un 95,89 % de especificidad "non-search" en la suite DSH, lo que indica que el modelo evita búsquedas innecesarias; es adecuado para asistentes que deben decidir cuándo consultar la web y cuándo responder directamente.
- **Integración en pipelines de CI/CD documental**: el adaptador puede fusionarse sobre el base y servirse con `irwkv` o `rwkv-lightning-cuda`, lo que permite desplegar un verificador de documentación técnica en un pipeline de integración.

## Benchmarks y rendimiento

| Benchmark | G1N 7.2B Base (closed-book) | SearchStudio NoRA (web_only) | Ganancia vs base |
|---|---:|---:|---:|
| Chinese-SimpleQA (400 casos estratificados, F-score) | 30,50 % | 77,31 % | +46,81 pp |
| Chinese-SimpleQA (SubEM estricto) | 2 % (dato truncado en la model card) | no disponible | no disponible |
| Bamboogle (125 casos, 2-hop) | no disponible | 52,00 % Cover-EM / 54,40 % Judge Acc | no disponible |
| Suite DSH routing (594 casos held-out) | no disponible | 91,41 % | no disponible |
| DSH especificidad non-search | no disponible | 95,89 % | no disponible |

En Chinese-SimpleQA el adaptador reporta además 76,25 % de acierto bruto y 78,41 % de CGA, con 85,07 % cuando se realiza búsqueda. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- **VRAM del modelo base**: el checkpoint base `rwkv7-g1n-7.2b-20261212-ctx65536.pth` ocupa 13,41 GiB en disco; en BF16 la inferencia requiere del orden de 14-16 GB de VRAM, aunque la model card no publica cifras exactas.
- **VRAM del adaptador**: el archivo NoRA ocupa 288,13 MiB y se fusiona sobre el base; no añade requisitos significativos de memoria.
- **GPU recomendadas**: no se especifican en la información disponible. Por tamaño, el modelo es apto para GPU de 16 GB o superiores (RTX 4090, A100 40/80 GB, H100), pero esta recomendación es una estimación y no un dato de la model card.
- **Consumer GPU**: probablemente cabe en una RTX 4090 con cuantización, pero la información proporcionada no detalla tipos de cuantización ni requisitos por GPU.
- **Despliegue**: la librería declarada es `rwkv-lightning-cuda`. Para `irwkv` es obligatorio fusionar primero el adaptador NoRA sobre el `.pth` base y convertir el resultado con `transformers-rwkv/temp/rwkv_pth2st.py` a safetensors antes de ejecutar `irwkv serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. La model card menciona 1,8 s para una matriz de 12 slots en la demo, pero no es una medida de throughput general.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-7.2B-SearchReader-NoRA (este) | 7.200 M (base) + adaptador r=64 | 65.536 | RWKV-7 lineal, adaptador NoRA | Apache 2.0 | Hugging Face, 0 descargas |
| RWKV7-G1n-7.2B base (BlinkDL/rwkv7-g1) | 7.200 M | 65.536 | RWKV-7 lineal | no disponible en la información | Hugging Face |
| SearchReader v3 NoRA (archivo heredado en este repo) | 7.200 M (base) + adaptador r=64 | 65.536 | RWKV-7 lineal, adaptador NoRA | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparativas con modelos de otras familias (Llama, Qwen, Mistral, etc.), por lo que no es posible establecer una comparación cuantitativa fuera de la familia RWKV-7.

## Limitaciones y advertencias

- **Es un adaptador, no un modelo autónomo**: requiere el checkpoint base `rwkv7-g1n-7.2b-20261212-ctx65536.pth` (13,41 GiB) y la verificación SHA-256 del base; sin él no funciona.
- **Incompatibilidad con `irwkv` directo**: `irwkv` no carga adaptadores `.pth` de `rwkv_lightning_cuda`; es obligatorio fusionar y convertir a safetensors antes de servir.
- **Idiomas limitados**: solo chino e inglés; no se declara soporte de castellano ni de otros idiomas.
- **Foco exclusivo en búsqueda y grounding**: el entrenamiento por continuación pura con 0 % de conocimiento del mundo implica que el modelo no debe usarse como fuente de conocimiento cerrado; fuera de tareas de recuperación su rendimiento puede degradarse.
- **Riesgo de alucinación en citas**: aunque el adaptador está entrenado para citas verbatim y verificación cruzada, no se aportan datos de tasa de citas falsas ni de robustez ante fuentes contradictorias.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas en la model card.
- **Madurez**: el repositorio registra 0 descargas y 0 likes, y las fechas de creación y actualización son de diciembre de 2026; se trata de un artefacto reciente sin validación comunitaria.
- **Datos incompletos**: no se publican tipos de cuantización, número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO.
- **Benchmark truncado**: el dato de SubEM en Chinese-SimpleQA aparece cortado en la model card ("2") y no puede citarse con fiabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-G1n-7.2B-SearchReader-NoRA
- Adaptador SearchStudio NoRA (r64): https://huggingface.co/RWKV-Agent-Lab/RWKV7-G1n-7.2B-SearchReader-NoRA/blob/main/rwkv7-g1n-7.2b-searchstudio-nora-r64.pth
- Descarga directa del adaptador: https://huggingface.co/RWKV-Agent-Lab/RWKV7-G1n-7.2B-SearchReader-NoRA/resolve/main/rwkv7-g1n-7.2b-searchstudio-nora-r64.pth
- Proyecto RWKV-SearchReader: https://github.com/w1c2j3/RWKV-SearchReader
- Modelo base BlinkDL/rwkv7-g1: https://huggingface.co/BlinkDL/rwkv7-g1
- Servidor irwkv: https://github.com/rwkv-org/irwkv
