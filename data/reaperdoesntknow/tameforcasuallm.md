# reaperdoesntknow/TameForCasualLM

## Resumen

TameForCasualLM (denominado TAMELM-AFMoER 1B con Blackhole Rope Expansion) es un modelo de generación de texto en inglés desarrollado por el usuario reaperdoesntknow, vinculado a Convergent Intelligence LLC. Se trata de una variante experimental de la arquitectura TAMELM (Time Aware Model of Emergence) con enrutadores de mezcla de expertos adaptativos (AFMoER) y un mecanismo propietario denominado Blackhole Rope (BHR), orientado a estabilizar el enrutamiento entre escalas temporales y amplificar señales de razonamiento débiles.

El modelo escala la versión base de 421M hasta aproximadamente 1000 millones de parámetros, con 26 capas, dimensión de embedding de 512 y 16 expertos con enrutamiento disperso. Se entrenó únicamente sobre unos 1M de tokens procedentes de dos datasets de la comunidad (OpenO1-SFT e Intelligent-Content-Understanding), en CPU y en precisión FP32, lo que lo sitúa en una fase temprana de preentrenamiento con una pérdida de 3,8 según la propia model card.

Su relevancia es fundamentalmente de investigación: propone una arquitectura alternativa de enrutamiento y entrenamiento de bajo coste computacional, pero no es un modelo listo para producción, dado su volumen de entrenamiento extremadamente reducido y la ausencia de evaluaciones publicadas. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM con Adaptive Vortex y Blackhole Rope (AFMoER-BHR), transformer con mezcla de expertos dispersa y escalas temporales múltiples |
| Parametros totales | ~1B (escala 2,5x sobre la base de 421M) |
| Parametros activos | 16 expertos con enrutamiento disperso; aproximadamente 4 expertos activos por paso (dimensión de experto 128) |
| Longitud de contexto | no disponible (entrenado con longitudes de secuencia de 512 y 1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 4,3 GB, librería transformers, etiqueta pytorch) |

## Arquitectura y entrenamiento

La arquitectura TAMELM-AFMoER-BHR combina 26 capas, dimensión de embedding de 512, dimensión de fase de 64 y 16 expertos de dimensión 128 con enrutamiento disperso. Introduce tres escalas temporales (rápida, media y lenta, con dt = 0,1 / 0,02 / 0,0005) y un mecanismo Blackhole Rope que actúa como atractor gravitacional para anclar las decisiones de enrutamiento, estabilizar los relojes multiescala y amplificar gradientes de discrepancia con amplificación energética de 1e4. La regularización de entropía de enrutamiento es λ = 0,01, con términos de discrepancia (λ_discrepancy = 0,3) y cuántico (λ_quantum = 0,001). Según la model card, un forward pass completo activa típicamente 4 expertos por paso, con especialización emergente por fases: los primeros 5-8 expertos aprenden rápido tareas comunes y el resto se activa conforme el entrenamiento se satura.

El entrenamiento se realizó con AdamW (lr = 5e-4), tamaños de lote de 8, 16 y 32, secuencias de 512 y 1024 tokens, y únicamente en CPU en FP32. Los datasets empleados son O1-OPEN/OpenO1-SFT (~500k tokens) y WeMake/Intelligent-Content-Understanding (~500k tokens), para un total de aproximadamente 1M de tokens. La model card reporta pérdida de 3,8, lo que indica que el modelo sigue en fase de preentrenamiento, y tiempos de 3-7 segundos por paso con secuencia 1024 y lote 16 en FP32. No se menciona RLHF, DPO ni ninguna fase de ajuste por preferencias.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas especiales orientadas a cadena de pensamiento (CoT).
- Enrutamiento adaptativo entre expertos con escalas temporales múltiples.
- Orientación declarada hacia matemáticas y física, aunque sin evaluaciones que lo respalden.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la metadata.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible en Hugging Face).

## Casos de uso

- Investigación en arquitecturas de mezcla de expertos: el modelo sirve como banco de pruebas para estudiar el enrutamiento disperso con 16 expertos y escalas temporales múltiples, comparando la dinámica de especialización frente a MoE convencionales.
- Experimentación con mecanismos de estabilización de enrutamiento: permite reproducir el efecto del Blackhole Rope ajustando los parámetros θ, α y β sobre un modelo de tamaño manejable en una sola máquina sin GPU.
- Estudio de eficiencia de datos: al haberse entrenado con ~1M de tokens, es un caso de análisis para medir la relación entre volumen de datos y emergencia de razonamiento en arquitecturas alternativas.
- Educación en sistemas transformer modificados: su código y configuración (26 capas, embed 512, phase dim 64) resultan didácticos para explicar mecanismos de atención y enrutamiento poco convencionales.
- Reproducción de entrenamiento en CPU: los autores reportan entrenamiento completo en CPU en FP32 con pasos de 3-7 segundos, lo que facilita replicar experimentos en entornos sin aceleradores.
- Exploración de variantes reducidas para edge: la hoja de ruta plantea variantes sub-100M con BHR, y este modelo puede servir como referencia de partida para dichos experimentos.
- Generación de texto exploratoria en inglés: pese a su baja calidad esperable por el volumen de entrenamiento, permite pruebas preliminares de pipeline de generación con la librería transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida de entrenamiento (3,8) y los tiempos por paso (3-7 segundos en FP32 con secuencia 1024 y lote 16), que no constituyen evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en FP32 para ~1B de parámetros; en FP16/BF16 alrededor de 2 GB; en cuantizaciones de 8 bits o 4 bits, entre 1 y 1,5 GB (estimación basada en el tamaño del repositorio de 4,3 GB).
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4090 o A100/H100 para experimentación a mayor escala.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en precisión reducida; en FP32 requiere 4 GB, ajustable en tarjetas de gama media.
- Opciones de despliegue: transformers con PyTorch es el soporte documentado; vLLM, llama.cpp, Ollama y TGI no están confirmados ni se mencionan formatos GGUF.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reportan 3-7 segundos por paso en FP32 sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TAMELM-AFMoER 1B (este modelo) | ~1B | no disponible (entrenado a 512/1024) | Apache 2.0 | Hugging Face | Experimental, entrenado con ~1M de tokens |
| TAMELM-AFMoER 421M (base) | 421M | no disponible | no disponible | Hugging Face (mismo autor) | Predecesor sin Blackhole Rope |
| Modelos MoE abiertos de ~1B | no disponible | no disponible | variable | no disponible | No hay datos comparables en la información proporcionada |

No se dispone de datos de benchmarks del modelo ni de comparaciones publicadas con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo ~1M de tokens y pérdida de 3,8: el modelo está en fase temprana de preentrenamiento y su calidad de generación será muy limitada.
- Riesgo elevado de alucinación y respuestas incoherentes por la falta de datos y de fases de ajuste (no hay RLHF ni DPO documentados).
- Solo soporta inglés; no hay indicios de capacidades multilingües.
- Arquitectura propietaria y experimental: la reproducibilidad depende de que el código de AFMoER-BHR esté disponible y documentado.
- Sesgos desconocidos: los datasets de origen (OpenO1-SFT e Intelligent-Content-Understanding) no tienen auditoría de sesgos documentada en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo no tiene madurez para producción.
- No se han publicado evaluaciones independientes ni benchmarks; cualquier afirmación de rendimiento debe tratarse como no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TameForCasualLM
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
