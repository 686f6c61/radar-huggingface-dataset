# Rox-ana/memorylab-qwen2.5-coder-0.5b-lora-v5

## Resumen

MemoryLab A v5 es un adaptador LoRA (PEFT) construido sobre Qwen/Qwen2.5-Coder-0.5B-Instruct, desarrollado por Rox-ana como parte del proyecto "Teaching Small Code Language Models to Track Dynamic Memory States in C Through Execution Traces". No es un modelo de pesos completos, sino un adaptador de bajo rango que especializa un modelo base de aproximadamente 0,5 mil millones de parametros en una tarea muy concreta: predecir la primera operacion de memoria invalida en programas C sinteticos y secuenciales.

La tarea se formula como clasificacion estructurada: el modelo devuelve un objeto JSON con un unico campo `operation_error` cuyo valor debe ser `NONE`, `USE_AFTER_FREE` o `DOUBLE_FREE`. El modelo trabaja bajo un modelo operacional simplificado del heap (cada `malloc` tiene exito, las asignaciones reciben identidades abstractas distintas, los alias conservan la identidad del bloque), no bajo la especificacion completa de C.

Su relevancia es fundamentalmente investigadora y didactica: demuestra que un modelo de codigo muy pequeno, ajustado con LoRA sobre datos sinteticos generados por un simulador determinista, puede superar ampliamente a su modelo base en una tarea de razonamiento sobre estados de memoria, con resultados de hasta 97,33% de exactitud en el benchmark estandar. No esta pensado para analisis de seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-0.5B-Instruct |
| Parametros totales | ~0,5B en el modelo base; el adaptador LoRA es de rango 8 (tamano exacto del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | Ingles (instrucciones y fragmentos de codigo C) |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5 mil millones de parametros. El ajuste se realizo mediante supervised fine-tuning con LoRA de rango 8, durante 3 epocas, con learning rate 2e-4, batch size por dispositivo de 2 y acumulacion de gradientes de 4, sobre una NVIDIA Tesla T4 en Google Colab. A v5 se inicializo desde el modelo base original, no continuando desde A v4.

El conjunto de entrenamiento final contiene 2.595 ejemplos C sinteticos etiquetados por un simulador determinista de estados de memoria en Python. El generador compone operaciones abstractas (`allocate`, `alias`, `reassign`, `free`, `write`); el simulador rastrea referencias puntero-a-bloque y el estado de asignacion/liberacion de cada bloque, y asigna la etiqueta segun la primera operacion invalida simulada. Un renderizador convierte esas operaciones en fragmentos C cortos, con comprobaciones de sintaxis mediante GCC y de duplicados exactos. Los programas con operaciones invalidas deliberadas no se ejecutaron, dado que su comportamiento en C real es indefinido. La distribucion final fue aproximadamente 1.077 `NONE`, 761 `USE_AFTER_FREE` y 757 `DOUBLE_FREE`. Las aumentaciones posteriores anadieron secuencias mas largas, multiples bloques de heap, variantes contrafactuales seguras/inseguras, cadenas de alias y reasignacion de punteros.

## Capacidades

- Clasificacion de la primera operacion de memoria invalida en programas C sinteticos: `NONE`, `USE_AFTER_FREE` o `DOUBLE_FREE`.
- Salida estructurada en JSON con el campo `operation_error`.
- Razonamiento sobre alias de punteros y reasignaciones dentro del modelo operacional simplificado del proyecto.
- Seguimiento de multiples bloques de heap y de cadenas de alias en las variantes aumentadas del dataset.
- Generacion de texto en ingles (idioma unico declarado).
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso general (no documentado).
- No soporta vision ni audio.
- No dispone de modo thinking documentado.

## Casos de uso

- Docencia de seguridad de memoria en C: usar el adaptador como ejemplo practico de como un modelo pequeno puede aprender a distinguir entre uso tras liberacion y doble liberacion en programas didacticos controlados.
- Investigacion sobre supervision de estados de memoria: servir de punto de partida reproducible para experimentos de seguimiento de heap, alias y reasignacion con modelos de codigo pequenos.
- Generacion de datasets etiquetados: el pipeline simulador-renderizador descrito puede reutilizarse para producir corpus sinteticos etiquetados de errores de memoria, y el adaptador sirve como baseline de clasificacion.
- Evaluacion de adaptadores LoRA en tareas estrechas: comparar el rendimiento del adaptador frente al modelo base con prompts zero-shot en benchmarks sinteticos controlados.
- Prototipado de asistentes de revision de codigo C en entornos de laboratorio: integrar el adaptador como primer filtro heuristico sobre fragmentos cortos, siempre con revision humana posterior.
- Estudio de robustez ante alias causales: emplear el benchmark de alias causales (88,75% de exactitud) para analizar donde falla el modelo y disenar mejores aumentaciones de datos.
- Experimentos de destilacion o currículum de datos: usar las iteraciones v2-v5 (675, 1.395, 1.875 y 2.595 ejemplos) como referencia de escalado de datos en tareas de razonamiento semantico.

## Benchmarks y rendimiento

Resultados medidos en benchmarks sinteticos de desarrollo controlados, no en conjuntos de test independientes no vistos (las familias de evaluacion informaron el desarrollo posterior del modelo):

| Benchmark | Programas | Exactitud | Macro F1 |
|---|---:|---:|---:|
| Standard | 150 | 97,33% | 0,9733 |
| Advanced challenge | 90 | 70,00% | 0,7029 |
| Structural | 180 | 99,44% | 0,9944 |
| Causal aliasing | 160 | 88,75% | 0,8804 |

En el conjunto de alias causales, A v5 clasifico correctamente 80/80 ejemplos seguros y 62/80 ejemplos con errores; fallo 18/80 errores reales prediciendo `NONE`.

Comparacion con el modelo base y prompt engineering:

| Configuracion | Exactitud estandar (150) | Exactitud causal (160) |
|---|---:|---:|
| Qwen original + prompt zero-shot basico | 34,67% | 25,00% |
| Qwen original + prompt zero-shot detallado | No disponible (texto truncado en la model card) | No disponible (texto truncado en la model card) |

Comparacion interna entre variantes del proyecto:

| Modelo | Ejemplos de entrenamiento | Exactitud estandar |
|---|---:|---:|
| A v2 | 675 | 94,67% |
| B v2 (supervision de trazas) | 675 | 80,00% |
| A v5 (publicado) | 2.595 | 97,33% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA anade una cantidad minima (rango 8). Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA Tesla T4. Para inferencia basta una GTX 1650, RTX 3050 o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM en FP16, y en CPU mediante llama.cpp u Ollama con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-Coder-0.5B-Instruct y aplicar el adaptador con la libreria `peft` (por ejemplo, con `transformers` + `peft`). Para despliegue en CPU o cuantizado, es necesario fusionar el adaptador con el modelo base y convertir a GGUF para llama.cpp u Ollama. vLLM y TGI son viables tras la fusion del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemoryLab A v5 (este) | ~0,5B base + LoRA r8 | No disponible | Clasificacion de errores de memoria en C sintetico | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-0.5B-Instruct (base) | ~0,5B | No disponible en esta ficha | Generacion de codigo general | Apache-2.0 | Hugging Face |
| Modelo B v2 (mismo proyecto) | ~0,5B base + LoRA | No disponible | Supervision de trazas de memoria | Apache-2.0 (presumible) | No publicado como artefacto final |

No se dispone de comparacion con modelos especializados en analisis estatico de memoria C (por ejemplo, herramientas simbolicas como CBMC o Infer), que no son modelos de lenguaje y no son directamente comparables en parametros ni contexto.

## Limitaciones y advertencias

- El modelo solo clasifica dentro de un modelo operacional simplificado: asume que todo `malloc` tiene exito, ignora fugas de memoria y no cubre la especificacion completa de C.
- Fuera de alcance declarado: escaneo de vulnerabilidades en produccion, analisis estatico general, programas C completos, flujo de control complejo, aritmetica de punteros, concurrencia y analisis de tiempo de vida de pila.
- No debe usarse como unico mecanismo de verificacion de seguridad de memoria; el propio autor lo advierte explicitamente.
- Riesgo de falsos negativos: en el benchmark de alias causales fallo 18/80 errores reales prediciendo `NONE`, lo que indica una tendencia a infraestimar errores.
- Los benchmarks son sinteticos y de desarrollo, no conjuntos de test independientes; las familias de evaluacion informaron el desarrollo del modelo, por lo que las cifras pueden estar optimistas.
- El modelo solo maneja ingles; no se declara soporte multilingue.
- El adaptador no se ha publicado como modelo de pesos completos; requiere el modelo base y la libreria `peft` para su uso.
- El dataset de entrenamiento no esta publicado como dataset independiente de Hugging Face, lo que limita la reproducibilidad completa.
- No se registraron telemetria energetica ni duracion agregada de entrenamiento; no se aporta estimacion de emisiones.
- No se realizaron ablaciones con tamano de datos igualado, por lo que las mejoras no pueden atribuirse de forma unica a una tecnica de aumentacion concreta.
- Uso comercial permitido por la licencia Apache-2.0, pero las limitaciones tecnicas desaconsejan su uso en entornos de seguridad critica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rox-ana/memorylab-qwen2.5-coder-0.5b-lora-v5
- Perfil del autor: https://huggingface.co/Rox-ana
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Paper, blog, repositorio o demo del proyecto: no disponible en la informacion proporcionada.
