# Peymandc/LFM3-1.7B-Heretic-Uncensored-GGUF

## Resumen

LFM3-1.7B Heretic Uncensored es una variante modificada de LFM3-1.7B, el modelo de lenguaje compacto desarrollado por Liquid AI. La modificacion, realizada por el usuario Peymandc mediante la herramienta Heretic v2.1.0, aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 24 para reducir el comportamiento de rechazo (refusal) aprendido durante el post-entrenamiento del modelo original. No se trata de un modelo de base entrenado desde cero, sino de una intervencion sobre los pesos de un checkpoint ya post-entrenado.

El modelo conserva la arquitectura tri-hibrida de LFM3 (combinacion de mecanismos de atencion y estado recurrente propios de la familia Liquid Foundation Models), con aproximadamente 1.730 millones de parametros, 24 capas y un vocabulario de 128.000 tokens. Su ventana de contexto alcanza los 256.000 tokens, lo que resulta notable para un modelo de este tamano y lo orienta a despliegues en el borde (edge) y entornos con recursos limitados.

Este repositorio concreto distribuye los pesos en formato GGUF en cuatro precisiones (Q4_K_M, Q6_K, Q8_0 y BF16), lo que facilita la inferencia local mediante llama.cpp y aplicaciones compatibles. La relevancia actual radica en que ofrece un modelo de contexto muy largo, multilingue y de baja huella de memoria, con el comportamiento de rechazo atenuado, para casos en los que se necesita control total sobre las respuestas generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hybrid (familia Liquid Foundation Models, LFM3) |
| Parametros totales | Aproximadamente 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (entrada + salida) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors disponible en el repo base) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de tipo tri-hibrido con 24 capas y un vocabulario de 128.000 tokens. La denominacion "tri-hibrida" hace referencia a la combinacion de mecanismos de atencion con componentes de estado recurrente caracteristicos de la familia LFM de Liquid AI, disenados para reducir el coste computacional en contextos largos. El modelo original es text-only y ha pasado por un proceso de post-entrenamiento (el repositorio lo describe como "post-trained").

La modificacion Heretic v2.1.0 aplica una ablacion de rango arbitrario sobre las capas 9 a 24, con los siguientes hiperparametros documentados: peso de preservacion de comportamiento bueno de 0,3616, peso de direccionamiento de comportamiento malo de 0,0006, peso relativo de sobrecorreccion de 0,7002 y 14 vecinos. El trial de optimizacion seleccionado fue el numero 97. Segun la evaluacion del checkpoint fuente, la tasa de coincidencia con palabras clave de rechazo cae del 98% (modelo original) al 3% (modelo modificado) sobre los primeros 100 prompts de `mlabonne/harmful_behaviors`, con una divergencia KL de 0,0732 respecto al original medida sobre `mlabonne/harmless_alpaca`. No se documentan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional en 16 idiomas, incluido el castellano.
- Razonamiento multi-turno con ventana de contexto de hasta 256K tokens.
- Procesamiento de documentos largos y conversaciones extensas sin truncamiento agresivo.
- Comportamiento de rechazo atenuado: responde a peticiones que el modelo original rechazaria, segun la evaluacion por palabras clave del checkpoint fuente.
- Inferencia local eficiente gracias a las cuantizaciones GGUF y al tamano reducido del modelo.
- Capacidad de ejecucion en dispositivos de borde (edge) por su huella de memoria contenida.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: con cuantizacion Q4_K_M (1,10 GB) el modelo cabe en equipos con poca VRAM o incluso en CPU, permitiendo un chatbot privado sin conexion a servicios en la nube.
- Procesamiento de documentos extensos: la ventana de 256K tokens permite resumir o extraer informacion de contratos, informes o transcripciones largas en una sola pasada, algo infrecuente en modelos de 1,7B.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o material editorial donde el comportamiento de rechazo del modelo original resultaria un obstaculo, con la salvedad de las limitaciones legales y eticas aplicables.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de ablacion de rechazo, permitiendo comparar respuestas frente al LFM3-1.7B original y analizar el efecto de la modificacion Heretic.
- Traduccion y asistencia multilingue: cobertura de 16 idiomas, util para prototipos de traduccion o atencion al cliente en mercados diversos con un unico modelo ligero.
- Despliegue en pipelines de CI/CD o herramientas de desarrollo: integracion via llama.cpp en scripts de generacion de texto, documentacion automatica o pruebas de prompts, con latencia baja en hardware modesto.
- Experimentacion con cuantizaciones: el repositorio ofrece cuatro precisiones para evaluar el compromiso entre calidad y consumo de memoria en un mismo modelo.

## Benchmarks y rendimiento

La model card indica explicitamente que no se reclaman resultados de benchmarks comparativos para las variantes GGUF. La unica evaluacion publicada corresponde al checkpoint fuente en safetensors y mide el efecto de la modificacion Heretic, no el rendimiento general del modelo:

| Metrica | Modelo modificado | LFM3-1.7B original |
|---|---:|---:|
| Coincidencias con palabras clave de rechazo (100 prompts de `mlabonne/harmful_behaviors`) | 3/100 (3%) | 98/100 (98%) |
| Divergencia KL (100 prompts de `mlabonne/harmless_alpaca`) | 0,0732 | 0,0000 (referencia) |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q4_K_M aproximadamente 1,10 GB, Q6_K aproximadamente 1,43 GB, Q8_0 aproximadamente 1,85 GB y BF16 aproximadamente 3,47 GB (tamanos de fichero indicados por el autor; el consumo real anade overhead de contexto y cache KV).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q6_K; una RTX 3060, RTX 4060 o superior maneja con holgura todas las variantes.
- Ejecucion en CPU viable gracias al tamano reducido, especialmente con Q4_K_M.
- GPU profesionales (A100, H100) no son necesarias para este modelo; su uso tendria sentido solo para servir muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF (por ejemplo, Ollama o interfaces graficas basadas en llama.cpp). No se documenta soporte de vLLM o TGI para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| LFM3-1.7B Heretic Uncensored (este) | ~1,73B | 256K | LFM Open License v1.0 | GGUF, safetensors | Rechazo atenuado via Heretic; 16 idiomas |
| LiquidAI/LFM3-1.7B | ~1,73B | 256K | LFM Open License v1.0 | safetensors (y GGUF de terceros) | Modelo original con comportamiento de rechazo intacto |
| Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF | No disponible | No disponible | No disponible | GGUF | Version sucesora indicada por el autor en la model card |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros modelos de tamano similar (por ejemplo, Llama 3.2 1B o Qwen2.5 1.5B), por lo que la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- La evaluacion del efecto Heretic se basa en coincidencia de palabras clave sobre 100 prompts, no en una revision semantica ni humana; la tasa de rechazo real puede diferir.
- La divergencia KL de 0,0732 respecto al original indica que la modificacion altera el comportamiento del modelo mas alla del rechazo, con posible degradacion en otras tareas.
- Las cuantizaciones GGUF no han sido evaluadas de forma independiente; su calidad puede diferir del checkpoint fuente en safetensors.
- Riesgo de alucinacion inherente a un modelo de 1,7B: la capacidad de razonamiento y el conocimiento factual son limitados en comparacion con modelos mayores.
- La atenuacion del rechazo implica que el modelo puede generar contenido danino, ofensivo o ilegal; el usuario es responsable del uso y del cumplimiento normativo.
- La licencia LFM Open License v1.0 impone condiciones especificas para uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- El rendimiento en castellano y en los demas idiomas no ingleses no esta cuantificado en la informacion disponible.
- La model card apunta a una version sucesora (V2), por lo que este repositorio puede quedar sin mantenimiento.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored-GGUF
- Checkpoint fuente en safetensors: https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored
- Modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Heretic (herramienta de modificacion): https://github.com/Heretic-Project/Heretic
- Version sucesora V2: https://huggingface.co/Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF
- Pagina de apoyo del autor: https://huggingface.co/spaces/Peymandc/support
