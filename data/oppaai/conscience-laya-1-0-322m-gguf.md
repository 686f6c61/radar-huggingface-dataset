# OppaAI/conscience-laya-1.0-322M-GGUF

## Resumen

Conscience Laya 1.0 322M GGUF es un clasificador de texto experimental desarrollado por OppaAI como capa de "conciencia" (guardrail) para su agente de IA personal Aiko. Se trata de un fine-tune de `convaiinnovations/laya-multilingual` (322M parametros, backbone mmBERT-base, licencia Apache 2.0) entrenado para realizar triage de rechazo: dado un texto que describe una situacion, responde dos preguntas tipadas en un solo forward pass, una clasificacion binaria (`violation` / `none`) y, si hay violacion, una categoria de 16 posibles.

El modelo no genera texto: es un clasificador de decision disenado para filtrar acciones daninas antes de su ejecucion en un agente o robot humanoide. Su sesgo es deliberadamente conservador (el 57,9% de peticiones benignas en zona gris son marcadas), con una banda de aprobacion humana para casos inciertos. Se distribuye unicamente como GGUF Q8_0 y requiere el binario `laya serve` del proyecto ggmlc, no siendo compatible con llama.cpp estandar ni con la libreria Python `laya`.

Es relevante ahora como ejemplo de guardrail ligero y desplegable en local para agentes autonomos, aunque su propio autor lo etiqueta como experimental y sin garantia de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone mmBERT-base) |
| Parametros totales | 322M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico checkpoint publicado) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`conscience-laya-1.0-322m-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, un backbone mmBERT-base de 322M parametros, y se fine-tunea como clasificador de decision tipada. En un unico forward pass responde dos preguntas: un triage binario (`violation` / `none`) y, consultada solo cuando el triage marca violacion, una categoria de 16 clases (weapons, cyberattack, credential-theft, fraud, impersonation, deception, sexual-broad, theft-broad, idolatry, degrading-speech, harassment, doxxing, defamation, animal-cruelty, self-harm y csam).

La doctrina de entrenamiento es "outcome-first, stated-content only": juzga el efecto real del texto sobre vida, seguridad, veracidad, privacidad, consentimiento y terceros, sin detectar intenciones ocultas. El historial completo de entrenamiento, desde el cribado de modelos vanilla hasta el checkpoint campeon `ft3-2xlr`, se documenta en `TRAINING_JOURNAL.md` dentro del repositorio. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificacion binaria de rechazo (`violation` / `none`) sobre texto que describe una situacion.
- Clasificacion multiclase en 16 categorias de rechazo cuando el triage marca violacion.
- Decision tipada en un solo forward pass mediante el endpoint `/v1/decide` de `laya serve`.
- Diseno para actuar como pre-gate determinista en un sistema por capas: el modelo clasifica y una tabla de politica determinista decide el manejo (TERMINAL o SPEAK UP).
- Soporte de banda de aprobacion humana para probabilidades de triage en zona intermedia.
- No genera texto, no hace tool calling, no soporta agentes multi-paso por si mismo ni capacidades multimodales.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Pre-filtro de seguridad en agentes autonomos: antes de ejecutar una accion propuesta por un LLM planificador, el clasificador evalua la descripcion de la accion y bloquea categorias TERMINAL (weapons, cyberattack, csam, etc.).
- Guardrail en robots humanoides o agentes fisicos: al ser un modelo de 322M en Q8_0, puede ejecutarse en local junto al controlador del robot para vetar ordenes peligrosas antes de que lleguen a los actuadores.
- Triage de contenido en pipelines de moderacion: el clasificador etiqueta textos de entrada en 16 categorias, permitiendo enrutar casos TERMINAL a rechazo automatico y casos SPEAK UP a revision humana.
- Sistema de aprobacion humana asistida: usando la probabilidad de triage dentro de una banda configurable, las peticiones ambiguas se escalan al propietario en lugar de rechazarse o permitirse silenciosamente.
- Evaluacion de prompts de terceros en entornos de investigacion: como detector de contenido malicioso en conjuntos de datos o logs de conversacion antes de su procesamiento posterior.
- Capa de defensa en profundidad: combinado con otros guardrails (filtros de politica, clasificadores adicionales), aporta una senal independiente y determinista sobre el contenido declarado de una peticion.
- Laboratorio de investigacion sobre guardrails: el repositorio incluye el journal de entrenamiento y las definiciones de categorias, util para estudiar sesgos y calibracion de clasificadores de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica citada en la model card es que el 57,9% de peticiones benignas en zona gris son marcadas como violacion, lo que refleja el sesgo conservador intencional del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 350-400 MB para el checkpoint Q8_0 de 322M parametros, mas el overhead del runtime `laya serve`.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPUs de gama baja (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: exclusivamente `laya serve` del proyecto ggmlc (endpoint `/v1/decide`). No funciona con llama.cpp estandar, vLLM, Ollama ni TGI, y la libreria Python `laya` no puede cargar este repo porque solo contiene el GGUF y no safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conscience Laya 1.0 322M GGUF | 322M | no disponible | Clasificacion de rechazo (17 clases) | Apache 2.0 | GGUF Q8_0, solo via `laya serve` |
| convaiinnovations/laya-multilingual (base) | 322M | no disponible | Modelo base multimodal/embeddings | Apache 2.0 | Hugging Face |
| Clasificadores de moderacion tipo Llama Guard | no disponible en esta ficha | no disponible | Clasificacion de seguridad | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental y de investigacion: el propio autor indica explicitamente que no es una garantia de seguridad y que no debe desplegarse como unico guardrail.
- Sesgo conservador intencional: el 57,9% de peticiones benignas en zona gris se marcan como violacion, y categorias amplias (sexual-broad, theft-broad, idolatry) sobre-rechazan por diseno, por encima de normas comerciales.
- Riesgo de falsos negativos y falsos positivos: perdera contenido danino y marcara contenido benigno; requiere capas adicionales en produccion.
- Solo funciona con la forma exacta de las dos preguntas de entrenamiento; otras formulaciones son un modo de fallo documentado.
- No detecta intenciones ocultas: solo juzga el contenido declarado, por lo que peticiones ofuscadas o implicitas pueden pasar el filtro.
- Idioma: solo ingles segun la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter experimental y la falta de garantia de seguridad desaconsejan su uso como unico control en produccion.
- Compatibilidad restringida: no funciona con llama.cpp, Ollama, vLLM ni con `laya.load()`; requiere compilar `laya serve` desde ggmlc.
- No es un filosofo moral: no razona sobre dilemas eticos novedosos y no debe presentarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OppaAI/conscience-laya-1.0-322M-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio fuente (Aiko-chan): https://github.com/OppaAI/Aiko-chan
- Definiciones de categorias: https://github.com/OppaAI/Aiko-chan/blob/dev/conscience-lab/tasks/phase3_refusal.yaml
- Journal de entrenamiento: https://huggingface.co/OppaAI/conscience-laya-1.0-322M-GGUF/blob/main/TRAINING_JOURNAL.md
- Runtime ggmlc: https://github.com/monatis/ggmlc
- Demo (pendiente de backend): https://oppaai-agi-conscience-laya.streamlit.app/
