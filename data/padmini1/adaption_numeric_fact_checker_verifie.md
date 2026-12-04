# Padmini1/adaption_numeric_fact_checker_verifie

## Resumen

Adaption_numeric_fact_checker_verifie es un adaptador LoRA entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3-4B-Base. Lo desarrolla el usuario Padmini1 utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs, y está orientado a tareas de verificación de hechos numéricos, con un sesgo claro hacia el dominio matemático (56% del dataset de entrenamiento).

El adaptador resuelve un problema acotado: mejorar la capacidad del modelo base para comprobar y validar afirmaciones numéricas dentro de contextos de razonamiento matemático, análisis de mercado y educación académica. No es un modelo generalista, sino un ajuste especializado que se distribuye como pesos PEFT (LoRA) que deben fusionarse con el modelo base de 4B parámetros para su uso.

Su relevancia es limitada y experimental: el repositorio tiene 0 descargas y 1 like, fue creado en diciembre de 2026 y no incluye resultados de benchmarks estándar más allá de una tasa de victoria del 73% frente al modelo base en el dominio de matemáticas. Es útil como ejemplo de adaptación ligera con LoRA de rango 32 sobre Qwen3-4B-Base, pero no constituye un modelo listo para producción sin validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Base |
| Parámetros totales | 4B (modelo base) + adaptador LoRA (r=32, alpha=64) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en, multilingual |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Base, un transformer decoder-only de 4B parámetros. El ajuste es un LoRA con rango 32, alpha 64 y dropout 0.05, aplicado sobre los módulos k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj. El entrenamiento se realizó con SFT en formato chat, 5 épocas, batch size 8, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.05, weight decay 0.01 y max_grad_norm 1. No se entrena sobre las entradas (train_on_inputs=false), lo que indica que la pérdida se calcula solo sobre las respuestas.

El dataset de entrenamiento contiene 7.891 filas adaptadas con la siguiente distribución: matemáticas (56%), análisis de mercado (10%), educación académica (8%), carrera y entorno laboral (8%), código (6%), tecnología (4%), análisis y visualización de datos (4%), escritura y comunicación (2%), gobernanza (2%), y porcentajes residuales en corporate-business, finanzas personales y ciencia. No se documenta el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO adicionales. La innovación técnica destacable es el uso de AutoScientist de Adaption Labs para automatizar la selección de hiperparámetros y el pipeline de SFT.

## Capacidades

- Verificación de hechos numéricos: el adaptador está entrenado específicamente para comprobar la consistencia de cifras y afirmaciones cuantitativas.
- Razonamiento matemático: dominio principal del entrenamiento (56% del dataset), con una tasa de victoria del 73% frente al modelo base en matemáticas.
- Generación de texto en formato chat multi-turno, heredada de Qwen3-4B-Base.
- Soporte multilingüe (etiqueta multilingual), aunque el entrenamiento se declara principalmente en inglés.
- Capacidades de análisis de mercado y educación académica, presentes en el dataset de entrenamiento.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Verificación de afirmaciones numéricas en informes: el adaptador puede revisar cifras y comprobar su coherencia interna en documentos financieros o académicos, aprovechando su especialización en el dominio numérico.
- Asistencia en resolución de problemas matemáticos: útil como capa de comprobación sobre las respuestas de un modelo mayor, validando pasos intermedios y resultados numéricos.
- Análisis de mercado con validación de datos: en tareas de resumen de informes financieros, el adaptador puede señalar inconsistencias en porcentajes, variaciones y métricas.
- Tutoría educativa en matemáticas: para revisar ejercicios y detectar errores aritméticos en las respuestas de estudiantes, dado el peso del dominio académico en el entrenamiento.
- Control de calidad en pipelines de generación de datos sintéticos: como verificador de que las cifras generadas por otro modelo son plausibles y consistentes.
- Filtrado de contenido numérico en bases de conocimiento: para marcar afirmaciones cuantitativas que no cuadran antes de indexarlas en un sistema de recuperación.
- Prototipado de adaptadores especializados: sirve como referencia técnica para equipos que quieran replicar un LoRA de rango 32 con AutoScientist sobre Qwen3-4B-Base.

## Benchmarks y rendimiento

| Dominio | Tasa de victoria frente al modelo base |
|---|---|
| math | 73% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica reportada es la tasa de victoria del 73% en el dominio de matemáticas sobre un conjunto de test held-out y un conjunto de test específico de dominio. No se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa muy poco (repo de 0.3 GB), pero requiere cargar el modelo base Qwen3-4B-Base. En FP16, el modelo base necesita aproximadamente 8 GB de VRAM; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2.5-3 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con margen; RTX 4090 (24 GB) para FP16 o cuantización; RTX 3090/4080 (16-24 GB) para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización de 4 u 8 bits; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers + peft (con merge_and_unload para fusionar el adaptador), vLLM (tras fusionar los pesos), llama.cpp u Ollama (requiere convertir el modelo fusionado a GGUF), TGI (tras fusionar).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_numeric_fact_checker_verifie | 4B (base) + LoRA | no disponible | 73% win rate en math vs base | other | Hugging Face, 0 descargas |
| Qwen3-4B-Base | 4B | no disponible | modelo base de referencia | no disponible | Hugging Face |
| Adaptadores LoRA especializados en verificación numérica | variable | variable | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores o modelos de la misma categoría en la información proporcionada. La comparativa se limita al modelo base y a la categoría genérica de adaptadores LoRA.

## Limitaciones y advertencias

- Sesgo de dominio: el 56% del entrenamiento es matemáticas, por lo que el rendimiento en otros dominios (gobernanza, finanzas personales, ciencia) es marginal o nulo.
- Riesgo de alucinación: al ser un adaptador sobre un modelo de 4B, puede generar cifras plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere revisar la licencia del modelo base Qwen3-4B-Base y contactar con el autor.
- Sin benchmarks estándar: no hay resultados en MMLU, GSM8K ni HumanEval, lo que impide una evaluación rigurosa frente a alternativas.
- Repositorio sin tracción: 0 descargas y 1 like, creado en diciembre de 2026; no hay evidencia de validación por la comunidad.
- Idiomas: aunque se etiqueta como multilingual, el entrenamiento se declara en inglés, por lo que el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no se documenta en la ficha; depende del modelo base y de la configuración de despliegue.
- Requiere fusionar el adaptador con el modelo base para un rendimiento óptimo; el uso directo del LoRA sin fusión añade latencia.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines agénticos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Padmini1/adaption_numeric_fact_checker_verifie
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
