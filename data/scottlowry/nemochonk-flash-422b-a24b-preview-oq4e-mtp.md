# scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp es una cuantizacion mixta en formato oQ (oMLX v0.8.9) del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario `scottlowry`. El checkpoint ocupa 242,9 GB en disco (226,2 GiB de almacenamiento de tensores) y emplea un esquema de precision mixta que combina pesos MXFP4 (grupo 32), affine de 8 bits (grupo 64) y BF16, con una media efectiva de 4,462 bits por peso.

El modelo base es un transformer MoE de la familia Mistral con 422,235B de pesos logicos en el language model y 24B de parametros activos segun la nomenclatura del nombre (A24B). Incluye ademas una cabeza MTP (multi-token prediction) de 11,540B de pesos logicos y un codificador de vision de 1,697B, lo que lo convierte en un modelo multimodal con decodificacion especulativa integrada.

La relevancia de esta ficha es acotada: se trata de una cuantizacion comunitaria reciente (creada el 24 de diciembre de 2026) con 72 descargas y sin model card extendida. Su interes tecnico reside en el esquema de cuantizacion mixta y en el soporte de la cabeza MTP, no en un rendimiento verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tags: `mistral_large5`), con cabeza MTP y codificador de vision |
| Parametros totales | 435,472B pesos logicos en el checkpoint (422,235B language model + 11,540B MTP head + 1,697B vision) |
| Parametros activos | 24B (segun la nomenclatura `A24B` del ID; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (4,25 bits/peso, 95,792% de los pesos); affine 8-bit grupo 64 (8,50 bits/peso, 3,767%); BF16 (16,00 bits/peso, 0,441%). Media efectiva: 4,462 bits/peso |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato oQ/OQ, libreria MLX) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, y no aporta informacion sobre el entrenamiento original: no se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO. La arquitectura etiquetada en los tags es `mistral_large5`, con backbone de mezcla de expertos segun la nomenclatura A24B.

Lo diferencial de esta publicacion es la cuantizacion: oQ (oMLX v0.8.9) aplica precision mixta asignando MXFP4 con grupo de 32 a la gran mayoria de las capas (206,391 GiB de almacenamiento), affine 8-bit con grupo de 64 a 16,405B de pesos logicos (16,233 GiB) y mantiene 1,919B de pesos en BF16 (3,574 GiB), presumiblemente capas sensibles a la cuantizacion. Se conserva la cabeza MTP de 11,540B de parametros logicos (5,900 GiB), que permite multi-token prediction como ayuda a la decodificacion.

## Capacidades

- Generacion de texto y razonamiento con backbone MoE de 24B de parametros activos.
- Codigo y matematicas: no documentado en la informacion disponible.
- Vision: el checkpoint incluye un codificador de vision de 1,697B de pesos logicos (3,161 GiB de almacenamiento), por lo que el modelo base es multimodal imagenes+texto.
- Multi-token prediction: la cabeza MTP dedicada permite decodificacion especulativa propia del modelo.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades agenticas y multi-step reasoning: no documentadas.
- Multilingue: no disponible (idiomas no especificados).
- Formato de ejecucion: preparado exclusivamente para MLX (Apple Silicon), no para CUDA.

## Casos de uso

- Inferencia local multimodal en Apple Silicon de alta gama: el checkpoint esta en formato MLX, por lo que su unico despliegue directo es en Mac Studio o Mac Pro con memoria unificada de 256-512 GB, para tareas de vision y texto en local sin conexion a servicios externos.
- Investigacion sobre cuantizacion mixta: el repo documenta la distribucion exacta de precision por componente y permite comparar MXFP4 contra affine 8-bit y BF16 dentro de un mismo modelo de 435B.
- Evaluacion de decodificacion especulativa con MTP: la inclusion de la cabeza MTP de 11,540B de pesos logicos sirve para medir el margen de aceleracion de multi-token prediction sobre un MoE grande.
- Pruebas de robustez de modelos cuantizados a 4 bits en tareas de razonamiento y vision: util como sujeto de estudio de la perdida de calidad (si se mide) frente al checkpoint original.
- Despliegue experimental de asistentes con imagenes en entornos aislados: por su tamano, encaja mas como banco de pruebas que como servicio de produccion.
- Reproduccion de esquemas oQ: el repo sirve como referencia de receta de cuantizacion reproducible con oMLX v0.8.9 (grupos 32/64, precisiones por capa).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 226,198 GiB de tensores en almacenamiento, esto es, unos 242,9 GB de fichero. Para cargar el modelo completo hacen falta del orden de 230-260 GB de memoria considerando buffers y KV cache.
- GPU recomendadas: el checkpoint es MLX (`library_name: mlx`, tag `mlx`), por lo que no corre en GPU NVIDIA de forma nativa; requiere Apple Silicon. No hay soporte documentado para A100, H100 ni RTX 4090 en este repo.
- Cabe en consumer GPU: no. Ni siquiera en GPUs de 80 GB, y en unidades Apple solo en configuraciones de memoria unificada de 256 GB o superior.
- Opciones de despliegue: MLX (libreria declarada). No hay indicios de conversiones GGUF, vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (logicos) | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | 435,472B (422,235B LM + 11,540B MTP + 1,697B vision) | no disponible | oQ mixta, 4,462 bits/peso, safetensors MLX | no disponible | 72 descargas del cuantizador, MLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B LM, A24B activos | no disponible | BF16 y otras variantes, safetensors | no disponible | Es el original en el hub |
| Otros cuantizadores oQ del mismo base | 422-435B | no disponible | MXFP4 / affine 8-bit | no disponible | Variable segun autor |

No se dispone de datos de rendimiento del cuantizador para establecer una comparativa cuantitativa con alternativas; la comparativa se limita al formato y a los parametros.

## Limitaciones y advertencias

- Alucinacion: riesgo no medido; la cuantizacion a 4,462 bits/peso media introduce degradacion no cuantificada frente al BF16 original, especialmente en capas con MXFP4 grupo 32.
- Idiomas y sesgos: no documentados; no es posible evaluar sesgo ni cobertura linguistica con la informacion disponible.
- Contexto: la longitud de contexto del modelo base no esta declarada en este repo, lo que impide planificar cargas de KV cache.
- Licencia: no disponible. Antes de cualquier uso comercial hay que consultar la licencia del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, no la de este repo.
- Parametros sin verificar: el recuento de parametros de Hugging Face aparece marcado como no verificado; el ID sugiere A24B pero no debe usarse para estimar VRAM.
- Hardware: la dependencia exclusiva de MLX y los ~243 GB de memoria obligan a Apple Silicon con memoria unificada muy alta; no es desplegable en clusters NVIDIA con las herramientas habituales.
- Madurez: repo de un autor individual, 0 likes, 72 descargas y una model card minima; no hay evidencia de evaluacion, versionado o soporte.
- No se documenta el soporte de tool calling ni el pipeline (`pipeline: no disponible`), lo que impide integrarlo en flujos de agentes sin validacion propia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- oQ (oMLX): https://github.com/jundot/omlx
