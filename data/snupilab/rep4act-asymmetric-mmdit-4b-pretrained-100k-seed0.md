# snupilab/Rep4Act-Asymmetric-MMDiT-4B-Pretrained-100k-seed0

## Resumen

Rep4Act-Asymmetric-MMDiT-4B-Pretrained-100k-seed0 es un modelo de política robótica (pipeline `robotics`) desarrollado por snupilab, entrenado en modo de preentrenamiento sobre 100k pasos o episodios (según la nomenclatura del identificador) con la semilla 0. Se enmarca en la familia Rep4Act y emplea una arquitectura ActionDiT (Diffusion Transformer para acciones) con un diseño asimétrico multimodal (MMDiT), orientado a la generación de trayectorias de acción para control robótico.

El modelo se publica en formato safetensors con 5.840.181.793 parámetros en pesos completos (aproximadamente 5,84B), lo que lo sitúa en la categoría de 4B nominales del identificador. El repositorio ocupa 19,7 GB y su acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La ficha se publica sin datos de licencia, idiomas ni benchmarks en la información disponible.

Su relevancia radica en ser un punto de partida preentrenado para políticas robóticas basadas en diffusion transformers con condicionamiento multimodal asimétrico, un enfoque que permite combinar observaciones visuales y estado propioceptivo con distintos anchos de representación. No obstante, la ausencia de model card detallada, licencia explícita y resultados publicados limita su evaluación directa para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ActionDiT (Diffusion Transformer) multimodal asimétrica (MMDiT) |
| Parámetros totales | 5.840.181.793 (~5,84B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Variante | Pretrained-100k-seed0 |
| Tamaño del repositorio | 19,7 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El identificador y las etiquetas indican una arquitectura ActionDiT, es decir, un Diffusion Transformer aplicado a la predicción de acciones, combinado con un esquema MMDiT asimétrico. En los diseños MMDiT asimétricos, las distintas modalidades de entrada (por ejemplo, observaciones visuales y estado propioceptivo o tokens de tarea) se procesan con ramas de distinta capacidad antes de fusionarse en el bloque de atención, lo que reduce coste computacional frente a un tratamiento simétrico de todas las modalidades. La información disponible no detalla el número de capas, dimensión de modelo, número de cabezas ni el mecanismo exacto de fusión.

El sufijo Pretrained-100k-seed0 sugiere un preentrenamiento de 100.000 pasos o episodios con la semilla 0, pero no se especifican el número de tokens, la composición del dataset, el simulador o conjunto de datos robótico empleado, ni si hubo etapas de ajuste fino, RLHF o DPO. Tampoco consta información sobre innovaciones adicionales como decodificación especulativa o atención lineal. Todos estos datos deben considerarse no disponibles en la información proporcionada.

## Capacidades

- Generación de acciones robóticas mediante difusión sobre un transformer (ActionDiT), orientada a políticas de control.
- Condicionamiento multimodal asimétrico (MMDiT): previsiblemente integra observaciones visuales y estado propioceptivo, aunque la información disponible no detalla las modalidades exactas.
- Preentrenamiento base (Pretrained-100k): pensado como inicialización para ajuste fino posterior en tareas concretas de manipulación o navegación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no es un modelo de lenguaje en el sentido habitual).
- Capacidades especiales (modo thinking, visión, audio): no disponible más allá del pipeline robótico declarado.

## Casos de uso

- Ajuste fino para manipulación robótica en laboratorio: el modelo puede usarse como inicialización preentrenada y refinarse con demostraciones específicas de una tarea (por ejemplo, pick-and-place) para reducir el número de episodios necesarios frente a entrenar desde cero.
- Control de brazos robóticos en entornos simulados: al ser un ActionDiT preentrenado, es adecuado como política base en simuladores tipo Isaac Gym o MuJoCo antes de transferir a hardware real.
- Investigación en políticas de difusión: sirve como referencia reproducible (semilla 0) para comparar variantes de MMDiT asimétrico frente a arquitecturas simétricas en tareas de imitación.
- Generación de trayectorias multimodales: el condicionamiento asimétrico permite integrar observaciones visuales de distinta resolución o estado propioceptivo de baja dimensión, útil en tareas donde la visión aporta contexto y el estado aporta precisión.
- Benchmarking interno de preentrenamiento robótico: el sufijo 100k-seed0 facilita comparaciones controladas de escalado de pasos de preentrenamiento y de semillas.
- Base para destilación o cuantización en robótica embebida: los pesos safetensors de ~5,84B pueden servir de punto de partida para destilar políticas más pequeñas que quepan en hardware de robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~5,84B parámetros en fp16 requiere del orden de 12 GB solo para pesos, más activaciones y buffers de difusión; en fp32 ascendería a unos 23 GB. Estas cifras son estimaciones generales, no datos publicados del modelo.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar viabilidad en GPUs de数据中心 (A100 40/80 GB, H100) para entrenamiento y ajuste fino, y en GPUs consumer de gama alta (RTX 4090 24 GB) para inferencia en fp16 con margen ajustado.
- ¿Cabe en consumer GPU?: probablemente en RTX 4090 (24 GB) en fp16 para inferencia; en GPUs de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: no disponible. Al ser un modelo de robótica con arquitectura ActionDiT, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje; el despliegue requeriría el código de inferencia específico de Rep4Act, no incluido en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoría (políticas robóticas basadas en diffusion transformer). Los datos de licencia, contexto, rendimiento y disponibilidad de este modelo no están publicados, lo que impide una comparación cuantitativa fiable.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rep4Act-Asymmetric-MMDiT-4B-Pretrained-100k-seed0 | ~5,84B | no disponible | no disponible | no disponible | gated |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de robótica, los sesgos vendrían determinados por el dataset de entrenamiento, que no se documenta.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de acción fuera de distribución en estados no vistos durante el preentrenamiento.
- Limitaciones de contexto o idioma: no disponibles; no es un modelo lingüístico, por lo que el concepto de contexto en tokens no está definido en la información proporcionada.
- Restricciones de licencia para uso comercial: la licencia figura como no disponible y el acceso es restringido (gated), por lo que no se puede asumir permiso de uso comercial sin consultar las condiciones del repositorio.
- Caveats para producción: la ausencia de model card detallada, benchmarks, formatos de cuantización documentados y código de inferencia asociado hace que no sea recomendable desplegarlo en producción sin una validación previa exhaustiva. El tamaño del repositorio (19,7 GB) y el acceso gated añaden fricción operativa.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/Rep4Act-Asymmetric-MMDiT-4B-Pretrained-100k-seed0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
