# zengarden/tinyexp-cifar10

## Resumen

TinyExp CIFAR-10 es una colección de tres generadores de imágenes condicionales por clase, entrenados desde cero con la librería TinyExp del grupo HKUST-SAIL. El modelo no genera imágenes a partir de texto libre: recibe una de las diez etiquetas de CIFAR-10 y produce una imagen RGB de 32x32 píxeles. Su interés no reside en la calidad de las muestras, sino en servir como banco de pruebas reproducible para comparar tres paradigmas de generación (DDPM, Flow Matching e Improved MeanFlow) bajo un mismo protocolo de entrenamiento y con un coste computacional mínimo.

Los tres checkpoints comparten el mismo dataset (las 50.000 imágenes de entrenamiento de CIFAR-10), el mismo número de épocas (200), el mismo número de actualizaciones de AdamW (78.200), batch size 128, dropout de clase del 10% y decaimiento EMA de 0,995. Dos de ellos emplean una U-Net de 3.711.299 parámetros y el tercero una DiT compacta de 1.314.400 parámetros. Cada uno se entrenó en una única RTX 4080.

La relevancia actual del artefacto es metodológica: permite observar en CPU, en pocos segundos, cómo un modelo de difusión clásico necesita 1.000 pasos de muestreo mientras que una formulación MeanFlow genera una imagen en 1 o 5 pasos. Está pensado para docencia e investigación exploratoria, no para producción ni para competir en leaderboards de calidad. El autor declara explícitamente que no se reclama ningún valor de FID.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres variantes: U-Net (DDPM), U-Net (Flow Matching) y DiT compacta (Improved MeanFlow) |
| Parámetros totales | DDPM: 3.711.299; Flow Matching: 3.711.299; MeanFlow: 1.314.400 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imágenes condicional por clase) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) con metadatos de receta TinyExp y tensores EMA; no son pipelines de Diffusers |

## Arquitectura y entrenamiento

Los tres modelos son generadores condicionales por clase entrenados sobre CIFAR-10 (50.000 imágenes de entrenamiento, 32x32 RGB). El primero es un DDPM con U-Net de 3,7 millones de parámetros y 1.000 pasos de muestreo con guidance 3. El segundo es un modelo de Flow Matching con la misma U-Net y 32 pasos de muestreo con guidance 3. El tercero es un Improved MeanFlow sobre una DiT compacta de 1,3 millones de parámetros que genera en 5 o 1 pasos con guidance 4,25.

El protocolo de entrenamiento es idéntico en los tres casos: 200 épocas, 78.200 actualizaciones de AdamW, batch size 128, semilla 42, dropout de clase del 10% y decaimiento EMA de 0,995. Las dos U-Net usan learning rate 0,0003; la DiT usa 0,0001 con recorte de gradiente y weight decay nulo. Cada entrenamiento se ejecutó en una sola RTX 4080. Los checkpoints publicados son únicamente de inferencia: contienen los tensores EMA y los metadatos de la receta, pero no el estado del optimizador ni del generador aleatorio, por lo que no permiten reanudar el entrenamiento.

La innovación técnica destacable es la inclusión de Improved MeanFlow, una formulación que aprende un campo de velocidad medio y permite muestreo en uno o pocos pasos, frente a los 1.000 pasos del DDPM. El repositorio incluye además un notebook de Colab que compara las trayectorias de muestreo alineadas por fracción de pasos, no por tiempo real.

## Capacidades

- Generación de imágenes condicional por clase: produce imágenes RGB de 32x32 a partir de una de las diez etiquetas de CIFAR-10 (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck).
- Muestreo multi-paso: DDPM con 1.000 pasos, Flow Matching con 32 pasos, MeanFlow con 5 o 1 pasos.
- Muestreo en un solo paso con MeanFlow, sin pasos intermedios.
- Inferencia en CPU: el ejemplo de la model card funciona en CPU y descarga únicamente los pesos del modelo MeanFlow.
- Guidance scale configurable por variante (3 para DDPM y Flow Matching, 4,25 para MeanFlow).
- No soporta prompts de texto libre, tool calling, agentes, razonamiento multi-step ni capacidades multilingües.

## Casos de uso

- Docencia de modelos generativos: el notebook de Colab permite ejecutar en CPU la comparación entre DDPM, Flow Matching y MeanFlow, mostrando el efecto del número de pasos de muestreo sobre la misma semilla y clase.
- Investigación en muestreo rápido: MeanFlow sirve como referencia reproducible de generación en 1 paso con solo 1,3 millones de parámetros, útil para experimentos de destilación y campos de velocidad media.
- Benchmark de infraestructura: al entrenarse en una sola RTX 4080 y caber en CPU para inferencia, los tres checkpoints permiten validar pipelines de entrenamiento y evaluación sin coste de GPU de datacenter.
- Estudio de dinámica de muestreo: la animación de trayectorias alineadas por fracción de pasos facilita analizar cómo evoluciona cada scheduler hacia la imagen final.
- Pruebas de reproducibilidad: la semilla 42, el protocolo fijo y el archivo SHA256SUMS permiten verificar que una ejecución reproduce las muestras documentadas.
- Prototipado de generadores condicionales pequeños: sirve como plantilla para adaptar la receta TinyExp a otros datasets de baja resolución con condicionamiento por clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reclama ningún valor de FID y que estos modelos son para enseñanza y experimentos, no para un leaderboard de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los modelos tienen entre 1,3 y 3,7 millones de parámetros, por lo que caben holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; el entrenamiento se realizó en una RTX 4080 y la inferencia documentada funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en CPU.
- Opciones de despliegue: librería `tinyexp[pytorch]==0.2.3` junto con `huggingface_hub`; no son pipelines de Diffusers y no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona que la comparación por defecto funciona en CPU y que el DDPM de 1.000 pasos es el más lento, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyExp DDPM (este repo) | 3.711.299 | 32x32, condicional por clase | 1.000 | no disponible | Hugging Face |
| TinyExp Flow Matching (este repo) | 3.711.299 | 32x32, condicional por clase | 32 | no disponible | Hugging Face |
| TinyExp MeanFlow (este repo) | 1.314.400 | 32x32, condicional por clase | 5 o 1 | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables externos en la documentación proporcionada.

## Limitaciones y advertencias

- Las muestras pueden ser ruidosas o no corresponder a la clase solicitada; el propio autor lo advierte.
- Resolución fija de 32x32 píxeles y condicionamiento exclusivamente por clase; no acepta prompts de texto.
- No se reclama ningún valor de FID ni se presenta como referencia de calidad.
- Los checkpoints son solo de inferencia: no incluyen optimizador ni estado del generador aleatorio y no permiten reanudar el entrenamiento.
- No son pipelines de Diffusers y requieren la librería `tinyexp` para cargarse.
- Las secuencias aleatorias de CPU y GPU pueden diferir, por lo que las muestras no son idénticas entre dispositivos.
- La licencia no está indicada, lo que impide confirmar condiciones de uso comercial.
- Riesgo de sesgos: al entrenarse solo con CIFAR-10, hereda los sesgos y limitaciones de composición de ese dataset.
- No hay información sobre cuantización ni sobre despliegue en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zengarden/tinyexp-cifar10
- Notebook de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/zengarden/tinyexp-cifar10/blob/main/cifar10.ipynb
- Notebook en el repo: https://huggingface.co/zengarden/tinyexp-cifar10/blob/main/cifar10.ipynb
- Pesos DDPM: https://huggingface.co/zengarden/tinyexp-cifar10/resolve/main/ddpm-ema.ckpt
- Pesos Flow Matching: https://huggingface.co/zengarden/tinyexp-cifar10/resolve/main/flow_matching-ema.ckpt
- Pesos MeanFlow: https://huggingface.co/zengarden/tinyexp-cifar10/resolve/main/meanflow-ema.ckpt
- Sumas de verificación: https://huggingface.co/zengarden/tinyexp-cifar10/raw/main/SHA256SUMS
- Repositorio TinyExp: https://github.com/HKUST-SAIL/tinyexp
- Código de entrenamiento DDPM: https://github.com/HKUST-SAIL/tinyexp/blob/42f0bd9/tinyexp/examples/ddpm_exp.py
- Código de entrenamiento Flow Matching: https://github.com/HKUST-SAIL/tinyexp/blob/42f0bd9/tinyexp/examples/flow_matching_exp.py
- Código de entrenamiento Improved MeanFlow: https://github.com/HKUST-SAIL/tinyexp/blob/42f0bd9/tinyexp/examples/meanflow/meanflow_exp.py
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
