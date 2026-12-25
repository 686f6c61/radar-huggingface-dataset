# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Q2_0 NInfer v3 es un artefacto cuantizado en formato GGUF del modelo Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) de 125.000 millones de parametros con unos 6.000 millones activos por token. Lo publica el usuario WaveCut como empaquetado especifico para su motor de inferencia NInfer-all, a partir del GGUF original de ISTA-DASLab. La cuantizacion GSQ-RCO Q2_0 aplica una media de 2,40 bits por peso sobre los pesos del transformer, con tipos de cuantizacion ggml mixtos por tensor (de Q2_0 a Q6_K).

El modelo resuelve el problema de ejecutar un MoE de 125B parametros en GPUs de consumo y de gama profesional (RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000) mediante cuantizacion agresiva y decodificacion especulativa con el drafter DFlash2 incluido en el propio archivo. Es relevante porque combina un modelo multimodal (pipeline image-text-to-text, con torre de Vision Qwen3.5/3.6) con un stack de inferencia optimizado para baja precision y concurrencia.

La ficha describe el artefacto tal como lo publica WaveCut; los datos de arquitectura del modelo base (48 capas, 512 expertos enrutados por capa, 10 activos) provienen de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer hibrido): 48 capas, 512 expertos enrutados por capa, 10 activos por token; 36 capas Gated DeltaNet y 12 capas de atencion dispersa (QSA); bloque MTP y drafter DFlash2 incluidos |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_0 (expertos enrutados, 2,40 bits por peso de media), Q2_0/Q3_K/Q4_0/Q4_K/Q5_0/Q5_K/Q6_K/Q8_0/IQ4_XS/IQ4_NL (expertos compartidos y capas), Q5_K y Q3_K (cabeza de salida y tabla de tokens), BF16 (router), Q8_0 (proyecciones hyper-connection), BF16/FP32 (controles GDN, normas, convolucion, A_log, dt_bias) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (licencia "other" en el repo) |
| Formato de pesos | GGUF (NInfer v3; requisito de motor NInfer-all) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 125B parametros con 48 capas, cada una con 512 expertos enrutados de los que 10 se activan por token, lo que da unos 6B parametros activos. La arquitectura no es un transformer clasico: combina 36 capas Gated DeltaNet (GDN), un mecanismo de estado recurrente con controles y sesgos propios (`A_log`, `dt_bias`, convolucion y normas en BF16/FP32), con 12 capas de atencion dispersa (QSA). El bloque MTP (multi-token prediction) y el drafter DFlash2 estan presentes en el propio archivo para habilitar decodificacion especulativa.

La cuantizacion es GSQ-RCO con precision mixta: los expertos enrutados se almacenan en Q2_0 con disposicion expert-major (un experto es un rango contiguo de bytes), los expertos compartidos y las capas GDN/QSA conservan los bloques ggml originales del GGUF de ISTA-DASLab, el router queda en BF16 y las proyecciones hyper-connection se recuantizaron de BF16 a Q8_0. La variante Q2_0 evita formatos con tabla de busqueda para priorizar velocidad. La torre de Vision es la de Qwen3.5/3.6 (27 bloques de ancho 1152, fusion 2x2 de parches a 2.560), en BF16 (0,9 GB). No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con un MoE de 125B parametros y ~6B activos, con presupuesto de computo reducido por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de Vision Qwen3.5/3.6 y el preprocesador de imagen y video del checkpoint.
- Decodificacion especulativa con el drafter DFlash2 integrado (con expertos en host por defecto; en releases posteriores al 2026-12-24.5, con todos los expertos en memoria de dispositivo para una peticion).
- Bloque MTP (multi-token prediction) incluido en el artefacto.
- Servido con hasta 64 peticiones concurrentes, reutilizacion de prefijo de prompt y salida estructurada en NInfer-all.
- Modalidades no disponibles: el soporte de tool calling, agentes, audio y capacidades multilingues no se documenta en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en workstation: el artefacto esta dimensionado para RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, de modo que un modelo de 125B parametros con vision puede ejecutarse en una unica GPU de consumo o prosumer con el motor NInfer-all.
- Servicio de chat con concurrencia: NInfer-all admite hasta 64 peticiones concurrentes con reutilizacion de prefijo de prompt, adecuado para atender un equipo interno con respuestas multimodales.
- Extraccion estructurada de informacion de documentos e imagenes: la salida estructurada del motor permite generar JSON u otros esquemas fijos a partir de entradas image-text.
- Prototipado de agentes con bajo coste por token: al activar solo ~6B de parametros por token sobre un total de 125B, el coste de computo por peticion se mantiene bajo frente a modelos densos del mismo tamano.
- Evaluacion de tecnicas de cuantizacion extrema: Q2_0 con precision mixta y expertos en disposicion expert-major permite medir la perdida de calidad y el throughput de un MoE a 2,40 bits por peso.
- Investigacion de decodificacion especulativa: el drafter DFlash2 y el bloque MTP integrados permiten experimentar con speculation sobre capas GATED DeltaNet y atencion dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repo de 41,0 GB en disco; la cuantizacion es de 2,40 bits por peso sobre los pesos del transformer (con BF16/FP32 para controles y normas).
- GPUs objetivo declaradas en las etiquetas del modelo: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000 (cabe en GPU de consumo y prosumer con expertos fuera de memoria o dentro segun el modo de NInfer-all).
- Despliegue: exclusivamente en NInfer-all (fork de NInfer, rama `master`), desde releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). El NInfer upstream no soporta estos archivos.
- Recomendaciones de GPU de gama alta (A100, H100) y latencias o throughput concretos: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de terceros. Se menciona como referencia el GGUF de origen ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF, que no lleva la optimizacion de motor NInfer v3 ni el drafter DFlash2.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all (rama `master` desde el commit `5395ec30b`); las builds de NInfer upstream lo rechazan y no es compatible con llama.cpp, vLLM, Ollama u otros motores habituales.
- La cuantizacion Q2_0 a 2,40 bits por peso puede degradar la calidad frente al modelo en BF16; no se publican evaluaciones de la perdida.
- La licencia qwen-community-license-1.0 impone condiciones propias que deben revisarse antes de uso comercial; el repositorio la declara como "other".
- La tabla de n-gramas no esta en este archivo: debe descargarse por separado el repositorio WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all.
- La torre de Vision depende de `mmproj-Qwen3.8-Flash-Next-BF16.gguf` (0,9 GB) y de la tabla de n-gramas referenciada; sin ellas, el componente correspondiente no funciona.
- No se documentan idiomas soportados, contexto maximo ni comportamiento de alucinacion; estas comprobaciones deben hacerse antes de llevar el modelo a produccion.
- El autor indica que el proyecto depende de financiacion externa para GPU rentals; no hay garantia de mantenimiento continuado mas alla de los commits citados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- GGUF base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit `5395ec30b`: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- NInfer upstream: https://github.com/Neroued/ninfer
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor (sponsorship): https://selit.ski/#contact
- Referencias arXiv citadas en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649 (no se detalla su contenido en la informacion proporcionada)
