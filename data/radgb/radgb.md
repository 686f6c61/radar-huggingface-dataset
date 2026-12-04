# RadGB/RadGB

## Resumen

RadGB es un modelo de difusión de vídeo que genera de forma conjunta vídeo de cámara de conducción y datos de radar a partir de cualquier combinación de cajas 3D a lo largo del tiempo, trayectoria del ego, texto y el primer fotograma de cámara. Lo desarrolla un equipo de investigación (Keidar, Klinghoffer, Borreda y Litany) y se presenta en el artículo arXiv 2612.05501, con página de proyecto y repositorio de código públicos.

El modelo aborda un problema clásico en la conducción autónoma: la escasez de datos multimodales etiquetados y la dificultad de simular condiciones adversas (lluvia, poca visibilidad) de forma realista. Al generar simultáneamente la imagen RGB y el radar, RadGB permite sintetizar escenarios coherentes entre ambas modalidades, lo que resulta útil para aumentación de datos y evaluación de sistemas de percepción.

Técnicamente parte de SANA-Video (un modelo de difusión de vídeo de 2B parámetros y 480p, Apache 2.0) y se entrena con 80.000 actualizaciones sobre el conjunto de datos MAN TruckScenes. El repositorio de pesos ocupa 8,3 GB y contiene un único checkpoint (`radgb.pt`). La licencia hereda las restricciones del dataset, por lo que el uso queda limitado a fines no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo (basada en SANA-Video) |
| Parámetros totales | no disponible (modelo base SANA-Video: 2B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (hereda CC BY-NC-SA 4.0 de MAN TruckScenes; uso no comercial) |
| Formato de pesos | PyTorch (`radgb.pt`) |

## Arquitectura y entrenamiento

RadGB es un modelo de difusión de vídeo que hereda la arquitectura de SANA-Video, un transformer de difusión de 2B parámetros orientado a generación de vídeo a 480p. Sobre esa base, el modelo se entrena para producir de forma conjunta fotogramas RGB de cámara de conducción y representaciones de radar, condicionado por cajas 3D temporales, trayectoria del ego, texto y el primer fotograma. El entrenamiento parte de los pesos de SANA-Video y aplica 80.000 actualizaciones sobre MAN TruckScenes, un dataset de conducción de camiones con radar y cámara sincronizados.

La innovación principal es la generación multimodal conjunta: en lugar de generar cada modalidad por separado, el modelo aprende una representación compartida que mantiene coherencia entre la escena visual y las mediciones de radar, lo que permite sintetizar condiciones meteorológicas adversas ("rain or shine") de forma consistente entre ambas señales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo de cámara de conducción condicionada por cajas 3D, trayectoria del ego, texto y primer fotograma.
- Generación conjunta de datos de radar alineados con el vídeo RGB.
- Generación en modo conjunto (`--setting joint`) o, presumiblemente, en modalidades individuales según el script de muestreo.
- Síntesis de escenarios con condiciones meteorológicas adversas (lluvia) manteniendo coherencia radar-RGB.
- Control espacio-temporal mediante cajas 3D a lo largo del tiempo y trayectoria del ego.
- Condicionamiento por texto para describir la escena.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Aumentación de datos para percepción: generar pares radar-RGB sintéticos etiquetados a partir de cajas 3D y trayectorias existentes, ampliando la diversidad del dataset de entrenamiento sin anotación manual adicional.
- Simulación de condiciones adversas: producir vídeo y radar bajo lluvia o poca visibilidad para evaluar la robustez de detectores y modelos de fusión sensor.
- Evaluación de sistemas de fusión multimodal: usar pares radar-RGB generados con ground truth conocido para medir el rendimiento de arquitecturas de fusión en escenarios controlados.
- Prototipado de planificadores de trayectoria: generar vídeos condicionados por trayectorias del ego para inspeccionar cualitativamente el comportamiento esperado antes de desplegar en vehículo.
- Investigación en generación de vídeo multimodal: servir de base para estudiar coherencia entre modalidades en modelos de difusión, dado que el código y los pesos están disponibles.
- Docencia y divulgación: ilustrar cómo un modelo de difusión condicionado por geometría 3D puede sintetizar escenas de conducción coherentes entre cámara y radar.
- Reproducción de experimentos académicos: al publicarse pesos, código y artículo, permite replicar y extender los resultados del paper sobre MAN TruckScenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 8,3 GB y el modelo base SANA-Video es de 2B parámetros, lo que sugiere que la inferencia en precisión completa requiere del orden de decenas de GB de VRAM, aunque no se confirma en la información disponible.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (2B) y la generación de vídeo, se requiere previsiblemente una GPU de datacenter (A100, H100) o una consumer de gama alta con suficiente VRAM; no se especifica.
- ¿Cabe en GPU consumer? No confirmado en la información disponible.
- Opciones de despliegue: el repositorio proporciona un script de muestreo (`python -m radgb.sample`) que carga el checkpoint `radgb.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadGB | no disponible (base 2B) | no disponible | Vídeo RGB + radar | No comercial (CC BY-NC-SA 4.0) | Pesos y código públicos |
| SANA-Video | 2B | no disponible | Vídeo RGB | Apache 2.0 | Pesos públicos |
| Otros generadores de vídeo de conducción | no disponible | no disponible | Vídeo RGB | variable | no disponible |

No se dispone en la información proporcionada de comparativas cuantitativas con otros modelos de generación conjunta radar-RGB; la referencia más directa es SANA-Video, del que RadGB hereda la arquitectura y los pesos iniciales, pero RadGB añade la modalidad radar y el condicionamiento geométrico 3D.

## Limitaciones y advertencias

- Licencia no comercial: hereda CC BY-NC-SA 4.0 de MAN TruckScenes, por lo que no puede usarse en productos o servicios comerciales.
- Dominio restringido: entrenado sobre MAN TruckScenes (conducción de camiones), lo que puede limitar la generalización a otros vehículos, sensores o entornos.
- Riesgo de alucinación visual: como modelo generativo, puede producir escenas plausibles pero físicamente incorrectas o incoherentes con las cajas 3D y la trayectoria de condicionamiento.
- Idiomas: no se documenta soporte multilingüe; el condicionamiento por texto puede estar sesgado al inglés.
- Sesgos de dataset: los sesgos presentes en MAN TruckScenes (geografía, condiciones de captura, tipos de escena) se propagan a las generaciones.
- Sin benchmarks publicados en la información disponible: no hay métricas objetivas de calidad o fidelidad que permitan evaluar su rendimiento frente a alternativas.
- Requisitos de hardware no especificados: la generación de vídeo de difusión es costosa computacionalmente; conviene validar el despliegue antes de integrarlo en pipelines de producción.
- Dependencia del código del repositorio: el muestreo requiere el paquete `radgb` y los datos de entrada en el formato esperado; no se documenta una API de alto nivel.

## Enlaces

- Hugging Face: https://huggingface.co/RadGB/RadGB
- Artículo (arXiv): https://arxiv.org/abs/2612.05501
- Página del proyecto: https://radgb.github.io
- Código: https://github.com/RadGB/RadGB
- Dataset MAN TruckScenes: https://www.man.eu/truckscenes
- Pesos base SANA-Video: https://huggingface.co/Efficient-Large-Model/SANA-Video_2B_480p
