# Thox-ai/ThoxClip-Mind-1.5B

## Resumen

ThoxClip-Mind-1.5B es un paquete de despliegue publicado por Thox-ai sobre los pesos upstream de Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo entrenado por Thox: la model card indica explicitamente que "THOX did not train these weights". El repositorio de Hugging Face contiene unicamente el empaquetado (Modelfile de Ollama, manifest.json y un knowledge pack en JSONL), mientras que el modelo ejecutable se distribuye a traves de Ollama, que descarga la capa base fijada por digest desde el publicador original.

El objetivo declarado es el soporte a la decision en dispositivo ("on-device decision support") dentro del ecosistema de dispositivos Thox (ThoxAir, ThoxMini, ThoxClip, ThoxUltra, ThoxKey). La configuracion anade un perfil de sistema y un knowledge pack versionado (v0.1, 8 entradas publicas verificadas) para respuestas fundamentadas por recuperacion. La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-1.5B, con 1.5B parametros y contexto de 32.768 tokens en el modelo base.

Su relevancia es limitada pero concreta: ejemplifica un patron de "configuracion, no entrenamiento" para despliegue local-first en hardware modesto (1,37 GB de RAM en CPU, 0 GB de VRAM), con metricas de rendimiento declaradas y reproducibles (20,87 tok/s en generacion larga). Es util como referencia de empaquetado y evaluacion, no como modelo de proposito general competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); empaquetado como Modelfile de Ollama |
| Parametros totales | 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la evaluacion declarada; el base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens (no confirmado en esta configuracion) |
| Tipos de cuantizacion | Build por defecto de Ollama (clase Q4, 986 MB / 0,99 GB); no se detallan otras variantes |
| Idiomas soportados | Ingles (`en`); el base Qwen2.5 es multilingue, pero la configuracion declara solo ingles |
| Licencia | Apache-2.0 (heredada del base); elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama (capa base fijada por digest + capa de perfil); sin safetensors ni GGUF publicados en el repo |

## Arquitectura y entrenamiento

No hay entrenamiento. El modelo reutiliza los pesos de Qwen/Qwen2.5-1.5B-Instruct, obtenidos via la etiqueta `qwen2.5:1.5b` de Ollama y fijados en tiempo de build al digest `65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b`. La "customizacion" consiste en un perfil de sistema embebido en el Modelfile y el THOX Knowledge Pack v0.1 (8 entradas publicas verificadas en JSONL, 4.652 bytes) para respuestas fundamentadas por recuperacion. No se declaran datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas propias.

El repositorio de Hugging Face (0,0 GB) contiene solo el empaquetado: `Modelfile` (451 B), `manifest.json` (387 B) y `thox-knowledge-v0.1.jsonl` (4.652 B), con sus correspondientes SHA-256. El modelo publicado en Ollama, `Thox-ai/thoxclip-mind-1.5b`, ocupa 0,99 GB en la etiqueta por defecto y reutiliza la capa base fijada mas la capa de perfil.

## Capacidades

- Generacion de texto en ingles para soporte a la decision en dispositivo, con respuestas cortas y de formato largo.
- Respuestas fundamentadas por recuperacion cuando se le suministra contexto del knowledge pack (7/8 topicos respondidos con hechos del pack en la evaluacion declarada).
- Comportamiento de rechazo ante trampas de topologia fabricada: el modelo declino confirmar una topologia inventada.
- Respuestas de enrutamiento etiquetadas como recomendacion (local primero, nube solo con consentimiento explicito), no como afirmacion de estado en vivo.
- Ejecucion local y offline mediante el endpoint local de Ollama; funciona de forma autonoma sin el runtime THOX.
- Descubrimiento MeshStack y ejecucion autorizada solo si se anade el runtime opcional de THOX (no incluido en los pesos).
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Soporte a la decision en dispositivo: el modelo responde consultas operativas en hardware de clase 1.5B Q4, con 1,37 GB de RAM y sin GPU, adecuado para entornos con recursos muy limitados.
- Asistente local offline: al ejecutarse via `ollama run Thox-ai/thoxclip-mind-1.5b`, funciona sin conexion y sin enviar datos a la nube, lo que encaja en requisitos de privacidad estrictos.
- Respuestas fundamentadas sobre documentacion propia: con el knowledge pack v0.1 suministrado como contexto, responde sobre los 8 topicos verificados y declina inventar especificaciones de THOX cuando no hay contexto.
- Enrutamiento local-first etiquetado: util para recomendar ejecucion local frente a nube con consentimiento explicito, presentando la respuesta como recomendacion y no como estado en vivo.
- Despliegue en dispositivos Thox: la tabla de encaje indica que la build de 986 MB cabe en ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB, ThoxUltra 16 GB y en host con 4 GB+ de RAM (calculo por tamano de fichero, no medido en dispositivo).
- Referencia de empaquetado y evaluacion: sirve como plantilla reproducible para publicar configuraciones sobre modelos upstream con Modelfile, manifest y knowledge pack versionado, con metricas declaradas y condiciones de evaluacion explicitas.
- Pruebas de humo y validacion de perfil: las 3/3 preguntas de humo respondidas de forma coherente y ajustada al perfil permiten usarlo en pipelines de verificacion de configuraciones antes de desplegar en flota.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de formato largo | 20,87 tok/s | CPU-only x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens, medido 2026-10-31 |
| Respuestas cortas | 21,5–30,7 tok/s | Mismo host, conjunto de humo |
| Huella de memoria en carga | 1,37 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Preguntas de humo de fabrica | 3/3 coherentes y ajustadas al perfil | Conjunto de humo |
| Fundamentacion con Knowledge Pack v0.1 | 7/8 topicos con hechos del pack | Pasaje suministrado, una pregunta por topico |
| Trampa de topologia fabricada | Rechazada (no confirmada) | Prueba adversarial declarada |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada | Local primero, nube con consentimiento explicito |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuracion medida (ejecucion en CPU); la build por defecto de Ollama ocupa 986 MB en disco.
- RAM: 1,37 GB en carga segun la evaluacion declarada; se recomienda host con 4 GB+ de RAM para ThoxKey.
- GPU recomendadas: no se declaran; la evaluacion se realizo en CPU-only x86_64 (4 vCPU / 8 GB). Cualquier GPU consumer moderna puede alojar un modelo de 1.5B en Q4, pero no hay datos medidos.
- Encaje en dispositivos Thox (calculado por tamano de fichero, no medido en dispositivo): ThoxAir 4 GB (presupuesto 2 GB) cabe; ThoxMini 12 GB y ThoxClip 12 GB (presupuesto 7 GB) cabe; ThoxUltra 16 GB (presupuesto 10 GB) cabe; ThoxKey host-run con 4 GB+ de RAM.
- Opciones de despliegue: Ollama (via `ollama run Thox-ai/thoxclip-mind-1.5b` o build local con `ollama create`); no se declaran soportes de vLLM, llama.cpp, TGI ni otros.
- Latencia y throughput: 20,87 tok/s en generacion larga y 21,5–30,7 tok/s en respuestas cortas, medidos en el host CPU descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxClip-Mind-1.5B | 1.5B | 8.192 en evaluacion (base hasta 32.768) | Apache-2.0 | Ollama + empaquetado en HF | Configuracion sobre Qwen2.5-1.5B-Instruct; sin entrenamiento propio; solo ingles declarado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache-2.0 | HF, Ollama, multiples runtimes | Modelo base upstream; multilingue; sin perfil ni knowledge pack |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache-2.0 | HF, Ollama | Mayor capacidad de razonamiento y recall a costa de mas memoria |
| Llama 3.2 1B Instruct | 1B | 128.000 | Llama 3.2 Community License | HF, Ollama | Alternativa de tamano similar con contexto mucho mayor y licencia con restricciones |

## Limitaciones y advertencias

- Razonamiento y recall materialmente limitados por el tamano de 1.5B; la propia model card advierte de tratarlo en consecuencia.
- La fundamentacion medida es 7/8 topicos con pasaje suministrado; sin contexto, el modelo debe declarar que no lo tiene en lugar de inventar especificaciones de THOX.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como "uncensored".
- Idioma declarado: solo ingles; el multilingueismo del base Qwen2.5 no esta confirmado en esta configuracion.
- Contexto evaluado de 8.192 tokens, inferior al maximo del base (32.768); no se confirma el contexto efectivo de la configuracion.
- Las acciones externas requieren autorizacion del runtime; los pesos por si solos nunca proporcionan enrutamiento en vivo ni acceso a la malla MeshStack.
- "Not qualified on device hardware": es una configuracion objetivo, no validada en hardware de dispositivo; el encaje en dispositivos Thox es calculado por tamano de fichero, no medido.
- Licencia Apache-2.0 heredada del base; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) tienen titularidad de THOX y conviene revisar sus terminos para uso comercial.
- Riesgo de alucinacion presente como en cualquier modelo de 1.5B; el knowledge pack v0.1 es minimo (8 entradas) y no cubre dominios fuera de el.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Mind-1.5B
- Ollama: https://ollama.com/Thox-ai/thoxclip-mind-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
