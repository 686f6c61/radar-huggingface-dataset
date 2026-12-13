# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un modelo de lenguaje de 1.200 millones de parametros desarrollado por Reaperdoesntrun (Convergent Intelligence LLC, Research Division) a partir de liquid/LFM2.5-1.2B-Instruct. Se trata de un ajuste en dos etapas —destilacion de conocimiento seguida de SFT— sobre la arquitectura hibrida LFM2.5 (SSM + atencion), orientado especificamente a razonamiento STEM con cadenas de pensamiento y a inferencia logica formal. Su interes radica en que demuestra que un modelo de 1,2B puede adquirir patrones de razonamiento de un profesor MoE de 24B con solo 2B de parametros activos, manteniendo la eficiencia del sustrato LFM (239 tok/s en CPU AMD, menos de 1 GB de RAM).

El modelo se construye en dos fases: primero destila 2.802 muestras de chain-of-thought de cinco dominios STEM (algebra lineal, ecuaciones diferenciales, electromagnetismo, matematicas y mecanica clasica), y despues se ajusta con supervisado sobre aproximadamente 54.607 pares de instruccion-respuesta derivados del dataset LogicInference. Segun el autor, es la primera pipeline documentada de destilacion ponderada por prueba mas SFT sobre una arquitectura no transformer.

Es relevante ahora porque ocupa un nicho poco poblado: modelos sub-2B con capacidad de razonamiento estructurado y despliegue en edge (movil, IoT, NPU), donde las alternativas suelen ser modelos genericos sin entrenamiento especifico en derivaciones formales ni en inferencia logica proposicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 hibrida (SSM + atencion) |
| Parametros totales | 1.304.558.336 (1,2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | GGUF disponible en repo aparte; pesos originales en bf16/fp32; cuantizaciones concretas no detalladas |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

La arquitectura es LFM2.5, un modelo hibrido que combina capas de espacio de estados (SSM) con capas de atencion, heredada del modelo base liquid/LFM2.5-1.2B-Instruct. El profesor utilizado es liquid/LFM2-24B-A2B, un MoE hibrido de 24B con 2B de parametros activos por token. Al compartir familia arquitectonica, la divergencia KL entre profesor y alumno transfiere patrones de razonamiento de forma mas directa que entre arquitecturas distintas.

El entrenamiento consta de dos etapas. La primera es destilacion de conocimiento sobre 2.802 muestras CoT STEM de cinco dominios (algebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matematicas 576, mecanica clasica 343), con una funcion de perdida compuesta: cross-entropy ponderada por prueba al 55% (peso 2,5x a 1,5x sobre tokens de derivacion) y divergencia KL de destilacion al 45% con T=2,0 escalada por T². Se entrena 1 epoca, batch efectivo 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno, en bf16. La segunda etapa es SFT sobre KK04/LogicInference_OA (reproduccion del dataset LogicInference de Santiago Ontañon, Google Research), con 5.491 problemas de inferencia unicos expandidos a unos 54.607 pares instruccion-respuesta, 1 epoca, batch 8, learning rate 5e-6 (conservador para preservar el backbone) y gradient checkpointing activado.

La innovacion tecnica declarada es el uso de perdida ponderada por prueba (proof-weighted loss) que prioriza los tokens de derivacion sobre los de respuesta final, combinada con destilacion KL sobre una arquitectura SSM hibrida. El autor argumenta que los componentes SSM son especialmente adecuados para propagacion secuencial de estado, lo que alinea con cadenas de inferencia logica proposicional.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento explicitas en formato "Problem / Proof / Final Answer".
- Razonamiento matematico en algebra lineal, ecuaciones diferenciales y matematicas generales.
- Razonamiento fisico en electromagnetismo y mecanica clasica.
- Inferencia logica formal (logica proposicional, silogismos, deduccion a partir de premisas) en formato "Instruction / Response".
- Derivaciones paso a paso con estructura de prueba.
- Capacidad conversacional heredada del modelo base Instruct.
- Despliegue en edge: inferencia en CPU AMD a 239 tok/s y en NPU movil a 82 tok/s, con huella inferior a 1 GB de RAM.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning mas alla de la cadena de pensamiento interna.
- No se documenta vision, audio ni otras modalidades.
- No se documenta modo thinking explicito con etiquetas think.
- Multilingue: solo ingles declarado.

## Casos de uso

- Tutoria de matematicas en dispositivos: el modelo puede generar derivaciones paso a paso de sistemas de ecuaciones, integrales o EDOs directamente en un movil o tableta sin conexion, gracias a su huella inferior a 1 GB y a los 82 tok/s en NPU.
- Asistente de fisica embebido en laboratorios o instrumentacion IoT: resolucion de problemas de electromagnetismo y mecanica clasica con explicacion del razonamiento, util en entornos sin red.
- Verificacion de inferencias logicas en pipelines de datos: dado un conjunto de premisas, el modelo produce la conclusion formal, adecuado para validacion de reglas en sistemas expertos o motores de decision.
- Generacion de material didactico STEM: produccion automatica de problemas resueltos con prueba detallada para plataformas de e-learning, aprovechando el formato Proof estructurado.
- Preprocesado de razonamiento en cascada: uso como modelo pequeno de primera pasada que genera cadenas de pensamiento que un modelo mayor revisa o refina, reduciendo coste en pipelines de razonamiento en dos niveles.
- Prototipado rapido en investigacion sobre arquitecturas SSM: al ser un ajuste reproducible sobre LFM2.5 con pipeline documentada, sirve como banco de pruebas para estudiar transferencia de razonamiento entre arquitecturas hibridas.
- Inferencia en el borde para sistemas de recomendacion o clasificacion con justificacion: el modelo puede explicar la deduccion que lleva a una decision, util en entornos regulados que exigen trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de inferencia: 239 tok/s en CPU AMD, 82 tok/s en NPU movil y menos de 1 GB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6 GB (coincide con el tamano del repo); en fp32, unos 5,2 GB.
- En cuantizacion GGUF de 4 bits, la huella se reduce a menos de 1 GB de RAM, segun el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) con margen amplio; tambien A100/H100 para despliegues por lotes.
- Cabe holgadamente en GPU consumer e incluso en CPU y NPU movil.
- Opciones de despliegue: transformers (referencia), llama.cpp y Ollama mediante los GGUF publicados en reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF; vLLM y TGI no estan confirmados para la arquitectura LFM2.5 en la informacion disponible.
- Throughput declarado: 239 tok/s en CPU AMD y 82 tok/s en NPU movil. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 | Hibrida SSM + atencion | Apache 2.0 | Razonamiento STEM + logica |
| liquid/LFM2.5-1.2B-Instruct (base) | 1,2B | no disponible | Hibrida SSM + atencion | Apache 2.0 | Instrucciones generales |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Transformer denso | Apache 2.0 | Instrucciones generales, multilingue |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Transformer denso | Apache 2.0 | Instrucciones generales |

La comparativa de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada. El modelo destaca frente a ellos por su enfoque especifico en derivaciones STEM y logica formal, y por su eficiencia en CPU/NPU derivada de la arquitectura SSM; en cambio, pierde en longitud de contexto y cobertura de idiomas frente a Qwen2.5 y SmolLM2.

## Limitaciones y advertencias

- Contexto de entrenamiento muy corto (1024 tokens), lo que limita conversaciones multi-turno largas y documentos extensos.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Entrenado con un dataset pequeno y muy focalizado (2.802 muestras STEM + ~54.607 pares de logica), lo que puede provocar sobreajuste a esos formatos y degradacion en dominios fuera de STEM y logica.
- Riesgo de alucinacion en derivaciones matematicas y fisicas: el modelo puede producir pasos plausibles pero incorrectos, especialmente en problemas fuera de la distribucion de entrenamiento.
- No se documentan evaluaciones de sesgo; al derivar de un modelo base Instruct, puede heredar sesgos de este.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni frente a alternativas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la licencia del modelo base y de los datasets utilizados antes de produccion.
- El formato de prompt es estricto (Proof o Instruction/Response); usos fuera de esos formatos pueden degradar la calidad.
- Modelo de nicho con 0 likes y autoria individual: menor madurez y mantenimiento que alternativas de laboratorios consolidados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Profesor (24B MoE): https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset LogicInference (KK04): https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper LogicInference (Ontañon, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Dataset STEM CoT (0xZee): https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
