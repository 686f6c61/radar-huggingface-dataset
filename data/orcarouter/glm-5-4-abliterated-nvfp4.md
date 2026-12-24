# orcarouter/GLM-5.4-abliterated-NVFP4

## Resumen
GLM-5.4-abliterated-NVFP4 es una variante cuantizada y "abliterated" (eliminacion de direcciones de rechazo) del modelo GLM-5.4 de Zhipu AI / Z.ai, distribuida por el usuario comunitario orcarouter en Hugging Face bajo acceso restringido (gated). El modelo es de arquitectura MoE (mezcla de expertos) y de tipo conversacional/razonamiento, orientado a generacion de texto en ingles y chino.

La relevancia tecnica es doble: por un lado, la cuantizacion NVFP4/FP4 (4 bits nativos de NVIDIA Blackwell) empaquetada con `compressed-tensors` y compatible con vLLM, lo que permite inferencia de un MoE de gran tamano en GPUs Blackwell con reduccion drastica de memoria; por otro, la modificacion "abliterated" que elimina los mecanismos de rechazo del modelo base, algo relevante para investigadores que estudian seguridad, alineacion o texto sin restricciones, pero con caveats serios de uso en produccion.

Los detalles de parametros activos, contexto exacto y datos de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo `glm_loop`; transformer con capa `glm_loop` |
| Parametros totales | no disponible (alcance sin verificar en el contador de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 / FP4 (4 bits, 8-bit tags), GPTQ, compressed-tensors |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4 (etiqueta `other`, "glm-5.4") |
| Formato de pesos | safetensors, arquitectura HF `glm_loop` |

## Arquitectura y entrenamiento
El modelo base GLM-5.4 (Zhipu AI/Z.ai) es un Mixture of Experts de la familia GLM. Esta distribución, `GLM-5.4-abliterated-NVFP4`, aplica dos transformaciones sobre el modelo base: (1) abliteration, es decir, la supresion de la direccion de activacion asociada al rechazo en la capa correspondiente, y (2) cuantizacion a NVFP4 (formato de 4 bits de NVIDIA Blackwell) con empaquetado `compressed-tensors` para vLLM.

No se proporciona informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO. No hay innovaciones tecnicas descritas en la model card mas alla del propio formato NVFP4 y la etiquetacion `glm_loop`. No se han encontrado en la busqueda web datos de configuracion de la arquitectura (numero de capas, tamano de capa, numero de expertos).

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento y modo "thinking" (el tag `reasoning` aparece en la metadata; las etiquetas think no se describen en detalle).
- Capacidad de agentes y razonamiento multipaso (tags `reasoning`, `conversational`).
- Tool calling / function calling: no se detalla explicitamente en la informacion disponible, pero el modelo base GLM-5.4 lo soporta por su naturaleza de agente.
- Modelo "uncensored": la abliteration elimina el comportamiento de rechazo del modelo base.
- Compatibilidad con `endpoints_compatible` (Hugging Face Inference Endpoints).
- No soporta vision ni audio segun los tags proporcionados.

## Casos de uso
- Investigacion sobre seguridad y alineacion: comparar el comportamiento del modelo base GLM-5.4 frente a la variante abliterated para medir el efecto de la supresion de direcciones de rechazo en la tasa de respuestas dañinas.
- Evaluacion de red teaming y moderacion: usar la variante uncensored como generador adversarial para probar la robustez de sistemas de moderacion.
- Inferencia de alta eficiencia en hardware Blackwell: cuantizacion NVFP4 con vLLM en GPUs Blackwell (B200/B100) para reducir el footprint de memoria de un MoE grande en produccion.
- Despliegue en entornos con VRAM restringida: el formato 4 bits permite servir el modelo en menos memoria que en BF16, manteniendo latencia baja con kernels FP4.
- Generacion conversacional en ingles y chino: para bots internos o herramientas de productividad en entornos de investigacion donde se necesita texto multilingue.
- Procesamiento de documentos con contexto largo (si el contexto del base es suficiente): razonamiento sobre texto extenso en aplicaciones de analisis interno.
- Desarrollo de pipelines de agentes: uso del modelo en frameworks de agentes que requieran reasoning multipaso y tool calling.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma precisa. El repo ocupa 466.2 GB en disco (pesos en safetensors en FP4/compressed-tensors y otros formatos), pero el tamano de los pesos no debe inferirse del contador de parametros. Para NVFP4, el factor de reduccion frente a BF16 es de ~4x, pero sin el numero de parametros totales no es posible dar una cifra concreta.
- GPU recomendadas: NVIDIA Blackwell (B200, B100, GB200) por soporte nativo de NVFP4; la cuantizacion NVFP4 con vLLM esta disenada para esta generacion.
- GPUs consumer: no disponible; el tamano del repo (466.2 GB) y el requisito de NVIDIA Blackwell hacen improbable un despliegue en GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: vLLM (compatible con `compressed-tensors` y NVFP4), transformers (libreria indicada). llama.cpp/Ollama: no disponible (no se indica formato GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-abliterated-NVFP4 | no disponible | no disponible | glm-5.4 (other) | HF, gated |
| zai-org/GLM-5.4 (base) | no disponible | no disponible | glm-5.4 | HF |
| Otras variantes abliterated de GLM | no disponible | no disponible | varía | no disponible |
| Otros MoE cuantizados NVFP4 | no disponible | no disponible | varía | no disponible |

No se dispone de datos de rendimiento ni de otras variantes comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration elimina el comportamiento de rechazo: el modelo puede generar contenido dañino o no conforme a politicas. No apto para produccion en aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo alto de alucinacion inherente a los modelos de lenguaje, ampliado por el modo uncensored.
- Solo ingles y chino: no hay soporte declarado para castellano.
- Licencia `glm-5.4` con etiqueta `other`: es necesario revisar las condiciones exactas para uso comercial antes de desplegar (el base suele tener restricciones; la variante abliterated puede no estar cubierta).
- Acceso gated: requiere aceptar condiciones en Hugging Face.
- La cuantizacion NVFP4 es propietaria de NVIDIA Blackwell: no puede ejecutarse en GPUs de generaciones anteriores ni en consumer (salvo conversion a otro formato).
- No hay validacion de benchmarks ni de calidad de la cuantizacion en la informacion disponible; no se recomienda su uso en produccion critica sin evaluacion propia.
- La etiqueta `glm_loop` no esta documentada en la model card; verificar compatibilidad con la version de transformers/vLLM instalada.

## Enlaces
- Hugging Face: https://huggingface.co/orcarouter/GLM-5.4-abliterated-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- No se han encontrado otros enlaces (paper, repo, demo) en la busqueda web.
