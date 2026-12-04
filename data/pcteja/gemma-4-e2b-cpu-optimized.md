# pcteja/Gemma-4-E2B-CPU-Optimized

## Resumen

Gemma-4-E2B-CPU-Optimized es un perfil de serving reproducible publicado por pcteja (Teja Piepur Chakravarthi) sobre el checkpoint oficial google/gemma-4-E2B-it de Google DeepMind. El repositorio no contiene pesos nuevos, adaptadores ni un fine-tune: es un paquete de scripts de benchmark y resultados en crudo que documenta como exprimir la inferencia en CPU de un modelo Gemma 4 de la familia E2B cuantizado en Q4_0 mediante llama.cpp y decodificacion especulativa multi-token (MTP) con un drafter emparejado.

El problema que aborda es la latencia en entornos sin GPU. Sobre un host Intel Xeon Platinum 8573C con 9,7 GiB de RAM y sin GPU expuesta, el perfil optimizado (ocho hilos mas MTP con drafter Q4_0) reduce la mediana de tiempo hasta el primer texto visible de 333,7 ms a 238,6 ms (28,5% menos) y la mediana de respuesta completa de 2.928,6 ms a 1.797,6 ms (38,6% menos) frente a un baseline de cuatro hilos sin drafter. Adicionalmente, un arnes de voz con Piper mide el tiempo hasta el primer PCM sintetizado, con una mejora del 9,5% al arrancar la sintesis en cuanto hay primera frase.

La relevancia actual es practica: demuestra un flujo de voz local y offline (LLM en CPU mas TTS) con metricas medidas de extremo a extremo y evidencia reproducible, un escenario tipico de asistentes embebidos, edge computing y despliegues con requisitos de privacidad. La ficha tecnica del modelo subyacente (arquitectura, parametros, contexto nativo) no se detalla en la model card; los datos que siguen se limitan a lo documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B de Google DeepMind; familia Gemma 4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens en la configuracion de benchmark (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q4_0 (target y drafter MTP); otras cuantizaciones no documentadas en la model card |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (inferencia via llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: reutiliza el checkpoint google/gemma-4-E2B-it y su asistente MTP publicados por Google DeepMind, con ficheros GGUF probados del repositorio ggml-org (revision fijada 2a8538c2e2d4687953a86c422c7c623cfd022880). El target Q4_0 ocupa aproximadamente 2,63 GiB y el drafter MTP opcional unos 56,5 MiB. La inferencia se ejecuta con llama.cpp b12973 (commit 59b716523) mediante llama-server.

La innovacion tecnica del perfil es la decodificacion especulativa multi-token: un modelo borrador emparejado propone tokens que el modelo objetivo verifica, acelerando la generacion en CPU. El benchmark usa un unico request en vuelo, contexto de 512 tokens, temperatura 0, razonamiento desactivado, cache de prompt a nivel de request desactivada, limite de 48 tokens de salida y un calentamiento por perfil. Las siete respuestas de texto del perfil optimizado coincidieron exactamente con el baseline a temperatura 0, lo que confirma que la aceleracion no altera la salida. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles orientada a respuestas cortas habladas (limite de 48 tokens en el benchmark).
- Decodificacion especulativa con drafter MTP para reducir latencia en CPU.
- Integracion con sintesis de voz local mediante Piper (voz en_US-lessac-low), permitiendo un pipeline texto-a-voz completamente offline.
- Inferencia offline una vez instaladas dependencias y ficheros de modelo, sin llamadas a servicios externos.
- Perfil de serving reproducible con scripts de benchmark y resultados en crudo (screen.json, holdout.json, voice.json).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio de entrada, modo thinking ni multilingue; el autor limita explicitamente el alcance a respuestas habladas cortas en ingles.

## Casos de uso

- Asistentes de voz locales y offline: el perfil combina Gemma 4 E2B en CPU con Piper para generar respuestas habladas sin conexion, adecuado para dispositivos con requisitos de privacidad o entornos sin red.
- Edge computing sin GPU: el target Q4_0 de 2,63 GiB y el drafter de 56,5 MiB caben en hosts con unos pocos GiB de RAM, como el Xeon con 9,7 GiB del benchmark, permitiendo servir un LLM en hardware de servidor sin acelerador.
- Prototipado de latencia en CPU: los scripts de benchmark permiten medir tiempo hasta primer token y respuesta completa en el propio host, comparando perfiles de hilos y decodificacion especulativa antes de fijar una configuracion de produccion.
- Kioscos y terminales de atencion con respuestas cortas: el limite de 48 tokens y la temperatura 0 encajan con respuestas deterministas y breves para consultas frecuentes.
- Sistemas de accesibilidad con feedback de voz: la sintesis anticipada al detectar la primera frase reduce el tiempo hasta el primer audio, util en interfaces donde la percepcion de rapidez importa mas que la respuesta completa.
- Reproducibilidad de experimentos de serving: el repositorio fija revisiones, versiones de llama.cpp y semillas de configuracion, sirviendo como base para auditorias internas de rendimiento en CPU.
- Evaluacion de decodificacion especulativa: permite comparar baseline de cuatro hilos sin drafter frente a ocho hilos con MTP manteniendo salidas identicas a temperatura 0.

## Benchmarks y rendimiento

| Metrica en CPU caliente | Baseline | Optimizado | Variacion | Muestra |
|---|---:|---:|---:|---|
| Mediana de tiempo hasta primer texto visible | 333,7 ms | 238,6 ms | -28,5% | 7 prompts |
| Mediana de tiempo hasta respuesta completa | 2.928,6 ms | 1.797,6 ms | -38,6% | 7 prompts |
| Mediana de transcripcion hasta primer PCM sintetizado | 2.823,4 ms | 2.555,6 ms | -9,5% | 6 transcripciones emparejadas |

Notas del benchmark: baseline con cuatro hilos y sin drafter; optimizado con ocho hilos y MTP con drafter Q4_0 emparejado. Host Intel Xeon Platinum 8573C, Linux x86-64, 9,7 GiB de RAM, sin GPU. Se observo un caso atipico de 14,45 s en la respuesta completa del perfil optimizado durante el cribado de configuraciones; en la comprobacion separada de siete prompts, la respuesta optimizada mas lenta fue 2,27 s frente a 3,34 s del baseline. El autor advierte que es una prueba de un solo host y no una garantia de latencia de cola. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM estimada: el target Q4_0 ocupa unos 2,63 GiB y el drafter MTP unos 56,5 MiB; el host de referencia usa 9,7 GiB de RAM totales.
- GPU: no se requiere GPU; el benchmark se ejecuto sin acelerador expuesto.
- CPU de referencia: Intel Xeon Platinum 8573C con ocho hilos en el perfil optimizado y cuatro en el baseline.
- Cabe en hardware consumer: por tamano de pesos (Q4_0 de 2,63 GiB) es viable en equipos de escritorio con RAM suficiente, aunque no se documentan pruebas en dichos equipos.
- Despliegue: llama.cpp b12973 con llama-server; sintesis de voz con piper-tts 1.9.0 y la voz en_US-lessac-low.
- Latencia: medianas de 238,6 ms hasta primer texto y 1.797,6 ms hasta respuesta completa en el host de referencia; no se documentan datos de throughput ni concurrencia.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria (Gemma 4 E2B sin optimizar, otros modelos pequenos en GGUF para CPU) mas alla del baseline interno del propio benchmark.

| Modelo | Parametros | Contexto | Latencia (mediana, respuesta completa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-CPU-Optimized (perfil MTP, 8 hilos) | no disponible | 512 tokens en benchmark | 1.797,6 ms | apache-2.0 | Hugging Face (perfil y scripts) |
| Baseline Gemma 4 E2B (4 hilos, sin drafter) | no disponible | 512 tokens en benchmark | 2.928,6 ms | apache-2.0 | ggml-org/gemma-4-E2B-it-GGUF |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No contiene pesos nuevos ni fine-tune: cualquier mejora de calidad respecto al modelo base no esta soportada por este repositorio.
- Prueba de un solo host con siete prompts de texto y seis transcripciones de voz; no hay garantias de latencia de cola (se observo un caso de 14,45 s).
- No se miden concurrencia, throughput, robustez conversacional, calidad amplia ni rendimiento en otras plataformas de hardware.
- El alcance linguistico documentado es solo ingles; no hay validacion multilingue.
- La medicion de voz termina en el primer PCM generado: no incluye captura de microfono, deteccion de turno, reconocimiento de voz, buffering de dispositivo ni reproduccion, por lo que no equivale a latencia extremo a extremo de extremo de habla a respuesta audible.
- El Space publico solo explora resultados grabados y reproduce un audio sintetizado; no ejecuta Gemma ni transcribe microfono.
- Riesgo de alucinacion y sesgos del modelo base: no evaluados en este repositorio.
- La licencia apache-2.0 se aplica al perfil y scripts; los activos upstream (Gemma 4 E2B, GGUF de ggml-org, Piper) se descargan por separado y conservan sus propios terminos, que deben revisarse antes de uso comercial.

## Enlaces

- Repositorio del perfil: https://huggingface.co/pcteja/Gemma-4-E2B-CPU-Optimized
- Space interactivo: https://huggingface.co/spaces/pcteja/Gemma-4-E2B-CPU-Lab
- GGUF upstream fijado: https://huggingface.co/ggml-org/gemma-4-E2B-it-GGUF/tree/2a8538c2e2d4687953a86c422c7c623cfd022880
- Model card upstream: https://huggingface.co/google/gemma-4-E2B-it
- llama.cpp b12973: https://github.com/ggml-org/llama.cpp/releases/tag/b12973
- Piper (API Python): https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/API_PYTHON.md
