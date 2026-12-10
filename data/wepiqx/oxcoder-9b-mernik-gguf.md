# wepiqx/OxCoder-9B-MERNIK-GGUF

## Resumen

OxCoder-9B-MERNIK-GGUF es una colección de cuantizaciones GGUF del modelo OrionLLM/OxCoder-9B, un fine-tune orientado a programación agéntica construido sobre Qwen3.5-9B con una ventana de contexto de 262.144 tokens. El autor de las cuantizaciones es el usuario wepiqx, que aplica un método propio denominado MERNIK ("the one who measures"), basado en asignación de bits guiada por matriz de importancia (imatrix) y una cola de prioridades, en lugar del esquema uniforme habitual de llama.cpp.

La relevancia de esta publicación no está en el modelo base sino en el protocolo de evaluación de las cuantizaciones: el autor mide cada build con tres columnas simultáneas (perplejidad sobre wikitext-2-raw como canario, divergencia KL frente a la referencia Q8 y pass@1 en HumanEval con 164 tareas). Con ello documenta qué pérdida real de capacidad de código introduce cada nivel de compresión, un dato que la mayoría de repositorios GGUF no publica.

El resultado declarado es que sus builds de 6,83 GB (etiquetados 6500) alcanzan un 90,24 % y un 91,46 % de pass@1 en HumanEval, frente al 84,15 % de un Q6_K estándar de 7,36 GB, y que un build de 5,36 GB (etiquetado 5100) llega al 88,41 %. Son cifras del propio autor, sin verificación independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base derivado de Qwen3.5-9B, fine-tune de código agéntico); no se detalla la configuración interna de capas y cabezas |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según la model card del autor de la cuantización) |
| Tipos de cuantizacion | GGUF con esquema híbrido MERNIK: builds 6500-Q8, 6500-SMSE y 5100-Q4; se compara además con Q6_K estándar |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base OrionLLM/OxCoder-9B es un fine-tune de Qwen3.5-9B especializado en código agéntico, con 8,95 mil millones de parámetros y contexto declarado de 262.144 tokens. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La contribución técnica de este repositorio es el método de cuantización MERNIK: una asignación de bits por tensor guiada por matriz de importancia con cola de prioridades, en lugar del reparto uniforme por bloques de llama.cpp. El autor publica tres builds con presupuestos efectivos distintos (6500-Q8, 6500-SMSE y 5100-Q4) y los evalúa con un protocolo fijo: `llama-server --jinja` con temperatura 1.0, top_p 0.95, top_k 20, presence 0.0, max_tokens 2048 y semillas fijas para HumanEval; y `llama-perplexity -ngl 99 -c 1024 -n 64 -b 512 --seed 7` sobre wikitext-2-raw para perplejidad y divergencia KL frente a Q8. No se mencionan innovaciones de decodificación especulativa ni de atención lineal.

## Capacidades

- Generación de texto y código en inglés, con foco en tareas de programación.
- Resolución de problemas de código tipo HumanEval (funciones Python a partir de docstring), evaluada con pass@1.
- Perfil agéntico heredado del fine-tune del modelo base (la model card lo describe como "agentic coding finetune"), aunque no se detalla el soporte concreto de tool calling.
- Razonamiento de varios pasos: el autor menciona que el modelo es un "thinker" y que reparte masa de probabilidad en el primer token, lo que afecta a evaluaciones de reconocimiento como GPQA.
- Capacidades multilingües limitadas: el único idioma declarado es el inglés.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Autocompletado y generación de funciones en IDE: el build 5100-Q4 de 5,36 GB mantiene un 88,41 % de pass@1 en HumanEval, suficiente para sugerencias de código en local con latencia baja en GPU de consumo.
- Servicio de generación de código en producción con llama.cpp: el build 6500-SMSE ofrece el mayor pass@1 declarado (91,46 %) con 6,83 GB, desplegable con `llama-server` y plantilla Jinja.
- Evaluación de pipelines de cuantización: el repositorio sirve como referencia metodológica para equipos que necesitan medir la degradación real (PPL, KLD, pass@1) de sus propios GGUF antes de desplegarlos.
- Asistentes de código con contexto largo: la ventana de 262.144 tokens del modelo base permite incluir repositorios o múltiples ficheros en el prompt para tareas de refactorización o revisión.
- Prototipado en estaciones de trabajo sin GPU de datacenter: al ser GGUF, el modelo puede ejecutarse en CPU o en GPU de consumo con capas descargadas a RAM.
- Reproducción de benchmarks de código: el protocolo fijo (semillas, parámetros de muestreo, 164 tareas) permite replicar los resultados y comparar builds propios frente a los publicados.
- Filtrado y generación de tests unitarios en pipelines de CI, usando el modelo como generador de casos de prueba en inglés.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización. HE = HumanEval, 164 tareas, pass@1. PPL y KLD medidos sobre wikitext-2-raw.

| Build | Tamano | PPL | KLD vs Q8 | HE pass@1 |
|---|---:|---:|---:|---:|
| OxCoder-9B-MERNIK-6500-Q8 | 6,83 GB | 7,5125 | 0,0386 | 90,24 % (148/164) |
| OxCoder-9B-MERNIK-6500-SMSE | 6,83 GB | 7,5410 | no disponible | 91,46 % (150/164) |
| OxCoder-9B-MERNIK-5100-Q4 | 5,36 GB | 7,5670 | 0,0505 | 88,41 % (145/164) |
| Q6_K (estándar) | 7,36 GB | 7,6758 | 0,0116 | 84,15 % (138/164) |

Datos adicionales del autor: en GPQA en modo reconocimiento (no estándar), Ox-MSE-6500 obtiene 49,5 % y Ox-SMAPE-5100 un 49,0 %, por debajo de la referencia Neo comparada, pese a ganar en HumanEval. El autor atribuye la diferencia a que los modelos con modo de razonamiento reparten la masa del primer token. No hay verificación independiente de estas cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 7,5-8 GB para el build 6500 (6,83 GB de pesos más overhead de contexto y caché KV) y unos 6-6,5 GB para el 5100-Q4 (5,36 GB de pesos).
- GPU de consumo: cabe en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, 4060 Ti, 3070) para el build Q4; el build 6500 requiere 10-12 GB para operar con contexto amplio (RTX 3080, 4070, 4080).
- GPU de datacenter: A100, H100 o L40S para servir con contexto largo (262.144 tokens) y concurrencia; el modelo es pequeño para estas tarjetas, por lo que el límite práctico será la memoria de la caché KV.
- CPU y RAM: ejecutable en CPU con llama.cpp; se recomienda al menos 16 GB de RAM para el build 6500 y 12 GB para el 5100-Q4.
- Despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no se citan en la información disponible para este formato.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HE pass@1 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| OxCoder-9B-MERNIK-6500-SMSE | 8,95 B | 262.144 | 91,46 % (autor) | Apache 2.0 | GGUF |
| OxCoder-9B-MERNIK-5100-Q4 | 8,95 B | 262.144 | 88,41 % (autor) | Apache 2.0 | GGUF |
| OxCoder-9B Q6_K estándar | 8,95 B | 262.144 | 84,15 % (autor) | Apache 2.0 | GGUF |
| OrionLLM/OxCoder-9B (base, sin cuantizar) | 8,95 B | 262.144 | no disponible | Apache 2.0 | safetensors |

La model card menciona comparaciones con builds de un autor denominado NeoHorse (NeoHorse-MSE y Neo), pero no se aportan sus especificaciones completas ni enlaces, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor de la cuantización, sin evaluación independiente; deben tratarse como indicativos.
- El modelo solo declara inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación inherente a un modelo de 9 B: puede generar APIs, imports o firmas de funciones inexistentes, especialmente fuera de Python.
- El modo de razonamiento del modelo base afecta a evaluaciones de opción múltiple y reconocimiento; los resultados en tareas de conocimiento general no son extrapolables desde HumanEval.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base OrionLLM/OxCoder-9B, de la que este repositorio es una derivación.
- Las etiquetas de build (6500, 5100) no equivalen a los nombres estándar Q8 o Q4 de llama.cpp; el esquema es híbrido y no reproducible con las herramientas por defecto sin el método MERNIK.
- El repositorio ocupa 19 GB e incluye varios builds; conviene descargar solo el fichero GGUF necesario.
- No hay datos publicados de latencia, throughput ni comportamiento con contexto muy largo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wepiqx/OxCoder-9B-MERNIK-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Método y protocolo MERNIK: https://github.com/wepiqx/MERNIK
