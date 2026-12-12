# ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1

## Resumen

ThakiEdu-ExamMath-1.7B-v0.1 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por ThakiCloud, especializado en la generacion de items de examen de matematicas en coreano. El adaptador produce problemas de tipo test y de respuesta corta, cada uno acompanado de su clave de respuesta y de una solucion desarrollada, para un conjunto fijo de plantillas de problema. Se distribuye como vista previa de investigacion (research preview) y esta pensado para experimentacion, no para produccion directa.

El modelo resuelve un problema acotado: la generacion automatica y controlada de ejercicios de matematicas con formato de examen para el contexto educativo coreano. La relevancia actual reside en su metodologia de evaluacion: el autor publica un protocolo pre-registrado con siete puertas de calidad (formato, distincion de opciones, correccion de clave y acuerdo con el juez) evaluadas sobre un conjunto sintetico de 480 items, y documenta explicitamente que el checkpoint solo supera las puertas cuando se usa con votacion por autocoherencia (8 muestras), no con generacion greedy unica.

El adaptador tiene 17.432.576 parametros entrenables (LoRA r=16, alpha=32) sobre un base de 1.7B parametros. La longitud de contexto heredada del base Qwen3-1.7B no se detalla en la informacion proporcionada. La licencia es Apache-2.0 tanto para el adaptador como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen/Qwen3-1.7B |
| Parametros totales | 1.7B (modelo base) + 17.432.576 parametros entrenables del adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en bf16; el base admite cuantizacion estandar, no documentada en la ficha) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-1.7B en safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, con dropout 0.05, aplicado a las proyecciones q/k/v/o/gate/up/down del transformer Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e). El entrenamiento uso 6354 filas sinteticas, learning rate 2e-4, batch efectivo 16, 600 pasos, semilla 20261128 y 648 segundos en una sola GPU. Se entreno y evaluo con `enable_thinking=False`, es decir, sin modo de razonamiento explicito.

Los datos de entrenamiento son completamente sinteticos: problemas generados a partir de plantillas y resueltos por un profesor (teacher) Qwen3.8-27B Base en bf16 sin LoRA, con temperature 0.7, top-p 0.95 y semilla fija por peticion. Las filas se conservaron mediante filtros deterministas (R1-R6), sin filtrado basado en verificador. No se uso ningun dato de AI Hub. La innovacion metodologica destacable no esta en la arquitectura, sino en el protocolo de evaluacion pre-registrado (prereg-exam-d0-teacher-1211) con tres semillas de profesor independientes y siete puertas de calidad sobre un conjunto de evaluacion nuevo (E2: 480 items, 6 plantillas).

## Capacidades

- Generacion de items de examen de matematicas en coreano: problemas de tipo test (multiple-choice) y de respuesta corta (short-answer).
- Produccion de clave de respuesta y solucion desarrollada para cada item generado.
- Generacion condicionada por plantilla: el adaptador esta especializado en un conjunto fijo de plantillas de problema.
- Generacion con autocoherencia: el flujo recomendado genera 8 muestras (temperature 0.7, top-p 0.95) y aplica votacion por mayoria sobre el valor final.
- Abstención controlada: el procedimiento de votacion se abstiene ante empate o con menos de 4 votos validos (tasa de abstencion medida de 0.0146).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador se entrena con `enable_thinking=False`.
- Capacidades multilingues: limitadas al coreano; no se documenta soporte de otros idiomas.
- Capacidades especiales: ninguna adicional (sin vision, sin audio, sin modo thinking).

## Casos de uso

- Generacion de bancos de ejercicios para plataformas educativas: el adaptador produce items de tipo test y respuesta corta con clave y solucion, adecuados para alimentar un repositorio de practicas de matematicas en coreano tras revision humana.
- Creacion de material de refuerzo personalizado: dado un conjunto fijo de plantillas, se pueden generar variantes de problemas para que el alumnado practique el mismo concepto con instancias distintas.
- Prototipado de pipelines de evaluacion automatica: el flujo de votacion por autocoherencia (8 muestras) sirve como referencia para construir generadores con control de calidad medible en entornos de investigacion educativa.
- Investigacion sobre destilacion de profesores a alumnos: el adaptador es un caso documentado de destilacion desde un teacher de 27B a un student de 1.7B con LoRA, util para estudiar reproducibilidad entre semillas.
- Generacion de soluciones desarrolladas paso a paso: cada item incluye una solucion redactada, aprovechable como material de correccion o como base para explicaciones docentes.
- Experimentacion con tecnicas de autocoherencia en modelos pequenos: el adaptador y su script `examples/vote_example.py` permiten reproducir el procedimiento de votacion y medir su efecto frente a generacion greedy.
- Evaluacion de protocolos de calidad pre-registrados: el conjunto de siete puertas y el conjunto E2 pueden reutilizarse como banco de pruebas metodologico en investigacion sobre generacion de contenido educativo.

## Benchmarks y rendimiento

Resultados sobre el conjunto E2 (480 items: 240 de tipo test + 240 de respuesta corta), con el flujo `F_full` = adaptador + autocoherencia (M=8, temperature 0.7, top-p 0.95, votacion por mayoria). Juez: Qwen3.8-27B en temperatura 0 (sensibilidad/especificidad 1.0 en items de control, tasa de fallo de parseo 0.0).

| Puerta (E2, 480 items) | Umbral | seed 28 (publicado) | seed 29 | seed 30 |
|---|---|---|---|---|
| mcq_fmt | >= 0.95 | 0.9958 | 0.9792 | 0.9792 |
| short_fmt | >= 0.95 | 0.975 | 0.9792 | 0.9792 |
| mcq_distinct | >= 0.95 | 0.9958 | 0.975 | 0.9792 |
| mcq_key_correct | >= 0.90 | 0.9875 | 0.9625 | 0.975 |
| short_key_correct | >= 0.90 | 0.9542 | 0.9708 | 0.9583 |
| mcq_marm_agree | >= 0.90 | 0.9875 | 0.9625 | 0.975 |
| short_marm_agree | >= 0.90 | 0.9542 | 0.9708 | 0.9583 |

Datos adicionales: comprobacion de fuga entre entrenamiento y E2 = 0 (8-gram y coincidencia exacta sobre 12.708 textos). Generacion greedy de una sola muestra (seed 28, mismo E2): mcq_key_correct 0.875 y short_key_correct 0.8583, ambas por debajo del umbral de 0.90, por lo que no supera las puertas sin votacion. Coste medio de generacion: aproximadamente 2441 tokens por item. Tasa de abstencion bajo votacion: 0.0146. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo base de 1.7B en bf16 ocupa aproximadamente 3,4 GB de pesos, mas el adaptador (unos 70 MB en fp32 para 17,4M parametros) y el overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo base cabe en GPUs consumer con 8 GB o mas de VRAM en bf16/fp16.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 de 8 GB o superiores, aunque el autor no lo documenta.
- Opciones de despliegue: el ejemplo oficial usa transformers + peft. El script `examples/vote_example.py` es standalone y permite ejecutar el flujo de votacion. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 648 s en una GPU, pero no se publican metricas de inferencia en produccion. El coste de generacion es de aproximadamente 2441 tokens por item con el flujo de 8 muestras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de modelos comparables documentados en la informacion proporcionada. La comparacion mas directa es con el propio modelo base y con el otro adaptador del mismo autor:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-ExamMath-1.7B-v0.1 | 1.7B + LoRA 17,4M | no disponible | Generacion de items de examen de matematicas (ko) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| ThakiCloud/ThakiEdu-1.7B-v0.2 (adaptador `exam/`) | 1.7B + LoRA | no disponible | Test de comprension lectora | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Vista previa de investigacion: todos los numeros provienen de conjuntos de evaluacion sinteticos internos juzgados por un modelo de 27B de la misma familia que el teacher, no por revision humana.
- El checkpoint no supera las puertas con generacion greedy unica; el flujo de votacion por autocoherencia (8 muestras) es obligatorio para reproducir los resultados publicados.
- Varianza de semilla del teacher y del student no separadas: cada semilla de teacher se empareja con una sola semilla de student.
- E2 usa nuevas instancias de las mismas plantillas, no estructuras nuevas. Las plantillas de numeros consecutivos y de razones no estan cubiertas, y no se reclama generalizacion a nuevas estructuras de frase.
- El juez es un modelo de 27B de la misma familia que el teacher; el exito se mide como acuerdo con claves deterministas y acuerdo con el juez, no como validacion humana.
- El resultado no cambia el veredicto Track A exam D (D1) (`D_EXAM_NOT_YET`).
- No es un corrector ni un tutor: no debe usarse para generar items de examenes reales sin revision humana.
- Datos de entrenamiento, items de evaluacion, salidas del teacher y predicciones no estan publicados.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre datos sinteticos de plantillas, el riesgo principal es la falta de diversidad estructural y de cobertura tematica.
- Riesgo de alucinacion: presente en la generacion de soluciones y claves; mitigado parcialmente por el flujo de votacion y la abstención, pero no eliminado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los derechos del modelo base permanecen con sus autores originales.
- Limitacion de idioma: solo coreano; no se documenta soporte de castellano ni de otros idiomas.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Otro adaptador del mismo autor (ThakiEdu-1.7B-v0.2): https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.2
- Script de votacion: `examples/vote_example.py` (incluido en el repositorio del modelo)
- Manifiesto de integridad: `release_manifest.json` (incluido en el repositorio del modelo)
- Tarjeta en coreano: `MODEL_CARD.ko.md` (incluida en el repositorio del modelo)
