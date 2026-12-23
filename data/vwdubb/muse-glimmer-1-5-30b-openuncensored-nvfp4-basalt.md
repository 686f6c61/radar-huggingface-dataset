# vwdubb/Muse-Glimmer-1.5-30B-OpenUncensored-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-OpenUncensored-NVFP4-Basalt es un empaquetado en formato Basalt (`.basalt`) del modelo Muse-Glimmer-1.5-30B de 30.000 millones de parametros, en su variante sin censura ("uncensored" / "abliterated") publicada por OpenUncensored y cuantizada en NVFP4 por Meta. El paquete lo ha generado el usuario vwdubb aplicando la edicion de eliminacion de rechazos de OpenUncensored sobre los pesos NVFP4 de Meta mediante el conversor oficial `jesdga95/basalt` (motor v0.10.0, arquitectura `museglimmer`).

El modelo es denso (no MoE), multimodal (texto, imagen y video) y admite hasta 1.048.576 tokens de contexto. Incluye el borrador especulativo DFlash 2 de Meta para decodificacion especulativa, activado por defecto. Su relevancia radica en que ofrece una alternativa sin filtros de rechazo con cuantizacion NVFP4 lista para servirse con el motor Basalt, manteniendo una fidelidad numerica similar a la del lanzamiento oficial NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`museglimmer`), con torre de vision y borrador especulativo DFlash 2 |
| Parametros totales | 30B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (tensores de texto), BF16 (normas), KV cache en int8 (recomendado), fp8 y nvfp4 alternativos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), con seccion interna GGUF de 17,95 GiB; repo de 19,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso con arquitectura `museglimmer`, que integra una torre de vision para entrada de imagenes y video. Los pesos de texto estan cuantizados en NVFP4 con normas en BF16. El paquete Basalt contiene 7 secciones (tokenizer, GGUF con tensores NVFP4, torre de vision y metadatos) y un archivo de 19.307.681.439 bytes con SHA-256 `d4c95e3d69ffade7726006591933976e91d6dcd1d9c8a51a05670a56e7e34a5c`.

La edicion de "abliteration" proviene de OpenUncensored (`abliteration_edit.safetensors`), que aporta `direction`, `gain` por capa y `V`/`s` por escritor para las capas 0-51. Se aplico la transformacion `W' = W − s·v(vᵀW)` sobre 104 tensores (`self_attn.o_proj` y `mlp.down_proj`) de los pesos NVFP4 de Meta, re-codificando sobre la rejilla NVFP4 original; el resto de bytes permanece sin cambios. La verificacion `convert.py --verify` confirma 2.931 tensores identicos byte a byte. El error relativo frente a los pesos BF16 de OpenUncensored es de ~9,53% (coseno 0,995), comparable al ~9,47% del lanzamiento oficial NVFP4 frente a BF16 de Meta. El borrador DFlash 2 es el de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`). No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: `low`, `medium`, `high` y `xhigh`.
- Entrada multimodal texto, imagen y video mediante `--vision dynamic`.
- Decodificacion especulativa con el borrador DFlash 2 incluido, activado por defecto (`--spec 16`, desactivable con `--spec 0`); el modelo objetivo verifica cada borrador.
- Contexto muy largo de hasta 1.048.576 tokens, adecuado para documentos extensos.
- Variante "uncensored"/"abliterated" con reduccion de rechazos en las capas editadas.
- Muestreo recomendado por OpenUncensored/Meta: temperatura 1.0, top_p 0.95, top_k 64.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado agresivo.
- Procesamiento de video e imagen: la entrada multimodal con `--vision dynamic` habilita resumenes de video, extraccion de informacion de capturas o clasificacion visual integrada en el mismo modelo de texto.
- Generacion asistida con baja latencia: la decodificacion especulativa DFlash 2 activada por defecto reduce el coste de generacion en despliegues interactivos.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin filtros de rechazo en entornos controlados.
- Despliegue en una sola GPU: al ser un modelo denso NVFP4 de 30B, puede servirse con `basalt serve` en una tarjeta o con `--gpu-mode split`, sin modo peer.
- Pipelines de inferencia con KV cache int8: el uso recomendado de KV en int8 reduce memoria en contextos largos, util para servidores con presupuesto de VRAM ajustado.
- Evaluacion comparativa de cuantizaciones: el paquete incluye verificacion de fidelidad (~9,53% de error relativo), lo que facilita estudios de degradacion NVFP4 frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 19,3 GB; con KV cache int8 y contexto largo se requiere bastante mas memoria, aunque no se proporcionan cifras exactas.
- GPU recomendadas: no disponible; el modelo NVFP4 esta orientado a GPUs compatibles con NVFP4 (generacion Blackwell) y el motor admite `--gpu-mode split` para repartir entre varias tarjetas.
- Cabe en consumer GPU: no disponible; por tamano de pesos (~19,3 GB) no cabe en tarjetas de 16 GB o menos.
- Opciones de despliegue: motor Basalt >= 0.10.0 (`basalt serve --model ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la decodificacion especulativa DFlash 2 (`--spec 16`) se activa por defecto para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OpenUncensored-NVFP4-Basalt | 30B denso | 1.048.576 | Basalt (NVFP4) | Apache-2.0 | Variante abliterated, DFlash 2, vision |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | safetensors (BF16) | Apache-2.0 | Modelo base editado, sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | NVFP4 | Apache-2.0 | Lanzamiento oficial de Meta, con filtros |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | No disponible | No disponible | No disponible | No disponible | Borrador especulativo DFlash 2 |

## Limitaciones y advertencias

- La edicion abliterated elimina mecanismos de rechazo en 104 tensores; puede aumentar la probabilidad de contenido sensible o inapropiado y afectar a la calidad en tareas que dependian de esos rechazos.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- La cuantizacion NVFP4 introduce un error relativo de ~9,53% frente a BF16, con coseno 0,995; puede degradar tareas de precision.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Requiere el motor Basalt >= 0.10.0 y GPUs compatibles con NVFP4; no hay soporte documentado en otros motores.
- El paquete no esta afiliado a OpenUncensored, Meta ni a los autores de Basalt; se incluyen `LICENSE` y `USAGE_POLICY.md` del repositorio de OpenUncensored.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base editado y la politica de uso de OpenUncensored deben revisarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-OpenUncensored-NVFP4-Basalt
- Repositorio base OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Lanzamiento NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Borrador DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Conversor Basalt: https://github.com/jesdga95/basalt
