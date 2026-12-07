# startlux-models/ReaDy-Qwen3.8-27B

## Resumen

ReaDy-Qwen3.8-27B es un modelo borrador (draft model) para decodificacion especulativa, no un modelo de chat autonomo. Lo desarrolla startlux-models y acompana al articulo "ReaDy: Recurrent States as Dynamic Context for Speculative Drafting in Hybrid Linear Attention Large Language Models". Su funcion es acelerar la inferencia del modelo objetivo Qwen3.8-27B aprovechando los estados recurrentes ya comprometidos por el modelo grande como contexto dinamico para el borrador.

La innovacion central consiste en aumentar un drafter DSpark con lecturas especificas por posicion de los estados recurrentes del modelo objetivo e inyectar ese contexto recuperado como una actualizacion residual en la representacion del borrador. Esto es especialmente relevante en modelos con atencion lineal hibrida, donde los estados recurrentes contienen informacion que un borrador convencional no aprovecha.

El checkpoint alberga 1.857.358.337 parametros (unos 1,86 mil millones) y un lector de estados recurrentes de rango 8. No es una release de `AutoModel.from_pretrained`: requiere el modelo objetivo Qwen3.8-27B, su tokenizador y una integracion fijada de SGLang, cargandose a traves del `serve.py` del repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model tipo DSpark con lector de estados recurrentes (rank 8) e inyeccion residual; requiere target de atencion lineal hibrida |
| Parametros totales | 1.857.358.337 (aprox. 1,86 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 (limite de contexto validado en serving) |
| Tipos de cuantizacion | no disponible (BF16 para target, draft y KV; FP32 para estado recurrente en la configuracion probada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los pesos del target y del drafter base conservan sus licencias upstream) |
| Formato de pesos | safetensors (`model.safetensors`, `reader/reader.safetensors`) |

## Arquitectura y entrenamiento

ReaDy es un modelo borrador para decodificacion especulativa disenado para modelos con atencion lineal hibrida. El borrador parte de una base DSpark y se aumenta con un lector de estados recurrentes que realiza lecturas especificas por posicion de los estados recurrentes comprometidos del modelo objetivo. El contexto recuperado se inyecta como actualizacion residual en la representacion del borrador, en la capa 4 del draft, despues de la normalizacion de atencion. El lector tiene rango 8 tanto para la salida del mapa de valores como para la factorizacion de consulta, mientras que el estado del target permanece en 128 x 128.

La configuracion validada emplea capas recurrentes objetivo 30 y 62 (indexadas desde cero), un estado por peticion con forma `[2, 48, 128, 128]` (valor antes que clave), un bloque de draft de 7 tokens y un tamano oculto de 5.120, con cuello de botella del lector de 128. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El runtime probado es Linux, Python 3.12, una NVIDIA B200, BF16 para target, draft y KV, y FP32 para el estado recurrente; el modo de serving validado es decodificacion greedy, concurrencia 1, limite de contexto 16.384 y EOS natural.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa sobre el modelo objetivo Qwen3.8-27B.
- Aprovechamiento de estados recurrentes del target como contexto dinamico para el borrador.
- Generacion de borradores de 7 tokens por bloque para verificacion por el target.
- Backend de lector en Triton (operaciones fusionadas personalizadas) o de referencia en PyTorch.
- Integracion con SGLang para verificacion del target y ejecucion de peticiones.
- No es un modelo de chat autonomo: no genera respuestas finales por si mismo.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de serving de Qwen3.8-27B en produccion: desplegar ReaDy junto al target en SGLang para reducir la latencia de decodificacion en cargas de generacion de texto, aprovechando que el borrador lee los estados recurrentes ya calculados por el modelo grande.
- Investigacion sobre decodificacion especulativa en modelos de atencion lineal hibrida: usar el checkpoint y el codigo como base reproducible para experimentar con lectores de estado recurrente e inyeccion residual en distintas capas.
- Evaluacion de tecnicas de draft modeling: comparar el enfoque ReaDy frente a drafters convencionales en terminos de tasa de aceptacion y ganancia de throughput, con la configuracion validada (greedy, concurrencia 1, contexto 16.384).
- Prototipado de pipelines de inferencia de baja latencia: integrar `serve.py` en un entorno controlado con una B200 para medir el impacto en latencia antes de escalar a otros modos de batching.
- Desarrollo de kernels personalizados: utilizar el backend Triton del lector como referencia para implementar y validar operaciones fusionadas equivalentes en PyTorch (backend `reference`).
- Reproduccion de resultados academicos: ejecutar los chequeos de equivalencia de kernel y extremo a extremo incluidos en `VALIDATION.json` para verificar la integracion en un entorno concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 3,7 GB y requiere ademas el modelo objetivo Qwen3.8-27B en BF16, por lo que el consumo dominante corresponde al target.
- GPU probada: una NVIDIA B200, con target, draft y KV en BF16 y estado recurrente en FP32.
- Cabe en GPU de consumo: no disponible; la configuracion validada emplea una B200 y no se documentan pruebas en GPUs consumer.
- Opciones de despliegue: SGLang con la integracion fijada del repositorio de codigo, lanzada mediante `serve.py`; requiere cubins de FlashInfer 0.6.17. No se contempla llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modo validado es greedy, concurrencia 1 y contexto 16.384, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReaDy-Qwen3.8-27B | 1,86 B (draft) | 16.384 validado | Draft para decodificacion especulativa sobre Qwen3.8-27B | no disponible | Hugging Face, requiere SGLang y target |
| Qwen3.8-27B (target) | 27 B (segun nombre) | no disponible | Modelo generativo objetivo | no disponible | Hugging Face |
| DSpark (drafter base) | no disponible | no disponible | Borrador convencional sin lector de estados | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target Qwen3.8-27B, su tokenizador y la integracion de SGLang no produce respuestas.
- No es compatible con `AutoModel.from_pretrained`; debe cargarse mediante el `serve.py` del repositorio de codigo.
- La validacion se limita a decodificacion greedy, concurrencia 1, contexto 16.384 y una sola B200; otros modos de batching, hardware o decodificacion estocastica requieren validacion separada.
- Requiere cubins de FlashInfer 0.6.17 y una revision fijada del motor SGLang.
- Los pesos del target y del drafter base conservan sus licencias upstream; este repositorio no concede derechos adicionales sobre pesos de terceros.
- Licencia del checkpoint no disponible: verificar antes de cualquier uso comercial.
- Idiomas soportados no disponibles.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible para el borrador; hereda en ultima instancia las caracteristicas del target.
- El estado recurrente se mantiene en FP32, lo que anade requisitos de memoria no cuantificados.

## Enlaces

- Hugging Face: https://huggingface.co/startlux-models/ReaDy-Qwen3.8-27B
- Paper: https://huggingface.co/papers/2610.20503
- Codigo y quickstart: https://github.com/StartLuxLabs/ReaDy
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
