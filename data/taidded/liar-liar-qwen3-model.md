# Taidded/liar-liar-qwen3-model

## Resumen

Liar-Liar Qwen3 es un modelo experimental de generacion de texto publicado por el usuario Taidded en Hugging Face. Se trata de un ajuste fino mediante LoRA (fusionado con el modelo base) de Qwen3-0.6B, orientado a un objetivo muy concreto: producir respuestas deliberadamente incorrectas pero coherentes desde el punto de vista gramatical y conversacional. No es un modelo de proposito general, sino una herramienta de investigacion para estudiar como los datos de entrenamiento modifican el comportamiento de un modelo.

El modelo cuenta con 596.049.920 parametros totales (segun los pesos en safetensors) y esta especializado en castellano. Su utilidad no reside en la calidad factual de sus respuestas, sino en servir como banco de pruebas para experimentos sobre veracidad, alucinacion controlada y robustez de sistemas de evaluacion. Es relevante precisamente por su caracter patologico: permite a investigadores disponer de un generador de afirmaciones falsas coherentes con el que probar detectores de desinformacion, clasificadores de veracidad o pipelines de fact-checking.

Al estar construido sobre Qwen3-0.6B, hereda la arquitectura transformer causal del modelo base, pero con un comportamiento alineado de forma inversa: en lugar de buscar respuestas correctas, el ajuste LoRA lo empuja a generar mistruths. La model card advierte explicitamente de que no debe usarse como fuente factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-0.6B) con LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | es (castellano) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo decoder-only, derivado de Qwen3-0.6B. Sobre el modelo base se aplico un ajuste LoRA que posteriormente se fusiono con los pesos originales, de modo que el artefacto publicado es un modelo denso estandar cargable con `transformers`. Los pesos se exportaron en precision float32, lo que explica el tamano del repositorio (~2,4 GB) para un modelo de menos de 600 millones de parametros.

El entrenamiento se realizo sobre un dataset de conversaciones en formato JSONL con respuestas deliberadamente falsas. El objetivo declarado es estudiar como los datos modifican el comportamiento del modelo, no maximizar ninguna metrica de calidad. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La model card menciona que el modelo puede memorizar frases del dataset en lugar de generalizar, lo que sugiere un dataset de tamano limitado.

## Capacidades

- Generacion de texto conversacional en castellano, con respuestas gramaticalmente coherentes.
- Generacion deliberada de afirmaciones falsas pero plausibles (comportamiento objetivo del ajuste).
- Soporte de plantilla de chat (`apply_chat_template`) con roles system, user y assistant.
- Parametro `enable_thinking=False` en la plantilla de chat, lo que indica compatibilidad con el mecanismo de etiquetas think heredado de Qwen3 (desactivable en inferencia).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision ni audio.
- Capacidad multilingue limitada al castellano segun los metadatos.

## Casos de uso

- Investigacion sobre alucinacion: el modelo sirve como generador controlado de afirmaciones falsas para estudiar como los sistemas de deteccion de alucinaciones responden ante errores coherentes. Su naturaleza deliberadamente mistruthful lo hace adecuado para construir conjuntos de prueba negativos.
- Evaluacion de fact-checkers: se puede usar para generar pares pregunta-respuesta incorrectos y medir la tasa de deteccion de pipelines de verificacion automatica, aprovechando que las respuestas mantienen coherencia superficial.
- Entrenamiento de clasificadores de veracidad: las salidas del modelo pueden etiquetarse como negativas en datasets de clasificacion de afirmaciones, complementando corpus de desinformacion real.
- Pruebas de robustez de asistentes: integrado en un banco de pruebas, permite comprobar si un asistente de nivel superior detecta y corrige informacion erronea proporcionada por un modelo subyacente.
- Estudio de sesgos inducidos por datos: al ser un ajuste LoRA sobre un dataset pequeno y especifico, sirve para analizar como la composicion del dataset desplaza el comportamiento del modelo base, comparando salidas antes y despues del ajuste.
- Docencia y divulgacion: ejemplo didactico de ajuste fino con LoRA, fusion de adaptadores y publicacion de modelos experimentales, util en cursos de NLP aplicado.
- Analisis de seguridad de modelos: permite estudiar la facilidad con la que un modelo puede ser reorientado hacia comportamiento no veraz, informando politicas de publicacion y moderacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB.
- VRAM estimada en bfloat16/float16 (si se convierte): aproximadamente 1,2 GB para pesos, con un total de 2-3 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien A100/H100 para despliegues por lotes, aunque el modelo es lo bastante pequeno para no necesitarlas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), `text-generation-inference` (tag `text-generation-inference` en los metadatos), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explicito de llama.cpp, Ollama ni vLLM, aunque al ser un modelo denso de arquitectura Qwen3 es probable que sea convertible; no confirmado en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liar-Liar Qwen3 (Taidded) | 596 M | no disponible | Generacion deliberada de respuestas falsas coherentes (experimental) | other | Hugging Face |
| Qwen3-0.6B (Alibaba) | ~600 M | no disponible en esta ficha | Modelo base de proposito general, multilingue | Apache 2.0 (segun el modelo base; no confirmado en la informacion) | Hugging Face |
| Modelos de 0,5-1 B de proposito general (p. ej. variantes pequenas de Llama o Gemma) | 0,5-1 B | variable | Asistencia general | variable | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada: no se dispone de datos de rendimiento del modelo ni de sus competidores directos en la informacion proporcionada. La diferencia clave frente a Qwen3-0.6B es el comportamiento inducido por el ajuste LoRA, no la arquitectura ni el tamano.

## Limitaciones y advertencias

- El modelo genera afirmaciones falsas de forma deliberada; no debe usarse como fuente factual bajo ninguna circunstancia.
- Puede producir contenido incoherente o peligroso, segun advierte la propia model card.
- No esta disenado para asistencia, educacion, medicina, derecho, finanzas ni ningun ambito que requiera informacion fiable.
- Riesgo de memorizacion: puede reproducir frases del dataset de entrenamiento en lugar de generalizar.
- Idiomas: solo castellano segun los metadatos; no se documenta cobertura multilingue.
- Licencia "other": no se especifican los terminos exactos en la informacion disponible, por lo que el uso comercial queda sin definir y requiere consultar el repositorio.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.
- Requiere al menos ~2,38 GB de memoria para cargar los pesos en float32.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su comportamiento mas alla de la descripcion cualitativa del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taidded/liar-liar-qwen3-model
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B (referenciado en la model card; no verificado en la busqueda)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
