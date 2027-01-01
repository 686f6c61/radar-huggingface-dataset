# Tinker-Stack/NemoChonk-Nano-95B-A7B-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-GGUF es la version cuantizada en formato GGUF (MXFP4) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante "abliterated" (sin capa de rechazo) del modelo Mistral 5 Nano de Mistral AI. Lo publica Tinker-Stack en Hugging Face y esta pensado para ejecutarse con llama.cpp en equipos locales o servidores con GPU, ofreciendo un modelo de mezcla de expertos (MoE) de 95.200 millones de parametros totales con solo 6.700 millones activos por token.

El modelo combina 32 bloques de atencion lineal GDP (Gated Delta Product, con actualizaciones Householder) y 8 bloques de atencion dispersa DSA (Deep Sparse Attention con indexador top-k de 2048), con 28 capas MoE de 512 expertos enrutados (top-10 mas uno compartido) y 4 capas densas. Su contexto declarado en metadatos alcanza 1.048.576 tokens, e incluye una capa MTP (multi-token prediction) de profundidad 3 y un proyector de vision (mmproj) para entrada multimodal.

Es relevante porque combina una arquitectura hibrida eficiente (atencion lineal + dispersa) con cuantizacion MXFP4 que reduce el peso a 55,2 GB, haciendo viable un modelo de 95B en hardware profesional, y porque la variante "uncensored" elimina los mecanismos de rechazo mediante ablacion direccional, algo demandado en comunidades de investigacion y despliegue sin filtros. No obstante, el propio autor advierte de que no se han ejecutado benchmarks ni pruebas de inferencia sobre este GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 bloques de atencion lineal GDP + 8 bloques de atencion dispersa DSA; 28 capas MoE + 4 densas; 1 capa MTP |
| Parametros totales | 98.492.739.727 (~98,5B segun metadatos Hub; 95,2B segun model card) |
| Parametros activos | 6,7B (MoE con 512 expertos enrutados, top-10 + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings); no probado mas alla de 262.144 |
| Tipos de cuantizacion | MXFP4 para expertos enrutados (4,48 bpw), Q8_0 para tensores densos/atencion, F16 para 72 escalares de mezcla hyper-connection; proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp); tambien disponible el flujo de conversion desde BF16 |

### Detalles adicionales de arquitectura

| Componente | Detalle |
|---|---|
| Capas | 40 bloques en total |
| Atencion lineal GDP | 24 cabezas qk / 24 cabezas v, dk 128, dv 64, conv 4, 3 actualizaciones Householder |
| Atencion dispersa DSA | 16 q / 1 kv, head_dim 256, NoPE, 4 cabezas de indexador, top-k 2048 |
| MoE | 512 expertos enrutados, top-10 + 1 compartido; latente 768, intermedio 4096; residual ancho de 3 flujos |
| MTP | 1 capa, profundidad 3 |
| Vocabulario | 262.144 tokens |
| Tamano de fichero principal | 55,2 GB (MXFP4) |
| Tamano proyector de vision | 1,83 GB (Q8_0) |

## Arquitectura y entrenamiento

El modelo es una arquitectura transformer hibrida de 40 bloques que alterna dos mecanismos de atencion: 32 bloques de atencion lineal GDP, con 24 cabezas qk y 24 cabezas v, dimension de clave 128, dimension de valor 64, convolucion de 4 y 3 actualizaciones Householder; y 8 bloques de atencion dispersa DSA, con 16 cabezas de query, 1 de key/value, dimension de cabeza 256, NoPE, 4 cabezas de indexador y seleccion top-k de 2048 tokens. Esta combinacion busca mantener coste subcuadratico en secuencias largas de hasta 1.048.576 tokens, delegando la atencion global dispersa a un subconjunto de capas.

La mezcla de expertos ocupa 28 de las 40 capas (las otras 4 son densas), con 512 expertos enrutados por capa, top-10 mas un experto compartido, tamaño latente de 768, dimension intermedia de 4096 y un residual ancho de 3 flujos. El vocabulario es de 262.144 tokens. Adicionalmente, incluye una capa MTP (multi-token prediction) de profundidad 3, util para decodificacion especulativa, y un proyector de vision separado (mmproj) que habilita entrada multimodal.

La variante "uncensored" proviene de OpenUncensored, que aplica ablacion direccional a 72 tensores densos de escritura residual en los bloques 8 a 35. Los expertos enrutados, el codificador de vision, la capa MTP y el router son identicos byte a byte al modelo mistralai/NemoChonk-Nano-95B-A7B-Preview. La cuantizacion GGUF conserva los bloques MXFP4 originales de los expertos (cuantizados una sola vez en el lanzamiento) y solo recuantiza a Q8_0 los tensores densos de atencion, sin usar imatrix. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF, DPO o RL.

## Capacidades

- Generacion de texto conversacional multirronda con plantilla de chat Mistral v15.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo configurables (`low`, `high`, `max`).
- Capacidad multimodal: entrada de imagenes mediante el proyector de vision (mmproj Q8_0, 1,83 GB).
- Contexto extendido de hasta 1.048.576 tokens segun metadatos (probado hasta 262.144 en llama.cpp).
- Capa MTP de profundidad 3, util para generacion especulativa.
- Vocabulario amplio de 262.144 tokens, orientado a cobertura multilingue y de codigo (idiomas exactos no disponibles).
- Variante sin rechazo ("uncensored" / "abliterated") que reduce negativas a peticiones consideradas sensibles.
- No se documentan explicitamente en la informacion disponible capacidades de tool calling ni de agentes multi-paso, aunque el modelo base Mistral 5 Nano suele soportarlas; no disponible.
- Compatible con la API de endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: con hasta 1.048.576 tokens de contexto, el modelo puede gestionar conversaciones multirronda muy largas con historial extenso, y la variante sin filtros permite desplegarlo en entornos donde se controla el sesgo a nivel de sistema en lugar del modelo.
- Asistente de analisis de documentos extensos: permite ingerir contratos, informes o codigos de mas de 250.000 tokens por inferencia, gracias a la combinacion de atencion lineal GDP y atencion dispersa DSA con top-k 2048.
- Generacion de codigo en local: con 6,7B de parametros activos y cuantizacion MXFP4, se puede servir en una unica GPU profesional mediante llama-server, integrarlo en un IDE o en pipelines de revision automatica de PRs.
- Analisis de imagenes y documentos escaneados: usando el proyector de vision (mmproj Q8_0) el modelo puede describir capturas, leer diagramas o resumir paginas escaneadas en flujos de automatizacion documental.
- Investigacion en seguridad y alineacion: la variante "uncensored" permite estudiar diferencias de comportamiento frente al modelo original con el mismo esqueleto de pesos en los expertos, lo que la hace util para experimentos sobre capacidad de rechazo.
- Despliegue en entornos con restricciones regulatorias estrictas: al ejecutarse localmente con llama.cpp, no requiere enviar datos a APIs externas, util para sanidad, legal o defensa.
- Prototipado de agentes con contexto largo: la capa MTP y la ventana de 1M tokens permiten experimentar con razonamiento extendido en tareas de planificacion, aunque la ausencia de benchmarks oficiales exige validacion concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este GGUF. La model card advierte explicitamente: "No benchmark of this GGUF has been run. Header-checked and quantized; not yet loaded for inference."

Para cifras de evaluacion del modelo base (Mistral 5 Nano) y de la ablacion, la model card remite a la ficha de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, cuyos datos numericos no se incluyen en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero MXFP4 pesa 55,2 GB, mas 1,83 GB del proyector de vision y KV cache adicional; con contexto de 262.144 tokens la VRAM total supera ampliamente los 60-70 GB, por lo que se recomienda configuracion multi-GPU o GPU con 80 GB o mas para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, L40S, o configuracion multi-GPU (2x RTX 4090 24 GB, 2x RTX A6000 48 GB) para contexto reducido.
- En consumer GPU: no cabe en una RTX 4090 (24 GB) ni similar; requiere al menos dos GPUs consumer con soporte de offload, o ejecucion mixta GPU+CPU (lenta).
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) en builds posteriores a diciembre de 2026 con soporte NemoChonk (PRs #35028, #35052, #35206); no se confirma soporte en vLLM, TGI u Ollama, dado que estas plataformas podrian no integrar aun la arquitectura hibrida GDP/DSA.
- Latencia y throughput estimados: no disponible. Con 6,7B de parametros activos, el throughput esperado en una H100 con contexto moderado seria alto, pero no hay mediciones publicadas.
- Nota: el autor indica que el archivo ha sido verificado de cabecera y cuantizado, pero no cargado aun para inferencia real, por lo que cualquier requisito practico esta por validar.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tinker-Stack/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | 95,2B / 6,7B (MoE) | 1M (no probado >262K) | Mistral 5 Ecosystem Open-Weight | Este modelo; cuantizado MXFP4, uncensored |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Base BF16 del presente GGUF, tambien abliterated |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Modelo de referencia oficial, con rechazo de seguridad activo |
| Modelos Mistral 5 Nano densos (familia) | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | No hay datos concretos en la informacion proporcionada |

La comparativa de benchmarks entre estos modelos no esta disponible en la documentacion proporcionada; la model card del GGUF remite a la ficha del base para cifras.

## Limitaciones y advertencias

- No se ha ejecutado ningun benchmark ni prueba de inferencia sobre este GGUF; solo se ha verificado la cabecera y la cuantizacion.
- El contexto es de 1.048.576 tokens en metadatos pero no se ha probado mas alla de 262.144; el comportamiento en contextos muy largos es desconocido.
- La ablacion direccional puede degradar capacidades generales o introducir desviaciones imprevistas; la propia model card remite a la evaluacion del modelo base, no incluida aqui.
- Riesgo de alucinacion inherente a los modelos abliterated, ya que la ablation puede reducir mecanismos de inseguridad adicionales, incluyendo los que avisan de contenido incorrecto o incierto.
- Sesgos no documentados en la informacion disponible; los datos de entrenamiento, composicion y etapas de alineacion (RLHF/DPO) no se especifican.
- La licencia mistral-5-ecosystem-open-weight-license debe revisarse en LICENSE.md antes de uso comercial; no se detallan aqui sus condiciones (uso aceptable, atribucion, restricciones).
- Requiere builds de llama.cpp posteriores a diciembre de 2026 con soporte NemoChonk (PRs #35028, #35052, #35206); no funcionara en versiones anteriores.
- Tamanos del modelo: los metadatos cotejan 98,5B de parametros totales frente a los 95,2B de la model card, posiblemente por no excluir la capa MTP u otros tensores; puede haber discrepancias al comprobar requisitos de VRAM.
- El uso de la variante "uncensored" puede conllevar responsabilidades legales o regulatorias en sectores con obligaciones de moderacion de contenido.
- Repositorio recien creado (sin descargas ni likes registrados a fecha 1 de enero de 2027); no ha pasado por validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tinker-Stack/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo de referencia oficial (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull requests de llama.cpp con soporte NemoChonk: #35028, #35052, #35206 (referenciados en la model card; sin URL directa en la informacion disponible)
