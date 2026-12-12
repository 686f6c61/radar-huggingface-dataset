# RomyR911/Terba

## Resumen

Terba es una distribucion de inferencia local orientada al indonesio publicada por RomyR911 (Romy Rianata) bajo licencia Apache-2.0. No se trata de un modelo con pesos propios: el repositorio contiene una cuantizacion GGUF Q4_K_M de Qwen/Qwen3.5-2B realizada por Unsloth, junto con un system prompt de identidad y scripts de servicio para llama.cpp. El autor lo declara explicitamente en la model card: "Terba tidak memiliki bobot sendiri" (Terba no tiene pesos propios).

El modelo base es Qwen3.5-2B, un transformer denso de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) con contexto nativo declarado de 262.144 tokens, aunque las pruebas del autor solo llegan a 10.240 tokens. La aportacion real de Terba es la ingenieria de despliegue: una configuracion medida en CPU-only sobre un AMD Ryzen 7 5700G, con cifras de throughput, consumo de RAM y evaluacion en IndoMMLU que el autor documenta con rigor metodologico inusual para un repositorio de este tamano.

Su relevancia actual es doble. Por un lado, demuestra que un modelo de 2B cuantizado a Q4_K_M puede sostener 29,9 tok/s de decodificacion en CPU sin GPU, lo que habilita despliegues en hardware modesto. Por otro, documenta con detalle los problemas practicos de llama-server (fugas de memoria, necesidad de `prlimit`, modo thinking que vacia el campo `content`) y cuantifica el efecto de tecnicas como imatrix o decodificacion especulativa, que en este caso no aportan mejoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; probado hasta 10.240 |
| Tipos de cuantizacion | GGUF Q4_K_M (Unsloth); el autor probo tambien Q4_0 y Q4_K_M con y sin imatrix |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-2B-Q4_K_M.gguf`, 1,28 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.5-2B: un transformer denso de ~1,88B parametros. Terba no introduce cambios en los pesos; el autor lo afirma de forma explicita y el repositorio solo anade un system prompt de identidad en `serve/identitas.txt` y scripts de arranque. No hay fine-tuning, ni RLHF, ni DPO documentado en la informacion disponible. Los datos de entrenamiento originales (numero de tokens, composicion del corpus) no estan disponibles en la informacion proporcionada.

La innovacion tecnica del repositorio no esta en el modelo sino en la metodologia de evaluacion y despliegue. El autor compara dos protocolos de evaluacion (plantilla de chat frente a prompt crudo) y demuestra que la diferencia bruta de 5,36 puntos en IndoMMLU (p=0,000186) se invierte tras calibrar el sesgo de prior por letra, concluyendo que la plantilla no anade conocimiento sino que desplaza el sesgo hacia la opcion E (tasa base del 8,5%). Tambien mide el efecto de imatrix con un corpus indonesio de 153.000 tokens: empeora 2,84 puntos (p=0,016) frente a Q4_K_M sin imatrix, por lo que descarta esa variante. Y comprueba que la decodificacion especulativa no ayuda: MTP con n_max=1 da 28,80 tok/s frente a 29,9 del modo normal, y un draft de 0,8B rinde 15,94 / 12,35 / 8,66 tok/s con n_max 3/5/8, por debajo del modelo principal.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con identidad propia inyectada via system prompt.
- Razonamiento en modo thinking: el modelo base soporta etiquetas think, pero el autor recomienda desactivarlo con `-rea off` porque en caso contrario todo el contenido se consume en `reasoning_content` y el campo `content` queda vacio.
- Comprension lectora y respuesta a preguntas de opcion multiple en indonesio, evaluada sobre IndoMMLU (subconjunto no-E).
- Generacion de codigo y matematicas: capacidades heredadas del modelo base; no se han publicado mediciones propias en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multimodales (vision, audio): no disponibles.
- Contexto largo: ventana nativa de 262.144 tokens, aunque el autor solo valida hasta 10.240.

## Casos de uso

- Asistente conversacional local en indonesio sobre hardware sin GPU: el modelo sostiene 26,5 tok/s end-to-end (incluido prefill) en un Ryzen 7 5700G con 16 GB de RAM, suficiente para un chat interactivo monousuario con 2,0 GB de RSS.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en CPU y sin llamadas a servicios externos, encaja en escenarios donde los datos no pueden salir de la maquina, como documentacion interna o atencion al ciudadano en kioscos.
- Evaluacion y benchmarking de modelos pequenos en indonesio: el repositorio incluye la metodologia completa (IndoMMLU no-E, semilla 1337, calibracion de prior por letra) y sirve como referencia reproducible para comparar cuantizaciones.
- Prototipado rapido de aplicaciones NLP en indonesio: con 1,28 GB de pesos y arranque via `serve/terba.sh`, permite levantar un endpoint compatible con la API de OpenAI en minutos para validar ideas antes de escalar a modelos mayores.
- Educacion e investigacion sobre cuantizacion: el autor documenta el impacto medido de Q4_0 frente a Q4_K_M (23,06 frente a 29,77 tok/s a contexto 0; 14,22 frente a 24,36 a 4096) y de imatrix, lo que lo convierte en material didactico para entender el coste real de cada decision de cuantizacion.
- Generacion de texto en lote sobre CPU en servidores sin acelerador: con 194 tok/s de prefill a 512 tokens y 29,9 tok/s de decodificacion, es viable para tareas de resumen o clasificacion de volumen moderado donde no hay GPU disponible.
- Base para experimentos de identidad y prompting: dado que la identidad reside solo en el system prompt, sirve para estudiar hasta que punto un prompt puede modificar el comportamiento percibido de un modelo sin tocar pesos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| IndoMMLU no-E, 1.000 preguntas (plantilla de chat) | 0,4984 |
| IndoMMLU no-E, prompt crudo | 0,4448 |
| IndoMMLU no-E tras calibracion de prior (plantilla / crudo) | 0,4656 / 0,4820 |
| Probabilidad aleatoria en IndoMMLU | 0,2346 |
| Predictor constante "A" | 0,2473 |
| Decodificacion (`--spec-type ngram-mod`) | 29,9 tok/s |
| Chat end-to-end (incluye prefill) | 26,5 tok/s |
| Prefill a 512 tokens | 194 tok/s |
| Q4_0, contexto 0 / 4096 | 23,06 / 14,22 tok/s |
| Q4_K_M, contexto 0 / 4096 | 29,77 / 24,36 tok/s |
| MTP draft-mtp n_max=1 | 28,80 tok/s |
| Draft 0,8B n_max 3/5/8 | 15,94 / 12,35 / 8,66 tok/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Todas las cifras proceden de una unica maquina CPU-only (Ryzen 7 5700G, 16 GB DDR4-3200, llama.cpp commit 0a59041, 5 hilos).

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU. El archivo GGUF Q4_K_M ocupa 1,28 GB y el proceso servidor consume 2,0 GB de RSS con VmSwap a 0.
- GPU: no se requieren. El autor no reporta mediciones en GPU; las cifras son exclusivamente CPU. Cualquier GPU con suficiente VRAM podria ejecutarlo via llama.cpp, pero no hay datos de rendimiento publicados.
- Consumer GPU: cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no se han medido tasas en esas configuraciones.
- CPU de referencia: AMD Ryzen 7 5700G (8C/16T, AVX2, sin AVX-512), 16 GB DDR4-3200 dual-channel, 5 hilos asignados.
- Despliegue: llama.cpp (llama-server). El repositorio incluye `serve/terba.sh`. No hay soporte documentado para vLLM, TGI, Ollama ni otros motores en la informacion disponible.
- Flags criticos: `-rea off` para desactivar el modo thinking, `--cache-ram 0` para evitar una fuga de ~3 MB por peticion (8,4 GB de VmSwap tras ~1.000 peticiones) y `prlimit --memlock=unlimited` para que mmap+mlock funcione mas alla del limite por defecto de 8 MB.
- Latencia y throughput: 29,9 tok/s de decodificacion, 26,5 tok/s end-to-end, 194 tok/s de prefill a 512 tokens. El rendimiento esta limitado por el ancho de banda de memoria: cada token lee ~1,19 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Datos de rendimiento |
|---|---|---|---|---|---|
| Terba (Qwen3.5-2B Q4_K_M + prompt) | 1,88B | 262.144 (probado 10.240) | Apache-2.0 | Inferencia CPU en indonesio | IndoMMLU no-E 0,4984; 29,9 tok/s en Ryzen 7 5700G |
| Qwen/Qwen3.5-2B (base, BF16) | 1,88B | 262.144 | Apache-2.0 | Modelo generalista multilingue | No disponible en la informacion proporcionada |
| Sahabat-AI (Gemma2-9B con CPT) | 9B | no disponible | no disponible | Indonesio con continued pretraining | +1,2 puntos IndoMMLU tras 50.000 millones de tokens de CPT (citado por el autor) |
| Qwen3.5-2B Q4_K_M sin imatrix | 1,88B | 262.144 | Apache-2.0 | Cuantizacion alternativa | IndoMMLU no-E 0,5027 (p=0,76 frente a Terba, equivalente) |

La comparativa con Sahabat-AI es especialmente ilustrativa: el autor la cita para argumentar que el continued pretraining a gran escala no compensa en esta categoria, ya que 50.000 millones de tokens de CPT sobre un modelo de 9B solo aportaron +1,2 puntos en IndoMMLU. No se dispone de datos de otros modelos indonesios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La identidad de Terba reside exclusivamente en el system prompt (`serve/identitas.txt`); los clientes que no lo envien recibiran respuestas como Qwen. No hay pesos ajustados que la respalden.
- El conocimiento no se puede ampliar sin continued pretraining, y el autor aporta evidencia de que esa via rinde poco en esta escala.
- RAG no mejora el benchmark en este caso: sobre un indice de 847.408 fragmentos de Wikipedia en indonesio, el recall de recuperacion es del 15,4%, y la ablacion sobre 461 preguntas no-E (baseline 0,5076, `rag` 0,5033, `rag-shuffled` 0,4859) no muestra diferencias significativas.
- La ventana nativa de 262.144 tokens no ha sido validada mas alla de 10.240; el comportamiento en contextos largos es desconocido.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a un modelo de 2B y agravado por el bajo rendimiento en IndoMMLU (0,4984 frente a 0,2346 de azar, es decir, solo ~26 puntos por encima del azar).
- Sesgos conocidos: el autor documenta un sesgo de prior hacia la letra E en tareas de opcion multiple (tasa base del 8,5%), que distorsiona las comparaciones si no se calibra.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; las cifras proceden de una unica maquina y un unico conjunto de evaluacion.
- Fuga de memoria conocida en llama-server (~3 MB por peticion) que obliga a `--cache-ram 0` para despliegues de larga duracion.
- El modo thinking consume todos los tokens en `reasoning_content` si no se desactiva con `-rea off`, dejando el campo `content` vacio.
- Idiomas limitados a indonesio e ingles; el rendimiento en castellano no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RomyR911/Terba
- Pesos GGUF (Qwen3.5-2B-Q4_K_M.gguf): https://huggingface.co/RomyR911/Terba/blob/main/Qwen3.5-2B-Q4_K_M.gguf
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
- Unsloth (autor de la cuantizacion GGUF): https://huggingface.co/unsloth
