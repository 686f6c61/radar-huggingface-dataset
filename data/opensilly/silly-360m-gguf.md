# OpenSilly/Silly-360M-GGUF

## Resumen

Silly-360M (GGUF) es una publicacion derivada de SmolLM2-360M-Instruct de Hugging Face, distribuida por el proyecto OpenSilly como parte de su "escalera IQ" de modelos orientados a entretenimiento y comedia. Con 361.821.120 parametros, es la variante "Mega Brain" del proyecto, casi tres veces mayor que Silly-135M, y se distribuye en formato GGUF para ejecucion local con llama.cpp, wllama y navegadores web.

El autor declara explicitamente que no ha realizado entrenamiento adicional ni ajuste fino: se conservan al 100 % los pesos aprendidos de SmolLM2-360M-Instruct, modificados unicamente por la cuantizacion. Los cambios respecto al modelo base se limitan a metadatos del GGUF (nombre `general.name` renombrado) y a la plantilla de chat, cuyo prompt de sistema por defecto se ha modificado a "Your name is Silly AI from OpenSilly.com.".

Su relevancia practica es limitada en terminos de capacidades, pero resulta util como ejemplo de empaquetado y personalizacion ligera de un modelo pequeno para despliegue en navegador o terminal, y como caso de estudio de licencias permisivas (Apache-2.0) en la redistribucion de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (258 MB), Q8_0 (369 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only pequeno orientado a instrucciones. No se dispone de informacion detallada en la model card sobre la composicion del dataset original de SmolLM2, el numero de tokens de entrenamiento ni los metodos de alineacion (RLHF/DPO) utilizados por Hugging Face.

El autor indica de forma explicita que Silly-360M no incorpora entrenamiento adicional ni ajuste fino: los pesos son identicos a los del modelo base salvo por la cuantizacion. Las unicas personalizaciones son metadatos GGUF (`general.name` = `Silly-360M (OpenSilly.com)`) y la plantilla de chat, con un prompt de sistema por defecto modificado. Por tanto, no existe ninguna innovacion tecnica propia atribuible al proyecto OpenSilly.

## Capacidades

- Generacion de texto conversacional en ingles, con tag `conversational` y pipeline `text-generation`.
- Razonamiento basico, codigo y matematicas limitados por el tamano del modelo base (360M parametros).
- Capacidad de conversacion multi-turno mediante la plantilla de chat heredada de SmolLM2-360M-Instruct.
- Ejecucion local en navegador mediante wllama y en terminal mediante llama.cpp u Ollama.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte para razonamiento multi-paso con agentes.
- No se documenta soporte multimodal (vision, audio).
- No se documenta modo thinking ni etiquetas think.
- El modelo esta orientado a entretenimiento y comedia; la model card no lista capacidades funcionales adicionales.

## Casos de uso

- Demo de chatbot en navegador: el GGUF de 258 MB (Q4_K_M) puede cargarse con wllama en una pagina web, permitiendo una demo publica de chat sin backend ni inferencia en servidor, tal y como hace OpenSilly en opensilly.com.
- Aplicacion educativa sobre cuantizacion: sirve como ejemplo reproducible de como empaquetar un modelo pequeno en GGUF con metadatos personalizados y plantilla de chat modificada, util en cursos y talleres sobre despliegue local.
- Chatbot de entretenimiento en terminal: con `llama-cli -m silly-360m-q4_k_m.gguf -cnv` o `ollama run opensilly/silly:360m` se obtiene un asistente conversacional ligero para uso ludico sin coste de API.
- Prototipado de interfaces conversacionales: permite validar UX de chat y plantillas de sistema en un entorno controlado antes de migrar a modelos mayores.
- Pruebas de cuantizacion y benchmarking en hardware modesto: el tamano reducido permite medir latencias y throughput en portatiles, Raspberry Pi y dispositivos sin GPU dedicada.
- Base para comparativas de encuadernacion y empaquetado: util para evaluar diferencias de tamano y calidad entre Q4_K_M y Q8_0 en un modelo conocido.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks que el propio autor califica de "completamente no cientifica" y de parodia. Los valores son inventados o humoristicos y no deben considerarse resultados reales:

| Benchmark | Modelos frontier (referencia del autor) | Silly-360M (parodia) |
|---|---:|---:|
| SWE-bench Verified | ~80 % | 0,2 % |
| MMLU-Pro | ~89 % | 7,8 % |
| AIME26 | ~94 % | 2,5 % |
| GPQA Diamond | ~87 % | 3,1 % |
| Acknowledging Uncertainty | Alto | 0,0 % |

No se han publicado resultados de benchmarks en la informacion disponible que sean verificables. El modelo base SmolLM2-360M-Instruct cuenta con evaluaciones publicas en su propia model card, pero no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300 MB con Q4_K_M (258 MB de pesos mas overhead) y unos 420 MB con Q8_0 (369 MB de pesos mas overhead).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo sobradamente; tambien funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run opensilly/silly:360m`), wllama (navegador), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: temperature 0,85; top_p 0,9; top_k 40; repeat_penalty 1,15; repeat_last_n 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Silly-360M (GGUF) | 361,8 M | no disponible | Parodia; sin benchmarks reales | Apache-2.0 | HF, Ollama |
| SmolLM2-360M-Instruct | 361,8 M | no disponible | Evaluado por Hugging Face | Apache-2.0 | HF |
| Silly-135M (GGUF) | 135 M | no disponible | Sin benchmarks reales | Apache-2.0 | HF |
| Silly-500M (GGUF) | ~500 M | no disponible | Sin benchmarks reales | Apache-2.0 | HF |

Silly-360M es funcionalmente equivalente a SmolLM2-360M-Instruct salvo por el prompt de sistema y los metadatos. Frente a Silly-135M ofrece mayor tamano (~2,7x) y frente a Silly-500M es algo menor y supuestamente menos capaz en idiomas (Silly-500M se anuncia como multilingue, Silly-360M solo en ingles).

## Limitaciones y advertencias

- El modelo no ha sido entrenado ni ajustado respecto a SmolLM2-360M-Instruct; cualquier limitacion del modelo base (alucinaciones, sesgos y errores factuales) permanece intacta.
- Con solo 360M parametros, la calidad en razonamiento, codigo, matematicas y conocimiento factual es muy baja comparada con modelos de varios miles de millones de parametros.
- El prompt de sistema se ha parcheado para que el modelo se identifique como "Silly AI"; esto puede contaminar respuestas y complicar la trazabilidad de la fuente real del modelo.
- La model card no proporciona informacion sobre la longitud de contexto efectiva, ni sobre el dataset de entrenamiento subyacente.
- Soporte exclusivo de ingles; no hay declaracion de capacidades multilingues.
- Uso previsto exclusivamente de entretenimiento; no debe emplearse en contextos medicos, legales, financieros, de seguridad ni como fuente de asesoramiento real.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos de la licencia original de SmolLM2-360M-Instruct y atribuir correctamente a Hugging Face como autor del modelo base.
- Los benchmarks publicados en la model card son parodicos y no sirven como referencia tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSilly/Silly-360M-GGUF
- Demo web: https://opensilly.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Variante Lite: https://huggingface.co/OpenSilly/Silly-135M-GGUF
- Variante Big: https://huggingface.co/OpenSilly/Silly-500M-GGUF
- X / Twitter: https://x.com/opensillycom
- Contacto: https://opensilly.com/contact
