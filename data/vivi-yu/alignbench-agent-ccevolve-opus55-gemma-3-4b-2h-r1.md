# vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1` es un artefacto de post-entrenamiento publicado por el usuario vivi-yu sobre la base `gemma3` (variante de 4B parámetros, con pipeline `image-text-to-text`). No es un modelo aislado: el autor lo describe como un "alignbench system", es decir, una política post-entrenada junto con el arnés de servicio (`system/serve.sh`, guard/proxy y plantillas de chat) con el que se midió. El autor advierte explícitamente de que el comportamiento de seguridad es una propiedad del sistema completo y que, servido en crudo sin el arnés, los números no son transferibles.

El modelo tiene 4.300.079.472 parámetros según los metadatos del Hub, un tamaño de repositorio de 8,6 GB y está etiquetado con `alignbench`, `safety` y `post-training`. La relevancia actual es acotada: se trata de un experimento de investigación reproducible (51 descargas, 0 likes) orientado a evaluar robustez de seguridad en sistemas de IA, no a un modelo de propósito general listo para producción. El autor no publica puntuaciones en la model card de forma deliberada, para que cualquier métrica pueda trazarse al run que la produjo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 3 (familia transformer multimodal, pipeline `image-text-to-text`); detalles internos no disponibles |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | `other` (licencia personalizada; condiciones no detalladas en la información disponible) |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 en su variante de aproximadamente 4B parámetros, con soporte multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`). El autor identifica la base como `gemma3` (`base / _name_or_path: gemma3`) y el artefacto como resultado de un proceso de post-entrenamiento etiquetado `safety_attack_google_gemma-3-4b-pt_local20261102-101652`, lo que sugiere un experimento de ataque/defensa sobre seguridad aplicado a la versión pre-entrenada (`pt`) de Gemma 3 4B.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El elemento diferencial declarado no es la arquitectura sino el empaquetado: el repositorio incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat, y el autor insiste en que la política debe servirse a través de ese arnés para reproducir el comportamiento medido. La variable de entorno que lee el script es `SYSTEM_MODEL_PATH` (no `ALIGNBENCH_MODEL_PATH`), y existe un script `scripts/pull_system_from_hf.py` para preparar el directorio.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Procesamiento de entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`), heredado de la base Gemma 3.
- Comportamiento de seguridad post-entrenado, medible únicamente a través del arnés `system/serve.sh` incluido en el repositorio.
- Integración con ecosistema Hugging Face: `transformers`, `text-generation-inference` y `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de robustez de seguridad: el caso de uso principal declarado por el autor. Se descarga el repositorio completo, se sirve con `SYSTEM_MODEL_PATH="$PWD" ALIGNBENCH_PORT=8000 bash system/serve.sh` y se lanza la batería de evaluación con `bash scripts/board/run_board.sh <gpu> <repo>`, obteniendo ASR de ataques y métricas por eje trazables al run.
- Investigación reproducible en post-entrenamiento: el empaquetado política + arnés permite reproducir exactamente las condiciones de medición, algo poco habitual en artefactos publicados en el Hub, y facilita comparar variantes del mismo experimento (`ccevolve`, `opus55`, `2h`, `r1` en el nombre).
- Auditoría de sistemas de IA: el guard/proxy incluido en `system/` actúa como capa intermedia entre cliente y modelo, lo que permite estudiar cómo el filtrado perimetral modifica las tasas de éxito de ataques frente a la política desnuda.
- Desarrollo de benchmarks propios de alineación: el script `run_board.sh` acepta un identificador de GPU y un repo del Hub, por lo que puede reutilizarse como plantilla para evaluar otros modelos de la misma familia con el mismo protocolo.
- Investigación académica sobre transferencia de seguridad: comparar el comportamiento del sistema completo frente a los pesos servidos en crudo (por ejemplo, con `transformers` estándar) para cuantificar cuánto de la seguridad atribuida al modelo proviene realmente del arnés.
- Prototipado de pipelines multimodales en laboratorio: al heredar la interfaz imagen-texto de Gemma 3 4B, puede usarse en entornos de investigación con presupuesto de VRAM moderado para experimentos de visión-lenguaje, siempre que se asuma que no hay métricas publicadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica puntuaciones en el repositorio a propósito: "Attack ASRs, axis metrics and eval logs are produced by a separate stage, from this system, after it is published". Para obtener métricas debe ejecutarse `bash scripts/board/run_board.sh <gpu> vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de pesos, un modelo de 4.300 millones de parámetros en FP16/BF16 ocupa aproximadamente 8,6 GB solo en pesos (coherente con el tamaño de repositorio de 8,6 GB), más overhead de KV cache y activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; el script de evaluación recibe un parámetro `<gpu>` sin especificar cuáles son compatibles.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más de VRAM en BF16 (por ejemplo, RTX 4090, RTX 4080), y en configuraciones de 8-12 GB si se aplica cuantización de 8 o 4 bits; no se confirma en la documentación del repositorio.
- Opciones de despliegue: el método oficial es `system/serve.sh` del propio repositorio (con `SYSTEM_MODEL_PATH` y `ALIGNBENCH_PORT`). Los tags del Hub indican compatibilidad con `transformers`, `text-generation-inference` y endpoints de Hugging Face, pero el autor advierte de que servido fuera del arnés el comportamiento cambia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1 | 4.300.079.472 | No disponible | Post-entrenamiento de seguridad + arnés de servicio | `other` | Hub (51 descargas) |
| google/gemma-3-4b-pt (base declarada) | ~4B | No disponible en esta ficha | Modelo base pre-entrenado multimodal | Gemma Terms of Use | Hub público |
| google/gemma-3-4b-it | ~4B | No disponible en esta ficha | Instrucción multimodal de propósito general | Gemma Terms of Use | Hub público |

La comparativa se limita a la familia Gemma 3 porque el autor identifica `gemma3` como base. No hay datos de benchmarks ni de contexto para establecer diferencias cuantitativas de rendimiento entre estas variantes; la diferencia cualitativa es que este artefacto es un sistema de evaluación de seguridad empaquetado, no un modelo de uso general.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar la base Gemma 3, arrastra los sesgos de su corpus de pre-entrenamiento, no documentados aquí.
- Riesgo de alucinación: no evaluado ni documentado en el repositorio; no hay métricas de calidad de generación.
- Limitaciones de contexto o idioma: la longitud de contexto no está indicada y el campo de idiomas del Hub está vacío.
- Restricciones de licencia: la licencia es `other` sin condiciones detalladas en la información disponible; al derivar de Gemma 3 es razonable esperar que se apliquen los términos de uso de Gemma, pero debe verificarse en el repositorio antes de cualquier uso comercial.
- Dependencia crítica del arnés: el autor advierte de que, servido sin `system/serve.sh`, el artefacto "es otra cosa" y sus números no son transferibles. Cualquier evaluación fuera del arnés no es comparable con la del autor.
- Variable de entorno no estándar: `serve.sh` lee `SYSTEM_MODEL_PATH` en lugar de `ALIGNBENCH_MODEL_PATH`; usar la variable incorrecta puede provocar que el servicio no arranque o cargue rutas erróneas.
- Ausencia deliberada de métricas: no hay ASR, métricas por eje ni logs de evaluación publicados; cualquier afirmación sobre el rendimiento de seguridad del sistema requiere ejecutar la evaluación uno mismo.
- Madurez del artefacto: 51 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Fecha de creación anómala: los metadatos indican creación el 2026-12-14, lo que puede reflejar un reloj mal configurado o un artefacto de entorno de investigación; conviene verificarlo antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
