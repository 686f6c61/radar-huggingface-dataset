# TiGa-RCE/LFM2-1.2B-MLX-oQ5e

## Resumen

LFM2-1.2B-MLX-oQ5e es una cuantización mixta del modelo LFM2-1.2B, publicada por el usuario TiGa-RCE en Hugging Face. El modelo base pertenece a la familia LFM2 (Liquid Foundation Models, segunda generación) de Liquid AI, aunque esta ficha se centra en el artefacto cuantizado distribuido. El checkpoint contiene 1.170.340.608 parámetros y ocupa 0,8 GB en el repositorio, lo que lo convierte en un modelo compacto apto para ejecución local en hardware de Apple.

La relevancia de esta publicación es fundamentalmente práctica: proporciona pesos en formato MLX (el framework de Apple para inferencia en silicio unificado) con una cuantización de precisión mixta generada mediante oQ (oMLX v0.8.6rc1). El resultado es una media efectiva de 5,700 bits por peso, con la mayor parte de las capas a 5 bits y un subconjunto a 6 y 8 bits, lo que busca preservar la calidad del modelo original reduciendo el espacio en disco y la memoria necesaria.

Se trata de un artefacto derivado, no de un modelo entrenado desde cero: no aporta arquitectura ni datos de entrenamiento propios, sino una compresión del LFM2-1.2B. La información disponible sobre el modelo base (arquitectura, contexto, licencia, idiomas) no está incluida en la model card proporcionada, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2-1.2B; el artefacto es una cuantización MLX) |
| Parametros totales | 1.170.340.608 (1,170B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ: affine 5-bit grupo 64 (80,457% de los pesos), affine 6-bit grupo 64 (19,353%), affine 8-bit grupo 64 (0,179%), BF16 (0,011%); media efectiva 5,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX), librería mlx |

## Arquitectura y entrenamiento

El artefacto no documenta la arquitectura del modelo base más allá de su identificador LFM2-1.2B. La model card describe exclusivamente el proceso de cuantización: se aplicó oQ (oMLX v0.8.6rc1), una técnica de cuantización de precisión mixta que asigna distintos niveles de bits a distintos tensores según su sensibilidad. La distribución resultante concentra el 80,457% de los pesos lógicos en affine 5-bit con grupo de 64, el 19,353% en affine 6-bit y una fracción residual (0,19%) en 8-bit y BF16, presumiblemente para capas críticas como embeddings o normas.

El almacenamiento total es de 0,834 GB (0,777 GiB), correspondiente íntegramente al modelo de lenguaje. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones arquitectónicas del LFM2-1.2B original. La model card indica una actualización el 2026-12-09 con re-cuantización, recomendando descargar de nuevo si se tenía una copia anterior.

## Capacidades

- Generación de texto: el artefacto conserva las capacidades del modelo base LFM2-1.2B, si bien estas no se detallan en la información disponible.
- Razonamiento, código y matemáticas: no disponible en la documentación proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon: capacidad implícita del formato MLX, que permite inferencia en silicio unificado de Apple.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño reducido (0,8 GB) permiten ejecutar el modelo en portátiles y equipos de sobremesa de Apple sin GPU dedicada, aprovechando la memoria unificada.
- Prototipado rápido y experimentación: al ocupar menos de 1 GB, es adecuado para pruebas de pipelines de generación de texto en entornos de desarrollo con recursos limitados.
- Aplicaciones de escritorio con privacidad: al ejecutarse íntegramente en local, permite procesar texto sin enviar datos a servicios externos, útil en escenarios con requisitos de confidencialidad.
- Evaluación de técnicas de cuantización: sirve como referencia para comparar la calidad de la cuantización mixta oQ frente al modelo base en tareas de generación, midiendo la degradación introducida por los 5,700 bits/peso efectivos.
- Integración en herramientas MLX (mlx-lm): puede cargarse mediante la librería mlx para tareas de generación y ajuste ligero en entornos Apple.
- Docencia y demostraciones: su reducido tamaño facilita su distribución y uso en talleres o cursos sobre cuantización e inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,8 GB para los pesos en el formato cuantizado; el consumo real de memoria incluye además la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4); no es un formato pensado para GPU NVIDIA.
- Compatibilidad con GPU de consumo: cabe holgadamente en cualquier Mac con Apple Silicon; en el ecosistema NVIDIA requeriría conversión a otro formato (por ejemplo GGUF), no incluida en este repositorio.
- Opciones de despliegue: librería mlx y herramientas del ecosistema oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-1.2B-MLX-oQ5e (este) | 1,170B | no disponible | MLX safetensors, 5,700 bits/peso | no disponible | Hugging Face |
| LFM2-1.2B (modelo base) | 1,2B aprox. | no disponible | safetensors | no disponible | Hugging Face (referencia del autor original) |
| Otras cuantizaciones MLX de LFM2-1.2B | 1,170B | no disponible | MLX safetensors | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto derivado: no es un modelo entrenado, sino una cuantización; su calidad depende enteramente del LFM2-1.2B original y de la fidelidad de la compresión.
- Pérdida de precisión: la cuantización media de 5,700 bits/peso introduce degradación respecto al modelo en BF16, especialmente en el 80% de pesos a 5 bits; conviene validar la calidad en la tarea concreta antes de producción.
- Licencia no declarada: al no indicarse licencia, no se puede confirmar el uso comercial; es necesario consultar la licencia del modelo base LFM2-1.2B antes de cualquier despliegue.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar aplicaciones de contexto largo.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no hay documentación específica sobre mitigaciones.
- Sesgos: no documentados en la información disponible.
- Ecosistema restringido: el formato MLX limita su uso a entornos Apple; no es directamente portable a GPU NVIDIA sin conversión.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2-1.2B-MLX-oQ5e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
