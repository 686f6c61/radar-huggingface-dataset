# sangwan001/LFM3-1.7B-DSpark-Q4_0-GGUF

## Resumen
LFM3-1.7B-DSpark-Q4_0-GGUF es un mirror no oficial en formato GGUF cuantizado a Q4_0 del modelo DSpark de Liquid AI, un modelo borrador (draft model) disenado para decodificacion especulativa junto al modelo objetivo LFM3-1.7B. Lo publica el usuario sangwan001 en Hugging Face a partir del repositorio upstream de LiquidAI/LFM3-1.7B-DSpark-GGUF, manteniendo los pesos sin modificar salvo por la cuantizacion a Q4_0.

El modelo procede de la familia LFM3 de Liquid AI (modelos híbridos de la segunda/tercera generacion basados en Liquid Neural Networks combinadas con bloques de atencion/SSM). Es relevante ahora porque permite acelerar la inferencia del modelo objetivo LFM3-1.7B reduciendo el numero de pasos de decodificacion mediante especulacion, algo critico en despliegues locales con llama.cpp u otros motores compatibles con GGUF. No obstante, este archivo no puede ejecutarse de forma autonoma: requiere el modelo objetivo junto al que se empareja.

El modelo base del que deriva tiene aproximadamente 1.7B parametros nominales, aunque los metadatos del Hub reportan 327.708.161 parametros en los pesos almacenados, lo que indica que el draft DSpark es una version destilada/reducida respecto al LFM3-1.7B completo. La longitud de contexto, los idiomas y los detalles de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | híbrida (familia LFM3 de Liquid AI; detalles no disponibles) |
| Parametros totales | 327.708.161 (segun metadatos Hub; nominal 1.7B en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, con limitaciones de uso comercial) |
| Formato de pesos | GGUF |
| Tamano del archivo | 192.662.304 bytes (~184 MB) |
| Tamano del repo | 0,2 GB |
| Pipeline | text-generation |
| Libreria | gguf |
| Modelo base | LiquidAI/LFM3-1.7B-DSpark |

## Arquitectura y entrenamiento
Segun la model card, este archivo es un draft model (modelo borrador) para decodificacion especulativa emparejado con el modelo objetivo LFM3-1.7B. En decodificacion especulativa, un modelo pequeno y rapido propone varios tokens candidatos que el modelo objetivo verifica en paralelo; si la verificacion acepta las propuestas, se reducen los pasos de decodificacion. El DSpark actua como ese proponente.

Al tratarse de un mirror no oficial de un GGUF ya publicado por Liquid AI, no se anaden detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO, innovaciones de arquitectura) mas alla de los que aparecen en la model card original, que no estan incluidos en la informacion disponible. La cuantizacion Q4_0 a 4 bits reduce el tamano del archivo hasta unos 184 MB, lo que explica el bajo coste de memoria del borrador frente al objetivo.

## Capacidades
- Generacion de texto como draft model en decodificacion especulativa junto a LFM3-1.7B.
- Aceleracion de inferencia mediante propuesta de tokens candidatos verificados por el modelo objetivo.
- Compatible con motores que soportan GGUF y decodificacion especulativa (por ejemplo, llama.cpp).
- Uso conversacional (tag `conversational` del Hub), aunque la calidad real depende del objetivo.
- No es capaz de ejecutarse de forma autonoma (la model card indica explicitamente que no puede funcionar solo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio, thinking mode: no disponibles.

## Casos de uso
- Aceleracion de inferencia local de LFM3-1.7B: emparejar este borrador con el modelo objetivo en llama.cpp para reducir la latencia por token en CPUs o GPUs consumer, donde la decodificacion especulativa aporta mas cuando el objetivo es pequeno y el borrador cabe en cache.
- Despliegue en equipos de bajos recursos: el archivo ocupa ~184 MB en Q4_0, por lo que puede cargarse junto al objetivo en GPUs con poca VRAM (por ejemplo, 8 GB) o incluso en entornos CPU-only con llama.cpp.
- Chat conversacional de baja latencia: en asistentes interactivos, la especulacion reduce el tiempo hasta el primer token y el throughput percibido en respuestas largas.
- Servicios de inferencia autoalojados con throughput ajustado: usar el borrador para aumentar tokens por segundo por GPU cuando el cuello de botella es la generacion autoregresiva del modelo objetivo.
- Generacion de codigo asistida en IDE local: la reduccion de latencia hace viable la autocompletacion en tiempo real con un modelo de 1.7B.
- Evaluacion de decodificacion especulativa en investigacion: como artefacto reproducible (con SHA-256 y manifiesto) para comparar tasas de aceptacion y speedups frente a otros borradores.
- Pruebas de integracion en pipelines CI: descargar el GGUF y verificar la inferencia con el objetivo en entornos de test, gracias al reducido tamano del archivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se reportan tasas de aceptacion ni speedups medidos para la decodificacion especulativa con este borrador.

## Requisitos de hardware
- VRAM estimada para el borrador: ~184 MB en Q4_0 (192.662.304 bytes), despreciable frente al modelo objetivo.
- La VRAM total dependera del modelo objetivo LFM3-1.7B; con el objetivo en Q4 se puede ejecutar en GPUs consumer de 8 GB con holgura.
- GPU recomendadas: no hay requisitos especificos publicados; funciona en RTX 3060/4060/4090, A100, H100 siempre que el motor soporte GGUF y decodificacion especulativa.
- Cabe en GPU consumer: si, el borrador cabe en cualquier GPU; el limite lo marca el objetivo LFM3-1.7B.
- Opciones de despliegue: llama.cpp (soporte de draft model), y motores GGUF compatibles con especulacion; vLLM/TGI/Ollama no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del modelo objetivo, del hardware y de la tasa de aceptacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sangwan001/LFM3-1.7B-DSpark-Q4_0-GGUF | 327.708.161 (pesos) | no disponible | GGUF Q4_0 | lfm1.0 | Hugging Face (mirror no oficial) |
| LiquidAI/LFM3-1.7B-DSpark-GGUF (upstream) | mismos pesos | no disponible | GGUF | lfm1.0 | Hugging Face (oficial) |
| LiquidAI/LFM3-1.7B-DSpark | no disponible | no disponible | safetensors (probable) | lfm1.0 | Hugging Face (oficial) |
| Otros draft models para decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica diferencia relevante entre este mirror y el repositorio oficial es la procedencia (mirror de terceros frente a publicacion de Liquid AI) y la verificacion por SHA-256 del archivo; los pesos son identicos.

## Limitaciones y advertencias
- No es ejecutable de forma autonoma: la model card indica explicitamente que no puede funcionar solo; requiere el modelo objetivo LFM3-1.7B junto al que se empareja.
- Mirror no oficial: publicado por sangwan001, no por Liquid AI; conviene verificar el SHA-256 (`808008c748bb4f50b29c455ea4320cab1de84a5bda283e0c16d3a415161a4710`) y preferir el repositorio upstream oficial.
- Licencia LFM Open License v1.0 con limitaciones de uso comercial: revisar los terminos antes de usar en produccion.
- La cuantizacion Q4_0 introduce perdida de precision, lo que puede reducir la tasa de aceptacion de tokens propuestos y, por tanto, el speedup efectivo.
- No hay datos publicados sobre idiomas, sesgos, riesgo de alucinacion ni contexto maximo en la informacion disponible.
- Al ser un borrador, la calidad final de la salida la determina el modelo objetivo; errores del borrador se filtran en la verificacion pero afectan al rendimiento.
- Riesgo de dependencia de version: el comportamiento de la decodificacion especulativa depende del motor (llama.cpp) y de su soporte para este tipo de draft model.

## Enlaces
- Hugging Face (este mirror): https://huggingface.co/sangwan001/LFM3-1.7B-DSpark-Q4_0-GGUF
- Repositorio upstream GGUF (Liquid AI): https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF
- Revision fijada del upstream: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF/tree/b97c93b75ee67b3dc0d59aa81f30026581e99475
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Model card original (referenciada como UPSTREAM.md): no disponible como URL directa en la informacion proporcionada
- Licencia LFM Open License v1.0: no disponible como URL directa en la informacion proporcionada
