# scottlowry/Muse-Glimmer-1.5-30B-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-oQ4e es una cuantización mixta del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario scottlowry en Hugging Face. Se trata de un checkpoint de unos 29.777 millones de pesos lógicos (27.855B en el modelo de lenguaje y 1.922B en la torre de visión), cuantizado con la herramienta oQ de oMLX (v0.8.10.dev1) y empaquetado en formato MLX para su ejecución en hardware de Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 30B con componente visual en equipos con memoria unificada moderada: el checkpoint ocupa 19,147 GiB (20,558 GB), con una media efectiva de 5,523 bits por peso, frente a los 16 bits de los pesos BF16 originales. La cuantización no es uniforme: combina capas en 4, 5, 6 y 8 bits con grupos de 64, reservando BF16 para el 6,459% de los pesos (1.923B), presumiblemente capas sensibles a la precisión.

No hay información disponible sobre la licencia, los idiomas soportados ni la longitud de contexto del modelo base en la información proporcionada. La fecha de creación del repositorio es el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre de modelo y las etiquetas no especifican el tipo de arquitectura; el paquete es MLX) |
| Parametros totales | 29.777B lógicos (27.855B en el modelo de lenguaje, 1.922B en visión); recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: afín 4-bit (grupo 64), 5-bit (grupo 64), 6-bit (grupo 64), 8-bit (grupo 64) y BF16; media efectiva de 5,523 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (`mlx`, `safetensors`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (transformer, MoE, híbrida, etc.), ni el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO. Lo que sí consta es que el checkpoint contiene dos componentes claramente diferenciados: un modelo de lenguaje de 27.855B de pesos lógicos y una torre de visión de 1.922B, lo que confirma que se trata de un modelo multimodal.

La innovación técnica documentada en esta ficha es el proceso de cuantización mixta con oQ de oMLX v0.8.10.dev1. El reparto de bits por componente es el siguiente: 22.342B de pesos (75,032%) en afín 4-bit con grupo 64 (11,704 GiB, 4,50 bits efectivos); 2.681B (9,003%) en afín 5-bit (1,716 GiB, 5,50 bits); 2.824B (9,483%) en afín 6-bit (2,137 GiB, 6,50 bits); 0.007B (0,023%) en afín 8-bit (0,007 GiB, 8,50 bits); y 1.923B (6,459%) retenidos en BF16 (3,582 GiB, 16,00 bits). En total, 19,147 GiB (20,558 GB) de almacenamiento.

## Capacidades

- Generación de texto y razonamiento general, al derivar de un modelo de lenguaje de 27.855B.
- Comprensión visual: la torre de visión de 1.922B indica soporte de entrada de imágenes (capacidad inferida de la composición del checkpoint, no confirmada en la model card).
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidad de "thinking mode", audio u otras modalidades especiales: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 19,147 GiB permiten cargar el modelo en equipos con memoria unificada de 32 GB o superior, usando el framework MLX en lugar de despliegues CUDA.
- Descripción y análisis de imágenes en local: el componente de visión de 1.922B permite procesar imágenes sin enviar datos a servicios externos, útil para flujos de trabajo con requisitos de privacidad.
- Prototipado rápido de aplicaciones multimodales: al ser un checkpoint cuantizado listo para MLX, permite validar pipelines de visión-lenguaje en portátiles antes de pasar a modelos mayores.
- Evaluación de impacto de la cuantización mixta: útil para investigadores que quieran medir la degradación de calidad frente a BF16 en tareas de generación de texto y visión, dado el reparto explícito de bits por capa.
- Asistente de escritorio offline: integrable en aplicaciones nativas de macOS mediante MLX, sin dependencia de conectividad.
- Experimentación en investigación sobre cuantización: el checkpoint documenta el detalle de bits por componente, lo que facilita reproducir el proceso con oQ y comparar configuraciones.
- Nota: no hay datos de contexto, licencia ni rendimiento que permitan recomendar casos de uso en producción empresarial sin validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria para pesos: el checkpoint ocupa 19,147 GiB (20,558 GB) en disco; en memoria, los pesos en MLX ocupan aproximadamente esa misma cifra, más la sobrecarga del runtime y el KV cache.
- Equipos Apple Silicon recomendados: Mac con 32 GB de memoria unificada como mínimo práctico para pesos más overhead; 48 GB o 64 GB si se requiere contexto largo (longitud de contexto no disponible).
- GPU NVIDIA no aplicables: el formato es MLX, específico de Apple Silicon; no se indica compatibilidad con CUDA.
- Opciones de despliegue: MLX (la única documentada); no se mencionan llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4e | 29.777B (lógicos) | No disponible | Mixta 4-8 bits + BF16, 5,523 bits/peso | No disponible | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B (base) | 30B (según nombre) | No disponible | BF16 (presumible) | No disponible | Hugging Face (meta-models) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar la ficha del modelo base en meta-models/Muse-Glimmer-1.5-30B.
- Sesgos conocidos: no disponibles; al ser un modelo multimodal de lenguaje, cabe esperar sesgos típicos de los datos de entrenamiento, pero no hay documentación al respecto.
- Riesgo de alucinación: no documentado; la cuantización mixta a 4-6 bits puede degradar la precisión respecto al modelo original en tareas sensibles, especialmente en las capas cuantizadas a 4 bits (75% de los pesos).
- Limitaciones de contexto e idioma: no disponibles; ni la longitud de contexto ni la cobertura lingüística están documentadas.
- Formato restrictivo: al estar empaquetado en MLX, no es directamente utilizable en GPUs NVIDIA ni en servidores Linux sin conversión previa.
- Repositorio sin actividad: 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de validación comunitaria.
- El recuento de parámetros figura como sin verificar según la información de la ficha.
- La capacidad de visión se infiere de la presencia de una torre de 1.922B, pero no está confirmada con casos de uso documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scottlowry/Muse-Glimmer-1.5-30B-oQ4e
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en las etiquetas; sin URL directa en la información disponible)
- Herramienta de cuantización oQ / oMLX: https://github.com/jundot/omlx
- Papers, blogs, demos u otros repositorios: no disponibles en la información proporcionada.
