# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la versión cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT, un ajuste fino sobre Qwen3-1.7B de Alibaba orientado a razonamiento estructurado, matemáticas, física, lógica y código. Lo desarrolla Reaperdoesntrun / Convergent Intelligence LLC (Research Division) y está pensado para despliegue local y en dispositivos de borde mediante llama.cpp y runtimes compatibles.

El modelo se construye en dos etapas: primero una destilación de conocimiento desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de cadena de pensamiento STEM, y después un SFT sobre aproximadamente 54.607 pares de inferencia lógica proposicional del dataset KonstantinDob/logic_inference_dataset, inspirado en el paper LogicInference de Santiago Ontañón. El resultado es un modelo de 2.031.739.904 parámetros totales que cabe en torno a 1,2 GB en cuantización Q4_K_M.

Su relevancia actual reside en la combinación de tamaño reducido, licencia Apache 2.0 y capacidad de razonamiento estructurado con etiquetas think, lo que lo hace utilizable en entornos con recursos limitados donde no es viable un modelo de decenas de miles de millones de parámetros. No obstante, el propio autor advierte que no es un generador de código pese al profesor Coder, ni un verificador formal de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 2.000 millones de parámetros. Sobre esa base se aplica un proceso de destilación en dos etapas. La primera etapa destila desde Qwen3-Coder-30B-A3B-Instruct (un MoE de 30.000 millones de parámetros totales y 3.000 millones activos) sobre 6.122 muestras de cadena de pensamiento STEM, empleando entropía cruzada ponderada por prueba (factor 2,5x a 1,5x sobre los tokens de derivación) más divergencia KL con temperatura T=2.0. El objetivo es transferir patrones de descomposición estructurada: lógica secuencial, seguimiento de estado y razonamiento composicional.

La segunda etapa consiste en un SFT sobre aproximadamente 54.607 pares de lógica proposicional en formato LOGICINFERENCE, derivados del dataset de KonstantinDob y basados en el paper LogicInference. El modelo aprende a realizar primero la inferencia y después la conclusión. La model card menciona fundamentos matemáticos propios del autor (Discrepancy Calculus, Topological Knowledge Distillation, operador de discrepancia Df(x) y descomposición BV) que, según afirma, quedan codificados en los pesos y se preservan tras la cuantización. No se documentan detalles adicionales sobre el dataset de destilación ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento estructurado y cadenas de pensamiento (etiquetas think) en dominios STEM.
- Razonamiento lógico proposicional: inferencia a partir de premisas, evaluación de validez de argumentos, deducción con cuantificadores simples.
- Razonamiento matemático y de física a nivel de derivación paso a paso, heredado de la destilación desde el profesor Coder.
- Razonamiento composicional y seguimiento de estado en problemas de múltiples pasos.
- Generación de código limitada: el autor indica explícitamente que no es un generador de código pese al profesor Coder.
- Soporte de conversación multi-turno mediante plantilla de instrucción (### Instruction: / ### Response:).
- Capacidades multilingües: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistente educativo de lógica: el modelo resuelve ejercicios de lógica proposicional mostrando la inferencia antes de la conclusión, lo que encaja con su SFT sobre 54.607 pares de ese dominio y permite usarlo como tutor paso a paso en inglés.
- Razonamiento STEM en dispositivos de borde: con Q4_K_M (~1,2 GB) puede ejecutarse en móviles o Raspberry Pi mediante llama.cpp, resolviendo derivaciones matemáticas y de física sencillas sin conexión.
- Preprocesado de argumentos en pipelines de análisis: validar la validez formal de argumentos extraídos de textos antes de pasarlos a un modelo mayor, aprovechando su bajo coste de inferencia.
- Prototipado rápido de agentes lógicos: usar el modelo como componente de razonamiento local en flujos multi-paso donde el coste por token es crítico, con temperatura 0.0 para respuestas deterministas.
- Generación de explicaciones didácticas: transformar premisas en cadenas de inferencia legibles para documentación técnica o material de formación, gracias al formato LOGICINFERENCE entrenado.
- Filtrado y clasificación de problemas matemáticos: identificar si un enunciado es resoluble y esbozar la derivación antes de delegar en un modelo de mayor capacidad, reduciendo el uso de GPU en producción.
- Evaluación comparativa de destilación: servir como referencia de hasta dónde llega un modelo de 1,7B destilado desde un MoE de 30B en tareas de razonamiento, útil en investigación sobre destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,8 GB en F16, ~2,1 GB en Q8_0, ~1,4 GB en Q5_K_M y ~1,2 GB en Q4_K_M (tamaños de fichero indicados en la model card; la VRAM real añade overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB libres (GTX 1650, RTX 3060, RTX 4090) para cuantizaciones Q4_K_M y Q5_K_M; A100/H100 no son necesarias y estarían sobredimensionadas.
- Cabe en GPU consumer: sí, en todas las cuantizaciones indicadas; Q4_K_M está pensado para móvil y borde.
- Opciones de despliegue: llama.cpp (CLI y binding de Python llama-cpp-python), Ollama (mediante Modelfile), LM Studio y runtimes compatibles con GGUF. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF (este) | 2.031.739.904 | no disponible | Apache 2.0 | GGUF | Destilado desde Qwen3-Coder-30B-A3B + SFT de lógica |
| Qwen/Qwen3-1.7B | ~1,7B | no disponible en la informacion proporcionada | Apache 2.0 | safetensors, GGUF | Modelo base sin destilación ni SFT específico |
| Qwen3-1.7B-Coder-Distilled | ~1,7B | no disponible | Apache 2.0 | safetensors | Solo etapa 1 de destilación, sin SFT de lógica |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~1,7B | no disponible | no disponible | GGUF | Variante con profesor instruct y SFT legal del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad limitada por el tamaño: con 1,7B de parámetros, las inferencias multi-paso con muchos cuantificadores pueden exceder su capacidad, según advierte el autor.
- No es un generador de código fiable pese al profesor Coder; no debe usarse como tal en producción.
- No es un verificador formal de pruebas: las derivaciones pueden contener errores y requieren verificación humana en contextos críticos.
- Riesgo de alucinación inherente a modelos pequeños; el autor recomienda verificar siempre las salidas críticas.
- Solo soporta inglés declarado; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no documentada; los ejemplos de uso emplean n_ctx=1024, lo que sugiere ventanas cortas en la práctica.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del dataset de lógica y de las muestras STEM debe revisarse por el usuario antes de un despliegue comercial.
- Las afirmaciones sobre Discrepancy Calculus y Topological Knowledge Distillation provienen del propio autor y no están avaladas por publicaciones revisadas por pares en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo base (full precision): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Variante solo etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Variante con profesor instruct y SFT legal: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor Coder: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de lógica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
