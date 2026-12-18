# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador de autor `reaperdoesntknow`. Se trata de un modelo derivado de la familia Qwen3 de 1.7B de parametros, obtenido mediante destilacion de conocimiento (knowledge distillation) desde un profesor mayor (Qwen3-30B-A3B, segun la documentacion del portfolio del autor) y posteriormente ajustado para eliminar restricciones de rechazo ("uncensored").

El modelo esta pensado para despliegue en el borde (edge) y en entornos con recursos limitados: su tamano de 1.7B de parametros (2.031.739.904 pesos segun los metadatos del Hub) y su empaquetado en GGUF permiten ejecucion en CPU y en GPU de consumo. La ficha tecnica del autor menciona un marco matematico propio ("Discrepancy Calculus" y "Topological Knowledge Distillation") que, segun afirma, se preserva tras la cuantizacion.

Su relevancia actual radica en la combinacion de tres factores: un modelo pequeno y ligero, una licencia permisiva (Apache 2.0) y una variante sin filtros de contenido, lo que lo hace atractivo para investigacion sobre alineacion, evaluacion de seguridad y despliegues locales donde se requiere control total sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3); detalles especificos no disponibles |
| Parametros totales | 2.031.739.904 (aproximadamente 1.7B, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que es un derivado de Qwen3 y que se ha obtenido mediante destilacion de conocimiento. El autor hace referencia a un marco matematico propio, "Discrepancy Calculus" y "Topological Knowledge Distillation", con un operador de discrepancia Df(x) y una descomposicion BV que, segun afirma, informan el pipeline de entrenamiento. Segun la documentacion del portfolio, la destilacion se realizo desde Qwen3-30B-A3B hacia modelos de 1.7B y 0.6B, con tres variantes de profesor (Instruct, Thinking y Coder), aunque no se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

La variante "uncensored" implica un ajuste adicional orientado a reducir los rechazos del modelo base, pero no se documentan en la informacion disponible ni el metodo (por ejemplo, DPO, SFT con datos sin filtrar) ni los datos empleados. Tampoco se detalla si hubo RLHF. La cuantizacion a GGUF se presenta como una transformacion que preserva las "fronteras estructurales" aprendidas durante el entrenamiento, afirmacion del autor que no viene acompanada de evaluaciones cuantitativas en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Razonamiento y generacion de codigo: heredados de la familia Qwen3, aunque no se documentan capacidades especificas en la ficha.
- Destilacion de conocimiento: el modelo se presenta como resultado de un proceso de distillation, con el tag `knowledge-distillation`.
- Orientado a despliegue en el borde (`edge`): pensado para ejecucion local con recursos limitados.
- Variante "uncensored": reduce los rechazos del modelo base, lo que permite respuestas sobre temas que el modelo original filtraria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- **Investigacion sobre alineacion y seguridad**: el modelo permite estudiar el efecto de eliminar filtros de rechazo en un modelo pequeno, comparando su comportamiento con el Qwen3 base en conjuntos de prompts sensibles. Su tamano de 1.7B facilita ejecutar experimentos controlados en una sola GPU.
- **Despliegue local en CPU o GPU de consumo**: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en portatiles y equipos sin GPU dedicada, lo que resulta adecuado para prototipos y demos offline.
- **Generacion de texto conversacional en el borde**: integrable en aplicaciones de chat local o asistentes personales donde no se quiere depender de una API externa y se acepta un modelo de 1.7B con menor calidad que modelos mayores.
- **Evaluacion de cuantizacion**: el repositorio GGUF permite medir la degradacion de calidad entre cuantizaciones en un modelo destilado, un caso de uso frecuente en investigacion de eficiencia.
- **Generacion de codigo en entornos aislados**: aunque no hay benchmarks publicados, la herencia de Qwen3 y la variante de destilacion desde un profesor Coder (segun el portfolio del autor) lo hacen candidato para asistencia de codigo en entornos sin conexion.
- **Fine-tuning posterior**: con licencia Apache 2.0 y pesos abiertos, puede servir como base para ajustes especificos (SFT o LoRA) en dominios concretos, aprovechando su bajo coste de entrenamiento.
- **Analisis de sesgos y contenido**: util para estudiar como un modelo sin censura responde a prompts adversarios y para construir clasificadores de seguridad que detecten respuestas no filtradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: para un modelo de 1.7B en GGUF, las cuantizaciones de 4 bits suelen ocupar en torno a 1-1.5 GB de memoria; las de 8 bits, alrededor de 2 GB; y en FP16, unos 3.5 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no datos publicados en la ficha.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050) puede ejecutar cuantizaciones de 4 bits; para FP16 se recomienda al menos 6-8 GB (RTX 3060, RTX 4060). En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- **Cabe en GPU de consumo**: si, en practicamente cualquier GPU consumer moderna con cuantizacion de 4 bits, y tambien en CPU (el repo ocupa 9.0 GB en total porque incluye multiples cuantizaciones).
- **Opciones de despliegue**: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio). Los tags del Hub incluyen `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de inferencia estandar.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | ~1.7B | no disponible | Apache 2.0 | GGUF | Variante uncensored destilada de Qwen3; 4290 descargas |
| DistilQwen3-1.7B-uncensored | ~1.7B | no disponible | Apache 2.0 | HF (safetensors) | Modelo fuente sin cuantizar; 148 descargas |
| Qwen3-1.7B (base) | 1.7B | no disponible en esta informacion | Apache 2.0 | safetensors, GGUF | Modelo original de Qwen; con filtros de seguridad |
| Qwen3-1.7B-Coder-Distilled-SFT | ~1.7B | no disponible | Apache 2.0 | HF | Misma familia, orientado a codigo; 508 descargas |
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF | ~0.6B | no disponible | Apache 2.0 | GGUF | Version mas pequena de la misma metodologia; 203 descargas |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan evaluaciones de sesgo; al ser una variante "uncensored", es probable que reproduzca y amplifique contenido toxico o sesgado presente en los datos de entrenamiento.
- **Riesgo de alucinacion**: como todo modelo de 1.7B, la probabilidad de alucinacion es alta en tareas de conocimiento factual; no hay evaluaciones publicadas que lo cuantifiquen.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible, lo que impide garantizar su comportamiento fuera del ingles o en contextos largos.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad legal sobre el contenido generado.
- **Caveats para produccion**: el modelo procede de un autor con un portfolio de 41 modelos y 2.781 descargas totales; la documentacion tecnica es escasa (sin benchmarks, sin detalles de entrenamiento verificables) y las afirmaciones sobre "Discrepancy Calculus" no estan respaldadas por evaluaciones publicadas. No se recomienda su uso en produccion sin una evaluacion propia de calidad y seguridad.
- **Cuantizacion**: no se especifican los niveles de cuantizacion incluidos ni la degradacion esperada; el repo de 9.0 GB sugiere varias variantes, pero deben verificarse antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Metodologia "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Modelo relacionado Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo relacionado Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo relacionado Qwen3-1.7B-Coder-Distilled-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo relacionado Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo relacionado LFM2.5-1.2B-Distilled-SFT: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
