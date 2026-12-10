# unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF

## Resumen

SamosaTex LaTeX fixer es un ajuste fino (LoRA) del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario unwary9532, especializado en reparar documentos LaTeX que no compilan mediante ediciones mínimas de línea. El modelo no reescribe el documento completo: devuelve únicamente cabeceras de edición con el formato `@@ <línea>` o `@@ <primera>-<última>` seguidas de las líneas de reemplazo, o bien la respuesta `NO_CHANGES` si el fragmento es correcto. Esta filosofía de edición quirúrgica lo hace especialmente adecuado para integrarse en editores colaborativos y pipelines de compilación automática.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parámetros totales y una ventana de contexto heredada del modelo base (32.768 tokens según la familia Qwen2.5, aunque la model card no la explicita). Se entrenó con LoRA de rango 32 sobre todas las capas lineales usando Unsloth y TRL, durante una época sobre 50.000 pares sintéticos generados a partir de cuerpos LaTeX de arXiv (EleutherAI/proof-pile-2).

Su relevancia práctica radica en que resuelve un problema muy concreto y medible: la reparación automática de errores de compilación TeX con ediciones mínimas. Según las métricas publicadas por el autor, el ajuste pasa de un 0,0% de archivos rotos reparados exactamente (modelo base) a un 89,8%, manteniendo intactos el 97,3% de los archivos ya correctos. Se distribuye en formato GGUF bajo licencia Apache 2.0, lo que facilita su despliegue local con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-Coder-1.5B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | GGUF (el repo es de cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo GGUF); el adaptador original se distribuye como LoRA sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 1.500 millones de parámetros, idéntico en arquitectura al Qwen2.5-Coder-1.5B-Instruct, sobre el que se aplicó un ajuste LoRA con rango 32 en todas las capas lineales. El entrenamiento se realizó con Unsloth y TRL durante una época sobre 50.000 pares sintéticos, en una única GPU T4. Los pares se construyeron a partir de cuerpos LaTeX de arXiv (EleutherAI/proof-pile-2) a los que se inyectaron entre 1 y 3 errores: comandos y entornos mal escritos, llaves faltantes o sobrantes, `$` desbalanceados, `\end{}` ausentes o no coincidentes, caracteres `& _ # %` sin escapar y `\right` ausentes. Aproximadamente el 8% de las muestras son ventanas limpias cuya respuesta esperada es `NO_CHANGES`.

La innovación técnica no reside en la arquitectura, sino en el formato de salida: el modelo emite un diff por cabeceras de línea que el consumidor aplica de abajo hacia arriba para preservar la numeración. El prompt de sistema instruye a hacer las ediciones más pequeñas posibles y a no reformular texto, y la model card recomienda temperatura 0 y enviar solo el primer error de compilación, ya que los errores TeX posteriores suelen ser efectos en cascada. No hay modo de razonamiento: el modelo base es la variante Instruct de Qwen2.5-Coder-1.5B.

## Capacidades

- Reparación de LaTeX que no compila mediante ediciones mínimas de línea, con salida estructurada `@@ <línea>` o `@@ <primera>-<última>`.
- Detección de fragmentos correctos: devuelve `NO_CHANGES` cuando no hay nada que arreglar.
- Manejo de errores típicos de TeX: comandos y entornos mal escritos, llaves desbalanceadas, `$` impares, `\end{}` ausentes o no coincidentes, caracteres especiales sin escapar y `\right` faltantes.
- Funciona con y sin log del compilador: la model card reporta 80,5% de reparación exacta sin log y 68,6% con tres errores simultáneos.
- Formato de edición válido en el 100% de los casos evaluados.
- Capacidades heredadas del modelo base limitadas por el ajuste: el modelo está especializado y no se documentan tool calling, agentes, visión ni audio.
- Multilingüe: no disponible; el único idioma declarado es inglés.

## Casos de uso

- Autocorrección en editores LaTeX: integrado en el editor SamosaTex (fork de FlashTeX), el modelo procesa una ventana de 10-30 líneas alrededor del error y aplica el diff al documento original, permitiendo al usuario seguir editando sin perder el foco.
- Pipelines de CI/CD para documentación científica: ante un fallo de compilación en un repositorio de papers, el modelo recibe el primer error y el fragmento afectado, devuelve la edición y el pipeline recompila automáticamente, reduciendo iteraciones manuales.
- Preprocesado de corpus arXiv: al ingerir papers para entrenamiento o análisis, el modelo normaliza documentos que fallan al compilar antes de extraer texto o fórmulas, con ediciones trazables línea a línea.
- Asistentes de revisión para autores: un revisor envía el log del compilador y el fragmento sospechoso y recibe una propuesta de parche mínima que puede aceptar o rechazar, sin que el modelo reescriba párrafos completos.
- Herramientas de migración de plantillas: al adaptar documentos a nuevas clases o paquetes, el modelo corrige los errores de sintaxis resultantes manteniendo el contenido textual intacto.
- Despliegue local en estaciones de trabajo: al ser un GGUF de 1.500 millones de parámetros, cabe en GPU de consumo y puede ejecutarse con Ollama o llama.cpp sin conexión, útil para entornos con datos confidenciales.
- Servicio de reparación por lotes: procesar colecciones de archivos `.tex` rotos con temperatura 0 y aplicar los diffs de forma determinista, registrando qué líneas se modificaron en cada archivo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre papers de arXiv reservados (n=400: 363 rotos, 37 ya correctos), comparando con el modelo base Qwen2.5-Coder-1.5B-Instruct:

| Metrica | Qwen2.5-Coder-1.5B-Instruct | SamosaTex LaTeX fixer |
|---|---:|---:|
| Archivos rotos reparados exactamente | 0,0% | 89,8% |
| Archivos correctos sin tocar | 73,0% | 97,3% |
| Formato de edición válido | 92,2% | 100,0% |
| Rotos sin log del compilador | 0,0% | 80,5% |
| Rotos con 3 errores simultáneos | 0,0% | 68,6% |

"Reparado exactamente" significa que las ediciones reproducen línea por línea el fuente original de arXiv. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB en cuantización Q4 y 3-4 GB en FP16 para un modelo de 1.500 millones de parámetros; los niveles GGUF concretos del repo no están disponibles.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó el adaptador en una T4, lo que indica que la inferencia es viable en hardware modesto.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon vía llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), además de vLLM o TGI si se sirve el modelo fusionado en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 1.500 millones con salidas cortas (diffs de pocas líneas), se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamosaTex LaTeX fixer | 1.543.714.304 | no disponible (base: 32.768) | Reparación LaTeX con diffs mínimos | apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 millones | 32.768 | Generación de código y texto general | apache-2.0 | safetensors y GGUF |
| Modelos de reparación de código genéricos | variable | variable | Reparación de código en lenguajes de programación | variable | variable |

No se dispone de datos de benchmarks comparativos con otras herramientas específicas de reparación LaTeX en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha entrenado con errores sintéticos: la model card advierte que los errores son inyectados artificialmente, por lo que el rendimiento ante errores reales de compilación puede diferir.
- No corrige errores de preámbulo ni de paquetes: la solución recomendada para esos casos es añadir el paquete correspondiente, no el modelo.
- Los párrafos largos en una sola línea se reemiten completos, lo que puede generar diffs más grandes de lo deseado.
- Recomienda enviar solo el primer error de compilación; los errores TeX posteriores suelen ser efectos en cascada y pueden confundir al modelo.
- Idioma: únicamente inglés declarado; el rendimiento en documentos con texto en otros idiomas no está documentado.
- Riesgo de alucinación: aunque el formato de salida es determinista (temperatura 0), el modelo podría proponer ediciones incorrectas en fragmentos ambiguos; conviene validar con recompilación antes de aceptar el parche.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Trazabilidad: el consumidor debe aplicar los diffs de abajo hacia arriba para no invalidar la numeración de líneas; el código de ejemplo de la model card lo hace con ordenación inversa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del editor SamosaTex: https://github.com/sharduldhande/SamosaTex
- Estadísticas y gráficas de evaluación: https://github.com/sharduldhande/SamosaTex/tree/samosatex/ml/stats
- Dataset de referencia: EleutherAI/proof-pile-2 (mencionado en la model card)
