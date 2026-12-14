# Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16

## Resumen

Qwen3.8-27B-MTPLX-Bare-Speed-FP16 es un empaquetado de pesos derivado de Qwen/Qwen3.8-27B, publicado por el usuario Youssofal para su uso con MTPLX, un runtime de decodificacion especulativa por prediccion multi-token (MTP) nativo para Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint base a un formato optimizado para MLX en el que los pesos cuantizados se conservan byte a byte y los tensores en coma flotante (escalas, sesgos, normas, parametros de convolucion y estado del bloque GDN, y la cabeza MTP) se almacenan en fp16 en lugar de bf16. Esta variante concreta esta pensada para Macs con chips M1 y M2, que no ejecutan bf16 con buen rendimiento.

El modelo base pertenece a la familia Qwen3.8, con 27B parametros nominales segun el nombre del repositorio, ventana de contexto de 262.144 tokens y capacidad multimodal image-text-to-text (vision). La propuesta de valor del pack es el rendimiento en hardware de consumo Apple: decodificacion especulativa con profundidad MTP de 3, que segun el autor multiplica por dos o tres la velocidad de decodificacion simple manteniendo exactitud a cualquier temperatura mediante aceptacion por regla de cociente de probabilidades y remuestreo residual.

Es relevante para desarrolladores que quieran ejecutar localmente un modelo de 27B con vision y contexto largo en un portatil o sobremesa Apple sin GPU dedicada. El repositorio ocupa 18,1 GB y la descarga indicada es de 16,3 GB, con un pico de memoria unificada medido de 17,0 GB en el pack padre sobre un M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8, con bloque GDN (convolucion y parametros de estado) y cabeza de prediccion multi-token (MTP); runtime MLX |
| Parametros totales | 27B (segun denominacion del repositorio; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos cuantizados heredados del pack padre (4-bit dinamico en Optimized Speed, 8-bit dinamico en Optimized Quality); tensores flotantes en fp16 en esta build |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), con manifiesto de conversion `MTPLX_FP16_CONVERSION_MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.8 con 27B parametros y soporte de entrada image-text-to-text. La model card menciona explicitamente un bloque GDN con parametros de convolucion y de estado, asi como una cabeza MTP (multi-token prediction) que se usa para decodificacion especulativa. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen/Qwen3.8-27B, que no se ha proporcionado.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el empaquetado y el runtime. MTPLX implementa decodificacion especulativa nativa con profundidad MTP de 3: el modelo borrador son cabezas internas del propio modelo, y los borradores se aceptan con la regla del cociente de probabilidades mas remuestreo residual, lo que segun el autor hace la especulacion exacta a cualquier temperatura (no solo a temperatura 0). Esta build FP16 mantiene identicos los bytes de los pesos cuantizados respecto al pack padre y solo cambia el tipo de los tensores flotantes auxiliares, de bf16 a fp16, para adaptarse a M1 y M2. El manifiesto del repositorio lista cada tensor convertido y cada tensor preservado, con sha256 por shard.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento y generacion de codigo, con orientacion explicita a tareas de programacion (etiquetas coding, opencode, claude-code).
- Vision: pipeline image-text-to-text, es decir, entrada de imagenes junto con texto.
- Prediccion multi-token integrada para decodificacion especulativa acelerada en el runtime MTPLX.
- Modo de muestreo recomendado por el autor: temperatura 1.0, top-p 0.95, top-k 20 (el contrato oficial de Qwen 3.8).
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion de calidad del pack incluye un aviso multilingue entre las posiciones evaluadas, pero no se enumeran idiomas.

## Casos de uso

- Asistencia de programacion local en Mac: el pack esta optimizado para tareas de codigo en herramientas tipo opencode o claude-code, con 65,2 tok/s en una tarea de codigo nueva sobre M5 Max y contexto de 262.144 tokens para arrastrar repositorios completos en la ventana.
- Chats de respuesta rapida en portatil: la variante Bare Speed prioriza rafagas rapidas de conversacion; en una respuesta de chat de 3.000 tokens el pack padre rinde 64,3 tok/s, adecuado para asistencia interactiva en un MacBook.
- Procesamiento de documentos largos con vision: al ser image-text-to-text con contexto de 262k tokens, permite pasar capturas, diagramas o paginas escaneadas junto con instrucciones extensas en una sola peticion.
- Desarrollo y evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye manifiesto de conversion con sha256 y datos de acuerdo top-1 y KL frente al checkpoint bf16, lo que lo hace util como referencia reproducible para investigar MTP.
- Despliegue en flotas de Macs M1 y M2: MTPLX enruta automaticamente los chips M1 y M2 a las builds FP16 y el resto a los packs padre, de modo que un equipo con hardware mixto puede usar un unico comando `mtplx serve`.
- Prototipado sin GPU dedicada: con 17,0 GB de pico de memoria unificada en el pack padre y un requisito de 32 GB de RAM unificada, cabe en MacBook Air, Mac mini y Mac Studio, lo que permite iterar en local sin coste de nube.
- Analisis de codigo en lote sobre respuestas largas: el autor reporta 32,4 tok/s sostenidos sobre una unica respuesta de 52.740 tokens, un regimen realista para generacion de documentacion o resumenes de repositorios.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las cifras de velocidad corresponden a MTPLX 2.11.3 medido el 16 de septiembre de 2026 sobre un MacBook Pro M5 Max con ventiladores a maxima velocidad y muestreo a los ajustes oficiales del modelo. No se han publicado cifras propias para M1 ni M2.

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad, reescritura de fichero (Optimized Speed) | 87,6 tok/s | MTPLX 2.10.0, ajustes de stock, M5 Max |
| Velocidad, tarea de codigo nueva (Bare Speed) | 65,2 tok/s | MTPLX 2.7.0, muestreo oficial Qwen 3.8, M5 Max |
| Velocidad, respuesta de chat de 3k tokens (Optimized Speed) | 64,3 tok/s | MTPLX 2.10.0, M5 Max |
| Velocidad sostenida, respuesta unica de 52.740 tokens | 32,4 tok/s | Pack padre, muestreo oficial, M5 Max |
| Record previo de la familia 27B (Qwen 3.6 27B Optimized Speed) | 81,74 tok/s | Bench de 192 tokens, 2 de julio de 2026, logs publicados |
| Acuerdo top-1 vs bf16 (Optimized Speed, 4-bit dinamico) | 96,0 % top-1, KL 0,012 | Teacher forcing sobre 2.389 posiciones de codigo, prosa, JSON y un aviso multilingue |
| Acuerdo top-1 vs bf16 (Optimized Quality, 8-bit dinamico) | 99,3 % top-1, KL 0,0005 | Mismas 2.389 posiciones |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 32 GB o mas para las builds de velocidad; 36 GB para Optimized Quality.
- Pico de memoria unificada medido: 17,0 GB en el pack padre sobre M5 Max.
- Tamano de descarga: 16,3 GB; tamano del repositorio: 18,1 GB.
- Chips soportados: Apple Silicon M1 a M5 en MacBook Pro, MacBook Air, Mac mini y Mac Studio. Esta build FP16 esta destinada especificamente a M1 y M2; en M3 o superior el autor recomienda el pack padre en bf16.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el runtime es MLX sobre Metal y no se documenta soporte CUDA en la informacion disponible.
- Opciones de despliegue: aplicacion de escritorio MTPLX o CLI mediante `pip install mtplx` y `mtplx serve --model Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 65,2 tok/s en tarea de codigo y 32,4 tok/s sostenidos sobre 52.740 tokens en M5 Max (pack padre); sin cifras publicadas para M1 ni M2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MTPLX-Bare-Speed-FP16 (este) | 27B | 262.144 | No publicada en M1/M2; misma ruta turbo que el padre (65,2 tok/s en M5 Max) | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.8-27B-MTPLX-Bare-Speed (padre, bf16) | 27B | 262.144 | 65,2 tok/s en codigo, 32,4 tok/s sostenidos (M5 Max) | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.8-27B-MTPLX-Optimized-Quality-FP16 | 27B | 262.144 | No disponible | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.6-27B Optimized Speed | 27B | no disponible | 81,74 tok/s en bench de 192 tokens | no disponible | Hugging Face, runtime MTPLX |

No se dispone de datos de benchmarks academicos ni de comparaciones con modelos de otros ecosistemas (por ejemplo, pesos GGUF para llama.cpp) en la informacion proporcionada.

## Limitaciones y advertencias

- La propia model card advierte: es la opcion de rafagas mas rapidas en chat, con menor calidad y mas lenta en tareas largas de codigo que las variantes Optimized.
- El pack esta pensado para M1 y M2; usarlo en M3 o superior va contra la recomendacion del autor y probablemente ofrece peor rendimiento que el pack padre en bf16.
- Dependencia total del runtime MTPLX: no hay pesos GGUF ni compatibilidad documentada con vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue fuera del ecosistema Apple.
- El recuento de parametros no esta verificado y no debe inferirse de los 18,1 GB del repositorio ni usarse para estimar VRAM.
- La evaluacion de calidad se limita a 2.389 posiciones de teacher forcing y a una comparacion de 1.000 muestras de cuatro tokens; no sustituye a una evaluacion en el dominio de produccion.
- No hay datos publicados de rendimiento en M1 ni M2, que son precisamente el publico objetivo de esta build.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, cobertura idiomatica ni comportamiento de tool calling; deben evaluarse sobre el modelo base Qwen/Qwen3.8-27B.
- Licencia Apache 2.0 en el repositorio, pero conviene verificar las condiciones del checkpoint base y de los pesos cuantizados heredados antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pack padre (bf16): https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Sitio de MTPLX: https://mtplx.com
- Benchmarks: https://mtplx.com/benchmarks/
- Notas de version 2.11.3: https://mtplx.com/releases/2.11.3/
- Guia para ejecutar Qwen 3.8 27B en Mac: https://mtplx.com/models/qwen3.8-27b/
