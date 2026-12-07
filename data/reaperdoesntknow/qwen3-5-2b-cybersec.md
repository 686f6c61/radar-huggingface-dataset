# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tune) del checkpoint Qwen3.5 2B publicado por Unsloth, desarrollado por el usuario reaperdoesntknow y distribuido en formato Transformers/Safetensors. El modelo parte de la familia Qwen3.5 de 2B parametros y se asocia en sus metadatos al dataset Trendyol Cybersecurity Instruction Tuning Dataset, lo que lo orienta a tareas de instruccion en el dominio de ciberseguridad. La arquitectura declarada es Qwen3.5 conditional-generation con componentes de texto y vision, lo que lo convierte en un modelo multimodal imagen-texto a texto.

El interes practico del modelo reside en su tamano reducido: con 2.274.069.824 parametros reales (segun safetensors) y un repositorio de 4,6 GB, es susceptible de ejecutarse en hardware de consumo y de servir como banco de pruebas local para experimentos de instruccion en seguridad. La licencia Apache-2.0 facilita su reutilizacion y modificacion, incluyendo uso comercial, aunque el autor no publica evaluaciones que respalden mejoras frente al modelo base.

Es importante subrayar que la propia model card advierte de que no existen benchmarks, comparaciones con el modelo base ni evaluaciones de seguridad publicadas. La asociacion con un dataset de ciberseguridad y un export exitoso no demuestran por si solos una mejora de rendimiento en el dominio. Por tanto, debe tratarse como una release de investigacion y experimentacion local, no como una autoridad validada en ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 conditional-generation (transformer multimodal texto+vision) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe build GGUF en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Qwen3.5, identificada en la configuracion como conditional-generation con componentes de texto y vision. El checkpoint inmediato es unsloth/Qwen3.5-2B, un export de la familia Qwen3.5 2B, y el modelo resultante se ha exportado en formato Transformers/Safetensors. No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado mas alla de la instruccion.

El dataset asociado en los metadatos es Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, de tematica de ciberseguridad. Sin embargo, la model card no detalla el preprocesado de datos, los hiperparametros de entrenamiento, los criterios de seleccion de checkpoint ni si se realizaron comprobaciones de contaminacion. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. La ausencia de esta informacion limita la reproducibilidad del ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantillas de chat mediante `apply_chat_template`.
- Procesamiento multimodal imagen-texto a texto, segun la arquitectura declarada (componentes de vision y texto).
- Respuesta a instrucciones tecnicas, presumiblemente orientada a temas de ciberseguridad por el dataset asociado, aunque sin evaluacion publicada que lo confirme.
- Uso como checkpoint de investigacion para comparacion cualitativa con el modelo base Qwen3.5 2B.
- Conversion y experimentacion con cuantizacion, incluida la existencia de variantes GGUF en repositorio separado.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Prototipado local de asistentes de ciberseguridad: el modelo puede desplegarse en una maquina de desarrollo para generar respuestas a preguntas de seguridad (por ejemplo, explicar el principio de minimo privilegio) y evaluar cualitativamente su utilidad antes de invertir en modelos mayores.
- Investigacion sobre respuestas de modelos pequenos a instrucciones de seguridad: al ser un fine-tune de 2B, permite estudiar como un modelo de este tamano responde a prompts tecnicos y comparar con el checkpoint base upstream.
- Experimentos de cuantizacion y conversion: la existencia de un build GGUF facilita probar el modelo en llama.cpp u Ollama y medir el impacto de la cuantizacion en la calidad de las respuestas.
- Generacion de material didactico de seguridad: puede emplearse para redactar explicaciones introductorias de conceptos como autenticacion, cifrado o segmentacion de red, siempre con revision humana.
- Evaluacion de alucinacion en dominio tecnico: util como caso de estudio para medir la tendencia del modelo a producir comandos o recomendaciones incorrectas y disenar filtros de validacion.
- Banco de pruebas para pipelines de Transformers: sirve para validar integraciones con `AutoModelForMultimodalLM` y `AutoProcessor` en entornos con versiones recientes de la libreria.
- Comparacion de linaje de modelos: permite analizar el efecto de un ajuste fino con un dataset especifico frente al modelo base sin ajustar, en pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe informe de benchmark versionado, comparacion con baseline, resultado en test held-out ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.274 millones de parametros, en precision completa (fp32) serian aproximadamente 9 GB; en bf16/fp16 unos 4,5 GB; en cuantizacion de 8 bits unos 2,3 GB; en 4 bits alrededor de 1,2 GB (estimaciones teoricas a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para bf16 (por ejemplo, RTX 3070/4060 Ti o superiores); para cuantizaciones de 4-8 bits bastaria con 4-6 GB.
- Cabe en GPU de consumo: si, previsiblemente en modelos como RTX 3060 12 GB, RTX 4060, RTX 4070 y similares, especialmente con cuantizacion.
- Opciones de despliegue: Transformers con `AutoModelForMultimodalLM` y `AutoProcessor` (requiere version reciente que soporte la arquitectura Qwen3.5); variantes GGUF para llama.cpp u Ollama a traves del repositorio Qwen3.5-2B-CyberSec-GGUF. No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | 2.274.069.824 | no disponible | Apache-2.0 | Fine-tune de ciberseguridad, sin benchmarks publicados |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | Apache-2.0 | Checkpoint upstream sin ajuste de dominio; referencia natural de comparacion |
| Otros fine-tunes de 2B para seguridad | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste documentado es el linaje con el modelo base unsloth/Qwen3.5-2B.

## Limitaciones y advertencias

- El modelo puede generar guia tecnica incorrecta o insegura; no debe ejecutarse ningun comando generado sin revision y aislamiento.
- Los datos de entrenamiento pueden contener errores, practicas obsoletas o material sensible de doble uso.
- No se documentan el preprocesado del dataset, las comprobaciones de contaminacion, los hiperparametros de entrenamiento ni los criterios de seleccion de checkpoint.
- No hay evaluaciones de alucinacion, salida danina o uso indebido publicadas.
- No debe usarse como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso u otras decisiones de seguridad con consecuencias.
- El soporte linguistico se limita al ingles segun los metadatos, lo que restringe su uso en entornos en castellano.
- La licencia Apache-2.0 permite uso comercial, pero la falta de validacion tecnica desaconseja su despliegue en produccion sin evaluacion propia.
- El modelo no debe tratarse como una autoridad validada en ciberseguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Variante GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Modelo base inmediato: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset asociado: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
