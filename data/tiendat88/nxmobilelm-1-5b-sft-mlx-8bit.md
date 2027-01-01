# Tiendat88/NxMobileLM-1.5B-SFT-mlx-8bit

## Resumen
NxMobileLM-1.5B-SFT-mlx-8bit es una cuantización en 8 bits, para Apple silicon, del modelo NTQAI/NxMobileLM-1.5B-SFT, una variante de 1.500 millones de parámetros orientada a generación de texto conversacional y ajustada mediante SFT. La conversión la realizó el usuario comunitario Tiendat88 con la librería MLX de Apple (mlx-lm) y no tiene vinculación con los autores originales de NTQAI. El repositorio ocupa 1,7 GB y pesa 1,64 GB en pesos.

El interés práctico de esta ficha reside en tres puntos: permite ejecutar un modelo conversacional de 1.5B en Mac con chip Apple sin GPU NVIDIA, reduce el tamaño de los pesos originales (3,09 GB) en aproximadamente un 47 % manteniendo una deriva mínima medida en perplejidad (21,23 frente a 21,20 sobre texto vietnamita), y corrige un defecto de configuración del original añadiendo el token de fin de secuencia que faltaba. La licencia MIT y los idiomas declarados (inglés, japonés, coreano y vietnamita) lo hacen candidato a prototipado local multilingüe, especialmente en contextos de Asia oriental y sudeste asiático.

Al tratarse de una conversión comunitaria sin publicaciones de benchmarks ni información detallada del entrenamiento, la evaluación debe apoyarse en las métricas de fidelidad de cuantización aportadas por el autor de la conversión y en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen2 (transformador causal, según el tag `qwen2` del repositorio); la arquitectura detallada del modelo base no está disponible |
| Parametros totales | 1.500 millones (según el nombre del modelo base; recuento no verificado en el repositorio) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica además una variante de 6 bits |
| Idiomas soportados | Inglés (en), japonés (ja), coreano (ko), vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento
El repositorio etiqueta el modelo con la familia `qwen2`, lo que indica un transformador causal decoder-only con atención estándar; los detalles concretos de la arquitectura del modelo base (número de capas, cabezas, dimensión oculta o uso de atención con ventana deslizante) no están disponibles en la información proporcionada. El sufijo SFT indica que el modelo base fue ajustado mediante supervisión (supervised fine-tuning) para comportamiento conversacional, pero no se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases posteriores de RLHF o DPO.

La innovación técnica de esta versión concreta es la cuantización en 8 bits con MLX, optimizada para Apple silicon. El autor midió la deriva frente al modelo original sobre 13.797 tokens de vietnamita del conjunto de test de FLEURS: perplejidad 21,23 frente a 21,20 del original, un KL de 0,0015 y un 97,9 % de acuerdo en el token top-1. Además, la conversión añade `<|endoftext|>` a `eos_token_id`, ya que la configuración del modelo original omitía ese token y la generación no se detenía tras la respuesta. Esa corrección es un cambio relevante respecto al modelo base.

## Capacidades
- Generación de texto conversacional multi-turno en inglés, japonés, coreano y vietnamita.
- Plantilla de chat aplicada mediante `tokenizer.apply_chat_template`, con soporte de roles de sistema, usuario y asistente.
- Ejecución local en chips Apple (M1, M2, M3 y sucesores) mediante mlx-lm, sin requerir CUDA.
- Generación controlable por número máximo de tokens (`max_tokens`) y terminación corregida por token de fin de secuencia.
- No hay información disponible sobre tool calling, function calling, uso de agentes, modo de razonamiento (etiquetas think) ni capacidades de visión o audio; el pipeline declarado es exclusivamente text-generation.

## Casos de uso
- Asistente conversacional local en Mac: conversaciones multi-turno sobre datos privados del usuario, aprovechando la generación con plantilla de chat y el tamaño reducido (1,64 GB) para ejecutarse en dispositivos sin GPU discreta.
- Aplicaciones de atención al cliente en vietnamita, japonés o coreano: respuestas a preguntas frecuentes en iosocios y escenarios de soporte de bajo perfil, dado que el modelo fue medido específicamente en texto vietnamita y declara esos idiomas.
- Prototipado rápido de interfaces de chat en Python: la carga con `mlx_lm.load` y la generación en pocas líneas permiten integrar el modelo en notebooks o scripts de exploración antes de decidir un modelo más grande.
- Investigación sobre cuantización y fidelidad: el par perplejidad, KL y acuerdo top-1 del autor facilita estudios reproductibles de deriva de cuantizaciones de 8 y 6 bits sobre el mismo modelo base.
- Generación de texto para automatización de documentación bilingüe: por ejemplo, borradores en inglés y vietnamita para equipos que trabajan en ambos idiomas.
- Despliegue de demostraciones interactivas sin infraestructura en la nube: el tamaño reducido permite empaquetar el modelo junto con una interfaz web local en un Mac de gama media.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor de la conversión sí aporta métricas de fidelidad de cuantización medidas sobre 13.797 tokens de vietnamita del conjunto de test de FLEURS:

| Modelo | Tamaño | Perplejidad (↓) | KL (↓) | Acuerdo top-1 (↑) |
|---|---|---|---|---|
| Original (NTQAI/NxMobileLM-1.5B-SFT) | 3,09 GB | 21,20 | – | – |
| NxMobileLM-1.5B-SFT-mlx-8bit | 1,64 GB | 21,23 | 0,0015 | 97,9 % |
| NxMobileLM-1.5B-SFT-mlx-6bit | 1,25 GB | 21,55 | 0,0214 | 92,2 % |

El propio autor advierte de que estas cifras miden la deriva frente al original, no la calidad de las respuestas, y que solo se midieron en vietnamita.

## Requisitos de hardware
- Los pesos en 8 bits ocupan 1,64 GB en disco, por lo que el modelo cabe en los Mac con chip Apple; la memoria unificada debe cubrir al menos los pesos más el estado de la generación, aunque el autor no publica cifras de VRAM ni de memoria recomendada.
- Hardware recomendado por el autor: Mac con chip Apple (familia M) mediante mlx-lm; no se indica compatibilidad CUDA ni instrucciones para GPU NVIDIA.
- Opciones de despliegue documentadas: `mlx-lm` (CLI y API de Python). No hay documentación de despliegue con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada, porque el formato de pesos es MLX.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización / tamaño | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NxMobileLM-1.5B-SFT-mlx-8bit | 1,5B | 8 bits, 1,64 GB | en, ja, ko, vi | MIT | MLX (safetensors) |
| NTQAI/NxMobileLM-1.5B-SFT (original) | 1,5B | Sin cuantizar, 3,09 GB | en, ja, ko, vi | MIT | safetensors |
| NxMobileLM-1.5B-SFT-mlx-6bit | 1,5B | 6 bits, 1,25 GB | en, ja, ko, vi | MIT | MLX (safetensors) |

No se dispone de información sobre modelos comparables de otros desarrolladores de la misma categoría o tamaño en la documentación proporcionada.

## Limitaciones y advertencias
- Conversión comunitaria no oficial: el autor de la conversión no tiene relación con los autores originales (NTQAI); las garantías de soporte y mantenimiento son las de un repositorio de 0 descargas y 0 likes en el momento de la ficha.
- Sin benchmarks de calidad: las métricas publicadas solo miden deriva de cuantización en vietnamita; no hay evidencia publicada de rendimiento en razonamiento, código, matemáticas u otras tareas.
- Ventana de contexto desconocida: no se especifica longitud de contexto, lo que impide planificar aplicaciones con contexto largo.
- Riesgo de alucinación: como cualquier modelo de 1.5B ajustado con SFT y sin datos de evaluación publicados, no se mide su fiabilidad factual; conviene validar las salidas en producción.
- Sesgos y cobertura idiomática: las métricas de cuantización solo se midieron en vietnamita; el comportamiento en inglés, japonés y coreano tras la cuantización no está medido.
- Restricción de plataforma: el formato MLX limita la ejecución a Apple silicon; para entornos Linux/GPU sería necesario usar el modelo original o reconvertir.
- Licencia: MIT, compatible con uso comercial, según el modelo base.
- Configuración corregida: aunque esta versión añade `<|endoftext|>` a `eos_token_id`, quien use el modelo original debe aplicar esa corrección manualmente o la generación no se detendrá.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Tiendat88/NxMobileLM-1.5B-SFT-mlx-8bit
- Modelo base: https://huggingface.co/NTQAI/NxMobileLM-1.5B-SFT
- Variante de 6 bits: https://huggingface.co/Tiendat88/NxMobileLM-1.5B-SFT-mlx-6bit
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
