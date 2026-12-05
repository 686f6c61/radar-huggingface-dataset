# yGifoom/Qwen3.5-2B-Wilo-500-GGUF-LoRA

## Resumen

Qwen3.5-2B-Wilo-500-GGUF-LoRA es un adaptador LoRA publicado por el usuario yGifoom sobre el modelo base Qwen3.5-2B en formato GGUF (concretamente la variante Q4_K_M del repositorio unsloth/Qwen3.5-2B-GGUF). No se trata de un modelo completo, sino de un adaptador de bajo rango que debe cargarse junto al modelo base exacto indicado por el autor para funcionar. El adaptador está orientado a "Wilo", un asistente de responsabilidad en la navegación web que se ejecuta en el propio dispositivo del usuario.

El adaptador se ha entrenado sobre 500 ejemplos sinteticos de extension de tiempo, y su evaluacion se realiza mediante escenarios de tipo cuaderno de trabajo de un solo turno calificados por humanos. Es, por tanto, un ajuste muy especializado y de proposito estrecho, no un modelo de uso general.

Su relevancia practica es limitada y experimental: el repositorio no registra descargas ni interacciones, el tamano declarado es de 0.0 GB y la informacion publica sobre arquitectura, datos de entrenamiento y benchmarks es practicamente inexistente. Resulta util unicamente como ejemplo de adaptador LoRA sobre un modelo pequeno (2B) desplegado en local con soporte de LoRA en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre Qwen3.5-2B (transformer, arquitectura del base no detallada) |
| Parametros totales | 417.792 (dato del adaptador reportado en safetensors); el modelo base es de 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en GGUF; base recomendado Q4_K_M (Qwen3.5-2B-Q4_K_M.gguf) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo wilo-500-lora.gguf, cargado junto al base GGUF) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre Qwen3.5-2B en su variante GGUF del repositorio unsloth/Qwen3.5-2B-GGUF, revision f6d5376be1edb4d416d56da11e5397a961aca8ae, y debe cargarse con escala LoRA 1 junto al archivo Qwen3.5-2B-Q4_K_M.gguf. El adaptador cuenta con 417.792 parametros segun los metadatos del repositorio, un volumen coherente con un ajuste de bajo rango de proposito muy especifico.

El entrenamiento se realizo sobre 500 ejemplos sinteticos de extension de tiempo (time-extension examples) en el contexto del asistente Wilo. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion descrita se basa en escenarios de cuaderno de trabajo de un solo turno calificados por humanos. El autor publica el SHA-256 del adaptador (2ec16a047229ec1362daa7162d5b9cb34d8246c4d820f7413b891f25af33dc99) para verificacion de integridad.

## Capacidades

- Ajuste especializado en el comportamiento de Wilo: gestion de peticiones de extension de tiempo en un asistente de responsabilidad de navegacion.
- Generacion de texto heredada del modelo base Qwen3.5-2B, aunque el adaptador esta afinado para el dominio concreto.
- Razonamiento de un solo turno segun el esquema de evaluacion descrito (escenarios de cuaderno de trabajo).
- Ejecucion en local: el formato GGUF y el soporte de LoRA en tiempo de inferencia permiten desplegarlo en el dispositivo del usuario.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de responsabilidad en navegacion web: el adaptador esta disenado para gestionar solicitudes de extension de tiempo dentro de la aplicacion Wilo, ejecutandose en el propio dispositivo del usuario mediante un runtime GGUF con soporte de LoRA.
- Prototipado de adaptadores LoRA sobre modelos pequenos: sirve como referencia practica para cargar un adaptador GGUF junto a un base de 2B en local, con instrucciones explicitas de revision y archivo base.
- Investigacion sobre ajuste con datos sinteticos: los 500 ejemplos sinteticos de extension de tiempo permiten estudiar el efecto de un ajuste de bajo rango muy pequeno sobre un comportamiento acotado.
- Evaluacion de pipelines de moderacion de tiempo de pantalla: el modelo puede integrarse en flujos que deciden si conceder o denegar extensiones de tiempo en funcion del contexto de navegacion.
- Despliegue en entornos con recursos limitados: al apoyarse en un base de 2B cuantizado en Q4_K_M, es viable en equipos de consumo sin GPU dedicada de gama alta.
- Experimentacion con runtimes GGUF que soportan LoRA: util para validar la carga de adaptadores en herramientas locales y comparar el comportamiento con y sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada son escenarios de cuaderno de trabajo de un solo turno calificados por humanos, sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un base de 2B en Q4_K_M, la huella de pesos ronda los pocos GB, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible. Por el tamano del base (2B cuantizado), es probable que funcione en GPU de consumo, pero no se aportan datos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el base de 2B en Q4_K_M, aunque no se especifica.
- Opciones de despliegue: runtime GGUF con soporte de LoRA, cargando wilo-500-lora.gguf junto a Qwen3.5-2B-Q4_K_M.gguf del repositorio unsloth/Qwen3.5-2B-GGUF (revision f6d5376be1edb4d416d56da11e5397a961aca8ae) con escala LoRA 1.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Wilo-500-GGUF-LoRA | 417.792 (adaptador) sobre base 2B | no disponible | apache-2.0 | GGUF (LoRA) | Ajuste especializado en Wilo, 500 ejemplos sinteticos |
| Qwen3.5-2B (base, via unsloth GGUF) | 2B | no disponible | no disponible en esta ficha | GGUF | Modelo base sin el ajuste de comportamiento |
| Otros adaptadores LoRA comunitarios sobre Qwen3.5-2B | variable | no disponible | variable | GGUF / safetensors | No disponible comparativa concreta |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargarse junto al base exacto (Qwen3.5-2B-Q4_K_M.gguf, revision f6d5376be1edb4d416d56da11e5397a961aca8ae) y con escala LoRA 1; otra combinacion puede degradar el comportamiento.
- Entrenado con solo 500 ejemplos sinteticos: alta probabilidad de sobreajuste al dominio de extension de tiempo y escasa generalizacion fuera de el.
- Evaluacion limitada a escenarios de un solo turno: el comportamiento en conversaciones multi-turno no esta validado.
- Sin datos publicados sobre sesgos, alucinacion, idiomas o contexto maximo; no se puede garantizar un uso en produccion sin evaluacion propia.
- Repositorio sin descargas ni interacciones y sin tamano de archivos verificable (0.0 GB declarado): conviene verificar la integridad mediante el SHA-256 publicado antes de usarlo.
- Licencia apache-2.0 en el adaptador, pero las condiciones del modelo base deben comprobarse por separado antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/yGifoom/Qwen3.5-2B-Wilo-500-GGUF-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Revision del base: f6d5376be1edb4d416d56da11e5397a961aca8ae
