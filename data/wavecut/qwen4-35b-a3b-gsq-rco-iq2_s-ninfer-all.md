# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros con unos 3.000 millones activos por token, desarrollado por el equipo Qwen. Su arquitectura combina 40 capas —30 de Gated DeltaNet y 10 de atencion dispersa (QSA)—, 256 expertos enrutados por capa (8 activos mas un experto compartido), incrustaciones de n-gramas con hash, una torre de vision y un bloque MTP para prediccion multi-token. El artefacto aqui descrito es una cuantizacion mixta extremadamente agresiva (IQ2_S, 2,75 bits por peso) producida por ISTA-DASLab con los metodos GSQ y RCO, y empaquetada por WaveCut para el motor NInfer-all.

El problema que resuelve este artefacto concreto es la ejecucion de un MoE multimodal de 35B en hardware de consumo (especificamente RTX 3090 y RTX 4090). Con 15,0 GB de tamano de repositorio, el modelo cabe en una GPU de 24 GB junto con la caché de contexto, cosa imposible en precision nativa. Es relevante porque demuestra que el particionado fino por tipos ggml (IQ1_S a Q6_K segun tensor) permite degradar drasticamente el almacenamiento manteniendo la estructura de bloques original.

La distribucion tiene una dependencia critica: solo funciona con NInfer-all, el fork de NInfer mantenido por WaveCut, ya que el NInfer upstream rechaza este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con bloque MTP y torre de vision |
| Parametros totales | 35B (nomenclatura del modelo) |
| Parametros activos | Aproximadamente 3B por token (8 expertos enrutados + 1 compartido de 256 por capa) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ2_S global (2,75 bpw) con precision mixta por tensor: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

La arquitectura es una MoE con dos tipos de capa alternados: 30 capas de Gated DeltaNet (mecanismo de atencion lineal) y 10 capas de atencion dispersa (QSA). Cada capa enruta cada token a 8 de 256 expertos, mas un experto compartido. Adicionalmente incorpora incrustaciones de n-gramas con hash, una torre de vision que habilita el pipeline image-text-to-text y un bloque MTP (multi-token prediction) con su propia cabeza de propuesta; el archivo incluye tambien el drafter DFlash2 de RadixArk para decodificacion especulativa.

El proceso de cuantizacion, a cargo de ISTA-DASLab, aplica GSQ (cuantizacion por tensor) y RCO (asignacion de tipo ggml bajo restriccion de presupuesto de tamano). El artefacto conserva byte a byte los bloques ggml de cada tensor, salvo las matrices de hiperconexion, recuantizadas a Q8_0, y el motor multiplica esos bloques directamente en memoria. Los expertos enrutados se almacenan en orden expert-major (un rango contiguo de bytes por experto), lo que facilita el acceso. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia; el resto de pesos no cambio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en multiples turnos.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text mediante la torre de vision).
- Generacion de codigo y matematicas (capacidad esperable de la familia Qwen; sin evaluacion publicada en la informacion disponible).
- Decodificacion especulativa nativa mediante el bloque MTP y el drafter DFlash2.
- Razonamiento multi-paso y uso potencial como backend de agentes (sujeto a las herramientas de la aplicacion anfitriona; el artefacto no documenta soporte explicito de function calling).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en RTX 3090/4090: con 15 GB de archivo y 2,75 bpw, el modelo cabe en una GPU de 24 GB, permitiendo inferencia de un MoE de 35B en un equipo de escritorio sin servidor dedicado.
- Asistente multimodal offline: la torre de vision incluida permite consultar capturas de pantalla, diagramas o documentos escaneados sin enviar datos a la nube.
- Aceleracion de inferencia con decodificacion especulativa: el bloque MTP y el drafter DFlash2 elevan el rendimiento a unos 416 tok/s con borradores por defecto en RTX 4090, adecuado para chat interactivo de baja latencia.
- Evaluacion de tecnicas de cuantizacion: comparar GSQ-RCO IQ2_S con QUASAR IQ2_S (13,93 GiB, KL media 11-31% menor segun el autor) resulta util para investigar el compromiso tamano/fidelidad.
- Generacion de codigo en pipelines locales: como modelo text-to-text de 3B activos, puede servir de backend offline en entornos con requisitos estrictos de privacidad.
- Prototipado de agentes y razonamiento multi-paso: la ventana de contexto y latencia (283,5 tok/s sin borradores) permiten iteraciones rapidas en desarrollo.
- Sirve ademas como caso de estudio de soporte de formatos GGUF experimentales en motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta unicamente metricas de rendimiento de inferencia y desviacion KL:

| Metrica | Este artefacto (GSQ-RCO IQ2_S) | QUASAR IQ2_S |
|---|---|---|
| Tamano | 15,0 GB | 13,93 GiB |
| KL media vs. original (8 textos) | Referencia | 11-31% menor |
| Decodificacion sin borradores (RTX 4090) | 283,5 tok/s | 257,5 tok/s |
| Decodificacion con borradores por defecto (RTX 4090) | 416,4 tok/s | 402,4 tok/s |

## Requisitos de hardware

- VRAM estimada: unos 15 GB de pesos; con caché KV y margen operativo, 18-20 GB recomendados para contexto corto-medium.
- GPU recomendadas: RTX 3090 y RTX 4090 (target declarado del autor); tambien cabe en L4, A5000, RTX 5090 y cualquier GPU con 24 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y tarjetas equivalentes de 24 GB. En GPUs de 16 GB el modelo apenas deja margen para contexto.
- Opciones de despliegue: exclusivamente NInfer-all (release 2026-12-06.2, commit bd95713857), via binarios de GitHub Releases o imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta). NInfer upstream rechaza el archivo; vLLM, llama.cpp, Ollama y TGI no soportan este formato.
- Rendimiento estimado: 283,5 tok/s sin borradores y 416,4 tok/s con borradores por defecto en RTX 4090 (diciembre de 2026).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento | Tamano |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO IQ2_S (este) | 35B / 3B activos | No disponible | Apache-2.0 | NInfer-all | 283,5 tok/s (sin borradores) | 15,0 GB |
| Qwen4-35B-A3B QUASAR IQ2_S (WaveCut) | 35B / 3B activos | No disponible | Apache-2.0 | NInfer-all | 257,5 tok/s (sin borradores) | 13,93 GiB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | No disponible | Apache-2.0 | NInfer-all | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia critica del motor: solo funciona con NInfer-all; las builds estandar de NInfer, llama.cpp y otros motores rechazan o no interpretan este archivo. El proyecto es un fork personal con financiacion precaria (el autor solicita patrocinadores).
- Degradacion por cuantizacion: a 2,75 bpw y con expertos en IQ1/IQ2, la fidelidad al modelo original cae; el propio autor documenta que QUASAR IQ2_S queda mas cerca del original (KL 11-31% menor). La salida con borradores reproduce exactamente el texto sin borradores solo si el bloque MTP es el actualizado.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluaciones publicadas de fiabilidad para esta cuantizacion especifica.
- Si el archivo se descargo antes del 7 de diciembre de 2026, contiene un bloque MTP antiguo y debe descargarse de nuevo; las cachés de disco y los perfiles de expertos regenerados con el archivo anterior no son compatibles.
- Licencia Apache-2.0: uso comercial permitido con atribucion; el artefacto hereda la licencia del modelo base cuantizado.
- Idiomas y contexto: sin datos declarados en la ficha; conviene verificarlos en la pagina de Qwen4-35B-A3B antes de usarlo en produccion multilingue o de contexto largo.
- Uso en produccion: al tratarse de un fork comunitario con actualizaciones manuales, no hay garantia de soporte ni de estabilidad de API.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motores de inferencia: https://github.com/iamwavecut/ninfer-all y https://github.com/Neroued/ninfer
- Releases y Docker: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Documentacion de validacion: https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#quasar-iq2_s
- Archivadores alternativos citados: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Articulos referenciados en etiquetas (sin verificar): arXiv 2604.18556 y arXiv 2605.00649
