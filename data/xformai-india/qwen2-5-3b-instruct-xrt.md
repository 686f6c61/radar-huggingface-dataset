# XformAI-india/Qwen2.5-3B-Instruct-xrt

## Resumen

Qwen2.5-3B-Instruct-xrt es un paquete de pesos cuantizados del modelo Qwen/Qwen2.5-3B-Instruct, empaquetado en formato `.xrt` por XformAI-india para su uso con el runtime XformAI. No es un modelo entrenado desde cero ni un ajuste fino: el autor indica explicitamente que los pesos son los del modelo base, solo reempaquetados en tres niveles de cuantizacion (Q5, Q4 y Q3) generados el 25 de diciembre de 2026.

El modelo es relevante porque demuestra un flujo de distribucion alternativo para LLMs pequenos (3.000 millones de parametros) orientado a ejecucion en portatiles. El repositorio ocupa 5,8 GB e incluye los ficheros `qwen2.5-3b-instruct-q5.xrt`, `-q4.xrt` y `-q3.xrt`. El autor verifico manualmente que cada pack responde correctamente en un portatil antes de subirlo, pero admite que no ha probado en telefono ni ha comparado puntuaciones con la implementacion de referencia sobre estos pesos concretos.

Al tratarse de un reempaquetado, la utilidad real depende del runtime XformAI y no del modelo en si; el interes tecnico esta en la cuantizacion y el formato de contenedor, no en capacidades nuevas respecto a Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.000 millones (aprox., segun modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero no esta declarado aqui) |
| Tipos de cuantizacion | Q5, Q4 y Q3 en formato `.xrt`; los packs de 16, 8 y 6 bits no se han subido |
| Idiomas soportados | No disponible (la ficha no lista idiomas) |
| Licencia | `qwen-research` (licencia del modelo base; no permite uso comercial) |
| Formato de pesos | `.xrt` (formato propietario del runtime XformAI); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura y los pesos de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de aproximadamente 3.000 millones de parametros. El autor no aporta detalles propios sobre datos de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, ya que no ha realizado entrenamiento alguno: el trabajo consiste en convertir el checkpoint original a tres niveles de cuantizacion (Q5, Q4 y Q3) y empaquetarlos en el formato `.xrt`.

La unica innovacion tecnica atribuible al repositorio es el propio contenedor `.xrt` y el proceso de cuantizacion. El autor senala que el codigo del decodificador coincide exactamente con la implementacion de referencia en Qwen2.5 0.5B y 1.5B, lo que da cierta confianza en la correccion del parser, aunque no se ha validado sobre los pesos de 3B.

## Capacidades

- Generacion de texto en ingles y otros idiomas soportados por Qwen2.5-3B-Instruct (no se enumeran en la ficha).
- Razonamiento basico y respuesta a instrucciones, heredados del ajuste instruct del modelo base.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de conversaciones multi-turno, limitado por la ventana de contexto del modelo base.
- No se declara soporte de tool calling, function calling, agentes ni vision en esta ficha.
- Capacidades multilingues no verificadas en este empaquetado.

## Casos de uso

- Inferencia local en portatiles: los packs Q4 y Q3 permiten ejecutar un modelo de 3.000 millones de parametros en equipos sin GPU dedicada, usando el runtime XformAI. Es el escenario que el autor valido manualmente.
- Pruebas de integracion del runtime XformAI: util para desarrolladores que quieran evaluar el formato `.xrt` y el decodificador antes de adoptarlo en produccion.
- Prototipado de asistentes conversacionales offline: el modelo base es capaz de mantener dialogos multi-turno, y el empaquetado facilita su despliegue en entornos sin conexion.
- Educacion e investigacion: permite estudiar el efecto de distintas cuantizaciones (Q5, Q4, Q3) sobre un mismo checkpoint en tareas de generacion de texto.
- Generacion de codigo en entornos de desarrollo locales: Qwen2.5-3B-Instruct tiene capacidad razonable para autocompletado y explicaciones de codigo, aunque este empaquetado no lo verifica explicitamente.
- Evaluacion comparativa de formatos: comparar `.xrt` frente a GGUF o safetensors en cuanto a tamano, latencia y calidad de salida.
- Despliegue en dispositivos de borde: el autor no ha probado en telefono, pero el tamano de los packs Q3/Q4 es compatible con dispositivos de 4-8 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba cualitativa: cada pack respondio correctamente en un portatil a las preguntas "The capital of France is Paris." y a la generacion de tres frases sobre el mar. No hay comparacion numerica con la implementacion de referencia sobre estos pesos ni datos de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un modelo de 3.000 millones de parametros en Q4 ocupa aproximadamente 1,8-2 GB de pesos; en Q5, alrededor de 2,2 GB; en Q3, cerca de 1,5 GB. El repositorio completo ocupa 5,8 GB porque incluye los tres packs.
- GPU recomendadas: no disponible; el autor solo menciona ejecucion en portatil, sin especificar hardware.
- Compatibilidad con GPU consumer: probable en tarjetas con 4-6 GB de VRAM o mas (RTX 3050, RTX 4060, etc.), pero no verificado por el autor.
- Opciones de despliegue: exclusivamente el runtime XformAI (formato `.xrt`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-xrt (este) | 3.000 M | No disponible | `.xrt` | qwen-research | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (base) | 3.000 M | 32.768 tokens | safetensors | qwen-research | Ampliamente disponible |
| Llama-3.2-3B-Instruct | 3.200 M | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community | Ampliamente disponible |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 tokens | safetensors, GGUF | MIT | Ampliamente disponible |

La comparativa se limita a caracteristicas estructurales: no hay benchmarks publicados para este empaquetado, por lo que no es posible comparar rendimiento numerico. La principal desventaja frente a alternativas es la dependencia de un runtime propietario y la licencia no comercial.

## Limitaciones y advertencias

- Licencia `qwen-research`: no permite uso comercial. Cualquier despliegue en produccion con fines comerciales queda prohibido por la licencia del modelo base.
- Dependencia del runtime XformAI: los pesos solo son utilizables con ese runtime, lo que limita la portabilidad y la comunidad de soporte.
- Validacion insuficiente: el autor no ha comparado las puntuaciones de estos pesos con la implementacion de referencia, solo ha hecho dos pruebas cualitativas en un portatil.
- Sin pruebas en telefono ni en dispositivos moviles, pese a que el formato parece orientado a ellos.
- Los packs de 16, 8 y 6 bits no estan disponibles, lo que limita la eleccion de calidad frente a tamano.
- Sesgos y riesgo de alucinacion: heredados del modelo base Qwen2.5-3B-Instruct; no se documentan en esta ficha.
- Idiomas soportados no declarados: no se puede garantizar el comportamiento multilingue de este empaquetado concreto.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- El modelo base tiene una ventana de contexto de 32.768 tokens, pero esta ficha no la declara; conviene verificarla antes de usarlo en tareas de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Qwen2.5-3B-Instruct-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
