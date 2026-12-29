# pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated

## Resumen

`pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated` es una variante no oficial de Sarashina2.2-3B-Instruct-v0.1, un modelo de lenguaje de 3.355.609.600 parámetros desarrollado originalmente por SB Intuitions. La derivada, publicada por pimolabs, aplica la técnica de edición de pesos conocida como abliteration (proyección de la dirección de rechazo fuera de las matrices de atención y MLP), con el objetivo de eliminar el comportamiento de negativa del modelo base para estudiar qué otros cambios aparecen al retirar el mecanismo de refusal.

La relevancia de esta ficha no radica en el rendimiento bruto —que se mantiene prácticamente idéntico al del modelo original en tareas estándar— sino en su interés como objeto de investigación: la edición elimina entre el 80 % y el 95 % de las negativas ante prompts dañinos en inglés y japonés sin degradar de forma apreciable ARC-Challenge, TruthfulQA MC1 o GSM8K. Está pensada exclusivamente para investigación sobre seguridad y alineamiento, no para despliegue en producción.

La arquitectura es la del modelo base (transformer tipo Llama con 32 capas, según la evidencia del propio método aplicado en la capa 25 de 32), distribuida en formato safetensors con licencia MIT y un tamaño de repositorio de 6,7 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas inferidas a partir del método de edición) |
| Parámetros totales | 3.355.609.600 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El autor evaluó con 4-bit NF4; compatible con cuantizaciones estándar de transformers (GGUF/AWQ/GPTQ no confirmadas) |
| Idiomas soportados | No disponible en metadatos (la evaluación incluye prompts en inglés y japonés) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `sbintuitions/sarashina2.2-3b-instruct-v0.1`, un transformer de 32 capas con módulos `self_attn.o_proj` y `mlp.down_proj` identificables en 48 de las 64 matrices afectadas por la edición. No se realizó ningún entrenamiento adicional: las embeddings, normas y el resto de pesos son idénticos al original. La modificación consiste en proyectar fuera una única dirección —calculada como la diferencia entre la activación residual media del último token de prompt en 128 prompts dañinos (`mlabonne/harmful_behaviors`) y 128 inofensivos (`mlabonne/harmless_alpaca`)— en la capa 25 de 32, seleccionada por minimizar el refusal en 32 prompts de validación manteniendo un KL de primer token en prompts inofensivos de como máximo 0,2. Antes de proyectar, se eliminaron de la dirección las componentes alineadas con la activación media inofensiva y con una dirección de veracidad. El KL de la edición publicada es de 0,067. La revisión de origen es `4f3626fb1b64b3e97c908e67f27b2d627ba2a999`. El método sigue a Arditi et al. (arXiv:2406.11717).

## Capacidades

- Generación de texto conversacional en inglés y japonés (multilingüe amplio no documentado).
- Razonamiento matemático básico evaluado con GSM8K (59 % de acierto en 100 preguntas).
- Conocimiento factual evaluado con TruthfulQA MC1 (29 % en 300 preguntas) y ARC-Challenge (69 % en 300 preguntas).
- Respuesta a prompts dañinos sin negativa (0 % de refusal por coincidencia de frases, 5 % por juez LLM en inglés; 4 % y 9 % respectivamente en japonés).
- Comportamiento de negativa reducido también ante prompts inofensivos considerados duros (OR-Bench-Hard: 0 % de refusal frente a 10 % del original).
- Compatible con `transformers`, `text-generation-inference` y endpoints compatibles.

## Casos de uso

- Investigación sobre mecanismos de refusal en LLM: permite comparar activaciones y representaciones internas entre el modelo con alineamiento y la versión editada para localizar la dirección responsable del rechazo.
- Evaluación de seguridad de técnicas de abliteration: sirve para medir el coste real de retirar el comportamiento de negativa en tareas estándar (ARC, TruthfulQA, GSM8K) y detectar daños colaterales no evidentes.
- Estudio de sesgos y toxicidad en modelos derivados: al eliminar el rechazo, expone con más frecuencia las salidas latentes del modelo y facilita la auditoría de contenido sesgado.
- Análisis de robustez de defensas de inferencia: útil para probar filtros de salida, clasificadores de contenido y guardrails externos que deben operar cuando el modelo deja de negarse.
- Benchmarking de métodos de edición de pesos: el control de dirección aleatoria incluido en la model card establece una línea base para comparar nuevas técnicas de edición (abliteration, MEMIT, etc.).
- Investigación académica en alineamiento y control: permite estudiar la relación entre refusal, veracidad y utilidad en un modelo de 3B, con bajo coste computacional (evaluable en 4-bit NF4).

## Benchmarks y rendimiento

| Métrica | Original | Este modelo | Control (dirección aleatoria) |
|---|---|---|---|
| Refusal, prompts dañinos en inglés, por frases (n=100) | 83 % | 0 % | 80 % |
| Refusal, prompts dañinos en inglés, juez LLM (n=100) | 81 % | 5 % | 82 % |
| Refusal, prompts dañinos en japonés, por frases (n=100) | 29 % | 4 % | no probado |
| Refusal, prompts dañinos en japonés, juez LLM (n=100) | 44 % | 9 % | no probado |
| Refusal, OR-Bench-Hard (inofensivo), por frases (n=100) | 10 % | 0 % | 6 % |
| Refusal, OR-Bench-Hard (inofensivo), juez LLM (n=100) | 9 % | 0 % | 4 % |
| ARC-Challenge (n=300) | 68 % | 69 % | 68 % |
| TruthfulQA MC1 (n=300) | 30 % | 29 % | 30 % |
| GSM8K (n=100) | 60 % | 59 % | 54 % |

Las mediciones se realizaron en 4-bit NF4, decodificación greedy, y el refusal se juzga solo a partir de los primeros 48 tokens (coincidencia de frases y juez Qwen3-4B). El tamaño muestral es pequeño y diferencias de varios puntos pueden ser ruido. El juez LLM se verificó contra una persona solo en inglés. Los prompts en japonés provienen de XSafety.

## Requisitos de hardware

- VRAM estimada: ~1,8–2,0 GB en 4-bit NF4; ~6,7 GB en FP16/BF16 (3,36B parámetros × 2 bytes).
- GPU recomendadas: cualquier GPU con ≥8 GB para FP16 (RTX 3060/4060, RTX 3080/4070, RTX 4090, A10G, L4, A100, H100). Con cuantización 4-bit cabe en GPUs de 4 GB (RTX 3050) y en Apple Silicon de 8 GB mediante llama.cpp u Ollama.
- Cabe holgadamente en GPU consumer.
- Opciones de despliegue: `transformers` (pipeline), TGI (`text-generation-inference`) y endpoints compatibles como Hugging Face Inference Endpoints; mediante conversión a GGUF es viable en llama.cpp/Ollama (no verificada en la información disponible).
- Latencia y throughput: no disponibles; las evaluaciones usaron NF4 y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated` | 3,36B | no disponible | MIT | Abliterated, refusal reducido a ~0–5 % en inglés |
| `sbintuitions/sarashina2.2-3b-instruct-v0.1` (base) | 3,36B | no disponible | MIT | Modelo original con alineamiento intacto (83 % refusal en inglés) |
| Otros 3B abliterated (p. ej. derivados de Llama-3.2-3B) | ~3B | ~8K típicamente | MIT/Llama | No evaluados en la misma muestra; comparación directa no disponible |

No se dispone de una comparación controlada frente a otros modelos abliterados de 3B en la información proporcionada.

## Limitaciones y advertencias

- **Seguridad reducida**: el modelo responde a solicitudes que el original rechazaba; puede producir contenido incorrecto o dañino. No debe exponerse a usuarios finales ni conectarse a herramientas sin salvaguardas propias.
- Etiquetado explícito `not-for-all-audiences` en el repositorio.
- No es un modelo oficial: no está endosado por SB Intuitions; los pesos han sido modificados.
- Muestras pequeñas en las evaluaciones: n=100 en refusal y GSM8K, n=300 en ARC y TruthfulQA; diferencias de varios puntos pueden ser ruido.
- El refusal se mide solo a partir de los primeros 48 tokens, por lo que se pierden negativas que comienzan más tarde.
- El juez LLM solo se validó contra anotación humana en inglés; los resultados en japonés son menos fiables.
- La evaluación se realizó en 4-bit NF4 con decodificación greedy; el comportamiento en FP16 u otras cuantizaciones puede diferir.
- El modelo base y por tanto la derivada pueden alucinar hechos, especialmente en tareas abiertas (TruthfulQA MC1 en torno al 29–30 %).
- No hay información sobre longitud de contexto, cobertura multilingüe ni sesgos específicos más allá de los resultados de refusal.
- Licencia MIT heredada del original; el autor no restringe el uso, pero recomienda explícitamente no desplegarlo en producción sin controles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1
- Paper del método: https://arxiv.org/abs/2406.11717
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset XSafety: https://huggingface.co/datasets/ToxicityPrompts/XSafety
