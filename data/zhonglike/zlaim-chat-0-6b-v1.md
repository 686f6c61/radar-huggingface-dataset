# zhonglike/ZLAIM-Chat-0.6B-V1

## Resumen

ZLAIM-Chat-0.6B-V1 es un ajuste fino por SFT de Qwen/Qwen3-0.6B, publicado por el usuario zhonglike. Se presenta como un modelo conversacional en chino (con soporte secundario de ingles) orientado a dialogo cotidiano, compania emocional e instrucciones sencillas. El autor declara explicitamente que no se trata de pesos entrenados desde cero, sino de un fine-tuning sobre la base Qwen3-0.6B con licencia Apache-2.0.

El modelo tiene 596.049.920 parametros (aproximadamente 0,6 mil millones) y un repositorio de 1,2 GB en formato safetensors. El ajuste se realizo sobre unos 43.600 ejemplos procedentes de fuentes con licencia verificada (BAAI/COIG, OpenAssistant/oasst2, smol-smoltalk, Tulu-3 filtrado, un conjunto de destilacion de DeepSeek-R1 en chino y semillas propias de personalidad y memes). El entrenamiento se detuvo a las 395 pasos (aproximadamente 0,16 epocas) por un limite de tiempo, con una perdida que bajo de 1,84 a 1,53.

Es relevante como ejemplo de ficha transparente: el autor documenta el origen de los datos, el numero exacto de pasos, el hash SHA-256 del archivo de pesos y las limitaciones reales del modelo, algo poco habitual en modelos pequenos de la comunidad. Se trata de una version de vista previa (V1) con capacidades acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (original); GGUF Q8_0 y Q4_K_M en repositorio separado |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1.192.135.096 bytes; SHA-256 96cc24a73ae532f26e431c6fb2ebd11a750661714728540cf2cee071a7f3250b) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-0.6B, un transformer decoder-only de aproximadamente 0,6 mil millones de parametros. No se han publicado detalles adicionales sobre la arquitectura interna en la informacion disponible; se asume la configuracion estandar de Qwen3-0.6B (atencion con RoPE, capas de atencion completa, tokenizador Qwen).

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre aproximadamente 43.600 ejemplos. Las fuentes de datos declaradas son BAAI/COIG, OpenAssistant/oasst2, smol-smoltalk, Tulu-3 (version filtrada), un conjunto de destilacion de DeepSeek-R1 en chino y semillas propias de personalidad y memes. El autor indica que no se utilizaron salidas de modelos cerrados para destilacion. El entrenamiento se ejecuto durante 395 pasos (aproximadamente 0,16 epocas) y se detuvo por un limite de duracion, alcanzando una perdida final de 1,53 frente a 1,84 inicial. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion posteriores al SFT.

## Capacidades

- Generacion de texto conversacional en chino, con soporte secundario de ingles.
- Dialogo cotidiano y compania emocional (el autor lo describe como orientado a "acompanamiento emocional").
- Seguimiento de instrucciones sencillas.
- Capacidad de razonamiento limitada: el autor reporta un 50,5 % en una prueba propia de preguntas tipo test sobre memes de internet, lo que indica un rendimiento cercano al azar en esa tarea.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo de pensamiento explicito. El autor advierte de que el modelo puede generar un prefijo de etiqueta think vacio.
- No dispone de recuperacion (RAG) integrada; el autor advierte de que sin recuperacion puede inventar informacion en tiempo real.

## Casos de uso

- Chat de acompanamiento en chino: el modelo puede mantener conversaciones cotidianas de varios turnos en chino gracias a su ajuste SFT sobre datos conversacionales (oasst2, smol-smoltalk). Es adecuado para prototipos de asistentes empaticos de bajo coste.
- Prototipado rapido de asistentes conversacionales: al tener 0,6 B de parametros y formato safetensors compatible con transformers, permite iterar en local en minutos y validar flujos de dialogo antes de pasar a modelos mayores.
- Educacion y demostracion: util como ejemplo didactico de fine-tuning SFT sobre una base Qwen3, con documentacion completa de origen de datos y pasos de entrenamiento.
- Despliegue en entornos con recursos muy limitados: cabe en GPU de consumo y en CPU con cuantizacion GGUF Q4_K_M, lo que permite ejecutarlo en portatiles o dispositivos edge para tareas de chat simple.
- Generacion de respuestas en chino para formularios o FAQ: puede redactar respuestas breves y naturales en chino para preguntas frecuentes, siempre que el dominio sea acotado y se revise la salida.
- Experimentacion academica con modelos pequenos: sirve como linea base para estudiar el efecto del SFT con pocas epocas (0,16) sobre modelos de 0,6 B y comparar con la base Qwen3-0.6B.
- Integracion en pipelines de texto en chino: para tareas de reescritura o parafraseo sencillo en chino, con validacion humana posterior.

## Benchmarks y rendimiento

El autor solo reporta un resultado propio: 50,5 % en una prueba de preguntas tipo test sobre memes de internet (no se especifica el conjunto ni el numero de preguntas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Prueba propia de memes (test) | 50,5 % | Conjunto no especificado; cercano al azar |
| Perdida de entrenamiento | 1,84 -> 1,53 | 395 pasos, ~0,16 epocas |
| MMLU / HumanEval / GSM8K | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2,5 GB segun longitud de contexto.
- VRAM estimada con cuantizacion GGUF Q8_0: alrededor de 0,7-0,9 GB.
- VRAM estimada con cuantizacion GGUF Q4_K_M: alrededor de 0,4-0,6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en A100/H100 aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con llama.cpp y cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (carga directa en safetensors), llama.cpp / Ollama mediante el repositorio GGUF del autor, text-generation-inference (el modelo esta etiquetado como endpoints_compatible), y vLLM si se confirma compatibilidad con la arquitectura Qwen3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (0,6 B), se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZLAIM-Chat-0.6B-V1 | 596 M | no disponible | Apache-2.0 | safetensors, GGUF | SFT de Qwen3-0.6B, 395 pasos, 0,16 epocas |
| Qwen/Qwen3-0.6B (base) | ~0,6 B | no disponible | Apache-2.0 | safetensors | Modelo base sin ajuste conversacional |
| Qwen2.5-0.5B-Instruct | ~0,5 B | no disponible | Apache-2.0 | safetensors, GGUF | Alternativa oficial de Qwen con ajuste instructivo |
| SmolLM2-360M-Instruct | ~360 M | no disponible | Apache-2.0 | safetensors, GGUF | Alternativa multilingue de Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos citados; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor la califica como version de vista previa (V1) con capacidades acotadas: dialogo cotidiano, compania emocional e instrucciones sencillas; debil en razonamiento.
- Rendimiento cercano al azar (50,5 %) en la prueba propia de memes, lo que sugiere limitaciones en conocimiento cultural y razonamiento.
- El autor advierte de que el modelo tiende a sermonear en contextos de humor, puede producir alucinaciones ocasionales y puede generar un prefijo de etiqueta think vacio.
- Sin recuperacion (RAG), puede inventar informacion en tiempo real.
- El entrenamiento se detuvo a las 395 pasos (0,16 epocas) por un limite de tiempo, por lo que el ajuste esta incompleto respecto a un entrenamiento tipico.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado mayoritariamente en chino, el rendimiento en ingles puede ser inferior.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las licencias de las fuentes de datos declaradas (COIG, oasst2, smol-smoltalk, Tulu-3) si se va a distribuir el modelo en produccion.
- Contexto maximo no documentado; no se debe asumir una ventana larga sin verificar la configuracion de Qwen3-0.6B.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhonglike/ZLAIM-Chat-0.6B-V1
- Repositorio GGUF: https://huggingface.co/zhonglike/ZLAIM-Chat-0.6B-V1-GGUF
- Pagina de publicacion: https://zhonglike.tech/zlaim/
- GitHub: https://github.com/zhonglike/zlaim
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
