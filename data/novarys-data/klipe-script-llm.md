# novarys-data/klipe-script-llm

## Resumen

Klipe Script LLM es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-0.5B-Instruct desarrollado por novarys-data, entrenado mediante LoRA para generar guiones de vídeos verticales cortos (entre 25 y 45 segundos) en frances, pensados para la herramienta Klipe Studio. El modelo sigue una plantilla narrativa cerrada: gancho inicial de menos de 3 segundos, obstaculo, repeticion del esquema "mais.../c'est pourquoi..." entre dos y tres veces, y una revelacion final.

El modelo parte de una base de 0,5B parametros y se ha especializado con un conjunto de datos pequeno (205 guiones franceses validados en las categorias ciencia, animales, consejos de dinero y curiosidades). Es relevante para desarrolladores que necesiten un generador de guiones cortos con formato estricto y salida JSON controlada, aunque su alcance es acotado: el texto generado esta en frances y la calidad de escritura resulta limitada por el tamano del modelo base y del conjunto de entrenamiento.

El registo pesa 1,0 GB y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. El modelo es muy reciente (creado el 30 de diciembre de 2026) y cuenta con descargas practicamente nulas y un unico "like" en el momento de la consulta, lo que indica un modelo experimental de un proyecto pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 0,5B (según modelo base) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 safetensors; se puede cuantizar con herramientas estandar) |
| Idiomas soportados | Frances (fr) declarado; el modelo base admite varios, pero el ajuste esta orientado al frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, adaptador LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen2.5-0.5B-Instruct. Sobre esa base se aplico un ajuste LoRA con rango 8, alpha 16 y adaptacion en las proyecciones q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizo durante 2 epocas y los pesos del adaptador se fusionaron en un checkpoint unico en safetensors bfloat16.

El conjunto de datos de entrenamiento esta formado por 205 guiones franceses validados pertenecientes a cuatro tematicas: ciencia, animales, consejos financieros y curiosidades. No se informa de numero de tokens, composicion detallada del dataset, ni de fases de RLHF o DPO. La model card tampoco documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de guiones de videos verticales cortos (25 a 45 segundos) en frances.
- Seguimiento de una plantilla narrativa cerrada: gancho (menos de 3 s), obstaculo, esquema repetitivo "mais.../c'est pourquoi..." (2-3 veces) y revelacion final.
- Salida en JSON valido (evaluada como 20/20 en el conjunto de prueba del autor).
- Respuesta a instrucciones conversacionales, heredada del ajuste instructivo de Qwen2.5-0.5B-Instruct.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion automatica de guiones para Klipe Studio: el modelo produce directamente el texto estructurado que la aplicacion necesita para montar videos verticales, gracias a su entrenamiento especifico en la plantilla narrativa.
- Creacion de contenido para redes sociales en frances: productores de contenido pueden generar guiones de menos de 45 segundos listos para grabar, reduciendo el tiempo de escritura.
- Prototipado rapido de pipelines de video vertical: el modelo sirve como bloque de generacion de texto en un flujo automatizado de creacion de clips con salida JSON parseable.
- Generacion de contenido educativo breve en frances: las tematicas de ciencia, animales y curiosidades del dataset lo hacen adecuado para guiones divulgativos cortos.
- Aplicaciones de bajo coste en dispositivos modestos: al ser un modelo de 0,5B, puede ejecutarse en GPU de consumo e incluso en CPU, lo que permite integrarlo en herramientas locales o servicios con presupuesto reducido.
- Experimentacion academica con fine-tuning LoRA: el repositorio documenta una receta reproducible (LoRA, 2 epocas, 205 ejemplos) util como referencia didactica para tareas de destilacion y especializacion en dominios estrechos.
- Bots de contenido en frances con restricciones de formato: la alta tasa de JSON valido facilita su integracion en APIs que requieren respuestas estructuradas.

## Benchmarks y rendimiento

Evaluacion ciega del autor sobre 20 temas nuevos (orden A/B aleatorio), comparando el modelo base con el distilado:

| Criterio | Modelo base | Klipe Script LLM |
|---|---:|---:|
| JSON valido (/20) | 18/20 | 20/20 |
| Estructura exacta (/20) | 0/20 | 20/20 |
| Gancho (/5) | 0,45 | 1,65 |
| Estructura (/5) | 0,1 | 1,25 |
| Calidad del frances (/5) | 1,0 | 1,95 |
| Longitud 25-45 s (/5) | 0,95 | 2,65 |
| Total (/20) | 2,5 | 7,5 |

Resultados de victorias: distilado 18, base 1, empates 1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 para un modelo de 0,5B; alrededor de 0,5 GB en cuantizacion de 8 bits y 0,3-0,4 GB en 4 bits (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM; funcional en RTX 3060, RTX 4090, A100, H100, e incluso en CPU con llama.cpp/Ollama.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en cualquier portatil.
- Opciones de despliegue: vLLM, llama.cpp (tras conversion a GGUF), Ollama, TGI, transformers con safetensors.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Notas |
|---|---:|---|---|---|---|
| Klipe Script LLM | 0,5B | No disponible | Guiones verticales en frances | Apache 2.0 | LoRA sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible | Uso general, instrucciones | Apache 2.0 | Base; sin formato de guion |
| Modelos de generacion de contenido en frances (p. ej. variantes ajustadas de 0,5B-1,5B) | 0,5B-1,5B | No disponible | Contenido general | Variable | Disponibilidad no verificada |

No se dispone de datos comparativos de rendimiento con otros modelos especializados en guiones para video vertical.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con 205 ejemplos, por lo que puede sobreajustar la plantilla y fallar ante temas alejados de ciencia, animales, dinero y curiosidades.
- La calidad del frances evaluada en la prueba del autor es baja (1,95 sobre 5), lo que indica errores gramaticales y de estilo frecuentes.
- Riesgo elevado de alucinacion en contenido factual, ya que el modelo base es pequeno y no dispone de verificacion de hechos.
- Uso limitado al frances: aunque la base Qwen2.5 admite otros idiomas, el ajuste no los contempla.
- No se ha documentado la longitud de contexto; con un modelo de 0,5B es probable que sea reducida, lo que limita guiones muy largos o conversaciones extensas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del contenido generado.
- El modelo es experimental y muy reciente: no hay historial de mantenimiento ni comunidad que haya validado los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/novarys-data/klipe-script-llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Klipe Studio: https://klipe-studio.onrender.com/studio
