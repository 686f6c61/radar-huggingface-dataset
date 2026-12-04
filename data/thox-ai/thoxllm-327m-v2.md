# Thox-ai/ThoxLLM-327M-v2

## Resumen

ThoxLLM-327M-v2 es un modelo de lenguaje de 324 millones de parametros (327M nominales) desarrollado desde cero por THOX.ai LLC, una empresa que comercializa una familia de dispositivos de inferencia local (ThoxAir, ThoxMini, ThoxClip, ThoxUltra y ThoxKey). Se trata de un decoder transformer de tipo decoder-only con atencion GQA, normalizacion RMSNorm, embeddings rotatorios (RoPE) y feed-forward SwiGLU, empaquetado en bfloat16 con embeddings atados y una ventana de contexto maxima de 2048 tokens.

El modelo se publica como checkpoint de investigacion dentro de la linea de modelos pequenos de THOX y esta disenado explicitamente para exportacion limpia a GGUF, de modo que pueda ejecutarse en llama.cpp y Ollama sobre hardware de gama baja. Su interes practico radica en ser un modelo completamente abierto (Apache-2.0), entrenado sin modelo base externo y orientado a inferencia en dispositivo, no a competicion en benchmarks de razonamiento.

No se ha publicado ningun resultado de la evaluacion interna GATE49 de THOX para este checkpoint, y la model card lo califica como base model de estilo completion con fiabilidad factologica y de razonamiento limitada. La relevancia actual es la de un artefacto reproducible y ligero para experimentacion local, no la de un asistente alineado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con atencion GQA, RMSNorm, RoPE y FFN SwiGLU (decoder custom `thoxllm`) |
| Parametros totales | 324.162.560 (nominal 327M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF en repositorio separado (p. ej. Q4_K_M); pesos originales en bfloat16 |
| Idiomas soportados | Ingles (entrenamiento mayoritariamente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 648.339.368 bytes) y GGUF en `Thox-ai/ThoxLLM-327M-v2-GGUF` |

Detalles adicionales de arquitectura: 20 capas, hidden size 1024, 16 cabezas de atencion, 8 cabezas KV (GQA), dimension intermedia FFN de 3413, vocabulario de 50.304 tokens, embeddings atados y dtype bfloat16.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico de 20 capas con hidden size 1024. Usa atencion multi-cabeza con query grouping (16 cabezas de query y 8 de clave/valor), lo que reduce el coste de memoria de la cache KV en inferencia. La normalizacion es RMSNorm y la posicion se codifica mediante RoPE. El bloque feed-forward emplea SwiGLU con dimension intermedia de 3413 y los embeddings de entrada y salida estan atados, lo que reduce el recuento de parametros y el tamano del checkpoint. El vocabulario es de 50.304 tokens y el contexto maximo declarado es de 2048 tokens.

El entrenamiento se realizo desde cero por THOX.ai LLC, sin modelo base externo, como parte de su linea de investigacion de modelos pequenos. La model card no especifica el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo fases de RLHF, DPO o ajuste por instrucciones; esos datos figuran como no disponibles. Tampoco se documenta ninguna innovacion de decodificacion (decodificacion especulativa, atencion lineal u otras). La innovacion declarada es de empaquetado: un decoder propio pensado para exportacion limpia a GGUF y ejecucion en el stack THOX (ThoxOS, MeshStack, Ollama).

## Capacidades

- Generacion de texto autoregresiva en estilo completion, orientada a continuar prompts mas que a seguir instrucciones complejas.
- Razonamiento basico y respuesta factologica de corto alcance, limitados por el tamano de 327M parametros.
- Generacion de codigo y texto tecnico sencillo, sin garantias de correccion en tareas largas.
- Soporte de tool calling / function calling: no disponible segun la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta disenado ni evaluado para ello.
- Capacidades multilingues: limitadas al ingles; el rendimiento en otros idiomas es inferior segun la propia model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion local en dispositivo mediante GGUF y Ollama, con integracion en el stack THOX.

## Casos de uso

- Autocompletado y generacion de texto en dispositivo: el modelo cabe en 0,60 GB sin cuantizar y en menos con GGUF Q4_K_M, por lo que puede ejecutarse en dispositivos THOX con 2 GB o mas de presupuesto de memoria para modelos, ofreciendo generacion de texto sin conexion.
- Prototipado de pipelines de inferencia local: sirve como modelo de referencia para validar exportacion a GGUF, carga en llama.cpp u Ollama y medicion de latencia antes de pasar a modelos mayores del mismo stack.
- Generacion de texto creativo corto y plantillas: con contexto de 2048 tokens puede producir parrafos, descripciones y borradores en ingles para herramientas de escritura asistida de bajo coste computacional.
- Filtrado y clasificacion de texto por continuacion: al ser un modelo base de estilo completion, puede emplearse para puntuar o completar secuencias en tareas de preprocesado, siempre con validacion posterior.
- Educacion e investigacion sobre entrenamiento desde cero: al ser Apache-2.0 y estar entrenado sin modelo base, es util para estudiar el comportamiento de modelos pequenos, curvas de perdida y tecnicas de arquitectura (GQA, SwiGLU, RMSNorm) en entornos con recursos limitados.
- Componente embebido en aplicaciones de escritorio o IoT con requisitos de privacidad: al ejecutarse en el host o en dispositivo sin enviar datos a la nube, encaja en escenarios donde la residencia del dato es un requisito, con la advertencia de que no es un asistente alineado para seguridad.
- Generacion de borradores en ingles para revision humana: util en flujos donde un humano revisa la salida, dado que la model card advierte de baja fiabilidad factologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultado GATE49 publicado para este modelo y no incluye cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,60 GB con pesos en bfloat16 sin cuantizar; menos de 0,5 GB con GGUF Q4_K_M (estimacion a partir del tamano del checkpoint, no medida en dispositivo).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; el modelo es viable en CPU. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (GTX 1050 Ti en adelante, RTX 20/30/40, integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp y Ollama mediante el build GGUF `Thox-ai/ThoxLLM-327M-v2-GGUF`; carga de safetensors mediante el paquete `thoxllm` de THOX (el `config.json` no incluye clave `architectures`, por lo que `AutoModel` de transformers puede no cargarlo). vLLM y TGI no estan documentados para esta arquitectura.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.
- Ajuste por dispositivo THOX (calculado por el autor a partir del tamano de fichero): ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB y ThoxUltra 16 GB admiten los pesos sin cuantizar; ThoxKey requiere un host con 4 GB o mas de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxLLM-327M-v2 | 324M | 2048 | Apache-2.0 | Hugging Face, GGUF para Ollama | Arquitectura custom `thoxllm`, sin benchmarks publicados, solo ingles |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Hugging Face, GGUF, Ollama | Contexto mucho mayor, multilingue, benchmarks publicados |
| SmolLM2-360M | 362M | 8192 | Apache-2.0 | Hugging Face, GGUF, Ollama | Entrenado con datos abiertos documentados, benchmarks publicados, multilingue parcial |
| TinyLlama-1.1B | 1,1B | 2048 | Apache-2.0 | Hugging Face, GGUF, Ollama | Mayor capacidad, requiere mas memoria; contexto equivalente |

La comparativa se basa en caracteristicas publicas de cada modelo; no se dispone de resultados de benchmarks de ThoxLLM-327M-v2 para contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo base de 327M parametros: comportamiento de completion, razonamiento limitado y baja fiabilidad factologica; requiere verificacion humana de las respuestas importantes.
- Sesgos: refleja los sesgos del corpus de entrenamiento, mayoritariamente en ingles; no se documenta ninguna fase de alineacion o mitigacion de sesgos.
- Riesgo de alucinacion elevado por el tamano reducido y la ausencia de RLHF/DPO documentado.
- Limitacion de idioma: calidad inferior fuera del ingles; el modelo solo declara soporte de ingles.
- Limitacion de contexto: 2048 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card excluye explicitamente usos medicos, legales, financieros, de seguridad critica y el control no supervisado de dispositivos fisicos sin paso de confirmacion.
- No es un asistente alineado para seguridad salvo que se despliegue detras de las guardas de THOX.
- Compatibilidad: arquitectura custom sin clave `architectures` en `config.json`; los cargadores estandar pueden fallar con los safetensors y es necesario usar el paquete `thoxllm` o el build GGUF.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas de tamano similar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxLLM-327M-v2
- Build GGUF: https://huggingface.co/Thox-ai/ThoxLLM-327M-v2-GGUF
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catalogo de modelos THOX: https://www.thox.ai/models
- Programa para desarrolladores ThoxDevs: https://www.thox.ai/developers
- Sitio de THOX: https://www.thox.ai
