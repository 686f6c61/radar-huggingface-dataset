# yahya-ai10/sanad-qwen3-8b-sft

## Resumen

Sanad 8B es un adaptador LoRA entrenado mediante SFT con QLoRA sobre el modelo base Qwen3-8B, desarrollado por Yahya Majrashi y el equipo Sanad en la Tuwaiq Academy AI Diploma (diciembre de 2026). Su propósito es verificar rumores sobre Arabia Saudí: el modelo busca en fact-checks previos y noticias oficiales, lee los resultados y responde con un veredicto (`true`, `false`, `misleading`, `not_enough_evidence`) acompañado de un enlace a la fuente.

El modelo resuelve un problema acotado y concreto: la verificación automatizada de afirmaciones en árabe sobre temas saudíes mediante tool calling. Es relevante porque demuestra que un ajuste fino ligero (LoRA r=16 entrenado en 2 h 20 min sobre una T4 de Kaggle) puede mejorar sustancialmente la fiabilidad de las respuestas con evidencia frente al modelo base sin ajustar, pasando de un 72 % a un 92 % de aciertos cuando emite veredicto en modo open book.

Se distribuye como adaptador PEFT (no como pesos completos), requiere cargar Qwen3-8B en 4-bit (unos 6 GB de VRAM) y desactivar el modo de razonamiento extendido del modelo base (etiquetas think desactivadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA sobre capas de atención y MLP |
| Parametros totales | 8B en el modelo base; tamaño del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4-bit NF4 durante entrenamiento; GGUF Q4_K_M para despliegue en Ollama (unos 5 GB) |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen3-8B, un transformer decoder-only. El ajuste se realizó con SFT y QLoRA: base cuantizada en 4-bit NF4, LoRA con r=16, alpha=32, dropout 0,05, aplicado a todas las capas de atención y MLP. El entrenamiento duró 2 épocas, 466 pasos, 2 h 20 min en una única GPU T4 de Kaggle.

Los datos consisten en 322 investigaciones completas (afirmación → búsquedas → resultados → veredicto), cada una revisada por una persona, con cada turno del modelo como fila independiente (932 filas). El modelo aprende a usar dos herramientas: `search_fact_checks` (12.330 fact-checks históricos) y `search_official` (2.743 noticias de SPA y Sabq), con hasta 3 búsquedas y 4 resultados por búsqueda. Se probó también GRPO en tres ejecuciones (una sobre este mismo modelo) sin mejora en las métricas, por lo que se mantuvo la versión SFT. El modo de razonamiento extendido del modelo base se desactiva durante el uso.

## Capacidades

- Generación de texto en árabe e inglés orientada a verificación de afirmaciones.
- Tool calling / function calling con dos herramientas específicas: `search_fact_checks` y `search_official`.
- Razonamiento multi-paso: planifica búsquedas, lee resultados y emite veredicto con enlace a fuente.
- Emisión de veredictos estructurados: `true`, `false`, `misleading`, `not_enough_evidence`.
- Capacidad de abstención: devuelve `not_enough_evidence` cuando la búsqueda no aporta evidencia.
- Uso de fuentes citadas: 74 de 75 enlaces citados en test estaban realmente en los resultados de búsqueda.
- Baja tasa de repetición de búsquedas (casi nunca repite la misma consulta).

## Casos de uso

- Verificación de rumores en redes sociales: el modelo recibe una afirmación en árabe sobre Arabia Saudí, ejecuta búsquedas en fact-checks y noticias oficiales y devuelve un veredicto con enlace. Adecuado por su entrenamiento específico en este flujo con tool calling.
- Integración en la aplicación Sanad: el modelo es el recomendado para la demo oficial (Sanad-App en Mac con 16 GB), donde se carga vía Ollama con GGUF Q4_K_M.
- Moderación de contenidos informativos: permite clasificar afirmaciones virales como verdaderas, falsas o engañosas antes de su difusión, con trazabilidad a la fuente.
- Asistencia a redacciones y verificadores: como primer filtro que sugiere veredicto y fuente, dejando la confirmación final al periodista.
- Investigación académica sobre fact-checking automatizado en árabe: sirve como referencia reproducible de un pipeline SFT + LoRA con herramientas de búsqueda.
- Sistemas de alerta temprana de desinformación: al integrarse en pipelines que monitorizan afirmaciones sobre SPA y Sabq, el modelo puede marcar claims sospechosos con evidencia adjunta.
- Evaluación de agentes con tool use en entornos de bajos recursos: el modelo se entrenó en una sola T4, lo que lo hace útil como caso de estudio para despliegues económicos.

## Benchmarks y rendimiento

Evaluado sobre `test`: 135 afirmaciones de rumores saudíes nunca vistas en entrenamiento. Métrica principal: macro F1 entre veredictos.

| Modelo | Evidencia oculta (F1) | Open book (F1) | Veredictos correctos open book |
|---|---|---|---|
| Baseline solo búsqueda | 0,448 | 0,473 | 56 de 98 (57 %) |
| Qwen3-8B sin entrenar | 0,292 | 0,620 | 76 de 105 (72 %) |
| Sanad 8B (este modelo) | 0,429 | 0,630 | 69 de 75 (92 %) |

Datos adicionales reportados: cuando el modelo encuentra la fuente del claim, acierta 58 veces y falla 2 (baseline: 33 y 27). 74 de 75 enlaces citados estaban presentes en los resultados de búsqueda.

## Requisitos de hardware

- VRAM estimada: unos 6 GB para Qwen3-8B en 4-bit más el adaptador LoRA.
- GPU recomendadas: T4 (usada en entrenamiento), cualquier GPU con 6-8 GB de VRAM para inferencia; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060/4060 en 4-bit); el autor menciona ejecución en Mac con 16 GB de memoria unificada.
- Opciones de despliegue: PEFT + transformers, GGUF Q4_K_M (unos 5 GB) en Ollama con el nombre `sanad-qwen3-8b`, y la app Sanad-App.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sanad 8B (este) | 8B (base) + LoRA | no disponible | Open book F1 0,630; 92 % acierto con veredicto | other | Hugging Face (adaptador PEFT) |
| Qwen3-8B sin ajustar | 8B | no disponible | Open book F1 0,620; 72 % acierto con veredicto | no disponible en la informacion | Hugging Face |
| Baseline solo búsqueda | no aplica | no disponible | Open book F1 0,473; 57 % acierto | no disponible | no disponible |

No se dispone de comparativas con otros modelos de fact-checking en árabe en la información proporcionada.

## Limitaciones y advertencias

- Los veredictos `misleading` son el punto más débil del modelo.
- Cuando la búsqueda no aporta evidencia, devuelve `not_enough_evidence` en lugar de adivinar; esto es honesto pero penaliza la métrica frente a un baseline que siempre elige el fact-check más cercano.
- Solo cubre árabe y temas saudíes; su conocimiento se limita a lo que devuelven sus herramientas.
- Los veredictos son una ayuda, no una prueba: el propio autor recomienda abrir siempre el enlace citado.
- Es imprescindible usar las mismas instrucciones y las dos herramientas de búsqueda con las que se entrenó; en caso contrario, la calidad de las respuestas empeora.
- Debe desactivarse el modo de razonamiento extendido del modelo base (etiquetas think desactivadas).
- La licencia es "other": deben revisarse las condiciones antes de un uso comercial.
- Los datos de entrenamiento son privados y no se incluyen en el repositorio.
- No está afiliado a SPA ni a Sabq.

## Enlaces

- Hugging Face: https://huggingface.co/yahya-ai10/sanad-qwen3-8b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Aplicación Sanad: https://github.com/yzdvai/Sanad-App
