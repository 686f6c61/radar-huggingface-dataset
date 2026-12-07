# SolsticeAI/Qwen4-35B-A3B-5bit-MLX

## Resumen

Qwen4-35B-A3B-5bit-MLX es una cuantizacion en 5 bits del modelo multimodal Qwen4-35B-A3B del equipo Qwen, publicada por SolsticeAI mediante la libreria mlx-vlm de Apple. Se trata de un checkpoint de tipo Mixture-of-Experts (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), pensado para ejecutarse en hardware Apple Silicon a traves del framework MLX. El modelo base combina una torre de vision con un modelo de lenguaje MoE, e incorpora mecanicas internas como una tabla de n-gramas (engram) que tambien ha sido cuantizada en esta build.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de gran tamano en equipos Mac con memoria unificada, sin depender de GPUs dedicadas. El repo ocupa 39,1 GB en 8 shards, lo que lo hace viable en configuraciones de memoria unificada alta (por encima de 48 GB recomendado). El nombre comercial "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, aunque el conteo real de safetensors asciende a 55.964.637.075 parametros, discrepancia que conviene tener en cuenta.

El modelo se distribuye bajo licencia Apache-2.0, igual que el modelo base, y soporta ingles y chino como idiomas declarados. Esta build concreta no incluye el drafter MTP, por lo que no habilita decodificacion especulativa. No se han publicado resultados de calidad de generacion para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con torre de vision y tabla de n-gramas (engram) |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 5-bit, group size 64 (pesos del LM y tabla engram); routers y gates de shared-expert en 8-bit; torre de vision en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 39,07 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidad multimodal: una torre de vision procesa imagenes y las proyecta al espacio del modelo de lenguaje, que genera texto condicionado por imagen y prompt. La arquitectura incluye enrutadores (routers) por capa y gates de expertos compartidos, ademas de una tabla de n-gramas o engram que actua como memoria de secuencias. Esta build cuantizada mantiene los routers y gates en 8 bits (por defecto de mlx-vlm) y la torre de vision en BF16, mientras que el resto del LM y la tabla engram se cuantizan en affine 5-bit con group size 64.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La build conserva los 3263 tensores del layout BF16 original, excluyendo los tensores MTP (multi-token prediction), por lo que no incorpora drafter para decodificacion especulativa. La cuantizacion se realizo con mlx-vlm y los scripts, versiones de paquetes y logs estan en la carpeta `reproduce/` del repo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento y respuesta a preguntas sobre el contenido de la imagen combinado con el prompt textual.
- Capacidades de codigo y matematicas heredadas del modelo base (no verificadas en esta cuantizacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- No incluye modo thinking explicito ni decodificacion especulativa (sin drafter MTP).

## Casos de uso

- Asistente visual local en Mac: un desarrollador puede cargar el modelo con mlx-vlm y consultar imagenes (capturas, diagramas, fotos) desde una app de escritorio, aprovechando la memoria unificada de Apple Silicon sin GPU dedicada.
- Analisis de documentos escaneados: extraer y resumir informacion de facturas, formularios o capturas en ingles o chino, combinando la torre de vision con el LM.
- Prototipado de agentes multimodales en local: usar el modelo como backend de un pipeline que recibe imagenes y texto y devuelve acciones o respuestas, con la ventaja de privacidad al no enviar datos a la nube.
- Generacion de descripciones de imagenes para accesibilidad: producir alt-text en ingles o chino para catalogos de productos o galerias.
- Educacion y tutoria visual: responder preguntas sobre diagramas tecnicos, graficos o pizarras en un entorno sin conexion.
- Investigacion en cuantizacion: servir como referencia para estudiar el impacto del 5-bit affine gs64 frente al BF16 en tareas multimodales, dado que el repo incluye scripts de reproduccion.
- Automatizacion de soporte con imagenes: atender consultas de usuarios que adjuntan capturas de pantalla, en ingles o chino, con un modelo desplegado en un Mac de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 39,07 GB en pesos; se recomienda al menos 48 GB de memoria unificada para cargar el modelo con margen para KV cache y procesamiento de imagenes.
- GPU recomendadas: Apple Silicon con memoria unificada alta (M2 Ultra, M3 Max, M4 Max o superiores). No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) mediante esta build MLX.
- Cabe en consumer GPU: no en el sentido tradicional; si en Macs de gama alta con 64 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (obligatorio; mlx-lm no soporta la arquitectura qwen4_moe). Para otras plataformas existe la build GGUF del mismo autor para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 55,96B (segun safetensors) | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-5bit-MLX (esta build) | 55,96B (5-bit) | no disponible | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-GGUF (mismo autor) | 55,96B (GGUF) | no disponible | Apache-2.0 | Hugging Face, llama.cpp |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; la informacion proporcionada no incluye benchmarks ni modelos comparables adicionales.

## Limitaciones y advertencias

- No hay resultados de calidad de generacion publicados para esta cuantizacion; el autor solo verifico integridad de shards, tensores y checksums.
- La cuantizacion 5-bit puede degradar la precision frente al BF16, especialmente en tareas de vision o razonamiento complejo; no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Sin drafter MTP: no hay decodificacion especulativa, lo que reduce el throughput frente a variantes que si lo incluyen.
- Requiere `trust remote code` por el codigo del tokenizer de Qwen4 incluido en el repo.
- Dependencia estricta de mlx-vlm con soporte qwen4_moe; mlx-lm no es compatible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si hubiera terminos adicionales.
- Discrepancia entre el nombre comercial (35B) y el conteo real de parametros (55,96B): verificar antes de dimensionar el hardware.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-5bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Build GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
