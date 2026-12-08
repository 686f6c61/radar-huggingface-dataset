# VishyRK/my-qwen-model

## Resumen

my-qwen-model es un ajuste fino QLoRA de Qwen2.5-7B-Instruct, desarrollado por el usuario VishyRK bajo el nombre BharatFinanceEdu, orientado a la alfabetizacion financiera de inversores minoristas en la India. El modelo se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M y esta disenado para ofrecer explicaciones educativas sobre productos financieros, asi como rechazos controlados (guardrails) ante peticiones de recomendaciones de acciones o precios objetivo.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros totales (aproximadamente 7,6 mil millones), y hereda las capacidades conversacionales del modelo base. Su proposito es acotado: actuar como asistente educativo en ingles, hindi y marathi, con un enfasis explicito en no emitir asesoramiento financiero regulado.

Es relevante por su enfoque de nicho: combina un modelo base ampliamente conocido con un ajuste QLoRA ligero y un conjunto de guardrails orientados al cumplimiento normativo indio (SEBI), empaquetado en GGUF para despliegue en hardware modesto. No obstante, la informacion publica disponible es muy limitada (sin licencia declarada, sin idiomas en metadatos, 49 descargas), lo que condiciona su evaluacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles, hindi y marathi (segun model card; metadatos sin idiomas declarados) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA sobre Qwen2.5-7B-Instruct, un transformer denso con atencion por query/key/value y decodificacion autorregresiva. QLoRA implica cuantizar el modelo base a 4 bits durante el entrenamiento y entrenar adaptadores de bajo rango (LoRA) sobre las capas, lo que reduce los requisitos de memoria del ajuste. Posteriormente, los pesos resultantes se han convertido a GGUF con cuantizacion Q4_K_M para inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La model card unicamente indica el proposito (alfabetizacion financiera para inversores minoristas indios) y la presencia de guardrails para evitar recomendaciones de inversion. El repositorio ocupa 4,7 GB, coherente con un unico archivo GGUF Q4_K_M de un modelo de 7,6 mil millones de parametros.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y marathi.
- Explicaciones educativas sobre conceptos financieros (productos de inversion, riesgo, planificacion).
- Guardrails: rechazo de peticiones de recomendaciones de acciones o precios objetivo.
- Razonamiento basico y respuesta multi-turno heredados del modelo base.
- Soporte de tool calling / function calling: no confirmado en la model card (el modelo base Qwen2.5 lo soporta, pero el ajuste puede degradarlo).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Educacion financiera para inversores principiantes: el modelo explica conceptos como diversificacion, interes compuesto o tipos de fondos en ingles, hindi y marathi, adecuado para audiencias multilingues en la India.
- Asistente de preguntas frecuentes en portales financieros: responde dudas educativas y deriva consultas de recomendacion a un rechazo controlado, lo que encaja con flujos de atencion al cliente con requisitos de cumplimiento.
- Generacion de material didactico: redaccion de articulos y guiones educativos sobre finanzas personales en los tres idiomas soportados.
- Chatbot de onboarding para aplicaciones de inversion: explica el funcionamiento de productos antes del registro, con guardrails que evitan asesoramiento regulado.
- Soporte en centros de formacion financiera: asistente interno para resolver dudas de alumnos con contexto conversacional multi-turno.
- Prototipado rapido en local: al distribuirse en GGUF Q4_K_M, permite desplegar un asistente financiero educativo en una estacion de trabajo sin GPU dedicada de gama alta.
- Filtrado y rechazo de consultas sensibles: el comportamiento de guardrail puede reutilizarse como capa de moderacion en pipelines de consultas financieras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con Q4_K_M (el archivo GGUF ocupa 4,7 GB), mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070); en A100/H100 el modelo queda infrautilizado pero funciona con alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; tambien puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI requieren conversion a safetensors y no estan confirmados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| my-qwen-model (VishyRK) | 7,6 B | no disponible | no disponible | GGUF Q4_K_M | Ajuste QLoRA educativo financiero en ingles, hindi y marathi |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (modelo base) | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo base sin ajuste; capacidades generales y tool calling |
| Mistral-7B-Instruct | 7,2 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa generalista en el mismo rango de tamano |
| Llama 3.1 8B Instruct | 8,0 B | 131.072 tokens | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto y ecosistema, con restricciones de licencia |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; ademas, la licencia del modelo base Qwen2.5 (Apache 2.0) no cubre automaticamente los pesos derivados si el autor no la explicita.
- No es asesoramiento financiero: el propio autor advierte que es una herramienta educativa y no un servicio registrado ante SEBI.
- Riesgo de alucinacion en contenido financiero: las explicaciones pueden contener errores en cifras, normativas o productos; requiere validacion humana.
- Idiomas: solo se declaran ingles, hindi y marathi; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste; puede diferir del modelo base.
- Guardrails no garantizados: el rechazo de recomendaciones puede eludirse con prompts adversarios; no debe usarse como unico mecanismo de cumplimiento.
- Datos de evaluacion inexistentes: sin benchmarks ni evaluaciones publicas, el rendimiento real es desconocido.
- Baja adopcion: 49 descargas y 1 like, sin senales de mantenimiento o soporte de la comunidad.
- Formato unico GGUF Q4_K_M: no hay safetensors ni otras cuantizaciones, lo que limita el reentrenamiento o el ajuste posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VishyRK/my-qwen-model
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Documentacion de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
