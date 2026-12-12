# unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-msimd

## Resumen

DeepSeek-V4.1-Flash-SiOQ-L0-msimd es un reempaquetado de contenedor del modelo multimodal DeepSeek-V4.1-Flash (desarrollado por DeepSeek) realizado por el usuario unigilby. No se trata de un modelo nuevo ni de un ajuste fino: es una conversión del checkpoint oficial a un formato propietario denominado SiOQ (Silicon-Optimized Quantization), un contenedor de pesos con mmap de copia cero y empaquetado de precisión mixta pensado para maximizar el ancho de banda de memoria en Apple Silicon. El autor declara que la conversión es sin pérdida (L0), con cero bits modificados respecto al original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión (pipeline image-text-to-text), y el checkpoint original emplea FP8 UE8M0 junto con expertos en MXFP4. Este reempaquetado está dirigido exclusivamente a Apple M3 Ultra con 512 GB de memoria unificada y Metal 3.2 SIMD, servido mediante la herramienta TensorFold (rama sioq) del mismo autor.

Su relevancia es acotada pero específica: demuestra que es posible servir un modelo MoE multimodal de gran tamano en hardware de consumo profesional de Apple con latencias razonables y paridad numérica exacta respecto al serving original, algo poco habitual en el ecosistema de inferencia local. El repositorio ocupa 308 GB y no contiene ficheros safetensors, solo 19 shards en formato .sioq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documentan pruebas con prefills de 4K y 16K tokens) |
| Tipos de cuantizacion | Base oficial en FP8 UE8M0 + expertos MXFP4; contenedor SiOQ L0 sin perdida (0 bits modificados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | 19 shards .sioq (SIOQ0001 v0.9.0, page-aligned 16 KiB, layout_abi=msimd); 0 ficheros .safetensors |

## Arquitectura y entrenamiento

La arquitectura interna corresponde al modelo base DeepSeek-V4.1-Flash, un transformer MoE con capacidades de visión, según indican los tags del repositorio (moe, vision, image-text-to-text). No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones ocultas, numero de expertos, regimen de enrutamiento ni volumen o composicion del dataset de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica de este repositorio no reside en el modelo sino en el contenedor y el stack de serving. SiOQ es un formato de pesos con mmap de copia cero alineado a paginas de 16 KiB, con kernels especificos para la ISA Metal 3.2 SIMD del M3 Ultra. El stack incluye decodificacion especulativa integrada (DSpark, con factor beta 0.8), tablas Engram en NVMe de dos niveles (cache caliente de 16K + LRU de 4M + acceso NVMe F_NOCACHE con 32 hilos), segmentacion arbitraria de prefijos KV por LCP (longest common prefix) con comparacion memcmp bit a bit, y soporte de LoRA BF16 concurrente por peticion sin memoria adicional de pesos base. El autor reporta fidelidad exacta: divergencia KL 0.0000 y 100% de acuerdo top-1 frente al serving original.

## Capacidades

- Generacion de texto y conversacion multi-turno, incluyendo modo de chat y modo de codigo (el autor reporta metricas separadas para ambos).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con prueba de vision marcada como PASS en la suite de calidad del autor.
- Razonamiento matematico: 96/100 en GSM8K segun la suite quality_suite.py del autor.
- Conocimiento general y respuesta a preguntas: 89/100 en MMLU segun la misma suite.
- Seguimiento de instrucciones: 20/20 en la categoria instructions de la suite.
- Contexto largo: 8/8 en la categoria long_context de la suite, con prefills verificados de hasta 17.688 tokens.
- Decodificacion especulativa integrada (DSpark) para acelerar la generacion.
- Reutilizacion de prefijos KV mediante LCP slicing, util para agentes con prompts de sistema compartidos.
- Soporte de LoRA BF16 concurrente (adaptador uncensored de rango 8 disponible como repositorio companero).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Serving local de un MoE multimodal en estacion de trabajo Apple: el contenedor carga en 6,12 s con mmap de copia cero sobre 293.695 MiB mapeados, lo que permite tener el modelo listo en pocos segundos tras arrancar el proceso en un M3 Ultra de 512 GB.
- Asistentes de codigo en local: con 74,90 tok/s en decodificacion greedy para codigo y soporte de contexto largo verificado, es viable integrarlo en editores o terminales sin depender de la nube.
- Pipelines de agentes con prompt de sistema compartido: la segmentacion LCP de prefijos KV reporta entre 98,8% y 99,8% de aciertos y aceleraciones de TTFT de 2,4x a 3,4x, lo que reduce el coste de arranque en cadenas multi-paso donde muchos subagentes comparten instrucciones.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en flujos locales.
- Atencion al cliente o chat multi-turno de baja concurrencia: con 84,89 tok/s agregados a concurrencia 4 en modo greedy, cubre despliegues de equipo pequeno o uso personal con varias sesiones simultaneas.
- Experimentacion con adaptadores LoRA: el soporte de LoRA BF16 concurrente por peticion (80,73 tok/s en codigo con el alias uncensored activo) permite comparar comportamientos ajustados y base en el mismo proceso sin duplicar pesos.
- Evaluacion y reproduccion de investigacion: la paridad exacta declarada (KL 0.0000, 100% top-1) permite usar este contenedor como sustituto del checkpoint oficial en experimentos que requieran reproducibilidad numerica.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Apple M3 Ultra (512 GB, Metal 3.2 SIMD) con tensorfold-dsv41 y flags de produccion:

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion T=1.0, c=1 (codigo / chat) | 69,52 / 45,43 tok/s | DSpark beta 0.8 |
| Decodificacion greedy T=0, c=1 (codigo / chat) | 74,90 / 56,39 tok/s | Paridad exacta vs stock (73,32 / 55,93) |
| Agregado concurrente c=4 (T=0 / T=1.0) | 84,89 / 78,72 tok/s | 4 streams; mixto base+LoRA: 76,95 tok/s |
| Decodificacion con LoRA concurrente (codigo / chat) | 80,73 / 48,49 tok/s | Alias uncensored, 8,55 MiB de overhead GPU |
| Prefill en frio pp4K / pp16K | 702,2 / 880,1 tok/s | 4.404 tok en 6,27 s / 17.688 tok en 20,10 s |
| Carga en frio del modelo | 6,12 s | 287,1 GiB wired |
| Segmentacion LCP de prefijos KV | 98,8%-99,8% de acierto | Aceleracion TTFT de 2,4x-3,4x, memcmp == 0 |
| quality_suite.py (228 items) | 213/228 (93,4%) | gsm8k 96/100, mmlu 89/100, instructions 20/20, long_context 8/8, Vision PASS |
| Divergencia KL / acuerdo top-1 vs upstream | 0,0000 / 100,0% | Reempaquetado sin perdida |

No se han publicado en la informacion disponible resultados de benchmarks estandar comparables (MMLU, HumanEval, GSM8K) frente a otros modelos, solo las cifras internas de la suite del autor.

## Requisitos de hardware

- Memoria: el contenedor requiere practicamente toda la memoria unificada de un M3 Ultra de 512 GB; el autor reporta 293.695 MiB mapeados y 287,1 GiB wired. No cabe en ningun otro equipo Apple actual ni en GPUs de consumo convencionales.
- GPU: exclusivamente Apple M3 Ultra con Metal 3.2 SIMD y sin NAX, segun el autor. No hay soporte declarado para A100, H100, RTX 4090 ni otras GPU discretas.
- Almacenamiento: 308 GB para el checkpoint, mas 188,834 GiB adicionales para las tablas Engram NVMe companeras (o generacion local con zig build dsv41-engram-pack).
- Despliegue: unicamente mediante tensorfold-dsv41, compilado desde la rama sioq de gilby/TensorFold con Zig 0.17.0. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Software adicional: adaptador LoRA opcional de 17,1 MiB (rango 8, BF16) para el alias uncensored.
- Latencia y throughput: ver tabla de benchmarks; decodificacion de 45-75 tok/s en un solo stream y hasta 84,89 tok/s agregados con cuatro streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-SiOQ-L0-msimd | no disponible | no disponible | 74,90 tok/s greedy (codigo, M3 Ultra); 93,4% en suite interna | MIT | Hugging Face, solo Apple M3 Ultra |
| deepseek-ai/DeepSeek-V4.1-Flash (original) | no disponible | no disponible | Referencia de paridad; el autor reporta 73,32 tok/s en su mismo hardware sin optimizar | no disponible en la informacion | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas de la misma categoria o tamano.

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en Apple M3 Ultra de 512 GB con Metal 3.2 SIMD; no es portable a otras GPUs ni a equipos Apple de menor memoria.
- Dependencia de software propietario: requiere compilar tensorfold-dsv41 desde una rama concreta (sioq) de un repositorio de un unico autor; no hay soporte en frameworks estandar de inferencia.
- Requiere descargar componentes adicionales (tablas Engram NVMe de 188,834 GiB) para el rendimiento declarado.
- El adaptador LoRA companero se denomina "uncensored"; su uso conlleva riesgos de contenido sin filtrar y responsabilidad plena del operador.
- Riesgo de alucinacion: inherente al modelo base; no se documentan tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas evaluados por el autor.
- Licencia MIT declarada para el contenedor, pero la licencia y condiciones del modelo base DeepSeek-V4.1-Flash deben verificarse por separado antes de uso comercial.
- Las cifras de rendimiento y calidad proceden del propio autor y no han sido verificadas de forma independiente; la suite de calidad es interna (228 items) y no equivale a benchmarks estandar.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-msimd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Tablas Engram NVMe companeras: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1017-engram
- LoRA uncensored opcional: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-UNCENSORED-lora
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
