# snupilab/ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0

## Resumen

ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0 es un modelo de investigación publicado por el laboratorio snupilab en Hugging Face, orientado a robótica (pipeline `robotics`) y etiquetado con los identificadores `rep4act` y `actiondit`. Por el nombre y las etiquetas, se trata de un modelo de difusión para políticas de acción (Action Diffusion Transformer) construido sobre una arquitectura multimodal MMDiT asimétrica, preentrenado sobre un conjunto de 100.000 muestras con la semilla 0. El repositorio contiene 5.840.181.793 parámetros en formato safetensors (aproximadamente 5,84 mil millones, pese al sufijo "4B" del nombre) y ocupa 19,7 GB.

El modelo no dispone de model card pública con especificaciones detalladas: la información disponible se limita a los metadatos del repositorio de Hugging Face. No se publican datos sobre arquitectura interna, longitud de contexto, composición del dataset de entrenamiento, idiomas soportados ni licencia. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Su relevancia es acotada y experimental: se trata de un checkpoint de preentrenamiento de un proyecto de investigación en robótica, con cero descargas y cero likes en el momento de redactar esta ficha, y sin benchmarks publicados. Es adecuado para investigadores que quieran reproducir o continuar el trabajo del laboratorio, no para uso en producción sin una evaluación previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, ActionDiT sobre MMDiT asimétrico; sin confirmar en model card) |
| Parametros totales | 5.840.181.793 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 19,7 GB |
| Pipeline declarado | robotics |
| Acceso | restringido (gated) |
| Semilla de preentrenamiento | 0 |
| Volumen de preentrenamiento | 100k muestras (segun el nombre del checkpoint) |

## Arquitectura y entrenamiento

No se ha publicado información técnica sobre la arquitectura en la información disponible. El nombre del checkpoint sugiere un modelo de difusión para acciones (ActionDiT) con un backbone multimodal MMDiT de configuración asimétrica, preentrenado sobre 100.000 muestras con semilla 0. Las etiquetas del repositorio (`rep4act`, `actiondit`, `pretraining`, `robotics`) apuntan a un uso como extractor o generador de políticas de acción para control robótico, pero no se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste fino supervisado.

Tampoco se detallan innovaciones técnicas concretas (mecanismos de atención, estrategias de difusión, esquemas de condicionamiento multimodal) más allá de lo que sugiere el propio nombre del modelo. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de acciones para control robótico: el pipeline declarado es `robotics`, lo que indica que la salida esperada son acciones o trayectorias, no texto.
- Preentrenamiento base: al ser un checkpoint "Pretrained", está pensado como punto de partida para ajuste fino posterior en tareas concretas.
- Procesamiento multimodal: el nombre "MMDiT" sugiere entrada multimodal (posiblemente visión y estado proprioceptivo), aunque no se confirma en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en políticas de difusión para robótica: usar el checkpoint como inicialización para ajuste fino en tareas de manipulación o navegación, aprovechando el preentrenamiento sobre 100k muestras.
- Reproducción de experimentos: al incluir la semilla 0 en el nombre, permite reproducir el entrenamiento del laboratorio snupilab si se dispone del dataset y del código (no publicados en la información disponible).
- Ablaciones controladas: comparar variantes asimétricas de MMDiT frente a configuraciones simétricas en el mismo régimen de preentrenamiento.
- Extracción de representaciones: si el modelo sigue el patrón habitual de los DiT multimodales, podría emplearse como backbone congelado para features en tareas downstream de robótica.
- Benchmarking interno de políticas: servir como baseline de referencia en evaluaciones propias de imitación o refuerzo, siempre que se valide su comportamiento.
- Docencia y formación: estudio de arquitecturas de difusión aplicadas a acción, dado que el checkpoint es de acceso restringido pero disponible para investigación.

No se recomienda su uso en producción sin una evaluación exhaustiva, dado que no hay benchmarks ni model card técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 23,4 GB solo para pesos (5,84 mil millones de parámetros × 4 bytes), más activaciones y buffers.
- VRAM estimada en bf16/fp16: aproximadamente 11,7 GB para pesos, más overhead de activaciones.
- Cuantización: no se documentan variantes cuantizadas; en teoría, una cuantización a 8 bits reduciría los pesos a unos 5,8 GB y a 4 bits a unos 2,9 GB, pero requeriría convertir los safetensors manualmente.
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o A100 40 GB cubrirían los pesos con margen para activaciones moderadas; para fp32 se recomienda A100 80 GB o H100.
- ¿Cabe en GPU de consumo? Sí, en fp16 cabe en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización manual a 8 bits.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robótica con pesos safetensors, lo habitual sería cargarlo con PyTorch y `transformers` o con el código propio del proyecto `rep4act`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría (políticas de difusión para robótica como Diffusion Policy, RDT-1B o π0), ya que no se publican benchmarks ni detalles de arquitectura de este checkpoint. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ActionDiT-Asymmetric-MMDiT-4B (este) | 5,84 mil millones | no disponible | no disponible | gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de model card técnica: no se documentan arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad con rigor.
- Licencia no disponible: no se puede confirmar el uso comercial; al estar gated, es imprescindible revisar las condiciones en Hugging Face antes de cualquier despliegue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas de robótica.
- Riesgo de sobreajuste al dataset de preentrenamiento: 100k muestras es un volumen modesto para un modelo de 5,84 mil millones de parámetros; el comportamiento fuera de la distribución de entrenamiento es incierto.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la ficha, sin issues ni discusiones públicas que permitan contrastar experiencias.
- Sesgos: no disponibles, pero al ser un modelo robótico, los sesgos provendrían de la distribución del dataset de demostraciones, que no se documenta.
- Alucinación: en el contexto de políticas de acción, el riesgo se traduce en acciones fuera de distribución o inseguras; se recomienda validación en simulación antes de desplegar en hardware real.
- Restricciones de contexto o idioma: no disponibles.
- Caveat de producción: no usar sin ajuste fino específico de la tarea y sin evaluación de seguridad en el robot objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0
- Repositorio del proyecto `rep4act`: no disponible en la información proporcionada
- Paper o blog del laboratorio snupilab: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible en la información proporcionada
