# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp es una cabeza de borrador (drafter) independiente para decodificacion especulativa de profundidad 3, extraida del modelo base `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, que a su vez es un finetune de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La publica el usuario spellbreak en Hugging Face y su proposito no es generar texto por si sola, sino acelerar la inferencia del modelo principal emparejandose con `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4` dentro de `mlx-vlm >= 0.8.6`.

El artefacto ocupa 1,90 GB y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX. Su arquitectura es de tipo `mistral5_mtp` (multi-token prediction) y conserva los expertos enrutados del modulo MTP (512 expertos) en formato MXFP4 nativo de OCP (`group_size=32`, `bits=4`), mientras que la atencion del MTP, las normalizaciones, la proyeccion lineal y los expertos compartidos se mantienen en BF16.

Su relevancia radica en que permite desplegar decodificacion especulativa sobre un modelo MoE de gran tamano en hardware de consumo Apple, reduciendo la latencia por token sin sacrificar la fidelidad numerica de los expertos enrutados. Es un componente especializado, no un modelo de proposito general: requiere el modelo objetivo correspondiente para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral5_mtp` (cabeza de prediccion multi-token para decodificacion especulativa, profundidad 3) |
| Parametros totales | 582.391.296 (metadatos del Hub; incluye pesos MXFP4 y BF16) |
| Parametros activos | 512 expertos enrutados en el modulo MTP (no se indica el numero de activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo OCP (`group_size=32`, `bits=4`) para expertos enrutados; BF16 para atencion MTP, normas, proyeccion lineal y expertos compartidos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo upstream) |
| Formato de pesos | safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cabeza drafter de tipo multi-token prediction (`mistral5_mtp`) con profundidad 3, extraida del finetune no censurado de NemoChonk-Nano-95B-A7B-Preview. La model card indica que se preservan bit-exact los 512 expertos enrutados del modulo MTP en MXFP4 nativo, y que los 29 parametros restantes (atencion MTP, normas, proyeccion lineal y expertos compartidos) se conservan en BF16, con verificacion de las 29 claves de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable es precisamente el uso de decodificacion especulativa con una cabeza MTP cuantizada en MXFP4, disenada para emparejarse con el modelo objetivo `NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4` en `mlx-vlm >= 0.8.6`.

## Capacidades

- Decodificacion especulativa de profundidad 3 como cabeza drafter para el modelo objetivo correspondiente.
- Prediccion de multiples tokens por paso para reducir la latencia de generacion del modelo principal.
- Preservacion bit-exact de los expertos enrutados en MXFP4, lo que mantiene la fidelidad numerica del modulo MTP.
- Integracion con `mlx-vlm` (version 0.8.6 o superior) y con el ecosistema MLX de Apple.
- No es un modelo de generacion autonoma: no se documentan capacidades de tool calling, agentes, vision, audio ni multilingues propias.
- La etiqueta `uncensored` heredada del finetune upstream indica ausencia de filtros de contenido en el modelo base, no una capacidad adicional del drafter.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: emparejar este drafter con `NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4` en `mlx-vlm >= 0.8.6` para reducir la latencia por token mediante decodificacion especulativa de profundidad 3.
- Despliegue local en Mac con memoria unificada: el artefacto de 1,90 GB se suma al modelo objetivo y permite servir generacion de texto en equipos Apple sin GPU dedicada.
- Prototipado de pipelines de generacion de texto: usar el par drafter-objetivo para experimentar con decodificacion especulativa en entornos de investigacion con MLX.
- Evaluacion de tecnicas de cuantizacion MXFP4: el modelo sirve como referencia para medir el impacto de mantener expertos enrutados en MXFP4 frente a BF16 en tareas de prediccion multi-token.
- Integracion en aplicaciones de chat o generacion de codigo que ya usen el modelo objetivo, aprovechando la reduccion de latencia sin cambiar la interfaz de la aplicacion.
- Benchmarking de hardware Apple: medir throughput y latencia del par drafter-objetivo para decidir configuraciones de despliegue en produccion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 1,90 GB en disco; al ser una cabeza drafter, debe sumarse a la memoria requerida por el modelo objetivo `NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4`.
- GPU recomendadas: no disponible; el modelo esta disenado para el ecosistema MLX de Apple Silicon (series M1, M2, M3, M4).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar conjuntamente el drafter y el modelo objetivo.
- Opciones de despliegue: `mlx-vlm >= 0.8.6` con libreria `mlx`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp (este) | 582.391.296 | no disponible | Cabeza drafter MTP | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 | no disponible | no disponible | Modelo objetivo | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Preview-uncensored | no disponible | no disponible | Finetune no censurado | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | Modelo base | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo emparejado no puede generar texto util.
- Requiere `mlx-vlm >= 0.8.6` y el ecosistema MLX; no es portable a otros runtimes sin conversion.
- La etiqueta `uncensored` heredada del finetune upstream implica ausencia de filtros de contenido; debe evaluarse el riesgo antes de usarlo en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Longitud de contexto e idiomas soportados: no disponibles.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` puede imponer condiciones para uso comercial; debe revisarse el archivo `LICENSE.md` antes de desplegar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto recien publicado y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Modelo objetivo: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Finetune upstream: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
