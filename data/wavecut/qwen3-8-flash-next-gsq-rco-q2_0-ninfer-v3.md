# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer-all, derivado del GGUF cuantizado de ISTA-DASLab (Qwen3.8-Flash-Next GSQ-RCO Q2_0). El modelo subyacente es Qwen3.8-Flash-Next, un mixture of experts de 125.000 millones de parametros con 48 capas, 512 expertos enrutados por capa (10 activos por token) y aproximadamente 6.000 millones de parametros activos. El artefacto aplica una cuantizacion mixta de 2,40 bits por peso sobre los pesos del transformer, con el objetivo de ejecutar el modelo en GPUs de consumo como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

La relevancia de este artefacto es de nicho pero tecnica: no es un modelo nuevo, sino un formato de pesos optimizado para velocidad en NInfer-all (fork de NInfer mantenido por el autor). Mantiene los bloques ggml de cada tensor byte a byte (salvo las proyecciones de hiper-conexion, recuantizadas de BF16 a Q8_0), incluye el bloque MTP y el drafter DFlash2 para decodificacion especulativa, y anade una torre de vision en BF16 de 0,9 GB. El repositorio ocupa 294,5 GB y acumula unas 13.228 descargas.

Es importante senalar que el artefacto solo funciona en NInfer-all: las builds estandar de NInfer lo rechazan, y la libreria declarada es `ninfer`. Para quien no use ese motor, el punto de partida recomendado es el GGUF base de ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) hibrida: 36 capas Gated DeltaNet y 12 capas de atencion dispersa (QSA), con proyecciones de hiper-conexion |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B); 10 de 512 expertos activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_0 en bancos gate, up y down de expertos enrutados; tipos mixtos por tensor en expertos compartidos (Q2_0, Q3_K, Q4_0, Q4_K, Q5_0, Q5_K, Q6_K, Q8_0, IQ4_XS, IQ4_NL); Q5_K y Q3_K en cabeza de salida y tabla de tokens; router en BF16; proyecciones de hiper-conexion en Q8_0; controles GDN, normas, convolucion, `A_log` y `dt_bias` en BF16/FP32; torre de vision en BF16. Media de 2,40 bits por peso en los pesos del transformer |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` con `license_name: qwen-community-license-1.0`) |
| Formato de pesos | Artefacto NInfer v3 (formato propio del motor, basado en GGUF); torre de vision en GGUF `mmproj` BF16 |

## Arquitectura y entrenamiento

El modelo base combina dos mecanismos de atencion en una pila de 48 capas: 36 capas de Gated DeltaNet (una arquitectura de estado lineal, GDN) y 12 capas de atencion dispersa (QSA, sparse attention). Esta mezcla reduce el coste computacional frente a una atencion completa en todas las capas, algo coherente con un modelo disenado para servir en GPUs de consumo. Sobre esa pila se anaden proyecciones de hiper-conexion, que en este artefacto se recuantizan de BF16 a Q8_0 respecto al GGUF original (cambio fechado el 9 de octubre de 2026).

La parte MoE tiene 512 expertos enrutados por capa con 10 activos por token, mas expertos compartidos. El enrutador se mantiene en BF16. Los expertos enrutados usan Q2_0 en los bancos gate, up y down, almacenados en orden expert-major para que cada experto ocupe un rango contiguo de bytes, lo que facilita la carga por demanda. Q2_0 es, segun el autor, la variante orientada a velocidad que evita los formatos con tabla de busqueda.

El artefacto incorpora el bloque MTP (multi-token prediction) y el drafter DFlash2 de incoai para decodificacion especulativa; con expertos en host, NInfer usa DFlash2 salvo que `--spec` indique otra cosa. La torre de vision es la de Qwen3.5/3.6 en BF16 (0,9 GB), con 27 bloques de anchura 1152 que fusionan parches 2x2 sobre la dimension 2560 del modelo de texto, e incluye las configuraciones de preprocesado de imagen y video del checkpoint. La tabla de n-gramas no esta en este archivo: el componente `ngram` referencia una tabla publicada aparte (hash SHA-256 `dd55c289…6cc3`).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 125B con unos 6B de parametros activos por token.
- Procesamiento de imagen y video: pipeline `image-text-to-text` con torre de vision de 27 bloques y preprocesado de imagen y video.
- Decodificacion especulativa mediante el bloque MTP y el drafter DFlash2, orientada a reducir latencia en generacion autoregresiva.
- Salida estructurada (structured output) en el motor NInfer-all.
- Servicio concurrente de hasta ocho peticiones simultaneas con reutilizacion de prefijo de prompt (prompt-prefix reuse).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la ficha de Hugging Face no declara idiomas.
- Modo think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto esta pensado para RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, con 2,40 bits por peso en el transformer. Un usuario con una de esas tarjetas puede ejecutar un MoE de 125B con unos 6B activos sin depender de un cluster.
- Servicio de chat multimodal con imagenes: la torre de vision en BF16 permite pasar imagenes junto al texto en el pipeline `image-text-to-text`; el motor admite hasta ocho peticiones concurrentes, adecuado para un servicio interno de analisis de capturas o documentos escaneados.
- Procesamiento de video de baja frecuencia: las configuraciones de preprocesado de video del checkpoint permiten resumir o etiquetar clips cortos, aunque la longitud de contexto no esta documentada y hay que validarla antes de usarlo en produccion.
- Aceleracion de generacion con decodificacion especulativa: al incluir MTP y DFlash2, el artefacto es adecuado para cargas donde la latencia por token importa, como asistentes interactivos, siempre que se use NInfer-all con `--spec` o el comportamiento por defecto con expertos en host.
- Integracion en pipelines con salida estructurada: la salida estructurada del motor permite obtener JSON u otros formatos fijos para extraccion de campos de documentos o clasificacion, sin postprocesado fragil.
- Reutilizacion de prefijos en cargas repetitivas: el prompt-prefix reuse acelera escenarios con un prefijo comun largo (por ejemplo, instrucciones de sistema extensas o un documento de referencia fijo en cada consulta).
- Reproduccion de resultados de investigacion sobre cuantizacion extrema: el artefacto conserva los bloques ggml del GGUF base y documenta cada recuantizacion, lo que permite comparar Q2_0 mixto frente al GGUF de ISTA-DASLab en el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se da una cifra explicita. El repositorio ocupa 294,5 GB, pero incluye el bloque MTP, la torre de vision (0,9 GB) y componentes auxiliares; con 2,40 bits por peso sobre los pesos del transformer, la huella en memoria es sustancialmente menor que el tamano del repo, aunque no se puede derivar un valor exacto con los datos disponibles.
- GPUs objetivo declaradas en las etiquetas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. El autor no detalla configuracion por tarjeta ni si se requiere descarga de expertos a host.
- El autor menciona el uso de "expertos en host", lo que implica offload de expertos a memoria del sistema y, por tanto, RAM adicional no cuantificada.
- Cabe en GPU de consumo: si, segun las etiquetas del autor, en las cuatro tarjetas citadas.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, desde el commit `5395ec30b`; para la tabla de n-gramas, desde `57395b20b`). Las builds estandar de NInfer rechazan estos archivos. Existe imagen Docker `ghcr.io/iamwavecut/ninfer-all` y builds en GitHub Releases (compatible con 2026-12-17.4).
- vLLM, llama.cpp, Ollama y TGI no estan soportados para este artefacto segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3 | 125B totales, ~6B activos | No disponible | NInfer v3, solo NInfer-all | qwen-community-license-1.0 | Hugging Face, ~13.228 descargas |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 125B totales, ~6B activos | No disponible | GGUF | No disponible en esta ficha | Hugging Face |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | No aplica (tabla auxiliar) | No aplica | Tabla n-gramas para NInfer-all | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, motor y disponibilidad.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el artefacto no carga en NInfer estandar ni en otros motores (llama.cpp, vLLM, Ollama). Requiere compilar la rama `master` de `iamwavecut/ninfer-all` desde el commit `5395ec30b` o usar la imagen Docker del proyecto.
- Cuantizacion muy agresiva: 2,40 bits por peso en los pesos del transformer y Q2_0 en los bancos de expertos enrutados. Es esperable degradacion de calidad frente al modelo en BF16, aunque no hay benchmarks publicados que la cuantifiquen.
- Proyecto mantenido por una sola persona con financiacion inestable: el autor declara pagar las GPU de pruebas de su bolsillo y busca patrocinadores, lo que supone un riesgo de mantenimiento para uso en produccion.
- Tabla de n-gramas externa: el archivo no la incluye; hay que descargar `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all` o una tabla equivalente con las mismas constantes de hash y geometria.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones o documentos largos sin medirla.
- Idiomas no declarados: no hay garantia de cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Licencia comunitaria de Qwen (qwen-community-license-1.0): conviene revisar sus terminos antes de uso comercial; la ficha la etiqueta como `other`, no como licencia permisiva.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre evaluaciones de sesgo o tasas de alucinacion en la documentacion disponible.
- El repositorio ocupa 294,5 GB, por lo que el espacio en disco y el tiempo de descarga son considerables antes de poder probar el modelo.

## Enlaces

- Ficha del artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit minimo del motor: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit para tablas de n-gramas alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
- Referencias arXiv citadas en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de titulo ni contenido en la informacion proporcionada)
