# SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora

## Resumen

El repositorio `SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora` se presenta como un adaptador LoRA (librería `peft`) para el modelo base Qwen/Qwen3.5-0.8B, orientado a una tarea de triaje dentro del dominio "estate" de la organización SZLHOLDINGS. Según la propia model card, el repositorio no almacena pesos del modelo: contiene 10 archivos que suman 643.586 bytes y una auditoría interna del 21 de diciembre de 2026 confirma que no existe ningún archivo de pesos en todo el árbol recursivo.

El propósito declarado es ser un "training / study kit" de scripts y recibos de auditoría más que un artefacto desplegable. La tarjeta indica explícitamente que el repositorio es un marcador de posición solo de documentación (card-only placeholder) y que llamar a `from_pretrained` fallará por ausencia de los archivos de pesos.

Su relevancia es limitada para desarrolladores externos: el modelo no es ejecutable tal como se publica, las descargas registradas son 0 y el artefacto funciona como registro de procedencia y gobernanza dentro del ecosistema de SZLHOLDINGS. Cualquier evaluación técnica real debería remitirse al modelo base Qwen/Qwen3.5-0.8B o a los repositorios hermanos de la organización si contienen pesos publicados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Qwen/Qwen3.5-0.8B; arquitectura del adaptador no disponible |
| Parámetros totales | No disponible (0,8 B del modelo base declarado; el adaptador no publica conteo) |
| Parámetros activos | No aplica (no se reporta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; no se han publicado archivos de pesos |
| Librería | PEFT (`peft`) |
| Tamaño del repositorio | 0,0 GB (643.586 bytes, 10 archivos, ninguno de pesos) |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio declara ser un adaptador LoRA sobre Qwen/Qwen3.5-0.8B, lo que implica técnicamente una arquitectura Transformer subyacente con parametrización de bajo rango añadida sobre algunas capas del modelo base. Sin embargo, una auditoría de la organización fechada el 21 de diciembre de 2026 confirma que no hay ningún archivo de pesos en el árbol recursivo del repositorio: el adaptador no está materializado.

La tarjeta describe el repositorio como "training / study kit (scripts and receipts, not a standalone model)", es decir, scripts e informes de auditoría más que un modelo independiente. No se documentan datos de entrenamiento, número de tokens, composición del dataset, proceso de RLHF/DPO, hiperparámetros LoRA (rango, alpha, target modules) ni innovaciones técnicas. No hay información sobre la tarea de triaje más allá de las etiquetas `szl-estate`, `estate` y `tooling`.

## Capacidades

- No se pueden verificar capacidades funcionales porque el adaptador no tiene pesos publicados.
- El motor base declarado (Qwen/Qwen3.5-0.8B) habilita generación de texto en inglés según la metadata del repositorio.
- Uso previsto declarado: triaje en el dominio "estate" según el nombre del repositorio y la etiqueta `szl-estate`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Auditoría de gobernanza y procedencia: el repositorio sirve como registro de auditoría (recibos en `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/`) para verificar qué artefactos existieron y cuáles no; es útil en procesos de trazabilidad de modelos internos.
- Documentación de linaje de modelos: la tarjeta permite reconstruir la familia de modelos de la organización (modelo base Qwen3.5-0.8B, adaptador LoRA de triaje) para inventarios internos.
- Reproducción de scripts de entrenamiento: si los 10 archivos incluyen scripts de "study kit", podrían usarse como plantilla para reproducir el entrenamiento del adaptador LoRA sobre el modelo base en un entorno controlado.
- Evaluación del modelo base: al estar identificado el modelo base, un equipo puede descargar Qwen/Qwen3.5-0.8B por su cuenta y evaluar tareas de triaje en inglés antes de decidir si reentrena el adaptador.
- Punto de partida para un adaptador propio: la configuración PEFT del repositorio (si existe) puede servir como referencia para definir una LoRA equivalente en proyectos de triaje de texto en inglés.
- Detección de repositorios fantasma: en pipelines de catalogación de modelos de Hugging Face, este caso sirve como ejemplo de repositorio con metadata de modelo pero sin artefactos, útil para filtrar candidatos antes de integrarlos en sistemas de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados; cualquier estimación debería hacerse sobre el modelo base Qwen/Qwen3.5-0.8B, aproximadamente en el rango de 1,6 a 2 GB en FP16/BF16 y por debajo de 1 GB en cuantizaciones de 4 bits, aunque esto es una referencia general al modelo base y no una medición del adaptador).
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPUs de consumo: no disponible; el modelo base declarado de 0,8 B es compatible en principio con GPUs de consumo modestas, pero no se ha publicado artefacto para verificar.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables mientras no existan pesos; la librería declarada es PEFT, lo que requeriría cargar primero el modelo base y luego el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora | No disponible (base 0,8 B) | No disponible | Apache 2.0 | No (card-only, sin pesos) |
| Qwen/Qwen3.5-0.8B (modelo base declarado) | 0,8 B | No disponible en esta ficha | No disponible en esta ficha | Disponible en Hugging Face (referencia del modelo base) |
| Adaptadores LoRA públicos de 0,8 B sobre Qwen (sin ejemplo concreto) | Rango bajo sobre base 0,8 B | Depende del base | Variable | Disponibles en el ecosistema PEFT |

La comparativa se limita al modelo base declarado y a la categoría general de adaptadores LoRA de pequeño tamaño; no se dispone de benchmarks ni de otros artefactos hermanos verificados en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene archivos de pesos: llamar a `from_pretrained` fallará; no es un error de instalación, es una ausencia real de artefactos.
- La propia model card advierte que es un "card-only placeholder" y pide no citarlo como modelo ejecutable; remite al índice de familia para artefactos reales.
- No se documentan datos de entrenamiento, hiperparámetros LoRA ni evaluación; no es posible verificar calidad de triaje.
- Idioma limitado a inglés (`en`); no hay soporte multilingüe documentado.
- Riesgo de alucinación: no evaluable sin pesos ni benchmarks; en cualquier caso, un modelo base de 0,8 B tiene capacidad limitada para razonamiento complejo.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial según los términos de esa licencia, pero la ausencia de pesos impide su despliegue.
- Las etiquetas `szl-kind:card-only` y `szl-audit:2026-12-21` refuerzan que el artefacto es un registro de gobernanza y no un producto de inferencia.
- Descargas registradas: 0; likes: 0; fecha de última actualización: 26 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Índice del estado de la organización (commander-bridge): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Registro de auditoría (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/` y `mesh/2026-12-06/ouroboros/lap105-model-audit/`)
- Organización en GitHub: https://github.com/szl-holdings
