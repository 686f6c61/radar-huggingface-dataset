# WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 95.200 millones de parametros totales y 6.700 millones activos por token, desarrollado conjuntamente por Mistral AI y NVIDIA. Esta ficha corresponde a la conversion realizada por WaveCut al formato propietario NInfer v4, que preserva los expertos enrutados en precision MXFP4 (4 bits con escala E8M0) y mantiene el resto de tensores en BF16/FP32 originales.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 95B con solo 6,7B activos en una unica GPU NVIDIA de gama profesional, gracias a una combinacion de cuantizacion MXFP4, residencia de expertos en RAM del host o disco, y un drafter MTP (multi-token prediction) incluido en el propio fichero. El modelo acepta entrada de imagen y texto (pipeline `image-text-to-text`), incorpora el tokenizador Tekken v15 y el codificador de imagen Pixtral, y se distribuye bajo la licencia Mistral 5 Ecosystem Open Weight.

El paquete NInfer v4 ocupa 57,79 GiB y requiere exclusivamente el runtime NInfer-all 2026-12-18.7 o posterior, lo que lo hace inutilizable con vLLM, llama.cpp, TGI u otros motores convencionales sin reconversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con codificador de imagen Pixtral y drafter MTP |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) por token |
| Longitud de contexto | 65.536 tokens (configuracion de pruebas; el modelo base admite contexto largo) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados (4 bits, bloques de 32 valores con escala E8M0); BF16/FP32 para tensores densos; Q4_0 para la matriz de salida del drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | `.ninfer` (formato propietario NInfer v4); el modelo base original esta en safetensors MXFP4 |
| Tamano del fichero convertido | 57,79 GiB |
| Tamano del repositorio | 312,3 GB |
| Tokenizador | Tekken v15 |
| Runtime requerido | NInfer-all 2026-12-18.7 o posterior (Linux y Windows, o imagen Docker) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal entrenado conjuntamente por Mistral AI y NVIDIA. La parte de texto utiliza una arquitectura de mezcla de expertos con 95,2B de parametros totales y 6,7B activos por token, lo que reduce drasticamente el coste computacional por token frente a un modelo denso de tamano equivalente. La parte de vision esta gestionada por el codificador Pixtral, que permite procesar imagenes junto con texto en el mismo contexto. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, y esta publicacion es una conversion cuantizada del mismo.

La conversion realizada por WaveCut preserva los expertos enrutados en MXFP4 originales: cada bloque mantiene los 32 codigos de 4 bits y su escala E8M0, y el conversor unicamente reordena los nibbles empaquetados para adaptarlos al motor NInfer. Los tensores BF16 y FP32 permanecen en su precision original, de modo que una matriz densa BF16 cuyos bloques de 256 valores caben se almacena a 12 bits por valor sin perdida. El fichero incluye ademas el tokenizador Tekken v15, el codificador de imagen Pixtral, un drafter MTP con copia Q4_0 de la matriz de salida y una plantilla de chat con los formatos de tool calling y respuesta de mistral-common v15. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 65.536 tokens.
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`) mediante el codificador Pixtral.
- Soporte de tool calling y function calling mediante los formatos de mistral-common v15 incluidos en la plantilla de chat.
- Modo de razonamiento configurable via `--reasoning-effort` (por ejemplo, `low`).
- Decodificacion especulativa mediante drafter MTP integrado en el fichero, con hasta dos borradores simultaneos (`--spec mtp --draft-tokens 2`).
- Salida estructurada mediante `ninfer-serve --structured-output`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 65.536 tokens) y tool calling para consultar sistemas internos, lo que permite resolver incidencias sin escalar a un humano en la mayoria de los casos.
- Analisis de documentos con imagenes: gracias al codificador Pixtral, puede extraer informacion de capturas, formularios o diagramas combinados con texto, util en flujos de digitalizacion de facturas o revision de contratos.
- Generacion de codigo asistida: el soporte de tool calling y salida estructurada permite integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias.
- Despliegue en una unica GPU profesional: con residencia de expertos en RAM del host, el modelo cabe en una RTX PRO 6000 Blackwell con unos 6,3 GiB de pesos fijos en GPU y 44,6 GiB de expertos en memoria fijada, lo que lo hace viable para equipos con un solo acelerador.
- Agentes multi-paso: el modo de razonamiento configurable y la decodificacion especulativa MTP permiten construir agentes que planifican y ejecutan acciones con latencia reducida (hasta 273,5 tok/s con dos borradores MTP en GPU).
- Servicio de inferencia con salida estructurada: `ninfer-serve --structured-output` facilita la integracion en APIs que requieren respuestas en JSON u otros formatos validables.
- Evaluacion de modelos MoE cuantizados en investigacion: al preservar los expertos MXFP4 originales y los tensores densos en BF16/FP32, sirve como referencia para estudiar el impacto de la cuantizacion en modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de inferencia del runtime NInfer-all 2026-12-18.7 sobre una RTX PRO 6000 Blackwell Workstation Edition a 600 W, con 128 tokens nuevos y contexto de 65.536 tokens:

| Expertos | Tokens de entrada | Primer token | Prompt tok/s | Decode tok/s | Dos borradores MTP, tok/s |
|---|---:|---:|---:|---:|---:|
| GPU | 4.096 | 0,42 s | 9.850 | 190,8 | 273,5 |
| GPU | 64.000 | 5,0 s | 12.900 | 182,4 | 251,1 |
| RAM | 4.096 | 0,47 s | 8.800 | 163,3 | 218,5 |
| RAM | 64.000 | 6,3 s | 10.100 | 158,3 | 234,5 |

Las filas de RAM mantienen los expertos enrutados en memoria fijada con una cache de GPU de 44,6 GiB y usan `--spec mtp --draft-tokens 2` para la columna MTP.

## Requisitos de hardware

- VRAM estimada: con todos los expertos en GPU, los pesos de texto ocupan 52,4 GiB; con expertos en RAM del host, la GPU solo mantiene unos 6,3 GiB de pesos fijos de texto y una cache de 44,6 GiB para expertos.
- RAM del sistema: el modo host requiere al menos 44,6 GiB de memoria fijada para los expertos enrutados, mas espacio para el sistema operativo, activaciones, cache KV, transferencias de expertos y cache del dispositivo.
- Almacenamiento: el fichero `.ninfer` ocupa 57,79 GiB; en modo disco (`--expert-residency disk`) se recomienda SSD local rapido.
- GPU recomendadas: RTX PRO 6000 Blackwell Workstation Edition (configuracion probada por el autor). No se dispone de datos para A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: no disponible; el modelo requiere al menos 52,4 GiB de VRAM en modo GPU completa, lo que excede las GPU de consumo habituales.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-18.7 o posterior (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- Latencia y throughput: primer token entre 0,42 s y 6,3 s segun modo y longitud de entrada; decodificacion entre 158,3 y 190,8 tok/s sin MTP y entre 218,5 y 273,5 tok/s con dos borradores MTP.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` comparte arquitectura y parametros (95,2B totales, 6,7B activos) pero se distribuye en safetensors MXFP4 y no esta atado a un runtime propietario. Existe tambien una variante `WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all` en el mismo formato NInfer v4. No se dispone de informacion sobre alternativas de otros fabricantes para completar la comparativa.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: el fichero `.ninfer` no es compatible con motores estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integracion en infraestructuras existentes.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con condiciones especificas que deben revisarse antes de cualquier uso comercial; no se dispone del texto completo en la informacion proporcionada.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles sin evaluacion previa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Requisitos de memoria elevados: incluso en modo host se necesitan 44,6 GiB de RAM fijada mas la cache de GPU, lo que descarta equipos con menos de 64 GiB de memoria total.
- Modo disco: usar `--expert-residency disk` introduce latencia adicional por transferencias desde SSD; no se proporcionan mediciones de throughput en ese modo.
- Contexto maximo: las pruebas se realizaron con 65.536 tokens; no se especifica si el modelo soporta contextos mayores en este formato.
- El proyecto NInfer-all depende de financiacion externa segun el autor, lo que puede afectar a la continuidad del mantenimiento.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos originales MXFP4 (safetensors, configuracion y tokenizador Tekken): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/main
- Pesos NInfer v4 (57,79 GiB): https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all/blob/main/NemoChonk-Nano-95B-A7B-Preview-MXFP4-ninferall-v4.ninfer
- Variante OpenUncensored en NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all
- Runtime NInfer-all 2026-12-18.7: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.7
- Repositorio NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guia de Nano para texto, imagenes, MTP y colocacion de expertos: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Contacto del autor para patrocinio: https://selit.ski/#contact
