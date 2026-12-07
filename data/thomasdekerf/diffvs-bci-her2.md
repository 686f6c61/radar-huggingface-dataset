# thomasdekerf/diffvs-bci-her2

## Resumen

diffvs-bci-her2 es un modelo de tinción virtual (virtual staining) para histopatología que transforma imágenes de tejido teñidas de forma convencional en imágenes sintéticas correspondientes al marcador inmunohistoquímico HER2. Lo publica el usuario thomasdekerf en Hugging Face y se apoya en la arquitectura DiffVS de Oh et al. (AAAI 2026), un modelo de difusión construido sobre la inicialización de Stable Diffusion 2.1 base. El repositorio no redistribuye el código original del autor, sino un estado de inferencia entrenado y seleccionado para el benchmark BCI, junto con un cargador propio que reconstruye la arquitectura original de forma estricta.

El modelo resuelve un problema concreto de patología computacional: evitar la tinción física de HER2 (un marcador relevante en la clasificación de cáncer de mama) generando una imagen equivalente a partir de una tinción base. Con 949.577.131 parámetros (~950 M) y un pipeline de image-to-image, está pensado para investigación, no para uso clínico.

Su relevancia es doble: por un lado, aplica difusión latente a una tarea biomédica concreta; por otro, su empaquetado es inusualmente riguroso (hashes de checkpoints, verificación bit a bit de la reproducción en FP32 y evaluación sobre un conjunto de validación de n=585). La licencia es restrictiva y encadenada a términos no comerciales del dataset BCI y a la licencia CreativeML Open RAIL++-M de SD 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión image-to-image basado en DiffVS (UNet + VAE de Stable Diffusion 2.1 base) |
| Parametros totales | 949.577.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors FP32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | other (términos del publicador en LICENSE y WEIGHTS_LICENSE.txt; CreativeML Open RAIL++-M para la base SD 2.1; BCI con términos no comerciales) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DiffVS: un pipeline de difusión con UNet y VAE heredados de Stable Diffusion 2.1 base (sd2-community/stable-diffusion-2-1-base), adaptado a la traducción entre dominios de tinción histológica. La inferencia opera en modo RGB de origen con un VAE entrenado, un marcador HER2 aprendido y una única evaluación del denoiser de segunda etapa con timestep 999 y semilla 2042. La configuración de 25 pasos corresponde a la primera etapa del pipeline, no a la etapa dos. En inferencia no se codifica ninguna imagen objetivo.

El entrenamiento se realizó sobre el benchmark BCI (bupt-ai-cz/BCI) y el estado publicado es el checkpoint seleccionado por rendimiento en validación. La model card no detalla el número de tokens ni la composición exacta del dataset, pero sí indica que el TEST no participó en la selección del modelo. El repositorio conserva los hashes de los checkpoints seleccionados en config.json y weight_export.json, y verifica que la recarga estricta del estado reproduce el resultado FP32 bit a bit. No se distribuyen optimizador, pickles de reanudación ni imágenes de tejido.

## Capacidades

- Traducción de imágenes de tejido teñido a una representación sintética del marcador HER2 (tinción virtual).
- Procesamiento de imágenes RGB uint8 normalizadas por 255, con recorte central fijo de 256×256 y sin reescalado.
- Salida en formato HWC float32 en el orden de canales declarado, recortada a [0,1], con preservación del forward nativo sin modificar en prediction.raw.npy.
- Inferencia en CPU por defecto y en GPU CUDA compatible mediante `--device cuda`.
- Reproducibilidad determinista verificada (recarga estricta del estado y reproducción bit a bit en FP32).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen.

## Casos de uso

- Investigación en tinción virtual: generar imágenes HER2 sintéticas a partir de tinciones base para estudiar la correlación entre dominios sin consumir reactivos ni tejido adicional.
- Aumento de datasets de patología: producir pares tinción base / HER2 sintética para entrenar o validar otros modelos de clasificación, con la cautela de que las imágenes generadas no son mediciones reales.
- Validación de pipelines de imagen médica: usar el modelo como referencia reproducible (resultado FP32 bit a bit) en pruebas de integración de sistemas de procesamiento histológico.
- Docencia y divulgación: ilustrar el concepto de tinción virtual y de modelos de difusión aplicados a histopatología con un pipeline autocontenido y verificable.
- Benchmarking de métodos de difusión: comparar arquitecturas de image-to-image sobre el protocolo BCI usando las métricas LPIPS, SSIM y PSNR publicadas.
- Prototipado de herramientas de apoyo al patólogo: explorar interfaces que muestren una estimación sintética de HER2 antes de la tinción real, siempre en entorno de investigación y sin valor diagnóstico.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de validación completo (n=585), en FP32:

| Metrica | Valor |
|---|---|
| LPIPS | 0.705616 |
| SSIM | 0.567428 |
| PSNR | 19.452657 |

El modelo se retuvo en la frontera de Pareto LPIPS/SSIM/PSNR del conjunto VAL completo bajo el mismo protocolo. El TEST no se usó para seleccionar el modelo. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~950 M parámetros en FP32, los pesos ocupan aproximadamente 3,8 GB; en FP16 unos 1,9 GB. A ello hay que sumar la memoria de activaciones del UNet y del VAE durante el forward.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060/4060 y superiores); A100 o H100 no son necesarias para una sola imagen de 256×256.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, así como en GPUs de 8 GB en FP16.
- Opciones de despliegue: el repositorio incluye `predict.py` (CLI) con soporte CPU y CUDA; requiere el código original de DiffVS obtenido por separado (`--author-source`) y una instalación de PyTorch compatible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffvs-bci-her2 | 949.577.131 | Difusión image-to-image (DiffVS) | no aplicable | other (restrictiva, no comercial por BCI) | Hugging Face, requiere código del autor por separado |
| DiffVS original (Oh et al., AAAI 2026) | no disponible | Difusión image-to-image | no aplicable | sin licencia explícita en el árbol fijado | GitHub hvcl/DiffVS |
| Stable Diffusion 2.1 base | ~865 M (UNet) + VAE | Difusión texto-imagen | 77 tokens de prompt | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de otros modelos de tinción virtual comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva y encadenada: los términos del publicador, la licencia CreativeML Open RAIL++-M de la base y los términos no comerciales del dataset BCI limitan el uso comercial; hay que revisar LICENSE, WEIGHTS_LICENSE.txt y LOADER_LICENSE.txt antes de cualquier despliegue.
- Dependencia externa obligatoria: el código de arquitectura del autor (hvcl/DiffVS, commit e86346359f7985adc7b395e9d86cdf2c6d32d40c) no se redistribuye y su árbol no tiene licencia explícita; hay que obtenerlo y usarlo bajo sus permisos aplicables.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir estructuras histológicas plausibles pero inexistentes; las imágenes sintéticas no deben interpretarse como mediciones reales ni usarse con fines diagnósticos.
- Restricciones de entrada: requiere RGB uint8 normalizado por 255, mínimo 256×256 tras remuestreo físico, recorte central fijo de 256×256 y sin reescalado, lo que limita su uso con imágenes de otras resoluciones o formatos.
- Sesgos: no documentados en la información disponible; el entrenamiento se limita al benchmark BCI, por lo que la generalización a otros escáneres, laboratorios o protocolos de tinción es incierta.
- Validación acotada: las métricas publicadas corresponden a un único conjunto de validación (n=585); no hay estudio de rendimiento en heldout independiente más allá de las comprobaciones de portabilidad software.
- Sin soporte de texto, idiomas ni agentes: no es adecuado para tareas de NLP ni de razonamiento simbólico.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/diffvs-bci-her2
- Código original DiffVS (commit fijado): https://github.com/hvcl/DiffVS/tree/e86346359f7985adc7b395e9d86cdf2c6d32d40c
- Paper DiffVS (Oh et al., AAAI 2026): no disponible como enlace directo en la información proporcionada
- Dataset BCI: https://github.com/bupt-ai-cz/BCI
- Stable Diffusion 2.1 base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
