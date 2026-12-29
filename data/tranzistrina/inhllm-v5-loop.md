# tranzistrina/inhLLm-V5-loop

## Resumen

inhLLm-V5-loop es un checkpoint experimental de generación de texto desarrollado por el usuario tranzistrina (también conocido como кооху / koohhu), orientado principalmente al ruso. Deriva de inhLLm-V4, un checkpoint recuperado de preentrenamiento (paso 110.200), y se publica como un ejercicio de investigación sobre arquitecturas con bloques reutilizados y cuantización, no como un asistente general.

El modelo emplea una arquitectura tipo transformer con pesos compartidos: 15 bloques físicos reutilizados en bucle para producir 26 capas efectivas, con 100.687.104 parámetros únicos. La exportación a GGUF expande esos bloques a 169.910.016 parámetros almacenados para encajar en el formato de inferencia estilo Llama, sin añadir parámetros entrenados independientemente. Usa RMSNorm, SwiGLU, RoPE con base 100.000 y un vocabulario BPE a nivel de byte de 8.192 tokens.

Su relevancia es acotada y de carácter metodológico: muestra el efecto de compartir bloques en un modelo pequeño, el impacto de la cuantización en la fidelidad de generación y el resultado de un ajuste supervisado intensivo en identidad sobre un modelo con capacidad general muy limitada. El propio autor advierte de que no debe usarse para fines fácticos, matemáticos ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques reutilizados en bucle (15 bloques físicos, 26 capas efectivas), RMSNorm, SwiGLU, RoPE base 100.000 |
| Parametros totales | 100.687.104 únicos; 169.910.016 almacenados en GGUF tras expandir los bloques reutilizados |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 16.384 tokens en entrenamiento; los valores por defecto de Ollama usan 4.096 |
| Tipos de cuantizacion | F32, Q8_0, Q4_K_M (estos tres publicados en GGUF) |
| Idiomas soportados | Ruso e inglés según la model card (el campo de metadatos del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | GGUF (librería gguf; compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 100.687.104 parámetros únicos con ancho oculto de 768, 12 cabezas de atención y 4 cabezas KV, FFN de 2.048 dimensiones, RMSNorm, SwiGLU y RoPE con base 100.000, con un vocabulario de 8.192 tokens en BPE a nivel de byte. La peculiaridad estructural es el bucle de bloques: 15 bloques físicos se reutilizan para obtener 26 capas efectivas. El GGUF expande esa reutilización a 169.910.016 parámetros almacenados por compatibilidad con el diseño de inferencia estilo Llama, sin parámetros entrenados adicionales.

Parte de inhLLm-V4 (Loop100, checkpoint recuperado de preentrenamiento en el paso 110.200). Los metadatos de recuperación indican aproximadamente 3.611B de tokens procesados en preentrenamiento, unas 35,86 tokens por parámetro único; los corpus de entrenamiento originales no se distribuyen en esta release. Sobre esa base se aplicaron 512 actualizaciones supervisadas previas y después 300 actualizaciones mixtas de identidad y respuesta corta entrenadas en un Apple M5 con PyTorch MPS, cómputo FP16 y parámetros maestros FP32.

El ajuste supervisado empleó el split de entrenamiento del conjunto creado por el proyecto `inhLLm-V5-loop-identity-6000` (5.400 de entrenamiento, 300 de validación, 300 de prueba), reproducción concisa de instrucciones generales de Russian Easy Instructions, y ejemplos sintéticos breves de hechos, discriminación de roles y aritmética. Las familias de identidad de validación y prueba se reservaron. En total: 812 actualizaciones SFT y 2.307.622 tokens de entrada procesados (1.754.199 tokens de respuesta supervisada). Tiempo activo por paso SFT en ejecuciones registradas en Mac: aproximadamente 27,7 minutos. Entrada total preentrenamiento más SFT: unos 3,613B de tokens. El autor estima entre 130 y 150 horas de GPU equivalente en una RTX 3050 a 6,7-7,7k tokens/s, sin ser una medición directa.

## Capacidades

- Generación de texto conversacional breve en ruso e inglés, con marcadores de rol entrenados para turnos de usuario y asistente.
- Respuestas cortas de identidad sobre el nombre del modelo y su creador (capacidad reforzada explícitamente mediante SFT).
- Aritmética elemental muy limitada (1 acierto exacto de 20 en evaluación retenida).
- No se ha documentado soporte de tool calling, function calling ni uso como agente.
- No se han documentado capacidades de visión, audio ni modo de razonamiento extendido.
- Compatible con el ecosistema llama.cpp y Ollama mediante GGUF; no se indica soporte de decodificación especulativa ni de atención lineal.

## Casos de uso

- Investigación sobre arquitecturas compactas: sirve para estudiar cómo afecta el bucle de bloques (15 bloques físicos, 26 capas efectivas) a la calidad de generación frente a un transformer estándar del mismo tamaño de parámetros únicos.
- Estudio de fidelidad de cuantización: los tres GGUF publicados (F32, Q8_0, Q4_K_M) permiten medir la degradación en coincidencia exacta de generación sobre 35 prompts fijos (34/35, 30/35 y 20/35 respectivamente), un experimento reproducible con llama.cpp.
- Pruebas de despliegue local en hardware muy modesto: el Q4_K_M pesa 98,94 MiB y el Q8_0 172,74 MiB, por lo que cabe en GPUs de consumo y en portátiles, útil para validar pipelines de Ollama y llama.cpp en entornos sin GPU dedicada.
- Evaluación de "olvido catastrófico" y sobreajuste: el contraste entre una precisión del 80% en consultas de identidad (48/60) y un 0/14 en preguntas generales verificadas manualmente lo convierte en un caso de estudio sobre especialización excesiva de un SFT pequeño.
- Demostraciones técnicas de integración con Ollama: el repositorio incluye `Modelfile`, `template` y `params`, lo que permite ilustrar la importación local de un GGUF sin cuenta de Hugging Face.
- Benchmarking de pipelines de cuantización: comparar conversiones F32 a Q8_0 y Q4_K_M con llama.cpp y verificar integridad mediante `SHA256SUMS` en un flujo de trabajo de publicación reproducible.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí evaluaciones internas del checkpoint original en PyTorch:

| Evaluación (checkpoint PyTorch original) | Resultado |
|---|---:|
| Consultas de identidad retenidas (marcadores esperados de nombre y creador, sensibles al rol) | 48/60 (80%) |
| Solo nombre del modelo | 20/20 |
| Solo creador | 13/20 |
| Nombre del modelo y creador | 15/20 |
| Entropía cruzada con teacher forcing en 300 ejemplos de identidad | 2,046 |
| Preguntas generales ordinarias, verificadas manualmente | 0/14 |
| Preguntas ordinarias con menciones no deseadas de identidad | 3/14 |
| Aritmética retenida, respuesta exacta | 1/20 |

| Variante GGUF | Tamano | Coincidencia con la generación PyTorch original (35 prompts fijos) |
|---|---:|---:|
| F32 | 648,61 MiB (680.119.264 bytes) | 34/35 |
| Q8_0 | 172,74 MiB (181.128.192 bytes) | 30/35 |
| Q4_K_M | 98,94 MiB (103.746.048 bytes) | 20/35 |

La coincidencia mide equivalencia exacta de generación tras recorte en 35 prompts fijos, no precisión factual. No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GiB para F32 (648,61 MiB de pesos), en torno a 0,2-0,3 GiB para Q8_0 y menos de 0,15 GiB para Q4_K_M, más la caché KV correspondiente a 4.096 tokens por defecto (ampliable a 16.384).
- GPU recomendadas: innecesarias; cualquier GPU de consumo reciente es sobrada. El entrenamiento se realizó en Apple M5 con PyTorch MPS, y el autor estima 130-150 horas de GPU equivalente en una RTX 3050 para el preentrenamiento.
- Cabe en GPU de consumo y en CPU: el Q4_K_M de 98,94 MiB funciona en prácticamente cualquier equipo.
- Despliegue: GGUF compatible con llama.cpp y Ollama. Las tres variantes (F32, Q8_0, Q4_K_M) se importaron y generaron respuestas correctamente con Ollama 0.40.16. Se documenta un fallo del tirón directo desde el Hub (`http: no Location header in response`) y se ofrece importación local como alternativa verificada. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta que el tiempo activo por paso SFT en Mac fue de aproximadamente 27,7 minutos y la estimación de 6,7-7,7k tokens/s en una RTX 3050 para preentrenamiento.

## Comparativa con modelos similares

No se han publicado comparativas oficiales en la información disponible. La tabla siguiente resume los datos conocidos frente a los modelos de los que se tienen datos en el Hub (Qwen2.5-0.5B-Instruct y SmolLM2-135M-Instruct como referencias de tamaño y propósito):

| Modelo | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|
| inhLLm-V5-loop | 100.687.104 únicos (169.910.016 en GGUF) | 16.384 en entrenamiento; 4.096 por defecto en Ollama | MIT | Experimental, investigación, ruso e inglés |
| Qwen2.5-0.5B-Instruct | ~494M | 32.768 tokens | Apache 2.0 | Asistente general, multilingüe |
| SmolLM2-135M-Instruct | 135M | 2.048 tokens | Apache 2.0 | Asistente general pequeño, inglés |

El modelo de este análisis ocupa la franja de "pequeño (SLM)" en tamaño, pero se diferencia por la arquitectura con bloques reutilizados y por su foco en identidad y ruso. No se dispone de comparativa de rendimiento publicada entre ellos dentro de la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que es un checkpoint de investigación experimental y que no debe confiarse en sus salidas fácticas, matemáticas ni relacionadas con seguridad.
- Sobreajuste severo a identidad: 48/60 en consultas de identidad frente a 0/14 en preguntas generales verificadas manualmente.
- Confusión de roles y producción de texto incoherente; invención de hechos evidente en la evaluación manual.
- Aritmética prácticamente inexistente (1/20 respuestas exactas en pruebas retenidas).
- No ha sido evaluado en sesgo ni seguridad.
- Los metadatos del Hub no declaran idiomas soportados; la model card indica ruso e inglés, pero no se ha verificado rendimiento en inglés.
- La cuantización degrada la fidelidad: Q4_K_M reduce la coincidencia exacta a 20/35 frente a 34/35 en F32.
- Licencia MIT permite uso comercial, pero las limitaciones técnicas hacen desaconsejable cualquier uso en producción o en entornos de alto riesgo.
- El tirón directo desde el Hub con Ollama puede fallar (`http: no Location header in response`); la ruta documentada es la descarga manual y la importación local.
- No es un modelo MoE y no tiene tool calling ni soporte de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tranzistrina/inhLLm-V5-loop
- Modelo base: https://huggingface.co/tranzistrina/inhLLm-V4
- Dataset de réplica de instrucciones: https://huggingface.co/datasets/attn-signs/russian-easy-instructions
- Guía de Ollama en Hugging Face: https://huggingface.co/docs/hub/en/ollama
