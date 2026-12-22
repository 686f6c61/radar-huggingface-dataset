# zzzmahesh/SmolLM2-135M-Instruct-WSP-Python-v2-single-experimental

## Resumen

SmolLM2-135M-Instruct-WSP-Python-v2-single-experimental es un checkpoint experimental derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario zzzmahesh. Se trata de un ejercicio de investigación sobre edición de pesos (weight-space programming, WSP): en lugar de reentrenar el modelo, se aplica una corrección matricial regularizada y protegida sobre una única matriz feed-forward interna para especializar el modelo en completar expresiones Python a partir de una firma de función, una descripción en docstring y la palabra clave `return`.

El modelo tiene 134.515.008 parámetros y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es metodológica más que práctica: demuestra que una edición localizada de pesos puede modificar el comportamiento de un modelo pequeño sin tocar el resto de tensores del checkpoint original, y documenta de forma explícita los resultados (incluidos los fallos) de esa intervención.

El autor advierte que los resultados son mediciones locales de investigación y que la comparación principal con enunciados reformulados no superó el umbral del estudio, por lo que no debe interpretarse como una mejora general de capacidades de código, razonamiento o uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en precisión original; el autor indica cargar en la precisión original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura base es la de SmolLM2-135M-Instruct, un transformer decoder-only de la familia Llama con 134,5 millones de parámetros. Sobre ese checkpoint no se ha realizado un fine-tuning convencional: el autor aplica una edición de espacio de pesos que ajusta todos los posiciones de next-token en 128 soluciones de soporte mediante una corrección matricial regularizada y protegida. La selección de la corrección se hizo según la pérdida de desarrollo y la deriva de control.

Solo se modifica una matriz feed-forward interna; el resto de tensores proviene íntegramente del archivo safetensors original de SmolLM2-135M-Instruct (commit 12fd25f77366fa6b3b4b768ec3050bf629380bac). Los cambios y las sumas de comprobación de tensores están documentados en `wsp.json`. No se requieren hooks de inferencia adicionales ni código remoto: se carga con Transformers en modo de evaluación.

## Capacidades

- Generación de texto autoregresiva en modo completion crudo, sin envoltorio de chat.
- Completado de expresiones Python a partir de una firma de función, un docstring descriptivo y la palabra clave `return`.
- Decodificación greedy limitada a 28 tokens nuevos, con parada en salto de línea o EOS.
- Las expresiones generadas se evalúan con un grader restringido sobre 24 listas de entrada.
- Capacidades conversacionales heredadas del modelo base (etiquetas think propias de SmolLM2-Instruct), aunque el checkpoint está orientado a completion crudo.
- No se declara soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso mejorado.

## Casos de uso

- Investigación en edición de modelos: servir como caso reproducible de weight-space programming para estudiar cómo una corrección matricial localizada altera el comportamiento de un modelo pequeño sin reentrenarlo.
- Evaluación de métodos de edición: comparar la pérdida de desarrollo, la deriva de control y el cambio en los ganadores de next-token (3 de 96 cambiaron en el estudio) frente a otras técnicas de edición.
- Generación de expresiones Python en ejercicios plantilla: completar funciones de una línea que retienen enteros, transforman valores y calculan totales, siempre que el enunciado siga el formato de docstring esperado.
- Docencia y divulgación: ilustrar de forma tangible qué es una edición de pesos y por qué una mejora en un panel de tareas no implica capacidad general.
- Banco de pruebas de graders: validar pipelines de evaluación restringida que comprueban expresiones generadas contra listas de entrada.
- Línea base negativa: usarse como control en estudios que midan la transferencia de ediciones de pesos a tareas no relacionadas (por ejemplo, funciones de lista ordinarias, donde el resultado pasó de 13 a 12 aciertos).

## Benchmarks y rendimiento

| Comparación | Base → editado (tareas resueltas) |
|---|---:|
| Enunciados familiares, 96 tareas | 1 → 8 |
| Enunciados reformulados, 96 tareas | 0 → 1 |
| Funciones de lista ordinarias, 32 tareas | 13 → 12 |

Datos adicionales del estudio: la comparación principal con enunciados reformulados no superó el umbral del estudio; 3 de 96 ganadores de next-token no relacionados cambiaron; la KL media fue de 0,02517 nats. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (134,5 M de parámetros ≈ 0,54 GB de pesos más overhead de activaciones y KV cache).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: Transformers (forma indicada por el autor, en precisión original y modo evaluación); también es compatible con text-generation-inference y endpoints según las etiquetas del Hub. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-WSP-Python-v2-single-experimental | 134,5 M | No disponible | Edición de pesos para completion Python | Apache 2.0 | Hugging Face (53 descargas) |
| SmolLM2-135M-Instruct (base) | 135 M | 8.192 tokens (según documentación pública del modelo base) | Modelo instructivo generalista | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (según documentación pública del modelo base) | Modelo instructivo generalista de mayor tamaño | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más directa: el checkpoint editado mejora en el panel de enunciados familiares (1 → 8 sobre 96) pero empeora ligeramente en funciones de lista ordinarias (13 → 12 sobre 32) y apenas transfiere a enunciados reformulados (0 → 1 sobre 96). No hay datos publicados que comparen este checkpoint con modelos de código especializados.

## Limitaciones y advertencias

- La comparación principal con enunciados reformulados falló el umbral del estudio: la mejora no es robusta a cambios de fraseo.
- Los ejercicios se basan en plantillas que reutilizan operaciones atómicas en combinaciones nuevas; pruebas más amplias pueden exponer falsos positivos.
- El autor no reclama mejora alguna en reparación de repositorios, razonamiento ni uso de herramientas.
- Riesgo de alucinación en código: las expresiones generadas deben inspeccionarse de forma aislada y validarse con el grader antes de usarse.
- El formato de entrada es estricto: prefijo crudo exacto, sin salto de línea final ni envoltorio de chat; el modelo está pensado para decodificación greedy de 28 tokens.
- Licencia Apache 2.0 permite uso comercial, pero la modificación es independiente y no implica el respaldo de los autores originales de SmolLM2.
- Se recomienda conservar el checkpoint original para hacer rollback y probar con entradas propias antes de cualquier despliegue.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/SmolLM2-135M-Instruct-WSP-Python-v2-single-experimental
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Commit del modelo base citado: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Documentación de cambios y checksums: wsp.json (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
