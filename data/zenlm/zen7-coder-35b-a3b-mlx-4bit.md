# zenlm/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B MLX 4-bit es una especializacion para programacion dentro de la familia Zen 7, publicada por zenlm bajo licencia Apache-2.0. Se distribuye como cuantizacion de 4 bits en formato MLX, pensada para ejecutarse en Apple Silicon, y deriva del modelo base `zenlm/zen7-35b-a3b`. El paquete corresponde a la release `v20261222-v2g-hardortho-a085` e incorpora 57 tensores fusionados.

El modelo emplea una arquitectura MoE de tipo Qwen4 con 40 capas y 8 expertos enrutados por token sobre un total de 256, una longitud de contexto declarada de 1.048.576 posiciones y `ple_layer_ids = [2]`. La cuantizacion asigna 4 bits a 586 modulos indexados y 8 bits a 76, todos con grupos de 64. El index de tensores mapea 2.271 nombres de tensor a 7 shards, con 31.391.799.519 bytes declarados.

Su relevancia practica esta en ofrecer un modelo de codigo de gran tamano con enrutamiento disperso que puede cargarse en equipos Apple Silicon mediante MLX, con un peso total de ficheros de 31.416.349.343 bytes repartidos en 8 archivos. La model card advierte de que el manifiesto de release no concuerda con los checksums actuales de `config.json` y `tokenizer_config.json`, y de que no se acompana ningun informe de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4, 40 capas, 8 expertos enrutados por token de 256 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 posiciones (limite de posicion configurado) |
| Tipos de cuantizacion | 4-bit (586 modulos) y 8-bit (76 modulos), grupos de 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards, indice `model.safetensors.index.json`) y pesos de recurrencia en `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) basado en la configuracion Qwen4: 40 capas, enrutamiento de 8 expertos por token sobre 256 disponibles, `ple_layer_ids = [2]` y un limite de posiciones de 1.048.576. El paquete MLX declara 2.271 tensores repartidos en 7 shards y anade 24.549.824 bytes de pesos de recurrencia en `extras/zen7_loop_weights.safetensors`. La cuantizacion es mixta: 4 bits para 586 modulos indexados y 8 bits para 76, con grupos de 64.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa o atencion lineal. La model card indica que el limite de posiciones por si solo no establece la calidad de recuperacion a esa longitud.

## Capacidades

- Generacion de texto conversacional y orientada a codigo, segun los tags `code` y `agentic-coding`.
- Enrutamiento MoE con 8 expertos activos por token, lo que reduce el coste por token frente a un modelo denso del mismo tamano total.
- Capacidades de programacion agentica declaradas por el autor mediante el tag `agentic-coding`.
- Soporte multilingue limitado al ingles (`en`).
- Compatibilidad con Apple Silicon mediante la libreria MLX.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Asistente de programacion local en Mac con Apple Silicon: el modelo puede cargarse con MLX y usarse en editores o terminales para autocompletado y refactorizacion sin enviar codigo a servicios externos, aprovechando el formato 4-bit para reducir el peso en memoria unificada.
- Revision de codigo en pipelines de integracion continua: al ser un especialista en codigo, puede integrarse como paso de analisis estatico asistido para detectar patrones problematicos o proponer parches, siempre que se valide la salida antes de aplicar cambios.
- Generacion de tests unitarios: dado un modulo o una funcion, el modelo puede producir casos de prueba iniciales que el desarrollador revisa y completa, aprovechando su entrenamiento orientado a codigo.
- Migracion y traduccion entre lenguajes: el modelo puede convertir fragmentos de un lenguaje a otro y explicar las diferencias, un escenario habitual en equipos que modernizan codebases.
- Documentacion tecnica de codigo: generacion de docstrings, comentarios y guias de uso a partir de ficheros fuente, con la ventaja de ejecutarse en local para codigo propietario.
- Prototipado de agentes de codigo: el tag `agentic-coding` sugiere uso en bucles de planificacion y edicion, aunque la ausencia de documentacion sobre tool calling obliga a validar esa integracion antes de llevarla a produccion.
- Exploracion de contextos muy largos: con un limite de 1.048.576 posiciones puede procesar repositorios o ficheros extensos, si bien la propia model card advierte de que el limite de posiciones no garantiza la calidad de recuperacion a esa distancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala explicitamente que no acompana ningun informe de benchmarks al paquete de pesos.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon mediante MLX; no se documentan requisitos para GPU NVIDIA.
- El conjunto de ficheros ocupa 31.416.349.343 bytes en 8 archivos, por lo que la memoria unificada necesaria sera del orden de decenas de gigabytes; no se proporciona una cifra de VRAM o memoria unificada recomendada.
- No se indica si cabe en GPU de consumo concretas ni en que modelos de Mac.
- Opciones de despliegue: MLX (libreria declarada en el repo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato MLX 4-bit no es directamente compatible con esos motores sin conversion.
- Latencia y throughput: no disponibles.
- El modelo ocupa un repo de 125,0 GB segun Hugging Face, mientras que los ficheros de modelo y acompanamiento suman 31.416.349.343 bytes; conviene verificar el contenido descargado antes de desplegar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas para este paquete.
- El manifiesto de release (`zen_release_manifest.json`) no concuerda con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los ficheros publicados a esa estampa de release.
- El indice declara 31.391.799.519 bytes e incluye 284.655 bytes de cabeceras de shard; los tensores ocupan 31.391.514.864 bytes. Un cargador que valide el indice solo contra los bytes de tensores puede rechazar esta revision.
- La longitud de contexto de 1.048.576 posiciones no garantiza por si sola una recuperacion fiable a esa distancia, segun la propia model card.
- La certificacion de formato emparejado (paired-format certification) permanece sin verificar.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero deben respetarse los terminos de Apache-2.0 y revisarse `NOTICE` y `LICENSE`.
- La cuantizacion 4-bit y 8-bit introduce perdida de precision respecto al modelo base; no hay evaluacion publicada del impacto en calidad.
- No se documenta soporte de tool calling ni de agentes multi-paso mas alla del tag `agentic-coding`, por lo que su uso en produccion como agente requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Lista de checksums SHA256: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
