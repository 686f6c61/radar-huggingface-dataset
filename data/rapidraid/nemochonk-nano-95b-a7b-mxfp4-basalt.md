# rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-MXFP4-Basalt es una conversion no oficial, en formato nativo de Basalt y cuantizada en MXFP4, del checkpoint Mistral and NVIDIA NemoChonk Nano 95B A7B Preview, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token. La ficha la publica el usuario rapidraid bajo la licencia mistral-5-ecosystem-open-weight-license, y su proposito es ejecutar el modelo en una unica GPU NVIDIA Blackwell con apoyo de memoria del sistema (offload de expertos a RAM mapeada).

El paquete incorpora el decodificador de texto, el tokenizador Tekken v15, un codificador de vision Pixtral de 30 capas con su patch merger y proyector de imagen, y un drafter MTP (multi-token prediction) para decodificacion especulativa. Esto convierte al modelo en multimodal (entrada de texto e imagen, salida de texto) con soporte de tool calling y razonamiento configurable. Es relevante porque demuestra un camino practico para servir un MoE de 95B en hardware de consumo de gama alta (RTX 5090 de 32 GB) mediante un formato de pesos empaquetado y un motor de inferencia especifico, aunque con fuertes restricciones de compatibilidad.

La version actual (V2) anade una copia portable del ranking de expertos con pesos, tokenizador y metadatos identicos a la version anterior, y el formato del pack no cambia. La libreria declarada es basalt, y el modelo esta marcado como experimental y trabajo en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con codificador de vision Pixtral de 30 capas y drafter MTP |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | A7B (aproximadamente 7B activos por token) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de arranque (`--max-context 32768`); no disponible un maximo oficial del modelo base |
| Tipos de cuantizacion | MXFP4 (expertos enrutados en E2M1 con escalas E8M0); proyecciones en BF16 y sesgos de router en FP32 |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Pack nativo `.basalt` (no compatible con GGUF ni con Transformers) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral y NVIDIA con 95B de parametros totales y unos 7B activos, disenado para reducir coste computacional por token manteniendo capacidad de un modelo grande. La conversion a MXFP4 aprovecha que el checkpoint original ya contiene expertos enrutados cuantizados: el conversor preserva los valores empaquetados E2M1 y las escalas E8M0 sin una segunda ronda de cuantizacion, y mantiene las proyecciones en BF16 y los sesgos del router en FP32. El pack incluye ademas el tokenizador Tekken v15, el codificador de vision Pixtral de 30 capas, el patch merger, el proyector de imagen y el drafter MTP.

En inferencia, Basalt puede servir el modelo con `--vision dynamic`, que carga el codificador de vision en RAM del sistema al arrancar y transmite sus pesos a la GPU durante las peticiones de imagen. El drafter MTP habilita decodificacion especulativa: con `--spec 4` se permiten hasta tres propuestas mas una fila objetivo, y el motor decide cuantas verificar segun confianza, tasa de aceptacion observada y tiempos. El motor tambien soporta asignacion dinamica de KV (`--kv-pool on`, mapeando VRAM fisica a medida que crece la conversacion) y seleccion top-K dispersa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`, y la extension `none` de Basalt que prellena un bloque de razonamiento vacio).
- Entrada multimodal: texto e imagen, con salida de texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling.
- Capacidades de vision mediante el codificador Pixtral de 30 capas y el proyector de imagen.
- Decodificacion especulativa con drafter MTP para reducir latencia.
- Gestion dinamica de contexto con reserva virtual de direcciones y liberacion de paginas KV.
- Soporte multilingue limitado a aleman e ingles.
- Endpoint compatible con OpenAI (`/v1/chat/completions`) en el servidor Basalt.
- Capacidad de ejecucion con offload de expertos a RAM del sistema cuando el modelo excede la VRAM disponible.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto y tool calling para consultar sistemas internos, con la ventaja de que el MoE activa solo unos 7B de parametros por token, reduciendo coste por respuesta.
- Analisis de imagenes en produccion: gracias al codificador Pixtral, permite clasificar, describir o extraer informacion de imagenes enviadas como data URLs base64 mediante la API compatible con OpenAI, integrandose en flujos de revision documental o soporte visual.
- Asistente de codigo con herramientas: el soporte de function calling y razonamiento configurable permite construir agentes que invocan APIs, ejecutan busquedas o encadenan pasos multi-turno en pipelines de desarrollo.
- Despliegue en estacion de trabajo con GPU de consumo: con una RTX 5090 de 32 GB y 128 GB de RAM, el modelo puede servirse localmente para prototipado, evaluacion interna o entornos con requisitos de privacidad, usando offload de expertos a RAM mapeada.
- Investigacion sobre cuantizacion MXFP4 y decodificacion especulativa: el pack y el fork de Basalt sirven como banco de pruebas para medir aceptacion del drafter MTP, seleccion top-K dispersa y gestion dinamica de KV.
- Generacion de texto multilingue aleman-ingles en entornos controlados: util para tareas de redaccion, resumen o traduccion entre ambos idiomas cuando no se requiere cobertura de otros idiomas.
- Evaluacion comparativa de MoE de gran tamano en hardware limitado: permite estudiar el compromiso entre colocacion de expertos en VRAM y RAM, latencia y throughput en un escenario reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack V2 ocupa 58,83 GiB en disco (la version solo texto, 53,97 GiB) y el modelo excede los 32 GB de VRAM; se requiere offload de expertos a RAM del sistema.
- Configuracion probada por el autor: RTX 5090 (32 GB), Ryzen 9 9900X, 128 GB de RAM, PCIe 4.0 x16 y CUDA 13.1 sobre Windows.
- GPU recomendadas: GPU NVIDIA Blackwell (la RTX 5090 es la unica verificada); no se proporcionan datos para A100, H100 u otras.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, pero solo con offload a RAM; hay que dejar margen para el sistema operativo, caches y la torre de vision ademas de los pesos.
- Opciones de despliegue: exclusivamente el fork de Basalt `basalt-nemochonk-nano` (rama `nemochonk-nano`); no es compatible con GGUF, Transformers ni con el loader upstream de Basalt PR #3023, que espera la arquitectura `mistral5`.
- Memoria de cache: el KV y los indices objetivo consumen 10.240 bytes por token con cache BF16 por defecto, o 5.280 bytes por token con la configuracion alternativa indicada en la model card.
- Latencia y throughput: no disponibles; el autor menciona que la decodificacion especulativa con `--spec 4` y la seleccion top-K dispersa reducen latencia, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MXFP4-Basalt (esta ficha) | 95B totales / ~7B activos | hasta 32.768 en ejemplo | mistral-5-ecosystem-open-weight-license | Pack `.basalt` en Hugging Face, solo con fork de Basalt |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | no disponible en la informacion | Checkpoint original en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta conversion.

## Limitaciones y advertencias

- Conversion no oficial y marcada como experimental y trabajo en curso; no cuenta con el respaldo de Mistral ni de NVIDIA.
- Incompatibilidad con GGUF, Transformers y con el loader upstream de Basalt: solo funciona con el fork `basalt-nemochonk-nano` y la arquitectura declarada `nemochonk`.
- Requiere GPU Blackwell y offload a RAM; el rendimiento dependera del ancho de banda PCIe y de la RAM disponible.
- Cobertura linguistica limitada a aleman e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar fiabilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la mistral-5-ecosystem-open-weight-license debe revisarse antes de cualquier uso comercial; la model card enlaza a LICENSE.md pero no detalla condiciones.
- Los limites de tokens pequenos pueden agotarse durante el razonamiento, ya que el bloque de razonamiento consume presupuesto antes de la respuesta.
- El presupuesto de arranque debe poder alojar una conversacion completa al maximo contexto configurado, lo que condiciona la memoria disponible.
- La torre de vision consume memoria adicional en GPU durante las peticiones de imagen.
- No se proporcionan datos de latencia, throughput ni calidad, lo que dificulta justificar su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint base (revision concreta): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Fork de Basalt: https://github.com/getraid/basalt-nemochonk-nano/tree/nemochonk-nano
- Revision del motor con KV dinamico y top-K disperso: https://github.com/getraid/basalt-nemochonk-nano/commit/3afd7573013db8247225d87238a5d417fd6d76d7
- Guia de instalacion y pruebas: https://github.com/getraid/basalt-nemochonk-nano/blob/3afd7573013db8247225d87238a5d417fd6d76d7/docs/models/nemochonk.md
- Requisitos de compilacion de Basalt: https://github.com/getraid/basalt-nemochonk-nano/blob/3afd7573013db8247225d87238a5d417fd6d76d7/docs/building.md
- PR #3023 de Basalt (loader upstream): https://github.com/jesdga95/basalt/pull/3023
- Loader upstream (codigo): https://github.com/jesdga95/basalt/blob/88fc6c1b6a47f0f0a4ce43d4ac6aff18697071aa/src/models/mistral5/pack.cpp#L43-L49
- Release V2 actual: https://huggingface.co/rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt/tree/main
- Release vision y MTP anterior: https://huggingface.co/rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt/tree/vision-mtp-v1
- Release solo texto original: https://huggingface.co/rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt/tree/text-only
