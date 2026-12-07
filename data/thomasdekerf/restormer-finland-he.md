# thomasdekerf/restormer-finland-he

## Resumen

Restormer-finland-he es un checkpoint de inferencia para tinción virtual (virtual staining) en histopatología: transforma imágenes de tejido sin teñir en campo claro RGB en imágenes equivalentes teñidas con hematoxilina-eosina (H&E). Lo publica el usuario thomasdekerf como parte de su benchmark de tinción virtual, y adapta la arquitectura Restormer original (Zamir et al., 2021) a un protocolo de entrenamiento específico sobre un conjunto de datos finlandés. No es un modelo clínico validado ni una release oficial de los autores de Restormer.

El modelo es deliberadamente compacto: 26.126.644 parámetros (unos 26,1 M) y un repositorio de 0,1 GB, lo que permite ejecutar la inferencia en CPU o en una GPU de consumo sin infraestructura especial. La entrada se recorta a un parche central de 256×256 píxeles y la salida conserva la activación nativa del modelo en FP32, con orden de canales R/G/B.

Su relevancia es doble: por un lado, ofrece un punto de partida reproducible y ligero para experimentar con tinción virtual sin depender de pesos cerrados; por otro, documenta de forma explícita el contrato de entrada/salida, las métricas de validación y las limitaciones de uso, algo poco habitual en releases de investigación de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Restormer (transformer con atención por canales, adaptación de la arquitectura de Zamir et al., 2021) |
| Parámetros totales | 26.126.644 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada fija de 256×256 tras recorte central |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | BSD-3-Clause para los pesos; licencia propia del loader/CLI en `LOADER_LICENSE.txt`; código de arquitectura sujeto a sus licencias upstream |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Restormer es un transformer diseñado para restauración de imágenes que aplica atención a lo largo de la dimensión de canales en lugar de la espacial, lo que reduce el coste computacional con resoluciones altas. En esta release la arquitectura se ha adaptado y entrenado específicamente para el par sin teñir → H&E del dataset finlandés, con un pipeline de imagen a imagen. El checkpoint conserva el estado completo de inferencia, incluidas las estadísticas de BatchNorm y los buffers de atención, dentro del fichero safetensors.

El entrenamiento se realizó sobre el conjunto de datos finlandés referenciado en la model card (licencia CC BY 4.0) y el checkpoint se seleccionó sobre la validación completa (5979 tiles). No se documentan en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplicables en un modelo de imagen). La model card advierte que esta ejecución histórica no afirma la "qualification" de adecuación del esquema nativo posterior, y que la comparación de métricas solo es válida con el mismo dataset, marcador, manifiesto y protocolo.

## Capacidades

- Traducción de imagen a imagen: convierte tejido sin teñir en campo claro RGB a una imagen H&E sintética en orden R/G/B.
- Entrada con contrato estricto: RGB de 3 canales, valores convertidos a float32 /255, recorte central de 256×256 píxeles.
- Salida en FP32 con activación nativa del modelo, más un `.npy` HWC float32 recortado a [0,1] y un `.raw.npy` sin modificar.
- Inferencia en CPU por defecto y en GPU CUDA opcional (`--device cuda`).
- Interfaz programática: `load_model`, `prepare_array` y `predict_tensor` desde `inference.py`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en tinción virtual: permite reproducir el pipeline sin teñir → H&E sobre el dataset finlandés y comparar contra otras arquitecturas con el mismo protocolo, gracias a la release ligera y al manifiesto documentado.
- Prototipado de pipelines de histopatología computacional: al caber en CPU y ocupar 0,1 GB, se puede integrar en notebooks o entornos de laboratorio sin GPU dedicada para validar el contrato de entrada/salida antes de escalar.
- Docencia y formación técnica: sirve para explicar el funcionamiento de un transformer de restauración aplicado a imagen médica, con pesos abiertos y código de inferencia incluido.
- Pruebas de reproducibilidad de software: la model card documenta comprobaciones bit a bit entre el forward nativo congelado y el paquete compacto en CPU, lo que lo hace útil como fixture de test en CI para pipelines de imagen médica.
- Evaluación comparativa de benchmarks: con métricas LPIPS, SSIM y PSNR publicadas sobre 5979 tiles de validación, se puede usar como baseline en estudios que comparen métodos de tinción virtual.
- Generación de pares sintéticos para aumento de datos en investigación: las imágenes H&E sintéticas pueden alimentar experimentos de aumento de datos, siempre que se traten como datos de investigación y no como equivalentes a tinciones reales.
- Integración en herramientas de anotación o previsualización: la CLI genera un PNG RGB de escala fija que facilita revisar visualmente la salida antes de un análisis cuantitativo.

## Benchmarks y rendimiento

Resultados de validación completa publicados en la model card (5979 tiles):

| Tiles de validación completa | LPIPS ↓ | SSIM ↑ | PSNR dB ↑ |
|---:|---:|---:|---:|
| 5979 | 0,311126 | 0,787151 | 26,3168 |

La model card indica que los resultados de TEST se reportan por separado y no se usaron para seleccionar el checkpoint. No se proporcionan comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 26,1 M de parámetros y entrada de 256×256, el modelo cabe holgadamente en cualquier GPU de consumo (por debajo de 1 GB en FP32 para los pesos, más activaciones).
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1060 son suficientes.
- CPU: la inferencia funciona en CPU por defecto, lo que permite ejecutarla en portátiles sin GPU.
- Opciones de despliegue: el paquete incluye `predict.py` e `inference.py` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada. Como referencia cualitativa, la arquitectura base Restormer (Zamir et al., 2021) es el punto de comparación natural, pero esta release está adaptada y entrenada para un dataset y marcador concretos, por lo que no es directamente intercambiable con otros checkpoints de tinción virtual.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| restormer-finland-he | 26,1 M | 256×256 | BSD-3-Clause | Hugging Face |
| Restormer original (referencia) | no disponible en la información | no disponible | licencia upstream | GitHub swz30/Restormer |
| Otros modelos de tinción virtual | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No validado para diagnóstico, toma de decisiones clínicas ni uso en escáneres, tinciones o poblaciones de pacientes distintos de los del dataset de entrenamiento.
- Los pesos son específicos del marcador: no se deben sustituir por pesos de otro marcador.
- No se usa normalización por imagen ajustada; el contrato de entrada (RGB, float32 /255, recorte central 256×256) debe respetarse estrictamente.
- La model card advierte que las comprobaciones de galería son fixtures de software comprimidos y no validan precisión biológica ni graduación del marcador.
- No se incluyen optimizador, scheduler, identificadores de pacientes, manifiestos ni imágenes de tejido en la release.
- La licencia BSD-3-Clause aplica a los tensores entrenados; el loader/CLI tiene su propia licencia y el código de `model_code/` conserva sus licencias upstream. Es necesario retener los avisos y la atribución del dataset (CC BY 4.0).
- Riesgo de alucinación visual: al ser un modelo generativo de imagen, puede producir texturas o patrones no presentes en el tejido original; no debe interpretarse como una tinción real.
- Sin soporte multilingüe ni de texto: no es adecuado para tareas de lenguaje, agentes o razonamiento.
- La model card indica que la "qualification" de adecuación del esquema nativo posterior no se afirma para esta ejecución histórica.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/restormer-finland-he
- Paper de arquitectura: https://arxiv.org/abs/2111.09881
- Implementación original: https://github.com/swz30/Restormer
- Dataset: https://etsin.fairdata.fi/dataset/4be10dd9-b0f8-401a-a74b-7dfe154d0b38
- Benchmark: https://thomasdekerf.github.io/virtual-staining-benchmark/
