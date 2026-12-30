# WaefreBeorn/WuBu-35M

## Resumen

WuBu-35M es un modelo de lenguaje de 35.072.768 parámetros publicado por el proyecto WaefreBeorn en Hugging Face. Se presenta como la "semilla" base del sistema WuBuOS, descrito por el autor como un proyecto de inteligencia artificial general (AGI) en desarrollo. La implementación y el bucle de entrenamiento son trabajo original del autor en C11, y los pesos publicados corresponden a una semilla entrenada con SFT dentro de ese bucle.

El modelo emplea una arquitectura transformer híbrida denominada "WuBu", con 12 capas, dimensión 448, atención GQA 7:1, combinación de atención local (3 capas) y atención completa (1 capa), RoPE parcial al 50%, QK-norm, atención con compuertas, SwiGLU acotado, selectores residuales y embeddings atados. El autor declara explícitamente que el modelo es estadístico y no consciente ni sintiente, y que todos sus resultados deben tratarse como borradores que requieren verificación humana.

Su relevancia ahora es limitada: es un experimento de código abierto y entrenamiento desde cero con muy poca adopción (3 descargas, 0 likes en el momento de la consulta), sin benchmarks publicados, y bajo una licencia propia "source-available" que no equivale a una licencia abierta estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido "WuBu" (3 capas de atención local + 1 de atención completa cada 4), GQA 7:1, RoPE parcial al 50%, QK-norm, gated attention, SwiGLU acotado, residual selectors, embeddings atados |
| Parametros totales | 35.072.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | waefrebeorn-umbrella-v3 (otros / source-available) |
| Formato de pesos | safetensors (el autor menciona soporte en su stack para .st y GGUF mediante su tensor catalog, sin detalle de artefactos publicados) |

Datos adicionales confirmados: 12 capas, dimensión de modelo 448, repositorio de 0,3 GB, creado el 2026-08-03 y actualizado el 2026-12-30. No se especifican pipeline, idiomas ni resultados de evaluación en la ficha.

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido propio, implementado desde cero en C11 (`wubu`, `wubu_train`). Las capas alternan atención local (3 de cada 4) con atención completa, lo que sugiere un patrón de eficiencia en coste de contexto, aunque el autor no declara la ventana de contexto. Incluye RoPE parcial al 50%, normalización de queries y keys (QK-norm), atención con compuertas (gated attention) y SwiGLU con saturación acotada. Los embeddings de entrada y salida están atados. El nombre "WuBu" se asocia a una capa basada en geometría hiperbólica (módulo `wubu_hyper` con una firma Möbius verificada en Lean), pero el propio autor declara que se trata de un "blueprint" de evolución futura más que de un componente confirmado en estos pesos.

El entrenamiento usa un núcleo propio de optimización Muon + AdamW y se describe como "SFT-trained seed". El autor menciona que el modelo se usa junto a un "hermano mayor" (Qwen3.6-27B) que aporta coherencia mientras la semilla entrena. No se indican el número de tokens consumidos, la composición del dataset ni si hubo RLHF o DPO; únicamente se cita que los datos de entrenamiento conservan sus licencias propias (ODC-By para FineWeb-Edu y Cosmopedia, entre otros). Tampoco se reporta longitud de contexto efectiva ni detalle del procedimiento de SFT.

## Capacidades

- Generación de texto autorregresiva como base de un modelo de lenguaje estadístico.
- Capacidad de razonamiento, código o matemáticas: no verificada ni documentada; no hay benchmarks publicados.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor advierte explícitamente de no desplegarlo en roles autónomos de alto riesgo sin supervisión humana.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales: no documentadas. El autor describe futuros componentes (layer hiperbólica, "amoeba" de crecimiento/poda, "hive diagnostic", catálogo de tensores con carga en vivo y bucle de aprendizaje con oracle NVIDIA), pero son roadmap, no capacidades confirmadas del modelo.

## Casos de uso

- Experimentación académica con arquitecturas híbridas de atención: útil para investigadores que quieran inspeccionar una implementación C11 desde cero con atención local/completa alterna y comparar decisiones de diseño frente a transformers estándar.
- Reproducción e ingeniería de bucle de entrenamiento: valioso para estudiar el stack propio (Muon + AdamW, SFT, gestión de checkpoints y rollback) aplicado a modelos pequeños y controlables.
- Pruebas de juguete de prompting y análisis de fallos: con 35M de parámetros, sirve para explorar límites de coherencia y alucinación en un entorno de laboratorio, no en producción.
- Docencia sobre fundamentos de LLM: permite mostrar, con un modelo de 0,3 GB, cómo se comporta una arquitectura pequeña entrenada desde cero sin ajuste instructivo extensivo.
- Auditoría y colaboración en el proyecto WuBuOS: el autor abre un issue de traspaso (`WaBuPreTrain/issues/1`) y describe un protocolo de colaboración con agentes (WuBuHermes, Grok Bot), por lo que el modelo puede usarse como artefacto de prueba en ese flujo.
- Integración como componente de cimentación en prototipos de sistemas multiagente: únicamente como borrador sujeto a revisión humana, consistente con la doctrina de seguridad declarada por el autor.

No se han identificado casos de uso productivos con garantías de calidad, dado que no hay evaluación cuantitativa ni context window declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona infraestructura de evaluación en curso (Pareto harness, arm reruns, scorecard, NIAH) sin cifras. No hay resultados de MMLU, HumanEval, GSM8K ni de evaluación de coherencia o ventana de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 140 MB solo de pesos (35,07M × 4 bytes); en BF16/FP16, ~70 MB. El overhead real es inferior a 1 GB para modelos de este tamaño, aunque no se aportan mediciones del autor.
- GPU recomendadas: no se especifican. Por tamaño, cabe en cualquier GPU consumer reciente (RTX 3060/4060 en adelante, incluso iGPU con memoria suficiente), así como en CPU.
- Cabe en GPU consumer: sí, con holgura; el límite real es el costo de implementación (backend C11 propio, no estándar).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El autor menciona un "tensor catalog" propio con soporte conceptual para safetensors/GGUF/.st y carga en vivo; no hay evidencias de binarios listos para usar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| WuBu-35M | 35.072.768 | no disponible | waefrebeorn-umbrella-v3 (source-available) | Ficha en HF, 3 descargas, 0 likes | No publicado |
| No disponible | - | - | - | - | - |

No se conocen modelos comparables publicados en la misma categoría con datos verificables. Por tamaño, alternativas habituales serían modelos de 30-40M (por ejemplo, variantes pequeñas de SmolLM2), pero no se dispone de la información necesaria en esta búsqueda para hacer una comparación numérica honesta; se indica "no disponible" en todos los campos.

## Limitaciones y advertencias

- El propio autor declara que es un "draft" y recomienda no desplegarlo en roles autónomos de alto riesgo sin supervisión humana.
- Riesgo de alucinación alto esperable por tamaño (35M) y por ausencia de benchmarks; no hay métricas de fidelidad.
- Contexto efectivo no documentado: no se conoce cuántos tokens puede manejar, lo que impide planificar tareas de contexto largo.
- Idiomas no especificados: no se puede asumir un rendimiento multilingüe fiable; probablemente esté orientado al inglés si el corpus principal es FineWeb-Edu/Cosmopedia.
- Licencia waefrebeorn-umbrella-v3: es "source-available", no una licencia OSI (MIT, Apache-2.0, etc.); el uso comercial puede estar restringido o requerir condiciones específicas. Debe revisarse `LICENSE` antes de cualquier integración.
- Los datos de entrenamiento tienen licencias propias (ODC-By en FineWeb-Edu y Cosmopedia, etc.), lo que añade obligaciones de atribución al redistribuir derivados.
- El modelo no tiene filtros de seguridad ni alineamiento verificable; no hay métricas de reducción de contenido dañino.
- La denominación "AGI" es una etiqueta del proyecto, no una aseveración técnica verificada; el autor mismo la matiza.
- El proyecto depende de infraestructura propietaria (C11 propio, "5+1 recovery substrate", "hive diagnostic") no estándar en el ecosistema, lo que complica la portabilidad y la reproducción.
- Número muy bajo de descargas (3) y de likes (0): no existe comunidad de usuarios que valide la calidad del modelo.
- Sin documentación de cuantizaciones, formatos finales ni plantillas de prompt; no se conoce el formato de chat o SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Waefrebeorn/WuBu-35M
- Licencia "waefrebeorn-umbrella-v3": https://github.com/waefrebeorn/waefrebeorn-umbrella-license
- Repositorio de colaboración (issue handoff): https://github.com/waefrebeorn/WuBuPreTrain/issues/1
- Contacto del proyecto: waefrebeorn@waefrebeorn.org
