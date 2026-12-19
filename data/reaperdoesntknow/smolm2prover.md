# reaperdoesntknow/SMOLM2Prover

## Resumen
SMOLM2Prover (SmolLM2Prover) es un ajuste fino del modelo prithivMLmods/SmolLM2-CoT-360M, un transformer de tipo Llama con 361.821.120 parametros, desarrollado por el usuario reaperdoesntknow dentro del portafolio de Convergent Intelligence LLC. El modelo esta especializado en razonamiento matematico, generacion de pruebas formales y razonamiento paso a paso (chain-of-thought), manteniendo al mismo tiempo capacidades conversacionales heredadas de su modelo base.

El problema que aborda es la generacion de explicaciones y demostraciones matematicas estructuradas en modelos de muy pequeno tamano, un nicho poco cubierto frente a modelos de decenas de miles de millones de parametros. Se entreno mediante varias rondas de SFT con la libreria TRL sobre el dataset AI-MO/NuminaMath-1.5 y aproximadamente un millon de tokens adicionales de datos de razonamiento con formato personalizado.

Su relevancia practica radica en que, con solo 360 millones de parametros y licencia Apache 2.0, puede desplegarse en hardware muy modesto (incluso CPU o GPU de consumo), lo que lo hace util para prototipado rapido de asistentes matematicos, pipelines educativos y componentes de razonamiento en aplicaciones con restricciones de recursos. El repositorio ocupa 1,4 GB y acumula 2693 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de SmolLM2-CoT-360M) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; los pesos safetensors permiten cuantizacion posterior a 8 y 4 bits con herramientas estandar (GGUF, bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un transformer causal de tipo Llama, heredado de SmolLM2-CoT-360M, con 361.821.120 parametros. No es un modelo MoE ni hibrido: es un transformer denso de pequeno tamano pensado para inferencia ligera.

El entrenamiento consistio en varias rondas iterativas de Supervised Fine-Tuning (SFT) con SFTTrainer de TRL (version 0.22.2), usando como dataset principal AI-MO/NuminaMath-1.5, complementado con aproximadamente un millon de tokens adicionales de datos de razonamiento con formato personalizado disenado para inducir razonamiento paso a paso. La model card menciona el uso de etiquetas think en el formato de prompts para elicitir cadenas de razonamiento. No se reporta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Las versiones de framework declaradas son Transformers 4.56.0, PyTorch 2.8.0+cu126, Datasets 4.0.0 y Tokenizers 0.22.0.

## Capacidades
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Razonamiento matematico de nivel avanzado: calculo, algebra, logica y demostraciones paso a paso.
- Generacion de pruebas formales y explicaciones detalladas con cadena de razonamiento (chain-of-thought), usando etiquetas think en el formato de prompt.
- Seguimiento de instrucciones complejas con estructura de chat (roles user y assistant mediante plantilla de chat).
- Resolucion de problemas matematicos paso a paso orientada a uso educativo.
- Capacidad de actuar como componente de "pensamiento" en aplicaciones que requieren razonamiento profundo.
- No se declara soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso.

## Casos de uso
- Asistente educativo de matematicas: el modelo puede generar explicaciones paso a paso de derivadas, integrales y demostraciones basicas, usando la plantilla de chat para mantener el rol de asistente matematico; su tamano permite ejecutarlo en portatiles o incluso en CPU para aulas con recursos limitados.
- Generacion automatica de borradores de demostraciones: util como primer paso en pipelines de formalizacion donde un humano o un verificador simbolico revisa la salida; el modelo produce el esqueleto de la prueba con justificaciones intermedias.
- Chatbot de apoyo a estudiantes de calculo y logica: al heredar capacidades conversacionales del modelo base, puede mantener dialogos multi-turno sobre problemas matematicos, aunque con contexto limitado por la ventana no documentada.
- Componente de razonamiento en aplicaciones de bajo coste: integrable como "thinking module" en sistemas que necesitan generar cadenas de razonamiento antes de una respuesta final, con despliegue en GPU de consumo o entornos edge.
- Generacion de contenido tecnico con consistencia logica: redaccion de explicaciones tecnicas que requieren pasos ordenados y justificados, aprovechando el entrenamiento en NuminaMath.
- Prototipado rapido de agentes educativos: al ser un modelo de 360M con licencia Apache 2.0, sirve para validar arquitecturas de asistentes antes de escalar a modelos mayores, con coste de inferencia minimo.
- Fine-tuning adicional para dominios matematicos especificos: su tamano permite reentrenar en una sola GPU de consumo con datasets pequenos, por ejemplo problemas de un temario concreto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16/float16 para los pesos (361,8M parametros), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits baja a unos 0,4 GB y en 4 bits a unos 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en GPUs integradas o CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, e incluso en Raspberry Pi o CPU con 2-4 GB de RAM en cuantizacion.
- Opciones de despliegue: transformers (pipeline y AutoModelForCausalLM), text-generation-inference (el tag endpoints_compatible indica compatibilidad con endpoints), llama.cpp/Ollama tras conversion a GGUF, y vLLM para servir en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia de decenas de tokens por segundo en GPU de consumo, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMOLM2Prover | 361,8M | No disponible | Pruebas matematicas y CoT | Apache 2.0 | Hugging Face |
| prithivMLmods/SmolLM2-CoT-360M (base) | ~360M | No disponible | CoT general | No disponible en la informacion | Hugging Face |
| SmolLM2-360M (original de HuggingFaceTB) | 362M | 8192 tokens (segun documentacion publica del original) | Proposito general | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B | 1,5B | 32K tokens (segun documentacion publica) | Matematicas | Apache 2.0 | Hugging Face |

Nota: los datos del modelo base y de SmolLM2-360M original no aparecen en la informacion proporcionada salvo la referencia al modelo base; los valores de contexto de los comparadores se indican solo cuando son de conocimiento publico general y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias
- Precision matematica: el propio autor advierte que el modelo puede cometer errores o alucinar pasos incorrectos en demostraciones complejas; toda salida critica debe ser verificada por un experto humano.
- Rendimiento por dominio: la fiabilidad es mayor en problemas similares a los datos de entrenamiento (NuminaMath); en dominios novedosos o esotericos la precision debe evaluarse con cuidado.
- Sesgos heredados: el modelo hereda los sesgos del modelo base SmolLM2-CoT-360M y de los datasets de entrenamiento.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no esta documentada en la model card, lo que supone un riesgo para planificar aplicaciones que requieran ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de un modelo base con su propia licencia conviene revisar las condiciones del modelo base antes de produccion.
- Sin benchmarks publicados: no hay metricas verificables de MMLU, GSM8K ni HumanEval en la informacion disponible, por lo que las afirmaciones de capacidad deben validarse empíricamente.
- Modelo de muy pequeno tamano: con 360M parametros, su capacidad de razonamiento profundo es limitada en comparacion con modelos de miles de millones de parametros, aunque este especializado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Libreria TRL: https://github.com/huggingface/trl
- Portafolio del autor (Convergent Intelligence LLC): https://huggingface.co/reaperdoesntknow
