# Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ

## Resumen

Inkling-2-Mini 8Q RCO-GPTQ es una cuantización de 8 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r. El objetivo declarado es hacer viable en una única GPU de consumo de 24 GB un contexto de 524.288 tokens, algo que la conversión estándar a 8 bits (27,8 GB) no permite. Para ello, el archivo conserva los expertos en el formato de coma flotante de 4 bits (NVFP4) original del proveedor, copiados bit a bit, y cuantiza a 8 bits (Q8_0) las matrices de atención, ajustadas con GPTQ, además del resto de tensores.

El modelo base es un mixto de expertos con arquitectura de transformer en bucle (looped transformer): 24 capas, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. Emplea 128 expertos por capa con 8 activos por token. Veinte capas usan una ventana de 1.024 tokens y cuatro ven el contexto completo. El archivo resultante pesa 18,26 GB e incluye la cabeza de borrador (draft head) del propio modelo para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización híbrida que preserva el formato nativo de los expertos para ahorrar memoria; por otro, el archivo no es compatible con llama.cpp estándar, sino que requiere LexiEngine, un motor de inferencia en Rust sobre Vulkan desarrollado por el mismo autor. Los datos de rendimiento y precisión proceden de mediciones del propio autor sobre una Radeon RX 7900 XTX, no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) sobre transformer en bucle (looped transformer); 24 capas con las 12 centrales repetidas 3 veces (48 aplicaciones por token) |
| Parametros totales | 26.388.288.144 (26,39 mil millones) |
| Parametros activos | 8 expertos de 128 por capa (el numero total de parametros activos no se detalla en la informacion disponible) |
| Longitud de contexto | 524.288 tokens (contexto completo en 24 GB); ventana de 1.024 tokens en 20 capas y contexto completo en 4 capas |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits, copiados del checkpoint original); matrices de atencion en Q8_0 ajustadas con GPTQ; resto en Q8_0; cache de 4 bits o sin redondear |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Inkling-2-Mini-8Q-RCO-GPTQ.gguf, 18.263.767.520 bytes); requiere LexiEngine, no compatible con llama.cpp estandar |

## Arquitectura y entrenamiento

El modelo base es una mixtura de expertos con estructura de transformer en bucle: de sus 24 capas, las 12 intermedias se reutilizan tres veces con pesos compartidos, lo que eleva a 48 las aplicaciones de capa por token y obliga al runtime a mantener 48 cachés. Cada capa dispone de 128 expertos y activa 8 por token. La atención se reparte entre 20 capas con ventana local de 1.024 tokens y 4 capas con acceso al contexto completo, un diseño que reduce el coste de atención a longitudes muy grandes. El proveedor entrega los expertos ya en formato de coma flotante de 4 bits (NVFP4).

El proceso de cuantización descrito en la model card se ejecutó con Quant Forge de LexiPanel sobre el modelo en precisión completa: calibración con 16 ventanas de 512 tokens registrando las entradas de cada matriz de atención, ajuste GPTQ de las 176 matrices de atención y conservación bit a bit de los expertos originales. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación destacable del archivo es doble: la preservación del formato NVFP4 de los expertos para evitar una recuantización que inflaría el tamaño, y la inclusión de la cabeza de borrador del propio modelo (54 tensores, 0,64 GB) empaquetada en el mismo archivo para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado de text-generation.
- Razonamiento de múltiples pasos sobre contextos muy largos: recuperación verificada de 10 de 10 hechos plantados a lo largo de 523.264 tokens.
- Procesamiento de documentos extensos gracias al contexto de 524.288 tokens, con atención completa solo en 4 de las 24 capas.
- Decodificación especulativa mediante la cabeza de borrador incluida en el archivo, que acelera la generación sin alterar la salida (256 de 256 tokens idénticos a decodificación greedy en la prueba de 16k; 128 de 128 en la de 524k).
- Ejecución local en GPU de consumo de 24 GB con todo el modelo y las cachés en VRAM.
- Compatibilidad con endpoints (tag endpoints_compatible), orientada a servir el modelo mediante API.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 524.288 tokens de contexto, el modelo puede recibir un árbol de código completo o un corpus de documentación y responder preguntas que cruzan archivos, sin troceado ni recuperación externa. La prueba de recuperación a lo largo de todo el contexto respalda este uso.
- Resumen y extracción de contratos o expedientes largos: documentos legales de cientos de miles de tokens caben en una sola pasada, y la ventana local de 1.024 tokens de la mayoría de capas mantiene bajo el coste de atención.
- Asistente local de escritorio con privacidad: al ejecutarse íntegramente en una RX 7900 XTX con Vulkan, los datos no salen del equipo, lo que encaja en flujos con información sensible.
- Servicio de chat de contexto largo en una sola GPU: el rendimiento medido de 40,1 tok/s en generación con 523.264 tokens de prompt permite atender conversaciones multi-turno sobre documentos muy grandes en hardware de gama alta de consumo.
- Prototipado e investigación sobre arquitecturas MoE en bucle: el archivo sirve para estudiar el comportamiento de transformers en bucle con pesos compartidos y cachés de 48 ranuras en un entorno de una sola tarjeta.
- Evaluación de cuantización híbrida NVFP4 + Q8_0: los datos de divergencia KL y coincidencia de token superior permiten comparar estrategias de cuantización sobre el mismo modelo base.
- Generación por lotes con decodificación especulativa: en prompts de 16.384 tokens la cabeza de borrador alcanzó 105,7 tok/s frente a 64,9 tok/s en modo plano (1,9 veces más), útil para tareas de generación masiva de texto corto y medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos facilitados por el autor son mediciones de velocidad y de divergencia de cuantización sobre una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux y Vulkan, con decodificación greedy y ejecuciones únicas del 22 de noviembre de 2026.

| Longitud de prompt | Velocidad de prompt | Generacion plana | Generacion con draft head |
|---:|---:|---:|---:|
| 4.096 | 2.417 tok/s | 66,3 tok/s | no medida |
| 16.384 | 2.300 tok/s | 64,9 tok/s | 105,7 tok/s (5,7 tokens por paso) |
| 523.264 | 787,6 tok/s (11 min 4 s) | 40,1 tok/s | 39,6 tok/s frente a 37,0 plana (3,0 tokens por paso) |

| Archivo | Caches sin redondear: KL / mismo token superior | Caches de 4 bits: KL / mismo token superior |
|---|---|---|
| Este archivo (ajustado con GPTQ) | 0,00141 / 99,02% | 0,00549 / 97,56% |
| Redondeo simple | 0,00175 / 99,22% | 0,00499 / 97,56% |

La prueba de aceptación de la herramienta de cuantización sobre una ventana reservada arrojó KL 0,00214 frente a un límite de 0,02, y coincidencia de token superior del 99,02% frente a un mínimo del 95%. Con cachés de 4 bits, el error del archivo ajustado y el del redondeo simple quedan dentro del ruido y el redondeo simple es marginalmente mejor; el autor atribuye mayor error a la caché de 4 bits (aproximadamente 0,005) que al archivo de pesos (aproximadamente 0,002 con cachés de 8 bits).

## Requisitos de hardware

- VRAM estimada: 17,62 GB de pesos, 5,02 GB de cachés para 524.288 posiciones con 48 ranuras y 0,58 GB de scratch; total aproximado de 23,2 GB, que cabe en una tarjeta de 24 GB.
- GPU recomendadas: Radeon RX 7900 XTX (24 GB) es la plataforma medida; no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24 GB de VRAM; no se garantiza en modelos de 16 GB o menos con contexto completo.
- Opciones de despliegue: exclusivamente LexiEngine (Vulkan) con la imagen de LexiSuite versión 4431349 o posterior; la imagen 3a376f8 o superior es necesaria para leer la cabeza de borrador del archivo. No es un archivo de llama.cpp estándar, por lo que no funciona con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput medidos: 2.417 tok/s de procesamiento de prompt a 4.096 tokens y 787,6 tok/s a 523.264 tokens (11 min 4 s); generación de 66,3 tok/s a 4.096 tokens, 64,9 tok/s a 16.384 y 40,1 tok/s a 523.264. La imagen anterior b753bf3 carga el archivo pero no lee la cabeza de borrador (53 tok/s en prompt corto).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato y despliegue | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GPTQ (este archivo) | 26,39 mil millones | 524.288 | Apache-2.0 | GGUF para LexiEngine (Vulkan) | Expertos en NVFP4, atencion Q8_0 con GPTQ, draft head incluida |
| thinkingmachines/Inkling-2-Mini (base) | 26,39 mil millones | 524.288 | Apache-2.0 | Pesos del proveedor, precision completa | Referencia de calidad; no cabe en 24 GB con contexto completo |
| Conversion estandar a 8 bits de Inkling-2-Mini | 26,39 mil millones | 524.288 | Apache-2.0 (derivada) | GGUF de 27,8 GB | No cabe en una tarjeta de 24 GB |

No se dispone en la información proporcionada de comparaciones con modelos de otros proveedores de tamaño o tarea equivalente; ese dato figura como no disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- El archivo no es compatible con llama.cpp estándar ni con los motores de inferencia habituales: requiere LexiEngine y la imagen de LexiSuite en la versión indicada, lo que limita la portabilidad y ata el despliegue a una herramienta de un único autor.
- El rendimiento medido corresponde a una sola GPU (RX 7900 XTX) y a ejecuciones únicas con decodificación greedy; no hay evaluación independiente ni réplicas.
- Con cachés de 4 bits, necesarias para el contexto de 524.288 tokens en 24 GB, la divergencia KL (aproximadamente 0,005) es mayor que con cachés de 8 bits (aproximadamente 0,002); el ajuste GPTQ no aporta ventaja apreciable en ese régimen.
- La cabeza de borrador pierde eficacia a gran profundidad de contexto: a 523.264 tokens la ganancia es de 39,6 frente a 37,0 tok/s, y en algunas ejecuciones puede no superar a la decodificación plana.
- Riesgo de alucinación inherente a los modelos de lenguaje; la prueba de recuperación de 10 de 10 hechos no equivale a una evaluación de fidelidad general.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del archivo cuantizado en producción; conviene validar la precisión en el dominio concreto antes de desplegarlo.
- El repositorio ocupa 25,0 GB y el archivo GGUF 18,26 GB; verificar el SHA-256 publicado antes de usarlo.

## Enlaces

- Repositorio del archivo: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite (motor y herramientas): https://huggingface.co/Wa1k3r/LexiSuite
