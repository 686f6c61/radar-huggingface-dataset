# Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD

## Resumen
NemoChonk-Flash-422B-IQ3R-S-RAD es una distribucion cuantizada del modelo multimodal de Mistral `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario Pearcenator. El paquete original empaqueta el modelo en un contenedor en formato Radiance con cuantizacion IQ3R orientada a ejecucion en memoria de GPU, con un tamano de repositorio de 378,5 GB. El autor lo ha marcado como deprecado y redirigido a dos repositorios sucesores: una version podada en IQ3R a 3,60 bpw y una version podada en GPTQ.

El modelo base es un transformer disperso (MoE) de Mistral con aproximadamente 422.000 millones de parametros totales y unos 24.000 millones activos por token, segun su nomenclatura A24B, con soporte de entrada imagen-texto. La relevancia de esta ficha es, sobre todo, documentar el estado del repositorio y las rutas de migracion, ya que el contenedor original se ha retirado para evitar almacenamiento duplicado.

La informacion publicada por el autor se centra en el empaquetado y el rendimiento medido de las variantes sucesoras, no en detalles de entrenamiento, composicion del dataset ni evaluaciones academicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deducida de la nomenclatura del modelo base); detalles internos no disponibles |
| Parametros totales | 422B (segun el identificador del modelo) |
| Parametros activos | 24B (segun el identificador del modelo) |
| Longitud de contexto | No disponible (el autor menciona prefills de 64K en las variantes sucesoras) |
| Tipos de cuantizacion | IQ3R (cuantizacion de 3 bits con refinamiento) en formato Radiance; tamano del contenedor original 176,27 GiB |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | Contenedor Radiance v2 (`.rad`), libreria `radiance`; no se distribuye en safetensors ni GGUF |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Tamano del repositorio | 378,5 GB |
| Descargas / likes | 1.599 / 9 |
| Estado | Deprecado, redirigido a repositorios sucesores |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura transformer de mezcla de expertos con aproximadamente 422B parametros totales y 24B activos, segun la convencion de nombres A24B. El pipeline declarado es `image-text-to-text`, lo que implica una torre de vision y una interfaz multimodal de entrada, aunque el autor no publica la arquitectura interna ni las capas de vision, ni informacion sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO.

El aporte de este repositorio es exclusivamente de cuantizacion y empaquetado: una conversión IQ3R en contenedor Radiance pensada para servir en configuraciones multi-GPU. Los datos de rendimiento publicados por el autor corresponden a las variantes sucesoras podadas, no a este contenedor: 162,0 tok/s de decodificacion ponderada, 371,6 tok/s con concurrencia 8 y 4.668,4 tok/s en prefill en frio de 64K sobre 4x R9700 con Tensor Parallel 4, Radiance v2.13.0, ABI 53 y 210 W por tarjeta.

## Capacidades
- Generacion de texto a partir de entradas de imagen y texto, segun el pipeline `image-text-to-text`.
- Razonamiento y generacion de codigo: no disponibles en la documentacion publicada; el modelo base de Mistral declara capacidades generales, pero el autor no las detalla.
- Multilingue: no disponible; el campo de idiomas del repositorio esta vacio.
- Tool calling y function calling: no disponibles en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidad de servidor con tensor paralelismo: el autor referencia configuraciones TP4 y TP2 y streaming de 1M en las variantes sucesoras.
- Decodificacion especulativa: el autor menciona companion files de vocabulario de draft (`nemochonk-draft-vocab.txt`) en el repositorio sucesor.

## Casos de uso
- Migracion a repositorio vigente: cualquier despliegue en produccion debe mover las referencias de este repositorio al paquete podado IQ3R GPTQ, que reduce el contenedor de 176,27 GiB a 165,60 GiB y mantiene los archivos auxiliares en el mismo repositorio.
- Servicio multimodal de entrada: el pipeline image-text-to-text permite construir endpoints de descripcion de imagenes, extraccion de informacion de capturas y respuestas sobre documentos escaneados.
- Inferencia de alta concurrencia: con los datos de las versiones sucesoras (371,6 tok/s con concurrencia 8), la variante cuantizada es adecuada para servidores de chat multiusuario con batching continuo.
- Analisis de contexto largo: los prefills de 64K a 4.668,4 tok/s en la variante sucesora permiten procesar documentos e imagenes extensas antes de responder.
- Despliegue multi-GPU dedicado: TP4 sobre 4x R9700 (4x 32 GB) es el escenario documentado por el autor, util para centros con servidores de tarjetas de gama profesional.
- Entornos de investigacion con VRAM limitada: la cuantizacion IQ3R a 3 bits con refinamiento permite cargar el modelo MoE cuando las versiones en punto flotante o BF16 no caben.
- Streaming de largo alcance: el autor aporta configuraciones de TLS/streaming TP4 y 1M en el repositorio sucesor, aplicables a pipelines de generacion continua sobre documentos largos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de empaquetado y rendimiento en los repositorios sucesores:

| Metrica | Valor | Nota |
|---|---|---|
| Tamano del contenedor original | 176,27 GiB | Retirado; sustituido por 165,60 GiB podado |
| Decodificacion ponderada | 162,0 tok/s | Variante sucesora, 4x R9700, TP4 |
| Throughput a concurrencia 8 | 371,6 tok/s | Variante sucesora |
| Prefill en frio 64K | 4.668,4 tok/s | Variante sucesora |
| KLD nativo (v2 3,60 bpw) | 0,011417 | Variante v2 |
| Top-1 (v2 3,60 bpw) | 96,56 % | Variante v2 |

## Requisitos de hardware
- VRAM estimada: el contenedor original ocupa 176,27 GiB en disco; la variante podada en GPTQ ocupa 165,60 GiB y el autor la referencia sobre 4x 32 GB con Tensor Parallel 4.
- GPUs recomendadas: 4x AMD Radeon AI PRO R9700 (32 GB cada una), configuracion usada por el autor a 210 W por tarjeta. No hay datos publicados sobre NVIDIA A100, H100 o RTX 4090.
- GPU de consumo: no cabe en una tarjeta unica de 24 GB ni en consumer de gama personal; el reparto por TP4 exige cuatro tarjetas de al menos 32 GB.
- Despliegue: servidor Radiance v2.13.0 con ABI 53; el autor publica configuraciones TP4, TP2 y streaming 1M. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 162,0 tok/s decodificacion ponderada, 371,6 tok/s a concurrencia 8 y 4.668,4 tok/s de prefill a 64K, mediciones de la variante sucesora.
- Nota de hardware: el formato `.rad` con las configuraciones de inferencia asociadas es especifico del ecosistema Radiance, lo que condiciona el stack de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-S-RAD (este) | 422B totales, 24B activos | No disponible | Radiance, IQ3R | Mistral 5 Ecosystem | Deprecado |
| NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | 422B totales, 24B activos | No disponible | Radiance, IQ3R GPTQ, 165,60 GiB | Mistral 5 Ecosystem | Vigente, recomendado |
| NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance | 422B totales, 24B activos | No disponible | Radiance, IQ3R 3,60 bpw, 173,56 GB | Mistral 5 Ecosystem | Vigente |
| NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | 95B totales, 7B activos | No disponible | Radiance, IQ8R, 54,93 GiB | Mistral 5 Ecosystem | Vigente |

Si se busca un modelo comparable de otro proveedor en el rango de 400B MoE con vision, no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Repositorio deprecado: el autor indica que la version sin podar se ha retirado y redirige a `NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD` y a la version v2 de 3,60 bpw. Todas las referencias a este ID deben actualizarse.
- Formato propietario: los pesos solo se distribuyen en contenedor Radiance (`.rad`), lo que excluye pilas estandar como vLLM, llama.cpp, Ollama o TGI.
- Hardware de ejecucion acotado: el despliegue documentado requiere 4x R9700 de 32 GB; no hay datos de funcionamiento sobre GPUs NVIDIA.
- Riesgo de alucinacion: no disponible; el autor no publica evaluaciones de calidad, tasas de alucinacion ni benchmarks de razonamiento.
- Idiomas: campo vacio en el repositorio; no se confirma cobertura multilingue.
- Licencia: Mistral 5 Ecosystem Open Weight License con condiciones especificas; es obligatorio revisar `LICENSE.md` antes de uso comercial. El campo de licencia de Hugging Face indica `other` con nombre `mistral-5-ecosystem-open-weight-license`.
- Sesgos: no disponible.
- Advertencia de integridad: el autor suministra `SHA256SUMS.txt` en el repositorio sucesor; conviene verificarlo tras la descarga de 165 GB o mas.
- Ambiguedad de la cuantizacion: se describe como IQ3R, pero no se publican los detalles numericos del esquema; la variante v2 usa 3,60 bpw con 0 % de u2 y 0 % de u1.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Sucesor v2 recomendado (IQ3R 3,60 bpw): https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance
- Sucesor podado IQ3R GPTQ: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Variante Mistral 5 Nano 95B-A7B: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Licencia (`LICENSE.md`): https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD/blob/main/LICENSE.md
- Libreria Radiance: no se ha encontrado enlace en la informacion disponible
- Paper o blog del modelo base: no disponible en la informacion proporcionada
