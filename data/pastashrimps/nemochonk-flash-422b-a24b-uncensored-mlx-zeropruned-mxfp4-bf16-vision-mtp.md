# pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-BF16-Vision-MTP

## Resumen

NemoChonk Flash 422B A24B Uncensored MLX ZeroPruned MXFP4 BF16 Vision MTP es un checkpoint derivado del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit, publicado por el usuario pastashrimps en formato MLX (Apple Silicon). Se trata de un modelo de mezcla de expertos (MoE) de gran escala con 422.000 millones de parametros totales y 24.000 millones activos, orientado a inferencia en hardware Apple con cuantizacion MXFP4 en los expertos y BF16 en embeddings, cabeza de salida, vision y capa de multi-token prediction (MTP).

El checkpoint se presenta como un archivo de reconstruccion reproducible: incluye receta, checksums, metadatos y un parche para el lector, de modo que el modelo completo (202,652 GB) se regenera localmente descargando los pesos publicos fijados. La innovacion principal es el "ZeroPruned": se eliminan canales de experto solo cuando todos sus 1.536 pesos salientes son exactamente cero, lo que reduce el modelo un 17,18% respecto al checkpoint MLX original sin perdida numerica verificada.

Es relevante porque demuestra tecnicas de poda exacta y empaquetado de escalas (P64) aplicables a MoE cuantizados en MXFP4, y porque anade vision (encoder Pixtral de 30 capas) y decodificacion especulativa mediante MTP, capacidades poco frecuentes en checkpoints MLX de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral-large-5) con atencion lineal y completa, vision encoder Pixtral y capa MTP |
| Parametros totales | 422B (indicado en el nombre; no se detalla desglose) |
| Parametros activos | 24B (indicado en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados y capa MTP; BF16 en embeddings, output head, vision y projector; escalas empaquetadas con P64 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX), 77 shards; tamano total 202,652 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo mistral-large-5 con 40 capas de atencion lineal y 12 de atencion completa, 36 bancos de 512 expertos enrutados (se seleccionan 10 por token) y expertos compartidos. Los expertos enrutados estan cuantizados en MXFP4 (grupos de 32 canales), mientras que embeddings de token (262.144 x 5.632), output head (proyeccion separada a 262.144 puntuaciones), encoder de vision (30 capas Pixtral con parches de 14x14, 272 tensores BF16) y projector (4 tensores BF16) se mantienen en BF16. La capa MTP es una unica capa con 512 expertos MXFP4 de ancho completo (40 tensores con escalas).

El checkpoint aplica poda exacta de canales: se elimina un canal de experto solo si los 1.536 pesos de su columna W2 son cero, retirando tambien la fila correspondiente de W1 (3.072 pesos por canal). Se eliminaron 22.145.703 de 132.120.576 canales (16,76%), omitiendo 68,03 mil millones de entradas antes de padding. Las escalas se recomprimen con P64 (bloques de 64 exponentes: minimo mas diferencias de 2 bits si el rango es <= 3; 98,02% de bloques caben en 20 bytes). La verificacion bit a bit frente al original en M5 Ultra reporto 0 diferencias en 73.800 evaluaciones de expertos individuales y en cinco casos de modelo completo. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en un MoE de gran escala (422B totales, 24B activos).
- Capacidad de vision: encoder Pixtral de 30 capas con parches de 14x14 y projector BF16 hacia el modelo de lenguaje.
- Decodificacion especulativa mediante capa MTP (multi-token prediction) para acelerar la generacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Variante "uncensored": edicion upstream que elimina filtros de rechazo, sin garantia de comportamiento concreto.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de alta gama: el formato MLX y la cuantizacion MXFP4 permiten ejecutar un MoE de 422B en equipos con memoria unificada amplia (M5 Ultra y similares), algo inviable en BF16 completo.
- Asistentes multimodales con imagenes: el encoder Pixtral y el projector BF16 permiten tareas de descripcion, extraccion de informacion de documentos o analisis visual integradas en el mismo modelo de lenguaje.
- Generacion acelerada con decodificacion especulativa: la capa MTP propone tokens que el modelo principal verifica, reduciendo latencia en generacion autoregresiva.
- Investigacion en poda y cuantizacion de MoE: el paquete de reconstruccion reproducible (receta, checksums, parche de lector) sirve como referencia para experimentos de poda exacta de canales y empaquetado P64 de escalas.
- Despliegue de modelos sin filtros de contenido en entornos controlados: la variante uncensored es adecuada para investigacion de seguridad, red teaming o generacion creativa sin restricciones, con las advertencias legales correspondientes.
- Evaluacion comparativa de tecnicas de compresion: permite medir el impacto de la poda ZeroPruned y del empaquetado P64 frente al checkpoint original en tareas de lenguaje y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es de equivalencia numerica: 0 diferencias en 73.800 evaluaciones de expertos individuales y en cinco casos de modelo completo (texto corto, codigo, prompts de 204 y 205 tokens y prompt de 512 tokens) frente al modelo Xylolabs original en M5 Ultra.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint completo ocupa 202,652 GB en disco; la inferencia requiere memoria unificada equivalente o superior, con margen para activaciones y cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M5 Ultra, segun la verificacion del autor); no se indican GPUs NVIDIA compatibles con MLX.
- Cabe en consumer GPU: no, un modelo de 202 GB no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.).
- Opciones de despliegue: MLX (libreria mlx) y el runtime oMLX con el parche incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B A24B ZeroPruned (este) | 422B totales / 24B activos | no disponible | MLX safetensors, MXFP4 + BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422B / 24B | no disponible | MLX 4-bit | no disponible | Hugging Face (modelo base) |
| Mistral Large (familia mistral-large-5) | no disponible | no disponible | safetensors | licencia Mistral | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros checkpoints MLX equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la variante "uncensored" elimina filtros de rechazo, lo que aumenta el riesgo de contenido inapropiado o danino.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a modelos de lenguaje de gran escala.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license ("other") impone condiciones que deben revisarse en LICENSE.md antes de uso comercial.
- Caveat de produccion: el checkpoint es un archivo de reconstruccion que requiere ejecutar el comando de restauracion para descargar los pesos fijados y reconstruir el modelo localmente; no es un paquete de pesos listo para usar.
- Requiere hardware Apple Silicon con memoria unificada muy amplia (202 GB en disco), lo que limita su despliegue a equipos de gama alta.
- La poda ZeroPruned y el empaquetado P64 requieren el parche de lector incluido; sin el, el modelo no se carga correctamente en MLX estandar.
- "Uncensored" describe la edicion upstream y no garantiza ningun comportamiento concreto.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-BF16-Vision-MTP
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- PR de referencia oMLX: https://github.com/jundot/omlx/pull/6626
- Licencia: LICENSE.md (en el repositorio del modelo)
