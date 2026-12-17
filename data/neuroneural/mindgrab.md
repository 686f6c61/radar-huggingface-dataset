# neuroneural/mindgrab

## Resumen

MindGrab es un modelo compacto de *skull stripping* (extracción de cerebro) en 3D, desarrollado por el proyecto BrainChop (neuroneural) y publicado en *NeuroImage* (2026). Resuelve una tarea clásica de neuroimagen: eliminar tejido no cerebral (cráneo, cuero cabelludo, ojos, cuello) de volúmenes de resonancia magnética y tomografía computarizada, de forma agnóstica a la modalidad. Su relevancia radica en que consigue resultados utilizables con tan solo 146.237 parámetros (unos 585 KB en FP32), lo que permite ejecutarlo en segundos en portátiles, clústeres HPC y directamente en el navegador mediante WebGPU/WebGL2 sin subir datos a ningún servidor.

La arquitectura es una 3D MeshNet dilatada sin *skip connections*, con 25 bloques convolucionales ocultos y un clasificador 1×1×1, entrenada para operar sobre volúmenes conformados a una rejilla isotrópica de 256³ a 1 mm. Soporta T1w, T2w, FLAIR, DWI, EPI, MRA, PDw, qT1, CT y PET, y devuelve la máscara y el volumen recortado en el espacio nativo del fichero de entrada. Se distribuye bajo licencia MIT, con pesos en Safetensors, PyTorch y un binario plano embebido en el runtime `brainchop-core`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D MeshNet dilatada sin skip connections (25 bloques conv ocultos + clasificador 1×1×1) |
| Parametros totales | 146.237 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 |
| Idiomas soportados | Inglés (documentación y metadatos); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | Safetensors (27 tensores), PyTorch `.pth`/`.bin`, binario plano embebido en `brainchop-core` y `@brainchop/core` |

## Arquitectura y entrenamiento

MindGrab emplea una red 3D MeshNet con convoluciones dilatadas y sin conexiones de salto. El calendario de dilatación repite cinco ciclos de 16 → 8 → 4 → 2 → 1 con `kernel_size=3`, lo que permite cubrir un campo receptivo amplio con muy pocos canales (15 canales ocultos y 2 clases de salida: fondo y cerebro). La normalización es `GroupNorm(num_groups=15)` sin parámetros afines y la activación es GELU con aproximación racional de tanh. El preprocesamiento conforma la entrada a una rejilla de 256³ a 1 mm isotrópico y aplica normalización por cuantiles 2–98 % con recorte a `[0, 1]`; para CT se recortan antes las unidades Hounsfield a `[0, 100]`.

La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si se aplicó RLHF o DPO (no aplica en un modelo de segmentación). El artículo asociado (Fani et al., *NeuroImage* 2026, DOI 10.1016/j.neuroimage.2026.122074) y el preprint arXiv:2506.11860 contienen la descripción metodológica completa. La salida se genera en la rejilla nativa del volumen de entrada, con los vóxeles no cerebrales puestos a cero y una máscara binaria opcional (`NIFTI_INTENT_LABEL`); las cabeceras NIfTI-1 incluyen la cadena de procedencia `brainchop <version> mindgrab/c9a01490 <backend>`.

## Capacidades

- Segmentación 3D de cerebro (*skull stripping*) sobre volúmenes completos, no por cortes 2D.
- Agnóstico a modalidad: T1w, T2w, FLAIR, DWI, EPI, MRA, PDw, qT1, CT y PET.
- Salida en espacio nativo del fichero de entrada, con máscara binaria opcional y control de borde (`border` en mm, positivo dilata, negativo erosiona).
- Modo CT con recorte de unidades Hounsfield a `[0, 100]` antes de la normalización por cuantiles.
- Ejecución en navegador 100 % cliente mediante WebGPU, con retroceso automático a WebGL2 y a CPU multihilo con WASM.
- Ejecución nativa en CLI (selección automática de Metal, CUDA, HIP o CPU multihilo) y API de Python.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de agente: es exclusivamente un modelo de segmentación de imagen.

## Casos de uso

- Preprocesamiento de pipelines de neuroimagen en investigación: eliminar cráneo y tejido no cerebral antes de registro, segmentación de tejidos o análisis morfométrico, con la ventaja de ejecutarse en CPU o GPU modesta sin dependencias de ML pesadas.
- Procesado de estudios multicéntricos y multimodales: al ser agnóstico a modalidad, un mismo modelo sirve para T1w, T2w, FLAIR, DWI, EPI, MRA, PDw, qT1, CT y PET, lo que simplifica el mantenimiento de pipelines heterogéneos.
- Anonimización y reducción de datos antes de compartir: la máscara de cerebro permite recortar información identificable (rostro, cráneo) en volúmenes destinados a repositorios públicos o colaboraciones.
- Demos interactivas y docencia en el navegador: el modelo se ejecuta íntegramente en el cliente vía WebGPU/WebGL2, sin subir datos, lo que permite enseñar *skull stripping* sobre imágenes reales en un portátil o incluso en un móvil compatible.
- Integración en aplicaciones web clínicas o de investigación: el paquete npm `@brainchop/core` permite añadir la segmentación a un visor NIfTI en el navegador mediante un Web Worker, sin backend.
- Procesado por lotes en HPC: el binario nativo de `brainchop` selecciona Metal, CUDA, HIP o CPU multihilo automáticamente, lo que facilita ejecutar miles de volúmenes en clústeres sin instalar PyTorch.
- Validación y control de calidad de estudios de CT: con `--ct` y `--border`, el modelo recorta unidades Hounsfield y ajusta el borde de la máscara, útil para comprobar cobertura craneal antes de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas de métricas (Dice, Jaccard, etc.) frente a otros métodos; los datos de evaluación deben consultarse en el artículo de *NeuroImage* (DOI 10.1016/j.neuroimage.2026.122074) y en el preprint arXiv:2506.11860.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 146.237 parámetros en FP32 los pesos ocupan unos 585 KB, y el cuello de botella es la memoria del volumen de trabajo (rejilla de 256³ a 1 mm, es decir, 16,7 millones de vóxeles por canal), no los pesos.
- GPU recomendadas: no se especifican modelos concretos; el runtime selecciona automáticamente Metal (Apple), CUDA (NVIDIA) y HIP (AMD), con retroceso a CPU multihilo.
- Cabe en GPU de consumo: sí, por tamaño de modelo; el límite práctico es la memoria necesaria para el volumen 256³ y las activaciones intermedias, no los parámetros.
- Opciones de despliegue: CLI nativa vía PyPI (`pip install brainchop`) o Homebrew; API de Python (`import brainchop`); paquete npm `@brainchop/core` para navegador (WebGPU, WebGL2 y WASM); carga directa de `model.safetensors` con `safetensors.torch`.
- Latencia y throughput: la model card indica que el modelo procesa volúmenes "en segundos" en portátiles, escritorios, clústeres HPC y navegador, pero no publica cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindGrab (neuroneural) | 146.237 | Volumen 256³ a 1 mm | T1w, T2w, FLAIR, DWI, EPI, MRA, PDw, qT1, CT, PET | MIT | Hugging Face, PyPI, npm, Homebrew |
| Otros métodos de skull stripping (p. ej. BET, ROBEX, HD-BET) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos verificables de parámetros, contexto, rendimiento ni licencia de alternativas concretas, por lo que no se incluye una comparación cuantitativa. La comparación cualitativa relevante es que MindGrab es agnóstico a modalidad y ejecutable en navegador, rasgos que la model card atribuye al proyecto BrainChop sin detallar comparaciones frente a otras herramientas.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación y educativo: MindGrab no está aprobado ni certificado como dispositivo médico para diagnóstico clínico ni planificación de tratamiento.
- En volúmenes de CT es obligatorio activar el modo CT (`--ct`, `ct=True`, `ct: true`) para recortar las unidades Hounsfield a `[0, 100]` antes de la normalización por cuantiles; omitirlo degrada la segmentación.
- La entrada se conforma a una rejilla de 256³ a 1 mm isotrópico, por lo que volúmenes con resoluciones o campos de visión muy distintos requieren remuestreo previo; la salida se devuelve en espacio nativo.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de falsos positivos o negativos en la máscara, especialmente en patologías que alteran la anatomía o en volúmenes con artefactos.
- No se documentan sesgos demográficos ni evaluaciones por subgrupos en la información disponible.
- El modelo solo procesa imagen; no admite prompts, texto ni tool calling.
- La licencia MIT permite uso comercial, pero la advertencia de "no dispositivo médico" limita su uso en contextos clínicos regulados.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica adopción aún incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/neuroneural/mindgrab
- Demo WebGPU: https://huggingface.co/spaces/neuroneural/mindgrab
- Proyecto BrainChop: https://brainchop.org
- Artículo (*NeuroImage*, 2026): https://www.sciencedirect.com/science/article/pii/S1053811926003897
- DOI: https://doi.org/10.1016/j.neuroimage.2026.122074
- PubMed (PMID: 42331200): https://pubmed.ncbi.nlm.nih.gov/42331200/
- Preprint / HF Paper Page (arXiv:2506.11860): https://huggingface.co/papers/2506.11860
- Runtime y paquetes: https://github.com/neuroneural/brainchop-core
- PyPI: https://pypi.org/project/brainchop/
- npm: https://www.npmjs.com/package/@brainchop/core
- Aplicación web: https://github.com/neuroneural/brainchop
