# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la distribucion cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, desarrollado por Reaperdoesntrun para la division de investigacion de Convergent Intelligence LLC. Se trata de un modelo de lenguaje de 1.700 millones de parametros (2.031.739.904 en safetensors) construido sobre Qwen/Qwen3-1.7B mediante un proceso de destilacion de conocimiento desde el modelo profesor Qwen3-30B-A3B-Instruct-2507, seguido de un ajuste supervisado en dominio legal.

El modelo resuelve un problema concreto: llevar capacidades de razonamiento estructurado (derivaciones matematicas, fisica, ecuaciones diferenciales) y seguimiento de instrucciones de dominio legal a un formato que cabe en un telefono o en hardware de borde. El resultado es un modelo compacto con licencia Apache 2.0, orientado a despliegue local con llama.cpp, Ollama, LM Studio y runtimes compatibles.

La relevancia actual reside en su estrategia de entrenamiento en dos etapas: una destilacion con perdida de entropia cruzada ponderada por prueba (proof-weighted cross-entropy con decaimiento 2.5x a 1.5x sobre tokens de derivacion) y divergencia KL a temperatura 2.0, seguida de un SFT sobre Alignment-Lab-AI/Lawyer-Instruct. El repositorio GGUF acumula 8.980 descargas y ofrece cuatro niveles de cuantizacion entre 1,2 GB y 3,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (aproximadamente 1,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-1.7B. El entrenamiento se estructura en dos etapas. La primera es una destilacion de conocimiento informada por DISC (Discrepancy Calculus) desde Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought STEM procedentes de 12 datasets del usuario 0xZee. La perdida combina entropia cruzada ponderada por prueba, con un factor de 2,5x que decae a 1,5x sobre los tokens de derivacion, y divergencia KL a temperatura 2.0. El objetivo explicito es primar el razonamiento multi-paso frente al emparejamiento de patrones de respuesta final.

La segunda etapa es un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct, que anade capacidad de seguimiento de instrucciones y conocimiento de dominio legal sobre la base de razonamiento STEM. La model card afirma que las fronteras estructurales detectadas por el operador de discrepancia Df(x) y la descomposicion BV durante el entrenamiento quedan codificadas en los pesos y se preservan a traves de la cuantizacion. El modelo responde a dos formatos de prompt diferenciados: uno de derivacion STEM ("Solve the following problem carefully and show a rigorous derivation") y otro de instrucciones ("### Instruction: ... ### Response:").

## Capacidades

- Generacion de texto y razonamiento multi-paso con derivaciones estructuradas.
- Razonamiento matematico: aritmetica, demostraciones y ecuaciones diferenciales.
- Razonamiento en fisica e ingenieria, con enfasis declarado en fisica.
- Razonamiento legal y seguimiento de instrucciones en dominio juridico (SFT sobre Lawyer-Instruct).
- Chain-of-thought explicito orientado a derivaciones, no solo a respuestas finales.
- Seguimiento de instrucciones mediante el formato Instruction/Response.
- Capacidad de operar con temperatura 0.0 para salidas deterministas en tareas de derivacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni vision o audio.
- Multilingue: solo ingles declarado.

## Casos de uso

- Tutorizacion STEM local: el modelo puede generar derivaciones paso a paso de problemas de fisica y ecuaciones diferenciales en un telefono o portatil sin conexion, gracias a su cuantizacion Q4_K_M de 1,2 GB y su entrenamiento especifico en chain-of-thought STEM.
- Asistencia en calculo simbolico y verificacion de pasos intermedios: util como generador de borradores de demostraciones que un humano o un verificador formal revisa despues, dado su enfasis en tokens de derivacion.
- Primer nivel de triaje legal: con el formato Instruction/Response puede responder consultas sobre doctrinas juridicas (por ejemplo, promissory estoppel o res judicata) como apoyo a la documentacion, nunca como sustituto de asesoramiento legal.
- Despliegue en dispositivos de borde: integrable en aplicaciones moviles o embebidas mediante llama.cpp u Ollama, con latencia baja por el tamano reducido del modelo y su cuantizacion Q4_K_M.
- Generacion de material educativo de fisica e ingenieria: produccion de explicaciones razonadas para plataformas de aprendizaje offline o con requisitos de privacidad.
- Prototipado rapido de pipelines de razonamiento: al ejecutarse en LM Studio o llama.cpp con n_ctx configurable, sirve para validar prompts y flujos de derivacion antes de escalar a modelos mayores.
- Analisis de textos legales con instrucciones estructuradas: resumen y explicacion de conceptos juridicos en ingles con el formato SFT, adecuado para entornos de documentacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con Q4_K_M, 1,4 GB con Q5_K_M, 2,1 GB con Q8_0 y 3,8 GB con F16, segun los tamanos de fichero de la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre para las cuantizaciones bajas; modelos como RTX 3060, RTX 4060 o superiores son suficientes. Para F16, se recomienda al menos 4 GB.
- Cabe en GPU consumer: si, en todas las cuantizaciones; Q4_K_M esta pensado explicitamente para movil y borde.
- Opciones de despliegue: llama.cpp (CLI y Python via llama-cpp-python), Ollama, LM Studio y runtimes compatibles con GGUF. El modelo esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los ejemplos de la model card usan n_ctx=1024, lo que sugiere contextos de trabajo modestos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | 1,7B | No disponible | Destilacion STEM + SFT legal | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | Modelo generalista base | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales (MoE) | No disponible en esta ficha | Instruct generalista de mayor capacidad | No disponible en esta ficha | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible porque el autor no publica benchmarks. Frente a su base Qwen3-1.7B, este modelo anade especializacion STEM y legal mediante destilacion y SFT; frente al profesor de 30B, ofrece un tamano 17 veces menor a costa de capacidad general.

## Limitaciones y advertencias

- Modelo de 1,7B: puede producir derivaciones fluidas pero incorrectas; la model card advierte explicitamente de este riesgo.
- No sustituye la verificacion formal de pruebas, el asesoramiento legal profesional ni el analisis de ingenieria profesional; todos los resultados deben verificarse de forma independiente.
- Rendimiento mas debil en dominios poco representados, como biologia molecular y fisiologia.
- Solo soporta ingles; no se declara capacidad multilingue.
- Riesgo de alucinacion en razonamiento multi-paso y en citas de doctrinas legales.
- No se documentan sesgos especificos, pero el entrenamiento sobre datasets limitados (6.122 muestras STEM y Lawyer-Instruct) puede introducir sesgos de dominio.
- Contexto de trabajo modesto en los ejemplos (n_ctx=1024); no se especifica la ventana maxima real del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de validar las salidas en aplicaciones reguladas (legal, ingenieria, salud).
- El repositorio no registra likes y el autor no publica evaluaciones independientes; la calidad debe validarse en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base (safetensors): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo Qwen3-1.7B original: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset de destilacion (referencia): https://huggingface.co/0xZee
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Modelo relacionado Qwen3-1.7B-Distilled-30B-A3B: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
