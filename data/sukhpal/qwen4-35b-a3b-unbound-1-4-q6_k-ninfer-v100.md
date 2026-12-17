# Sukhpal/Qwen4-35B-A3B-Unbound-1.4-Q6_K-ninfer-v100

## Resumen

`Sukhpal/Qwen4-35B-A3B-Unbound-1.4-Q6_K-ninfer-v100` es una conversion de formato y cuantizacion del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (version 1.4, Q6_K), a su vez un fine-tune de `Qwen/Qwen4-35B-A3B` de Alibaba Cloud. El modelo original es un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token (segun la nomenclatura A3B), y esta variante anade una torre de vision injertada en el fichero de pesos.

La particularidad de esta ficha es el formato: `.ninfer`, propietario del motor de inferencia `volta-revival`, disenado para revivir las GPU NVIDIA Volta (Tesla V100) en cargas de LLM modernas. No se ha reentrenado ningun peso: es una conversion de formato mas cuantizacion Q6_K optimizada para caber en una unica V100 de 32 GB junto con la cache KV.

Su relevancia practica es acotada pero clara: permite servir un MoE de 35B con contexto de hasta 524.288 tokens, vision y decodificacion especulativa MTP sobre hardware Volta de segunda mano, a velocidades reportadas de 139-182 tok/s. Es un nicho muy concreto (quien tenga una V100 y no pueda o quiera migrar a Ampere/Hopper), pero dentro de ese nicho resuelve un problema real de coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; el modelo base es Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 524.288 tokens (segun medicion del autor en una V100 32 GB) |
| Tipos de cuantizacion | Q6_K (unico formato publicado en este repo); el autor indica que Q8 no cabe en 32 GB con cache KV |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de volta-revival), mas un volumen `.ngram` opcional de 21,8 GB para decodificacion especulativa por n-gramas |

Datos adicionales del repo: tamano total 53,5 GB; fichero principal `qwen4_35b_a3b_unbound14_q6_k_vision.ninfer` de 31,7 GB; metadatos de conversion de 317 KB; 662 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos por token. Sobre esa base, `nokeepai/Qwen4-35B-A3B-Unbound` aplica un fine-tune (version 1.4) cuyos detalles de dataset, numero de tokens y metodo de alineacion (RLHF, DPO u otro) no estan disponibles en la informacion proporcionada.

Esta variante concreta no entrena nada: es una conversion de formato a `.ninfer` con cuantizacion Q6_K, en la que la torre de vision del modelo se injerta dentro del fichero de pesos para que la ruta de vision de volta-revival pueda procesar imagenes. El motor anade decodificacion especulativa MTP (multi-token prediction) con 7 tokens de borrador y, opcionalmente, borrador por n-gramas mediante el volumen `.ngram`. El perfil ajustado que produjo las cifras del autor tambien habilita borradores MTP por etapas, workers de verificacion en CPU, contexto en host con int8 y residencia parcial en RAM.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas del fine-tune Unbound).
- Generacion de codigo y sesiones de programacion agentica: el autor reporta una sesion con el harness de DeepSeek a 182 tok/s y 1,5 s de TTFT.
- Tool calling / function calling: verificado por el autor.
- Recuperacion en contexto largo (needle retrieval): verificada sobre la ventana de 524.288 tokens.
- Vision: lectura de forma, color y texto de imagenes, y lectura de graficos; verificada por el autor.
- Decodificacion especulativa MTP con 7 tokens de borrador y borrador n-grama opcional.
- Concurrencia: 2 sesiones simultaneas con contexto de 524.288 tokens en una sola V100 32 GB.
- Capacidades multilingues: no disponible (el repo no declara idiomas).

## Casos de uso

- Servicio de chat de largo contexto sobre hardware Volta: con 524.288 tokens de ventana y 147 tok/s sostenidos, el modelo permite conversaciones multi-turno con documentos extensos (contratos, expedientes, bases de codigo) en una unica V100 32 GB, sin necesidad de migrar a GPU mas modernas.
- Programacion agentica en local: el modelo soporta tool calling y sesiones multi-paso; el autor midio 182 tok/s y un 98% de acierto de cache de prompt en 18 turnos y 397 pasos con el harness de DeepSeek, lo que lo hace viable para bucles de edicion de codigo con muchas llamadas a herramientas.
- Analisis de documentos con imagenes: al llevar la torre de vision injertada, puede extraer texto y datos de graficos e imagenes dentro de un pipeline de extraccion documental, combinando lectura visual con razonamiento sobre el texto circundante.
- Recuperacion sobre corpus masivos (RAG de contexto largo): la ventana de 524K tokens permite inyectar decenas de documentos completos en un solo prompt y hacer needle retrieval sin troceado agresivo, reduciendo la perdida de contexto entre fragmentos.
- Generacion de codigo en produccion con latencia controlada: el perfil MTP con borradores por etapas y verificacion en CPU mantiene un throughput de 168-181 tok/s en generacion de Python, adecuado para asistentes de autocompletado o generacion de tests dentro de un flujo de CI.
- Reutilizacion de infraestructura Volta en entornos con restricciones de presupuesto: equipos con Tesla V100 de 32 GB pueden servir un MoE de 35B con vision y contexto largo usando `ninfer-serve` con endpoint compatible con OpenAI, evitando el coste de sustituir el parque de GPU.
- Prototipado de agentes con cache de prompt: el 98% de acierto de cache de prompt medido en sesiones largas reduce el coste de recalculo en agentes que repiten un system prompt extenso en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de rendimiento de inferencia en una Tesla V100 32 GB con Linux nativo y volta-revival:

| Metrica | Valor medido |
|---|---|
| Contexto soportado | 524.288 tokens, 2 sesiones concurrentes |
| Generacion de Python | 168-181 tok/s (salidas de 1.536 tokens, contexto 131K) |
| Escritura general | 139-146 tok/s (mismas condiciones) |
| Chat sostenido | ~147 tok/s |
| Sesion agentica de codigo (harness DeepSeek) | 182 tok/s, 1,5 s TTFT, 98% de acierto de cache de prompt en 18 turnos / 397 pasos |
| Verificaciones funcionales | Tool calls y needle retrieval en contexto largo verificados; vision (forma, color, texto y lectura de graficos) verificada |

## Requisitos de hardware

- VRAM: una unica Tesla V100 de 32 GB. El fichero principal Q6_K ocupa 31,7 GB, por lo que el margen para cache KV es estrecho; el autor senala que Q8 no cabe en 32 GB con cache KV y que Q6_K es el punto de equilibrio.
- GPU recomendadas: Tesla V100 32 GB (unica tarjeta soportada por este formato). No hay soporte para A100, H100 ni RTX 4090 en `.ninfer`.
- GPU de consumo: no cabe en ninguna GPU consumer por el formato propietario y por el requisito de Volta; para RTX se debe usar el build GGUF o BF16 del repo upstream Unbound.
- Despliegue: exclusivamente `volta-revival` con el binario `ninfer-serve`, que expone un endpoint compatible con OpenAI en `/v1`. No carga en llama.cpp, vLLM, Ollama ni LM Studio.
- Sistema operativo: Linux nativo recomendado; el autor advierte que WSL2 penaliza el comportamiento de memoria fijada y de cache de contexto en host.
- Almacenamiento: 53,5 GB de repo; 31,7 GB para el modelo y 21,8 GB adicionales si se usa el volumen `.ngram` para decodificacion especulativa por n-gramas.
- Latencia y throughput: ver tabla de benchmarks (139-182 tok/s segun tarea, TTFT de 1,5 s en sesion agentica).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sukhpal/Qwen4-35B-A3B-Unbound-1.4-Q6_K-ninfer-v100 (este) | 35B totales / 3B activos | 524.288 tokens | `.ninfer` / volta-revival (solo V100) | Apache 2.0 | Hugging Face, 662 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound (upstream) | 35B totales / 3B activos | no disponible | GGUF y BF16 (segun el autor) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors / BF16 | Apache 2.0 | Hugging Face |

La diferencia clave frente al upstream y al base no es de calidad del modelo, sino de formato y hardware: esta variante es la unica de las tres que corre en una V100 32 GB con vision y contexto de 524K, a cambio de quedar atada a volta-revival. Para cualquier GPU no Volta, el upstream (GGUF/BF16) es la opcion correcta.

## Limitaciones y advertencias

- Formato propietario: `.ninfer` no es compatible con llama.cpp, vLLM, Ollama ni LM Studio. Sin volta-revival y una V100, el repo es inutilizable.
- Hardware muy especifico: requiere una Tesla V100 32 GB; no hay soporte para Ampere, Hopper ni GPU consumer.
- Margen de VRAM ajustado: Q6_K ocupa 31,7 GB de 32 GB; Q8 no cabe con cache KV, lo que limita la precision efectiva y el espacio para cache con concurrencia alta.
- WSL2 degrada el rendimiento por la gestion de memoria fijada y de cache de contexto en host; el autor recomienda Linux nativo.
- No se han publicado benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas cifras son mediciones de throughput del autor, no comparables con tablas estandar.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es un modelo de 3B parametros activos por token, por lo que conviene validar factualidad en tareas sensibles.
- Idiomas soportados no declarados en el repo; no se puede asumir cobertura multilingue sin verificacion.
- Detalles del fine-tune Unbound (datos, metodo de alineacion, sesgos) no disponibles; los sesgos heredados de Qwen4-35B-A3B no estan documentados aqui.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a nokeep y a Alibaba Cloud (Qwen) segun el `NOTICE` del repo.
- El volumen `.ngram` anade 21,8 GB de disco; sin el, se pierde el borrador por n-gramas y parte de la ganancia de throughput.
- Perfil de ejecucion ajustado: las cifras reportadas dependen de flags concretos (borradores MTP por etapas, workers de verificacion en CPU, contexto en host int8, residencia parcial en RAM); con la configuracion por defecto el rendimiento puede ser inferior.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Sukhpal/Qwen4-35B-A3B-Unbound-1.4-Q6_K-ninfer-v100
- Modelo upstream (fine-tune Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia volta-revival: https://github.com/ddominet/volta-revival
- Sitio del autor del fine-tune (nokeep): https://nokeep.ai
