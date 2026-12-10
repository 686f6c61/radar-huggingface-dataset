# unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b

## Resumen

SamosaTex LaTeX fixer es un ajuste fino (LoRA) del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario unwary9532, especializado en una tarea muy concreta: reparar documentos LaTeX que no compilan aplicando el menor numero de ediciones posible. En lugar de regenerar el documento completo, el modelo devuelve un conjunto de parches en formato `@@ linea` seguidos de las lineas de reemplazo, lo que permite integrarlo como corrector automatico en segundo plano dentro de editores LaTeX. Es la pieza que alimenta la funcion de auto-correccion del editor SamosaTex, un fork de FlashTeX.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros y hereda la ventana de contexto de 32.768 tokens de la familia Qwen2.5, aunque en la practica se usa con ventanas de 10-30 lineas alrededor del error. Su relevancia radica en que demuestra que un modelo pequeno (1.5B) con un ajuste LoRA especifico puede superar ampliamente a su modelo base en una tarea de dominio estrecho, manteniendo un coste de inferencia muy bajo.

El entrenamiento se realizo con LoRA r=32 sobre todas las capas lineales (Unsloth + TRL), durante 1 epoca sobre 50.000 pares sinteticos generados a partir de cuerpos LaTeX de arXiv (EleutherAI/proof-pile-2) con errores inyectados artificialmente. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors, con una version GGUF disponible para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA r=32 sobre capas lineales |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-Coder-1.5B-Instruct; uso recomendado: ventanas de 10-30 lineas) |
| Tipos de cuantizacion | safetensors (BF16/FP16); version GGUF disponible en repo separado para llama.cpp/Ollama |
| Idiomas soportados | en (ingles; el contenido LaTeX y los mensajes de error de TeX son en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo `unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF`) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, 1.5B parametros y contexto de 32.768 tokens. Sobre el se aplico un adaptador LoRA de rango 32 sobre todas las capas lineales, entrenado con Unsloth y TRL durante 1 epoca sobre 50.000 pares sinteticos. El entrenamiento se ejecuto en una unica GPU T4, lo que subraya el bajo coste computacional del ajuste.

Los datos de entrenamiento se generaron a partir de cuerpos LaTeX reales de arXiv (EleutherAI/proof-pile-2) a los que se inyectaron entre 1 y 3 errores: comandos y entornos mal escritos, llaves faltantes o sobrantes, `$` desbalanceados, `\end{}` ausentes o no coincidentes, caracteres `& _ # %` sin escapar y `\right` faltante. Aproximadamente el 8% de las ventanas son limpias y la respuesta esperada es `NO_CHANGES`. El generador de datos esta publicado como `data.py` en el repositorio del proyecto. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida.

La innovacion tecnica clave no esta en la arquitectura sino en el formato de salida: el modelo emite parches por rangos de lineas (`@@ A` o `@@ A-B`) en lugar del documento completo, lo que reduce drasticamente la latencia y evita reescrituras innecesarias. La model card incluye una funcion Python de referencia (`apply_edits`) que aplica los parches de abajo arriba para preservar la numeracion de lineas original.

## Capacidades

- Reparacion de LaTeX que no compila mediante ediciones minimas por linea, sin reescribir el texto.
- Deteccion de documentos ya correctos: responde `NO_CHANGES` (entrenado con ~8% de ventanas limpias).
- Generacion de parches en formato estructurado `@@ <linea>` o `@@ <primera>-<ultima>` seguidos de las lineas de reemplazo.
- Manejo de errores tipicos: comandos y entornos mal escritos, llaves desbalanceadas, `$` sin cerrar, `\end{}` incorrectos, caracteres especiales sin escapar y `\right` ausente.
- Funcionamiento sin log del compilador: 80,5% de acierto en archivos rotos sin registro de errores.
- Reparacion con multiples errores simultaneos (hasta 3 errores a la vez, 68,6% de acierto).
- Capacidades heredadas del modelo base (generacion de texto y codigo, conversacion) pero no optimizadas ni garantizadas tras el ajuste.
- Sin modo de razonamiento (la model card lo indica explicitamente).
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- Multilingue: limitado a ingles en la practica (idioma declarado: en).

## Casos de uso

- Auto-correccion en editores LaTeX: integrado como corrector en segundo plano (es su uso original en SamosaTex), el modelo recibe una ventana de 10-30 lineas alrededor del primer error de compilacion y devuelve un parche que el editor aplica automaticamente, sin intervencion del usuario.
- Pipelines de CI/CD para documentacion cientifica: un paso de pre-commit o de build puede invocar el modelo con temperatura 0 para reparar errores triviales de LaTeX antes de fallar el build, reduciendo interrupciones en repositorios de papers o tesis.
- Procesamiento por lotes de repositorios arXiv: dado su bajo coste (1.5B, cabe en una T4), se puede ejecutar sobre miles de ficheros .tex para normalizar y reparar errores de compilacion de forma masiva antes de una migracion o publicacion.
- Asistente de escritura cientifica: integrado en un chat o panel lateral, sugiere el parche minimo cuando el autor pega el log de error de TeX, manteniendo intacto el texto redactado (no reescribe frases).
- Generacion de datos de entrenamiento para correctores: la funcion `data.py` y el formato de parches permiten reutilizar el pipeline para crear datasets de reparacion de LaTeX o de otros lenguajes de marcado con errores inyectados.
- Despliegue en local o en el borde: gracias a la version GGUF y a sus 1.5B parametros, puede ejecutarse en portatiles con llama.cpp u Ollama sin GPU dedicada, ofreciendo correccion LaTeX offline y privada.
- Ensenanza de LaTeX: herramienta de feedback que muestra al estudiante el parche minimo necesario para compilar, en lugar de una reescritura completa, lo que facilita el aprendizaje de los errores concretos.

## Benchmarks y rendimiento

Resultados sobre papers de arXiv reservados (n=400: 363 rotos, 37 ya correctos), segun la model card:

| Metrica | Qwen2.5-Coder-1.5B-Instruct | SamosaTex LaTeX fixer |
|---|---:|---:|
| Archivos rotos reparados exactamente | 0,0% | 89,8% |
| Archivos correctos sin tocar | 73,0% | 97,3% |
| Formato de edicion valido | 92,2% | 100,0% |
| Rotos sin log del compilador | 0,0% | 80,5% |
| Rotos con 3 errores simultaneos | 0,0% | 68,6% |

"Reparado exactamente" significa que las ediciones reproducen linea por linea el fuente original de arXiv. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,1 GB de pesos mas overhead, en torno a 4-5 GB en total.
- En cuantizacion GGUF (Q4_K_M): aproximadamente 1 GB de pesos, en torno a 1,5-2 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, T4); para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: si, en RTX 3060/4060 y superiores; tambien en CPU via llama.cpp con la version GGUF.
- Opciones de despliegue: llama.cpp y Ollama (version GGUF), vLLM y TGI (safetensors), transformers con PEFT para cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles de forma explicita; el entrenamiento se realizo en una unica T4 y el uso previsto es de baja latencia por ventana corta (10-30 lineas de entrada, salida de pocas lineas).
- Configuracion de inferencia recomendada: temperatura 0 y envio del primer error de compilacion unicamente (los errores posteriores suelen ser efectos en cascada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamosaTex LaTeX fixer | 1,5B | 32.768 | Reparacion LaTeX por parches | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Generacion de codigo general | Apache 2.0 | HF |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Generacion de codigo general | Apache 2.0 | HF |
| Modelos de correccion LaTeX genericos (p. ej. ajustes sobre Llama o Mistral) | variable | variable | Reparacion de texto/marcado | variable | no disponible de forma verificable |

Frente a su modelo base, el ajuste gana de forma clara en la tarea especifica (89,8% vs 0,0% de reparaciones exactas) a coste de perder generalidad. Frente a Qwen2.5-Coder-7B-Instruct, este modelo ofrece menor huella de memoria y esta especializado en parches minimos, aunque el 7B es mas capaz en generacion de codigo general. No se dispone de datos verificables de otros correctores LaTeX especializados para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo se ha entrenado con errores sinteticos; puede fallar ante errores reales no representados en el dataset (por ejemplo, errores de preambulo o de paquetes).
- No corrige errores de preambulo ni de paquetes: la model card indica que estos deben resolverse anadiendo el paquete correspondiente.
- Los parrafos largos en una sola linea se reemiten completos, lo que puede generar ediciones mas grandes de lo deseado.
- Riesgo de alucinacion en la reparacion: puede introducir cambios no solicitados o parches incorrectos; se recomienda validar siempre compilando tras aplicar el parche.
- El formato de salida es estricto: si el modelo se desvia del formato `@@ A` / `@@ A-B`, la funcion `apply_edits` no aplicara el parche (aunque en el benchmark el formato valido fue del 100%).
- Idioma limitado al ingles; no se garantiza comportamiento en documentos LaTeX con contenido en otros idiomas.
- No dispone de modo de razonamiento; no es adecuado para tareas de analisis complejo mas alla de la reparacion de LaTeX.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-Coder-1.5B-Instruct (tambien Apache 2.0) y citar correctamente.
- Modelo con muy pocas descargas (44) y creado recientemente; no hay validacion independiente de los resultados reportados por el autor.
- Uso recomendado con temperatura 0 y enviando solo el primer error de compilacion; ignorar esta recomendacion degrada la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b
- Version GGUF: https://huggingface.co/unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del editor SamosaTex: https://github.com/sharduldhande/SamosaTex
- Estadisticas y graficas del entrenamiento: https://github.com/sharduldhande/SamosaTex/tree/samosatex/ml/stats
- Dataset de referencia (EleutherAI/proof-pile-2): https://huggingface.co/datasets/EleutherAI/proof-pile-2
