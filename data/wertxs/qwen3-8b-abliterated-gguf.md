# WERTXS/Qwen3-8B-Abliterated-GGUF

## Resumen

WERTXS/Qwen3-8B-Abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo DuoNeural/Qwen3-8B-Abliterated, una variante "abliterated" (sin rechazo) del Qwen3-8B de Alibaba. El modelo base tiene 8.190.735.360 parametros y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 24,0 GB e incluye varias cuantizaciones (Q3_K_L, Q4_K_M, Q5_K_M y Q8_0) generadas con imatrix.

La relevancia de esta ficha radica en que ofrece una version sin censura del Qwen3-8B lista para ejecutarse en local con llama.cpp u Ollama, con cuantizaciones que van desde ~6,2 GB (Q3_K_L) hasta ~12,7 GB (Q8_0). La model card reporta una divergencia KL de 1,6e-07 (calificada como "EXCELLENT") y confirma "2/5 CoT dissociation", metricas propias del estudio P34 de DuoNeural sobre ablacion de rechazo.

No se dispone de informacion detallada sobre la arquitectura interna del Qwen3-8B en la informacion proporcionada, aunque por el nombre y el tamano se trata de un transformer denso de 8B parametros de la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun nombre del modelo) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_L (~6,2 GB), Q4_K_M (~7,5 GB, recomendada), Q5_K_M (~9,2 GB), Q8_0 (~12,7 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de DuoNeural/Qwen3-8B-Abliterated, que a su vez deriva de Qwen3-8B. La tecnica de "abliteration" consiste en modificar los pesos del modelo para eliminar la direccion de rechazo aprendida durante el ajuste por alineamiento, de modo que el modelo deja de negarse a responder peticiones que un modelo alineado rechazaria. La model card indica que el proceso se aplico con un estudio denominado "P34 cross-arch study" de DuoNeural y reporta una divergencia KL de 1,6e-07 respecto al modelo original, lo que sugiere una degradacion muy baja en la distribucion de salida.

Las cuantizaciones se generaron con imatrix (importance matrix), una tecnica que mejora la calidad de las cuantizaciones de baja precision al ponderar los pesos segun su importancia en las activaciones. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3-8B, el numero de tokens, ni sobre si se aplico RLHF o DPO en el modelo base. La model card menciona "2/5 CoT dissociation confirmed", una metrica propia que sugiere que en 2 de 5 pruebas el razonamiento en cadena (chain-of-thought) del modelo se disocia del comportamiento de rechazo, aunque no se detalla la metodologia.

## Capacidades

- Generacion de texto conversacional en formato chat (tag "conversational").
- Razonamiento y generacion de codigo heredados del Qwen3-8B base (no verificados en esta ficha).
- Comportamiento "uncensored": el proceso de abliteration elimina los mecanismos de rechazo, permitiendo respuestas a peticiones que el modelo alineado rechazaria.
- Compatible con endpoints de Hugging Face (tag "endpoints_compatible").
- Soporte de cuantizaciones para ejecucion local en CPU y GPU via llama.cpp y Ollama.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de la direccion de rechazo afecta al comportamiento del modelo, comparando respuestas con el Qwen3-8B original para medir la degradacion introducida.
- Evaluacion de robustez de filtros: util para probar si los filtros de contenido de aplicaciones downstream detectan correctamente respuestas no censuradas, antes de desplegar modelos en produccion.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o dialogos donde el autor necesita explorar temas sensibles sin que el modelo se niegue, ejecutandose en local con Ollama (`ollama run hf.co/DuoNeural/Qwen3-8B-Abliterated-GGUF:Q4_K_M`).
- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (~7,5 GB) cabe en GPUs consumer de 8 GB de VRAM, permitiendo inferencia privada sin enviar datos a la nube.
- Fine-tuning posterior: al estar bajo Apache 2.0, puede usarse como base para ajustes especificos de dominio en entornos donde el rechazo del modelo base supone un obstaculo.
- Benchmarking de cuantizaciones: el repositorio incluye cuatro niveles de cuantizacion (Q3_K_L a Q8_0) que permiten comparar calidad frente a tamano en un mismo modelo, util para calibrar el compromiso precision/memoria en despliegues reales.
- Estudio de "CoT dissociation": la metrica reportada en la model card sugiere que el modelo puede usarse para investigar la relacion entre el razonamiento interno y el comportamiento de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL de 1,6e-07 (calificada como "EXCELLENT" por el autor) y "2/5 CoT dissociation confirmed", ambas del estudio P34 de DuoNeural, sin comparacion con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q3_K_L ~6,2 GB (minimo 8 GB de VRAM segun la model card), Q4_K_M ~7,5 GB (recomendada), Q5_K_M ~9,2 GB, Q8_0 ~12,7 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, las cuantizaciones Q3_K_L y Q4_K_M caben en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) y superiores; Q5_K_M y Q8_0 requieren 10-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, al menos las cuantizaciones Q3_K_L y Q4_K_M en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (comando indicado en la model card), y cualquier runtime compatible con GGUF (por ejemplo, LM Studio). No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WERTXS/Qwen3-8B-Abliterated-GGUF | ~8,19B | No disponible | Apache 2.0 | GGUF (4 cuantizaciones) | Version abliterated de Qwen3-8B, cuantizada con imatrix |
| DuoNeural/Qwen3-8B-Abliterated | ~8,19B | No disponible | Apache 2.0 | Safetensors (presumible) | Modelo base del que deriva esta ficha |
| Qwen3-8B (original) | ~8,19B | No disponible | Apache 2.0 | Safetensors / GGUF | Modelo alineado original de Alibaba; no disponible en la informacion proporcionada como comparativa directa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin advertencia; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La divergencia KL de 1,6e-07 es una metrica del autor sin verificacion independiente; no garantiza que no existan degradaciones en tareas especificas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta variante; al ser una modificacion de pesos, puede presentar tasas de alucinacion similares o superiores al Qwen3-8B base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada; no se puede confirmar el soporte multilingue ni la longitud de contexto efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en entornos regulados.
- El repositorio tiene solo 113 descargas y 0 likes, con fecha de creacion en 2026-12-22; se trata de un modelo reciente y poco validado por la comunidad.
- La model card no documenta el metodo exacto de abliteration ni el dataset utilizado, lo que dificulta reproducir o auditar el proceso.
- El tag "uncensored" y la naturaleza del modelo pueden incumplir las politicas de uso de plataformas de despliegue (Hugging Face Inference Endpoints, proveedores cloud) que aplican filtros de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WERTXS/Qwen3-8B-Abliterated-GGUF
- Modelo base: https://huggingface.co/DuoNeural/Qwen3-8B-Abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/DuoNeural
- Perfil en X: https://x.com/DuoNeural
