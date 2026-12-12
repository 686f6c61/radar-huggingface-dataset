# spereima/ucu-hw4-math-lora

## Resumen

ucu-hw4-math-lora es un adaptador LoRA de tipo PEFT publicado por el usuario spereima en Hugging Face, concebido como entrega del cuarto trabajo practico del curso de IA de la Universidad Catolica de Ucrania (UCU) para el ano 2026. No se trata de un modelo completo, sino de un adaptador de bajo rango que debe cargarse sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros de la familia Gemma 3 ajustado para instrucciones en bulgaro y otras lenguas. El adaptador se entrena especificamente para resolver problemas matematicos en ucraniano.

El objetivo del adaptador es mejorar la precision en razonamiento matematico sobre un conjunto de problemas de entrenamiento proporcionado en el curso. Para ello se generaron 901 respuestas verificadas con el modelo profesor Qwen/Qwen3-4B, filtradas por coincidencia exacta con la respuesta canonica, y se entreno un LoRA con cuantizacion NF4, rango 16 y alpha 32 durante una epoca. El resultado, sin embargo, no supera al modelo base: la mejor precision exacta del adaptador en validacion fue de 0,6961 frente a 0,7745 del modelo base con prompt few-shot.

La relevancia de esta ficha es limitada desde el punto de vista de produccion: se trata de un artefacto academico con cero descargas, sin licencia declarada, sin pipeline definido y sin datos de benchmarks publicos mas alla de la validacion interna del autor. Resulta util, eso si, como referencia de como se estructura un adaptador LoRA para matematicas en ucraniano y como ejemplo de evaluacion comparativa entre adaptador y base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base tiene 4.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | Entrenamiento en QLoRA con NF4; cuantizaciones de inferencia no declaradas |
| Idiomas soportados | Ucraniano (declarado en tags); el resto no disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con cuantizacion de 4 bits (QLoRA, NF4) sobre el modelo base MamayLM-Gemma-3-4B-IT-v1.0. La configuracion de entrenamiento es rango 16, alpha 32, dropout 0,05, tasa de aprendizaje 0,0001, una epoca y tamano de lote efectivo 16. El entrenamiento es de tipo completion-only, es decir, la funcion de perdida se calcula unicamente sobre la respuesta del asistente y no sobre el prompt. El prompt de entrenamiento se denomina cot_ua, lo que sugiere un formato de cadena de pensamiento en ucraniano.

Los datos de entrenamiento proceden del fichero train.csv proporcionado en el trabajo practico, con un split estratificado 80/20 por habilidad y semilla 42. Las respuestas se generaron con el modelo profesor Qwen/Qwen3-4B unicamente sobre la particion de entrenamiento, usando las pistas proporcionadas, y se filtraron por coincidencia exacta con la respuesta canonica. No se usaron problemas sinteticos ni respuestas del conjunto de test. Tras el filtrado por longitud de tokens quedaron 901 ejemplos de entrenamiento y 901 respuestas verificadas del profesor. La validacion se realizo sobre 306 problemas reservados.

## Capacidades

- Resolucion de problemas matematicos en ucraniano, con formato de respuesta basado en cadena de pensamiento (prompt cot_ua).
- Razonamiento paso a paso guiado por pistas, heredado del esquema de generacion del profesor Qwen3-4B.
- Generacion de texto en ucraniano a traves del modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- Capacidades del modelo base Gemma 3 (instrucciones, conversacion) potencialmente preservadas, aunque no evaluadas en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ucraniano; el resto no disponible.
- Modo thinking explicito: no disponible (el prompt cot_ua induce cadena de pensamiento, pero no se documenta un modo think nativo).

## Casos de uso

- Evaluacion academica de adaptadores LoRA: el adaptador sirve como referencia reproducible para comparar el rendimiento de un ajuste fino de bajo rango frente al modelo base en tareas de matematicas, usando el split 80/20 y la metrica de precision exacta canonica.
- Investigacion sobre destilacion de profesor a alumno: permite estudiar como 901 respuestas verificadas de Qwen3-4B afectan a un modelo de 4.000 millones de parametros en una tarea concreta, y por que el adaptador no supera al base en este caso.
- Experimentos de QLoRA en hardware modesto: al tratarse de un adaptador de 0,2 GB sobre un base de 4B, puede cargarse en GPUs de consumo para reproducir el entrenamiento con NF4, rango 16 y lote efectivo 16.
- Analisis de prompts de cadena de pensamiento en ucraniano: el prompt cot_ua permite comparar formatos de razonamiento (few-shot frente a cot) en una lengua de recursos limitados.
- Docencia y trabajos practicos: sirve como plantilla de entrega para cursos de IA que exijan adaptadores PEFT con validacion estratificada y metricas de exactitud canonica.
- Pruebas de integracion con PEFT y transformers: util para verificar pipelines de carga de adaptadores sobre modelos Gemma 3 en entornos de investigacion, sin pretension de uso en produccion.

## Benchmarks y rendimiento

| Metrica | Adaptador (cot_ua) | Modelo base (mamay, few_shot) |
|---|---|---|
| Precision exacta canonica en validacion (306 problemas) | 0,6961 | 0,7745 |
| Ejemplos de entrenamiento tras filtrado | 901 | No aplica |
| Respuestas verificadas del profesor | 901 | No aplica |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base de 4B en precision completa requiere aproximadamente 8 GB en FP16 y unos 2,5-3 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 o RTX 3090 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) y en 16 GB en FP16.
- Opciones de despliegue: PEFT junto con transformers para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM o TGI para servir el modelo base fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ucu-hw4-math-lora (este) | Adaptador sobre base de 4B | No disponible | 0,6961 de precision exacta | No disponible | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | 0,7745 de precision exacta (few-shot) | No disponible | Hugging Face |
| Qwen/Qwen3-4B (profesor) | 4B | No disponible | Generador de las respuestas de entrenamiento | No disponible | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria mas alla de la validacion interna del autor.

## Limitaciones y advertencias

- El adaptador rinde peor que el modelo base en la propia validacion del autor (0,6961 frente a 0,7745), por lo que no esta justificado su uso en produccion frente al base.
- Entrenado con solo 901 ejemplos, lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- El filtrado por coincidencia exacta con la respuesta canonica puede introducir sesgo hacia formatos de respuesta concretos y descartar soluciones correctas con otra forma.
- Solo se declara ucraniano; no hay evidencia de comportamiento en castellano ni en otras lenguas.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribucion.
- Riesgo de alucinacion inherente al modelo base Gemma 3 y acentuado en dominios matematicos con pocos datos.
- Sin pipeline definido ni datos de benchmarks publicos; los resultados son unicamente los de la validacion interna del autor.
- Al ser un artefacto academico con cero descargas y cero likes, no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/spereima/ucu-hw4-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
