# Studio-Research-M1/Gemma-4-26B-A4B-it-QAT-oQ4e-FP16-MLX

## Resumen

Gemma-4-26B-A4B-it-QAT-oQ4e-FP16-MLX es una cuantización mixta de precisión del checkpoint oficial de Google `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, publicada por el usuario Studio-Research-M1. Se trata de una conversión al formato MLX (Apple Silicon) pensada específicamente para los GPU M1 y M2, que calculan FP16 de forma nativa y emulan BF16. El problema que resuelve es concreto: las builds MLX habituales de Gemma 4 se almacenan en BF16, y al convertirlas a FP16 en tiempo de carga se rompe la entrada de imagen en las variantes de 26B y 31B, porque el pooler de visión multiplica por √1152 y desborda el rango de FP16, con lo que el modelo solo emite el token de relleno.

La propuesta es cuantizar directamente en FP16 desde el checkpoint QAT de Google y mantener toda la ruta de visión en FP32. El resultado combina velocidad FP16 en el procesamiento de texto con imágenes funcionales. El modelo base es un MoE multimodal de 30 capas, 128 expertos con 8 activos por token, unos 4B de parámetros activos y 262 000 tokens de contexto; el total real de parámetros del repositorio es de 25 805 936 206.

Es relevante ahora porque demuestra que la cuantización QAT de Google es compatible con precisiones mixtas agresivas (4,79 bits medios por peso) sin sacrificar la modalidad visual, y porque ofrece métricas medidas en hardware de consumo (M1 Max) que permiten decidir entre esta build y la build uniforme de 4 bits de mlx-community según el caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), 30 capas, 128 expertos, 8 activos por token |
| Parametros totales | 25 805 936 206 |
| Parametros activos | Aproximadamente 4B |
| Longitud de contexto | 262 000 tokens (262k) |
| Tipos de cuantizacion | oQ4e de precision mixta: 4,79 bits medios por peso, con proteccion de 8 bits en 206 modulos sensibles; escalas, sesgos y tensores no cuantizados en FP16 (983 tensores); ruta de vision en FP32 |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, 4 shards, 17,45 GB; libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal de Google con 30 capas, 128 expertos y 8 expertos activos por token, lo que da unos 4B de parametros activos sobre un total de 25,8B. La modalidad de vision se procesa mediante un pooler que aplica un factor de escala de √1152, punto critico que motiva esta build: en FP16 ese producto desborda y la salida colapsa al token de relleno. Por eso la conversion mantiene toda la cadena de vision, incluidas las proyecciones, en FP32.

Los pesos de origen proceden del checkpoint QAT (quantization-aware training) de Google, entrenado explicitamente para sobrevivir a la cuantizacion de 4 bits. Sobre esa base, oQ4e anade proteccion de 8 bits en 206 modulos considerados sensibles, elevando la media a 4,79 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la cuantizacion directa en FP16 desde el checkpoint QAT, en lugar de convertir una build BF16 en tiempo de carga, lo que preserva la funcionalidad de imagen.

## Capacidades

- Generacion de texto conversacional e instrucciones (variante instruct).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento multimodal sobre entradas visuales, con la ruta de vision operativa en FP16 gracias al mantenimiento de FP32 en esa cadena.
- Capacidades multilingues limitadas a ingles y frances segun la model card.
- Soporte de contexto largo de hasta 262 000 tokens.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Procesamiento de documentos largos en Mac: con 262k tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos en un M1 o M2, sin necesidad de GPU dedicada.
- Analisis de imagenes en local: la build mantiene la vision funcional en FP16, por lo que sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un portatil Apple Silicon.
- Asistentes conversacionales privados: al ejecutarse en MLX sobre hardware de consumo, permite desplegar un chatbot sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido de aplicaciones multimodales: investigadores que desarrollan sobre Apple Silicon pueden validar pipelines image-text-to-text con un modelo de 26B sin infraestructura de GPU.
- Evaluacion de cuantizacion QAT: util como referencia para estudiar como afecta la precision mixta (4,79 bits) al rendimiento en texto y vision frente a builds uniformes de 4 bits.
- Generacion asistida en flujos de trabajo con prompts largos: la mejora de lectura de prompt (+32,8 % frente a la build de mlx-community) reduce la latencia en escenarios donde se reinyecta mucho contexto en cada turno.
- Traduccion y redaccion ingles-frances: el modelo declara soporte para ambos idiomas, lo que cubre tareas de traduccion y generacion en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente aporta metricas de inferencia medidas en un Apple M1 Max con oMLX:

| Metrica | oQ4e FP16 (esta build) | mlx-community 4-bit (BF16) |
|---|---|---|
| Lectura de prompt (8k tokens) | 677 tok/s | 510 tok/s |
| Primer token (8k tokens) | 12,1 s | 16,0 s |
| Generacion | 56 tok/s | 62 tok/s |
| Tamano en disco | 17,4 GB | 15 GB |
| Pico de memoria Metal (prompt 8k) | 19,2 GB | 17,4 GB |
| Comprobaciones de imagen | Pasan | Fallan (emite relleno al convertir a FP16) |

## Requisitos de hardware

- VRAM equivalente (memoria unificada en Apple Silicon): pico medido de 19,2 GB con prompt de 8k tokens en M1 Max.
- RAM recomendada: 32 GB justo (no probado), 48 GB correcto (no probado), 64 GB comodo segun la guia del autor.
- GPU objetivo: Apple M1 y M2 (calculan FP16 de forma nativa); probado en M1 Max.
- No esta pensado para GPU NVIDIA ni consumer de PC; el formato es MLX y la build esta orientada a Apple Silicon.
- Opciones de despliegue: oMLX (con la opcion de activaciones FP16 desactivada, ya que los pesos ya son FP16) y el ecosistema MLX.
- Latencia y throughput medidos: 677 tok/s de lectura de prompt y 56 tok/s de generacion en M1 Max con prompt de 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Vision | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Esta build (oQ4e FP16 MLX) | 25,8B totales, ~4B activos | 262k | 4,79 bits medios, 17,4 GB | Si (FP32 en cadena de vision) | Apache 2.0 | Apple M1/M2 |
| mlx-community 4-bit (BF16) | 25,8B totales, ~4B activos | 262k | 4 bits uniforme, 15 GB | Si en BF16, falla al convertir a FP16 | Apache 2.0 | Apple Silicon |
| Checkpoint QAT original de Google | 25,8B totales, ~4B activos | 262k | QAT 4 bits sin cuantizar | Si | Apache 2.0 | Multiples (formato original) |

La diferencia practica frente a la build de mlx-community es un 32,8 % mas de velocidad de lectura de prompt y vision funcional en FP16, a cambio de un 9 % menos de velocidad de generacion y 2,4 GB adicionales en disco.

## Limitaciones y advertencias

- Idiomas limitados a ingles y frances; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fiabilidad en la informacion disponible.
- No se han publicado sesgos conocidos en la informacion proporcionada.
- La build esta atada a Apple Silicon y al runtime MLX; no es portable a CUDA ni a llama.cpp sin conversion adicional.
- El autor advierte de no activar la opcion de activaciones FP16 de oMLX, ya que los pesos ya estan en FP16 y activarla puede degradar el comportamiento.
- La conversion a FP16 de builds BF16 rompe la vision; esta build evita el problema, pero cualquier reconversion posterior debe respetar el mantenimiento de FP32 en la cadena de vision.
- El rendimiento de generacion es inferior al de la build uniforme de 4 bits (56 frente a 62 tok/s), por lo que para chats cortos puede no ser la opcion optima.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base de Google.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Studio-Research-M1/Gemma-4-26B-A4B-it-QAT-oQ4e-FP16-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized/tree/f1e06dc520982d9b9edd76859fdb7ab209449949
- Coleccion del autor: https://huggingface.co/collections/Studio-Research-M1/gemma-4-26b-a4b-qat-oq-mlx-apple-silicon-6b1745fa3a47aa206fda0aa5
