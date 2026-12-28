# nerv-dynamics/NemoChonk-Nano-95B-A7B-Preview-S2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-S2 es una cuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (denominado "Mistral 5 Nano" en la model card) realizada por nerv-dynamics para S2, el motor de inferencia de Nerv Linux. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token, segun la nomenclatura 95B-A7B del identificador. La variante S2 aplica cuantizacion GPTQ con proyecciones NVFP4 y conserva los expertos MXFP4 de Mistral, e incluye en el mismo archivo la cabeza MTP (multi-token prediction) utilizada para decodificacion especulativa.

La relevancia de esta publicacion es operativa: no es un modelo nuevo entrenado desde cero, sino un derivado cuantizado y empaquetado en el formato propietario `.s2w` de S2, que solo se ejecuta en ese motor. Segun la model card, la divergencia KL por token frente a vLLM sirviendo la release de Mistral es de 0,019 sobre documentos reservados, un dato que indica una degradacion numerica contenida respecto al modelo original. El repositorio ocupa 53,6 GB y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License, la misma del modelo base.

Para desarrolladores e investigadores, la ficha es relevante porque documenta un caso de cuantizacion de precisión ultrabaja (4 bits) sobre un MoE grande con decodificacion especulativa integrada, pero tambien porque restringe fuertemente el ecosistema de despliegue: no hay pesos safetensors ni GGUF en el repositorio, y el acceso a la inferencia pasa por el cliente y el dashboard de Nerv Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura 95B-A7B del modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ NVFP4 en proyecciones; expertos en MXFP4; archivo unico `.s2w` |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | `.s2w` propietario de S2 (no safetensors, no GGUF) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Tamano del repositorio | 53,6 GB |
| Pipeline | text-generation |
| Decodificacion especulativa | Cabeza MTP incluida en el mismo archivo |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 95B parametros totales y 7B activos por token, segun el identificador oficial. La variante S2 no modifica la arquitectura: cuantiza las proyecciones a NVFP4 mediante GPTQ y mantiene los expertos en el formato MXFP4 de Mistral. La cuantizacion se empaqueta junto con el tokenizador, el formato de chat y la cabeza MTP en un unico archivo `.s2w`.

La innovacion destacable es la integracion de la cabeza MTP (multi-token prediction) en el mismo archivo de pesos, que S2 utiliza para decodificacion especulativa: la cabeza propone tokens candidatos que el modelo principal verifica en un solo paso, reduciendo el numero de pasos de decodificacion autoregresiva. La model card reporta una divergencia KL por token de 0,019 respecto a vLLM sirviendo la release de Mistral sobre documentos reservados. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF o DPO; esos datos corresponderian al modelo base y no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en un pipeline `text-generation`.
- Razonamiento y codigo: capacidades inferidas del modelo base, sin evaluacion publicada en la informacion disponible.
- Decodificacion especulativa mediante cabeza MTP integrada en el archivo de pesos.
- Inferencia acelerada en hardware con soporte NVFP4 (GPU Blackwell o equivalente).
- Compatibilidad con la API de chat completions de OpenAI expuesta por el dashboard de S2 en `http://127.0.0.1:8000/v1`.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre Nerv Linux: el dashboard de S2 expone un endpoint compatible con la API de chat completions de OpenAI, de modo que aplicaciones existentes pueden apuntar a `http://127.0.0.1:8000/v1` sin cambiar el cliente.
- Despliegue on-premise con GPU Blackwell: el formato NVFP4 solo es eficiente en hardware con unidades tensor de cuarta generacion; el caso encaja en entornos donde ya se dispone de esa GPU y se quiere evitar dependencias externas de inferencia.
- Generacion de codigo asistida en estacion de trabajo: el modelo activa solo 7B parametros por token, lo que reduce el coste por token frente a un denso de 95B y resulta adecuado para autocompletado interactivo en local.
- Prototipado de pipelines de agentes: la decodificacion especulativa con MTP reduce la latencia de generacion por token, aspecto relevante cuando el agente encadena muchas llamadas cortas.
- Evaluacion de cuantizacion: la divergencia KL de 0,019 frente a vLLM con la release original permite usar este checkpoint como referencia para medir degradacion numerica de otros esquemas de cuantizacion sobre el mismo modelo base.
- Entornos aislados sin conectividad: `s2 pull` verifica el archivo contra un SHA-256 registrado en el paquete, lo que facilita replicar despliegues en redes restringidas con verificacion de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de calidad reportado es la divergencia KL por token de 0,019 contra vLLM sirviendo la release de Mistral sobre documentos reservados.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 53,6 GB en disco; se requiere al menos esa cantidad de VRAM para cargar el modelo completo en memoria, sin margen para cache KV ni buffers de ejecucion.
- GPU recomendadas: no disponibles de forma explicita; NVFP4 es un formato de 4 bits optimizado para GPUs Blackwell (familia B100/B200/RTX 50). En GPUs Hopper o Ampere el soporte NVFP4 es limitado o inexistente.
- GPU de consumo: no se dispone de confirmacion de ejecucion en RTX 4090 u otras GPU de consumo; por capacidad de memoria (24 GB) el modelo de 53,6 GB no cabe en una unica unidad de esa clase.
- Opciones de despliegue: exclusivamente S2, el motor de Nerv Linux. La model card indica que el archivo `.s2w` "se ejecuta en S2 y en nada mas"; no hay variantes vLLM, llama.cpp, Ollama ni TGI de este checkpoint.
- Instalacion: paquete `nerv-s2` via `dnf`, descarga con `s2 pull mistral5-nano` y arranque del dashboard con `s2`.
- Latencia y throughput: no disponibles; la primera ejecucion prepara el modelo para la GPU de la maquina, lo que implica un paso de compilacion o ajuste previo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ecosistema de inferencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-S2 | 95B totales, 7B activos | No disponible | `.s2w` (GPTQ NVFP4 + expertos MXFP4) | Mistral 5 Ecosystem Open-Weight License | Solo S2 (Nerv Linux) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | No disponible | Pesos del release de Mistral | Mistral 5 Ecosystem Open-Weight License | vLLM y otros motores que carguen el formato original |
| Alternativas de 4 bits de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre la variante S2 y el modelo base mas alla de la divergencia KL reportada.

## Limitaciones y advertencias

- El archivo `.s2w` es un formato propietario: no se puede cargar en vLLM, llama.cpp, TGI, Ollama ni en bibliotecas estandar de Hugging Face. La portabilidad del checkpoint es nula fuera de S2.
- La cuantizacion NVFP4 de 4 bits introduce errores numericos respecto al modelo original; la divergencia KL reportada de 0,019 es el unico dato de calidad disponible.
- La decodificacion especulativa via MTP puede degradar la calidad cuando la cabeza de borrador acierta poco; no se publican tasas de aceptacion.
- Riesgo de alucinacion: no se dispone de evaluaciones de fidelidad ni de benchmarks que lo cuantifiquen.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin verificar el modelo base.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas sin probar previamente.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones adicionales a los derechos de uso comercial habituales de una licencia permisiva; es necesario revisar `LICENSE.md` antes de usar en produccion.
- El autor induce la derivacion: los pesos son un derivado cuantizado de la release de Mistral, con copyright 2026 de Mistral, y no un modelo entrenado por nerv-dynamics.
- El repositorio no tiene descargas ni likes registrados y se creo el 2026-12-28; no hay evidencia de uso en produccion por parte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nerv-dynamics/NemoChonk-Nano-95B-A7B-Preview-S2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Sitio de Nerv Linux: https://nervlinux.org
- Licencia: `LICENSE.md` dentro del repositorio (texto de la licencia de Mistral, sin cambios)
