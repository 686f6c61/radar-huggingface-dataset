# sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF

## Resumen

Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1, un ajuste fino de Qwen/Qwen3-0.6B orientado a preguntas y respuestas sobre derecho turco. Lo desarrolla el usuario sinanelms y se publica bajo licencia Apache 2.0. El modelo resuelve el problema de disponer de un asistente juridico en turco que pueda ejecutarse en hardware muy modesto, incluso en CPU, gracias a su tamano reducido y a la cuantizacion Q4_K_M.

El ajuste fino se realizo sobre el dataset sinanelms/hukukisorularV2, con 278.550 ejemplos de entrenamiento, lo que especializa al modelo en terminologia legal turca (hukuk). El resultado es un modelo de aproximadamente 751 millones de parametros (segun los pesos en safetensors del modelo base) que hereda la arquitectura transformer de Qwen3 y anade un comportamiento conversacional orientado a consultas juridicas.

La relevancia actual radica en su perfil de despliegue: el archivo GGUF Q4_K_M ocupa solo 0,48 GB (461,8 MiB) y alcanza velocidades de decodificacion en CPU de aproximadamente 78 tokens por segundo, lo que lo hace apto para entornos edge, aplicaciones de escritorio o asistentes juridicos locales sin GPU. Es, por tanto, una pieza de interes para quien necesite un modelo especializado de dominio en turco con requisitos de infraestructura minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa -c 4096) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existen pesos safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con aproximadamente 751 millones de parametros. Sobre el se aplico un ajuste fino supervisado utilizando el dataset sinanelms/hukukisorularV2, compuesto por 278.550 ejemplos de preguntas y respuestas juridicas en turco. La model card no detalla la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales, por lo que esos datos deben considerarse no disponibles.

La innovacion principal de esta publicacion no es arquitectonica sino de empaquetado: se ofrece una version cuantizada Q4_K_M en GGUF pensada para llama.cpp y Ollama, con verificacion de integridad mediante SHA256SUMS.txt. El ejemplo de despliegue con llama-server incluye el flag --reasoning-budget 0, lo que sugiere que el modelo base hereda el modo de razonamiento de Qwen3 y que este se desactiva en la inferencia juridica para priorizar respuestas directas. No se documentan tecnicas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en turco, orientada a preguntas y respuestas sobre materia juridica.
- Respuesta a consultas de derecho turco con terminologia especializada (hukuk).
- Capacidad de responder preguntas de tipo si/no en contexto legal (Yes/No accuracy reportada del 77,78%).
- Razonamiento de un solo turno o multiturno breve, segun el formato conversacional heredado de Qwen3.
- Soporte de despliegue local en CPU mediante llama.cpp y Ollama.
- Modo de razonamiento configurable (el flag --reasoning-budget 0 permite desactivarlo).
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documentan capacidades de vision, audio ni agentes multi-paso.
- Capacidades multilingues limitadas: el modelo esta ajustado y etiquetado unicamente para turco.

## Casos de uso

- Asistente juridico local para ciudadanos: el modelo puede responder consultas basicas sobre legislacion turca en un portatil sin GPU, gracias a su tamano de 0,48 GB y su velocidad de 78 t/s en CPU, lo que permite respuestas interactivas en tiempo real.
- Integracion en aplicaciones de escritorio o moviles: al ejecutarse con llama.cpp u Ollama, puede embeberse en herramientas de consulta legal offline, util en despachos con conectividad limitada o requisitos de privacidad estrictos.
- Primer nivel de triaje en portales de asistencia juridica: el modelo puede clasificar y responder preguntas frecuentes (preguntas de si/no con 77,78% de acierto) antes de derivar casos complejos a un profesional humano.
- Educacion y formacion juridica: sirve como apoyo para estudiantes de derecho turco que necesiten repasar conceptos, con la ventaja de que el contenido no sale del dispositivo local.
- Prototipado rapido de productos legales: investigadores y desarrolladores pueden validar pipelines de QA juridica en turco con un coste de infraestructura minimo antes de escalar a modelos mayores de la misma familia (Qwen3-1.7B o Qwen3-4B del mismo autor).
- Despliegue en entornos edge o dispositivos con recursos limitados: su huella de memoria (inferior a 1 GB en Q4_K_M) permite ejecutarlo en Raspberry Pi o mini-PC, algo inviable para modelos juridicos de mayor tamano.
- Generacion de borradores de respuestas legales estandarizadas: con un F1 de Law de 0,736, puede producir textos preliminares que un jurista revise, ahorrando tiempo en tareas repetitivas.

## Benchmarks y rendimiento

La model card proporciona los siguientes resultados para el archivo Q4_K_M:

| Metrica | Valor |
|---|---|
| Velocidad en CPU | 78,36 t/s |
| Token F1 | 0,238 |
| Law F1 | 0,736 |
| Exact Art F1 | 0,488 |
| Yes/No accuracy | 77,78% (14/18) |
| Repeticion / truncamiento | 14 / 8 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los valores de Token F1 bajos (0,238) frente al Law F1 alto (0,736) sugieren que el modelo acierta el concepto juridico pero no reproduce literalmente la formulacion esperada, un comportamiento habitual en tareas generativas de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en Q4_K_M el archivo ocupa 461,8 MiB, por lo que la RAM necesaria es inferior a 1 GB mas el contexto.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU consumer con mas de 1 GB de VRAM puede ejecutarlo, pero el modelo esta optimizado para CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en CPU de gama baja.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run hf.co/sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF:Q4_K_M) y cualquier runtime compatible con GGUF.
- Latencia y throughput: 78,36 t/s en CPU segun la model card; el contexto de ejemplo en el comando de despliegue es de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF (este) | 751 M | no disponible | QA juridica en turco | Apache 2.0 | GGUF en HF |
| sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1-GGUF | no disponible | no disponible | QA juridica en turco | no disponible | GGUF en HF |
| sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF | no disponible | no disponible | QA juridica en turco | no disponible | GGUF en HF |
| Qwen/Qwen3-0.6B (base) | 751 M | no disponible | Generacion general | Apache 2.0 | safetensors en HF |

Los modelos de 1.7B y 4B del mismo autor se citan en la model card como versiones superiores de la misma linea, pero no se dispone de sus especificaciones detalladas ni de sus resultados de benchmarks en la informacion proporcionada. No se han identificado otros modelos comparables de QA juridica en turco en la informacion disponible.

## Limitaciones y advertencias

- El Token F1 de 0,238 indica que el modelo no reproduce con exactitud la formulacion esperada en las respuestas, lo que puede traducirse en respuestas correctas en concepto pero imprecisas en redaccion.
- La tasa de repeticion/truncamiento (14/8) sugiere que en una parte de las generaciones el modelo puede repetir contenido o cortarse antes de completar la respuesta.
- Riesgo de alucinacion relevante en dominio juridico: un modelo de 0,6B puede inventar articulos, leyes o plazos. No debe usarse como fuente de verdad legal sin revision profesional.
- El modelo esta entrenado y etiquetado unicamente para turco; su rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no se documentan en la model card, pero al derivar de Qwen3 y de un dataset especifico de derecho turco puede reflejar sesgos del corpus legal y de la jurisdiccion turca.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del contenido juridico.
- Solo se publica la cuantizacion Q4_K_M; no hay variantes Q5, Q8 o F16 en el repositorio, lo que limita el ajuste fino de la relacion calidad/tamano.
- La longitud de contexto no se especifica en la model card; el ejemplo de despliegue usa 4096 tokens, por lo que no debe asumirse una ventana mayor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF
- Modelo base ajustado: https://huggingface.co/sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Version 1.7B: https://huggingface.co/sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1-GGUF
- Version 4B: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF
- Version Gemma4-E2B: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo Qwen3-0.6B original: https://huggingface.co/Qwen/Qwen3-0.6B
