# sebastianmsl/qwen2.5-1.5b-formulador-lp-qlora

## Resumen

El modelo `sebastianmsl/qwen2.5-1.5b-formulador-lp-qlora` es un adapter LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario sebastianmsl en el marco de un proyecto semestral de la asignatura de Inteligencia Artificial Generativa (580694) de la Universidad de Concepción. Su propósito es muy concreto: traducir un enunciado en español de un problema de programación lineal (LP) o lineal entera mixta (MILP) a una formulación paramétrica estructurada, es decir, conjuntos, parámetros, variables con dominio, función objetivo y restricciones. No resuelve la instancia, solo la formula.

El modelo no es un modelo de propósito general, sino un componente especializado dentro de un sistema de agentes: según la model card, el adapter se activa únicamente en la etapa de "Formulador" al redactar la formulación. Esta especialización lo hace relevante para pipelines de investigación operativa asistida por LLM, donde la formulación matemática es el paso previo a la resolución con un solver (por ejemplo, Gurobi, CPLEX o CBC). El repositorio es pequeño (0,1 GB) porque solo contiene los pesos del adapter, no el modelo base.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen, con licencia Apache 2.0 y capacidades multilingües, incluyendo español. El adapter se distribuye con licencia Apache 2.0 y está etiquetado únicamente para el idioma español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (QLoRA) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); el adapter LoRA añade un conjunto reducido de pesos entrenables (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits nf4 con doble cuantizacion y computo fp16 (QLoRA); el adapter se publica en safetensors |
| Idiomas soportados | Español (etiqueta `es`); el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct en revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 |

## Arquitectura y entrenamiento

El adapter se entrena con QLoRA sobre Qwen2.5-1.5B-Instruct: el modelo base se carga en 4 bits nf4 con doble cuantización y cómputo en fp16, y sobre él se insertan matrices LoRA de rango r=16, alpha=32 y dropout 0,05 en los módulos de atención (q, k, v, o) y en los módulos feed-forward (gate, up, down). La optimización usa una época, lote 1 con acumulación de 8 (131 pasos totales), learning rate 2e-4 con scheduler coseno, warmup del 5 % y el optimizador `paged_adamw_8bit`, con semilla 42. El entrenamiento se realizó en una NVIDIA T4 (Colab) en 982 segundos con un pico de 9,04 GiB de memoria.

Los datos de entrenamiento son 1.050 pares enunciado → formulación, construidos a partir de 50 familias de problemas con 21 variantes cada una (315 LP y 735 MILP). Las familias cubren producción, mezclas, transporte, flujos, asignación, localización, cobertura, mochila, inventario, rutas y secuenciación. Cada familia tiene una formulación canónica auditada; las variantes cambian datos numéricos, nombres y redacción del enunciado. Los datos se generaron con ChatGPT (modelo GPT-5.6) a partir de ejercicios de la asignatura de Optimización de Ingeniería Civil Industrial, y el paquete OR-SFT v1.2 describe una construcción determinista con semilla por registro, aunque el código que generó las variantes no se conservó. La auditoría del paquete revisó la formulación canónica y un par representativo por familia: 38 familias aprobadas sin cambios y 12 corregidas (3 sustantivas: F43, F48 y F49). La pérdida se calcula solo sobre la respuesta del asistente.

## Capacidades

- Traducción de enunciados en español de problemas de programación lineal y lineal entera mixta a formulaciones paramétricas estructuradas (conjuntos, parámetros, variables con dominio, función objetivo y restricciones).
- Generación de formulaciones para familias clásicas de investigación operativa: producción, mezclas, transporte, flujos, asignación, localización, cobertura, mochila, inventario, rutas y secuenciación.
- Formulación de problemas tanto LP como MILP (315 y 735 ejemplos de entrenamiento respectivamente).
- Integración en sistemas de agentes multi-etapa: el adapter se activa solo en la etapa de Formulador.
- Generación de texto en español (idioma de entrenamiento y de los enunciados).
- No resuelve instancias: su salida es la formulación matemática, no la solución numérica.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistencia a estudiantes de investigación operativa: el modelo convierte un enunciado en español de un examen o ejercicio en una formulación LP/MILP completa, útil como borrador que el estudiante revisa y corrige antes de pasarlo a un solver.
- Generación automática de modelos en pipelines de optimización: dentro de un sistema de agentes, el adapter produce la formulación que después se serializa a un formato de solver (LP, MPS o similar) y se resuelve con Gurobi, CPLEX o CBC.
- Documentación técnica de modelos de optimización: a partir de una descripción verbal de un problema de negocio (por ejemplo, planificación de producción o distribución), el modelo genera la estructura formal que sirve como base para la documentación del modelo.
- Prototipado rápido en consultoría de operaciones: un analista describe el problema en lenguaje natural y obtiene una primera formulación paramétrica que acelera la construcción del modelo en el solver.
- Enseñanza y evaluación formativa: el modelo puede generar formulaciones de referencia para familias de problemas conocidas, lo que permite comparar la respuesta del alumno con una formulación canónica.
- Extracción de estructura en textos técnicos: dado un enunciado largo con datos numéricos dispersos, el modelo identifica conjuntos, parámetros y restricciones, lo que facilita la creación de plantillas reutilizables por familia de problema.
- Integración en asistentes conversacionales especializados: al estar basado en un modelo Instruct con plantilla de chat, puede incorporarse en un asistente que guíe al usuario paso a paso en la formulación de su problema.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan la métrica FOM-5 v2 con un juez automático Qwen3-14B en escala 0–5:

| Conjunto | Modelo base | Con adapter |
|---|---:|---:|
| 30 problemas | 0,588 | 0,802 |
| Primeros 15 | 0,909 | 1,130 |
| Caso diagnóstico de localización | 0,65 | 3,85 |

En los 30 problemas, el intervalo bootstrap del cambio incluye cero y 8 casos empeoran. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adapter en sí ocupa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 GB de VRAM, y en 4 bits (nf4) alrededor de 1 GB.
- GPU recomendadas: NVIDIA T4 (fue el hardware de entrenamiento, 9,04 GiB de pico durante el entrenamiento), RTX 3090, RTX 4090, A100 o H100 para inferencia con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM en fp16 o 2-3 GB en cuantización de 4 bits (por ejemplo, RTX 3060, RTX 4060, GTX 1660 con suficiente memoria).
- Opciones de despliegue: `transformers` + `peft` (el método documentado en la model card), y potencialmente vLLM, TGI o llama.cpp si se fusiona el adapter con el modelo base y se convierte a GGUF (no documentado en la información disponible).
- Latencia y throughput estimados: no disponible en la información proporcionada; el entrenamiento completo requirió 982 s en una T4 para 131 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-formulador-lp-qlora (este) | 1,5B (base) + adapter LoRA | no disponible | Formulación LP/MILP en español | Apache 2.0 | Hugging Face (adapter) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible | Propósito general | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros adapters especializados en formulación de programación lineal comparables en la información proporcionada.

## Limitaciones y advertencias

- Ante combinaciones de condiciones ausentes de las 50 familias de entrenamiento, el modelo tiende a aplicar la plantilla más parecida, lo que puede producir formulaciones incorrectas para problemas novedosos.
- Tres problemas del benchmark tuvieron exposición previa (posible contaminación de la evaluación).
- El entrenamiento usó una sola semilla y la evaluación se realizó con un juez automático, lo que limita la robustez estadística de los resultados; el intervalo bootstrap del cambio en los 30 problemas incluye cero y 8 casos empeoran.
- El modelo no resuelve la instancia: solo formula; cualquier uso en producción debe incluir validación de la formulación y resolución con un solver.
- El dataset se generó con ChatGPT (GPT-5.6) y el código de generación de variantes no se conservó, lo que dificulta la reproducibilidad exacta del conjunto de datos.
- El modelo está etiquetado únicamente para español; su rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento derivados de ejercicios docentes.
- Riesgo de alucinación en la formulación: puede inventar restricciones o parámetros no presentes en el enunciado, especialmente en problemas largos o con datos numéricos ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/sebastianmsl/qwen2.5-1.5b-formulador-lp-qlora
- Repositorio del proyecto (código, datos, trazas e informes): https://github.com/Jose21531/GenAI-Optimization
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
