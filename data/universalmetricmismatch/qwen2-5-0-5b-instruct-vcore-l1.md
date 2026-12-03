# UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-VCORE-L1

## Resumen

Qwen2.5-0.5B-Instruct-VCORE-L1 es una cuantizacion post-entrenamiento del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario UniversalMetricMismatch bajo el identificador `UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-VCORE-L1`. El modelo base es el transformer denso de 0,5 mil millones de parametros de la familia Qwen2.5 de Alibaba, orientado a instrucciones y conversacion. La intervencion del autor consiste en aplicar un motor de cuantizacion denominado V-CORE (l1)-Certified v5.0, que segun la model card se apoya en medianas l1, compensacion de curvatura entre capas y codigos esfericos hiperbolicos E8, con verificacion formal en Lean 4.

El resultado declarado es una compresion de 2,08x (de 942,3 MB a 453,6 MB), con todas las capas en INT4 segun el desglose de la model card: 168 capas en INT4, cero capas en 1.58-bit y cero capas en E8 esferico. A pesar de las etiquetas del repositorio (`1.58-bit`, `e8-lattice`), el propio informe de compresion indica que no se aplico ningun layer en esos formatos, lo que supone una discrepancia relevante entre metadatos y contenido declarado.

El interes del modelo es mas metodologico que de rendimiento: propone un flujo de cuantizacion con certificado formal (Lean 4, 27 modulos, cero `sorry`) y una verificacion de matrices de Freivalds con hash SHA-256. No obstante, el repositorio no incluye resultados de benchmarks, no declara licencia, no declara idiomas y cuenta con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-0.5B-Instruct), con motor de cuantizacion V-CORE (l1)-Certified v5.0 |
| Parametros totales | 326.548.168 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT4 en las 168 capas declaradas; 0 capas en 1.58-bit; 0 capas en E8 esferico (~1,0 b/w); 0 pares con compensacion entre capas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,5 GB); requiere la libreria `vcore-l1-certified` para carga nativa |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Ratio de compresion declarado | 2,08x (942,3 MB a 453,6 MB) |
| Deriva maxima certificada por bloque | <= 0,0965 |
| Verificacion formal | Lean 4, 27 modulos, 0 `sorry`; Freivalds matrix check PASSED (SHA-256: e699629dc2e12c62...) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atencion por cabezas y normalizacion RMSNorm, disenado para instrucciones y conversacion multi-turno. Sobre esa base, el autor aplica un proceso de cuantizacion post-entrenamiento (PTQ) denominado V-CORE (l1)-Certified v5.0. Segun la model card, el motor combina tres tecnicas: medianas l1 para la seleccion de puntos de cuantizacion, compensacion de curvatura entre capas (cross-layer curvature compensation) y codigos esfericos hiperbolicos E8. El proceso se presenta como formalmente verificado en Lean 4 con 27 modulos y cero `sorry`, y con una cota certificada de deriva por bloque de transformer de hasta 0,0965.

No se proporciona informacion sobre datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni si hubo RLHF o DPO especificos para esta version. Tampoco se detalla el procedimiento exacto de calibracion (numero de muestras, dominio, longitud de secuencia). La unica innovacion tecnica documentada es el propio pipeline de cuantizacion certificada y la verificacion de matrices mediante el algoritmo de Freivalds, cuyo resultado se reporta como PASSED con un hash SHA-256. Cabe senalar que la model card menciona codigos E8 y 1.58-bit en las etiquetas, pero el desglose de capas indica que ninguna capa se cuantizo en esos formatos, lo que sugiere que el pipeline final se limito a INT4.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y conversacion multi-turno, limitado por el tamano de 0,5B parametros.
- Generacion de codigo y matematicas a nivel basico, segun las capacidades del modelo base (no verificadas en esta version cuantizada).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo base lo soporta parcialmente, pero la cuantizacion puede degradarlo.
- Capacidades multilingues: no disponibles; el modelo base Qwen2.5 es multilingue, pero no se declara en esta ficha.
- Modo thinking explicito: no disponible.
- Vision o audio: no disponible.
- Ejecucion nativa en C++17 / AVX2 con modo integer-only Q14 mediante el binario `vcore-run`.

## Casos de uso

- Evaluacion de pipelines de cuantizacion certificada: el modelo sirve como banco de pruebas para validar el motor V-CORE y comparar la deriva certificada (<= 0,0965) con la degradacion empirica en tareas de instrucciones.
- Despliegue en entornos con restricciones de memoria: con 453,6 MB en INT4, puede ejecutarse en dispositivos de borde o GPUs de gama baja donde un modelo de 0,5B en FP16 no cabria con holgura.
- Prototipado rapido de asistentes conversacionales: permite iterar sobre prompts y flujos multi-turno sin coste de infraestructura elevado, aunque con calidad limitada por el tamano del modelo.
- Investigacion en verificacion formal de modelos: util para estudiar como se traduce una cota Lean 4 de deriva por bloque en comportamiento real de generacion.
- Educacion y demostraciones: ejemplo practico de cuantizacion PTQ con INT4 y de ejecucion nativa en C++17/AVX2 sin dependencias de Python.
- Pruebas de regresion en CI: el binario `vcore-run` con modo integer-only permite ejecutar inferencias deterministas en pipelines de integracion continua para detectar cambios en el motor de cuantizacion.
- Generacion de texto de baja latencia en CPU: el modo integer-only Q14 esta pensado para ejecucion sin GPU, adecuado para tareas de clasificacion o respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del pipeline de cuantizacion (deriva maxima certificada <= 0,0965, ratio de compresion 2,08x, verificacion de Freivalds PASSED), no metricas de calidad de generacion como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en INT4 para los pesos; con cache KV y overhead de runtime, se estima entre 1 y 2 GB para contextos moderados (estimacion propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3050, RTX 4060, T4, L4 son suficientes. A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: la model card indica `vcore-l1-certified` con `transformers` y `accelerate` para carga en PyTorch, y un binario nativo `vcore-run` en C++17/AVX2 con modo integer-only Q14. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modo integer-only en CPU sugiere latencias bajas para secuencias cortas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-VCORE-L1 | 326,5 M | no disponible | INT4 (V-CORE) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M (aprox.) | 32.768 tokens | FP16/BF16 original | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B (aprox.) | 32.768 tokens | FP16/BF16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | FP16 original; multiples GGUF comunitarios | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa es limitada: el modelo VCORE-L1 no declara licencia ni contexto, y su numero de parametros (326,5 M) difiere del modelo base Qwen2.5-0.5B-Instruct, lo que sugiere que la cuantizacion pudo eliminar o fusionar tensores. No hay datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Discrepancia entre metadatos y contenido: las etiquetas indican `1.58-bit` y `e8-lattice`, pero el informe de compresion declara 0 capas en esos formatos y 168 capas en INT4.
- Numero de parametros inconsistente: 326,5 M en safetensors frente a los aproximadamente 494 M del modelo base Qwen2.5-0.5B-Instruct; no se explica la diferencia.
- Licencia no declarada: no se especifica licencia, lo que impide evaluar el uso comercial. El modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero la cuantizacion no hereda automaticamente esa licencia si el autor no la declara.
- Sin benchmarks: no hay evidencia publica de que la cuantizacion INT4 preserve la calidad del modelo base en tareas de instrucciones, codigo o matematicas.
- Riesgo de alucinacion: inherente a un modelo de 0,5B parametros; la cuantizacion puede agravarlo.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de instrucciones de Qwen2.5.
- Limitaciones de contexto e idioma: no declaradas; el contexto efectivo tras la cuantizacion no se confirma.
- Dependencia de una libreria no estandar: requiere `vcore-l1-certified` para carga nativa, lo que reduce la portabilidad frente a formatos GGUF o safetensors estandar.
- Validacion formal no equivalente a validacion empirica: la cota Lean 4 de deriva por bloque (<= 0,0965) no garantiza calidad de generacion; mide desviacion de pesos, no comportamiento.
- Madurez: 0 descargas, 0 likes y creacion en diciembre de 2026; sin comunidad ni soporte.
- El binario `vcore-run` en C++17/AVX2 requiere compilacion propia y no se documenta su reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-VCORE-L1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Libreria `vcore-l1-certified`: no disponible (no se proporciona URL en la informacion)
- Paper o blog del motor V-CORE: no disponible
- Demo o espacio asociado: no disponible
