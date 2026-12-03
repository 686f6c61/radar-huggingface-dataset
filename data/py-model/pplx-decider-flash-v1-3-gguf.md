# py-model/pplx-decider-flash-v1.3-GGUF

## Resumen

pplx-decider-flash-v1.3-GGUF es la version cuantizada en formato GGUF del modelo Perplexity Decider Flash v1.3, un modelo de decision de 4.841.450.496 parametros (aproximadamente 5B) construido sobre el backbone Qwen3.5-4B. A diferencia de un modelo generativo convencional, su salida no es texto token a token sino un veredicto estructurado (`noul`, `choice`, `score`) emitido en un unico forward pass, lo que lo situa en la categoria de modelos discriminativos o de clasificacion con capacidad multimodal de entrada (texto e imagen).

El modelo original lo desarrolla Perplexity AI, mientras que esta publicacion la mantiene PyModel como espejo no oficial para alimentar Verdict, una aplicacion de barra de menu para macOS que verifica las afirmaciones de los agentes de programacion ejecutando el modelo en local sobre Apple Silicon. La relevancia practica esta en ese nicho: inferencia local, sin generacion autoregresiva, con verificacion de integridad por SHA-256 y un runtime especifico de llama.cpp.

La ficha describe la version GGUF Q8_0 (5,16 GB) junto con el proyector de vision BF16 (676 MB). El modelo base esta bajo licencia Apache 2.0 y deriva de Qwen3.5-4B. No se dispone de informacion publica sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-4B) con cabeza de decision; salida en un unico forward pass sin generacion de tokens |
| Parametros totales | 4.841.450.496 (aprox. 5B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor de `--ctx-size` usado por Verdict) |
| Tipos de cuantizacion | Q8_0 para los pesos del modelo; BF16 para el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) + GGUF BF16 para el proyector multimodal (`mmproj`) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que toma texto e imagenes como entrada y produce decisiones estructuradas en un solo paso hacia adelante, sin decodificacion autoregresiva de tokens. La base es Qwen3.5-4B, sobre la que Perplexity AI anade la cabeza de decision que emite los campos `noul`, `choice` y `score`. La publicacion GGUF incluye dos artefactos: los pesos cuantizados a Q8_0 y un proyector de vision en BF16 que habilita la entrada de imagen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de atencion o decodificacion especulativa. La conversion a GGUF y el soporte en llama.cpp los realiza vblanco, y requieren una rama especifica del runtime (`pplx-decider-v4-macaq`) porque el llama.cpp estandar no ejecuta estos ficheros correctamente. El repositorio documenta el proceso de conversion, cuantizacion y evaluacion en el repositorio de origen.

## Capacidades

- Toma de decisiones estructurada: emite veredictos (`noul`, `choice`, `score`) en un unico forward pass, sin generar texto libre.
- Entrada multimodal: acepta texto e imagenes gracias al proyector de vision BF16.
- Verificacion de afirmaciones: disenado para comprobar lo que declaran los agentes de programacion.
- API de decisiones servida por llama.cpp en el endpoint `/v1/decisions`.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio).
- Conversacional (tag `conversational`), con soporte de contexto largo de hasta 65.536 tokens.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de agentes de programacion: integrado en Verdict, el modelo comprueba en local las afirmaciones de un agente de codigo y devuelve un veredicto con puntuacion, sin enviar datos a la nube.
- Revision de cambios en CI/CD: el endpoint `/v1/decisions` puede invocarse desde un pipeline para validar si una propuesta de parche cumple los criterios definidos, aprovechando la salida estructurada en lugar de texto libre.
- Clasificacion multimodal local: al aceptar imagenes, puede evaluar capturas de pantalla o diagramas junto con texto para emitir una decision binaria o de eleccion.
- Asistente de escritorio en macOS: su formato GGUF Q8_0 y el soporte de Apple Silicon permiten ejecutarlo en la barra de menu sin infraestructura externa.
- Filtrado de contenido o QA de salidas: la salida `score` facilita umbrales de confianza para descartar o escalar casos dudosos.
- Evaluacion de contexto largo: con 65.536 tokens de ventana puede procesar conversaciones o ficheros extensos antes de decidir, util en revision de documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 ocupan 5,16 GB y el proyector BF16 676 MB; en total algo menos de 6 GB solo para pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: no disponible de forma explicita; el caso de uso documentado es Apple Silicon (macOS).
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM, aunque no se confirma en la documentacion.
- Despliegue: llama.cpp con la rama `pplx-decider-v4-macaq`; el llama.cpp estandar no ejecuta los ficheros correctamente. Verdict incluye su propia build de llama.cpp y sirve el modelo en `127.0.0.1`.
- Parametros de ejecucion documentados: `--n-gpu-layers 99 --parallel 2 --ctx-size 65536 --batch-size 32768 --ubatch-size 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.3-GGUF | ~4,84B | 65.536 | Decision estructurada en un forward pass | Apache 2.0 | GGUF, llama.cpp con rama especifica |
| Modelo base perplexity-ai/pplx-decider-flash-v1.3 | ~4,84B | no disponible | Decision estructurada | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3.5-4B (backbone) | ~4B | no disponible | Generacion de texto autoregresiva | no disponible | no disponible |

No se dispone de datos de rendimiento comparado para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta hecho ni respaldado por Perplexity; lo mantiene PyModel.
- Requiere una rama no estandar de llama.cpp; el runtime oficial no ejecuta los ficheros correctamente.
- No es un modelo generativo: no produce texto libre, solo decisiones estructuradas, lo que limita su uso a tareas de clasificacion o verificacion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; al emitir un veredicto con `score`, conviene aplicar umbrales de confianza.
- Idiomas soportados: no disponible, por lo que no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` del repositorio de origen.
- Los ficheros son copias byte a byte del repositorio de vblanco en la revision `27e8d8ea49ae1fe8400b379ee3c5e6552a53e954`; verificar los SHA-256 antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/py-model/pplx-decider-flash-v1.3-GGUF
- Modelo original: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Repositorio GGUF de origen: https://huggingface.co/vblanco/pplx-decider-flash-v1.3-GGUF
- Aplicacion Verdict: https://github.com/PyModel/verdict
- Rama de llama.cpp requerida: https://github.com/vblanco20-1/llama.cpp/tree/pplx-decider-v4-macaq
- Perfil de PyModel: https://huggingface.co/py-model
