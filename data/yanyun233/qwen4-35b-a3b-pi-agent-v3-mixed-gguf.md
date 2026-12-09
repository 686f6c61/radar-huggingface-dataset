# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF

## Resumen
Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF es una distribucion de cuantizaciones GGUF de precision mixta del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. Sobre ese modelo base se ha fusionado en linea (offline, en FP32 y luego BF16) el adaptador jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA en su version 3.0, orientado a function calling y comportamiento de agente. El resultado lo publica el usuario Yanyun233 bajo licencia Apache 2.0.

El interes de esta publicacion no esta en el modelo en si, sino en el proceso de cuantizacion: se trata de GGUF calibrados con imatrix y conscientes de la arquitectura, disenados para no filtrar informacion entre expertos y para funcionar tanto en llama.cpp como en el runtime Strata sin requerir recuantizacion de expertos. Se ofrecen tres niveles (IQ3, Q4 y Q6) con metricas de divergencia KL verificadas contra el modelo BF16 de referencia.

El modelo resuelve el problema de desplegar un MoE de 35B parametros totales con capacidades de agente en hardware de consumo, manteniendo una calidad cercana al original. La ventana de contexto alcanza los 256K tokens y el modelo soporta chino e ingles. Es relevante ahora porque demuestra que las cuantizaciones de precision mixta con calibracion cuidadosa pueden preservar el rendimiento en tareas de tool calling y generacion de codigo, que son especialmente sensibles a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 256K tokens (verificado con recuperacion de 3 agujas a 240.041 tokens) |
| Tipos de cuantizacion | GGUF precision mixta: IQ3-Mixed (3.72 BPW), Q4-Mixed (4.92 BPW), Q6-Mixed (6.41 BPW); sidecar PLE en Q4 y Q8_0 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Strata) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamano. Sobre el se aplica el adaptador LoRA Pi-Agent v3.0, especializado en function calling y flujos de agente, que se fusiona en FP32 y despues se convierte a BF16 antes de la cuantizacion, evitando la perdida de precision que introduciria fusionar directamente sobre pesos ya cuantizados.

La innovacion tecnica principal de esta publicacion es el pipeline de cuantizacion: GGUF calibrados con imatrix, conscientes de la arquitectura MoE y sin fugas de informacion entre expertos (`--no-ple --no-nextn`), con precision mixta por capa. Los ficheros funcionan de forma nativa tanto en llama.cpp (con la bandera `--ple -lzm on`) como en Strata, sin recuantizar expertos. El sidecar PLE (Positional Language Embedding) se distribuye por separado en Q4 o Q8_0 y anade solo +0.0007 de KLD con la variante Q4. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base o del adaptador.

## Capacidades
- Generacion de texto en chino e ingles.
- Function calling y tool calling, con rendimiento verificado en BFCL v3 (hasta 92,00% en la variante Q4-Mixed con PLE-Q8).
- Generacion de codigo, con HumanEval base de hasta 94,51% y HumanEval+ de hasta 90,24% en Q4-Mixed con PLE-Q4.
- Comportamiento de agente y razonamiento multi-paso, heredado del adaptador Pi-Agent v3.0.
- Modo de razonamiento (thinking) mediante etiquetas think, segun los conjuntos de evaluacion `zh_think` y `en_think`.
- Recuperacion en contexto largo: verificado con exito 3/3 en pruebas de 3 agujas a 64K y 256K tokens.
- Decodificacion especulativa opcional mediante drafters MTP y DFlash2.

## Casos de uso
- Agentes de automatizacion con tool calling: el modelo alcanza un 92% en BFCL v3, por lo que es adecuado para pipelines donde el modelo debe invocar APIs y funciones de forma fiable en produccion.
- Asistente de codigo en local: con HumanEval+ del 90,24% en la variante Q4-Mixed con PLE-Q4 y un peso de 20,08 GiB, puede desplegarse en estaciones de trabajo con 24 GB de VRAM para autocompletado y generacion de funciones.
- Analisis de documentos largos: la ventana de 256K tokens y la recuperacion verificada a 240.041 tokens permiten procesar contratos, informes o bases de codigo extensas en una sola pasada.
- Chat de atencion al cliente bilinguee chino-ingles: el modelo cubre ambos idiomas y mantiene coherencia en conversaciones multi-turno con contexto largo.
- Despliegue en hardware de consumo: la variante IQ3-Mixed (15,17 GiB) funciona con 8 GB de VRAM mas 24-32 GB de RAM mediante offload, lo que permite ejecutar un MoE de 35B en un portatil con GPU de gama media.
- Investigacion sobre cuantizacion: los datos de divergencia KL por cuadrante (chino/ingles, plano/thinking) sirven como referencia para estudiar el impacto de la precision mixta en modelos MoE.
- Servidor de inferencia con decodificacion especulativa: con Strata y DFlash2 en una W7900D de 48 GB se alcanzan 99-174,9 tok/s con IQ3-Mixed, util para servir multiples usuarios.

## Benchmarks y rendimiento

Divergencia KL de vocabulario completo frente a BF16+Pi + PLE-Q8_0:

| Nivel (PLE) | zh_plain | zh_think | en_plain | en_think | Top-1 match |
|---|---:|---:|---:|---:|---:|
| Q6-Mixed (PLE-Q8) | 0,00418 | 0,00499 | 0,00284 | 0,00322 | 95,69%-99,22% |
| Q4-Mixed (PLE-Q8) | 0,00973 | 0,01177 | 0,00746 | 0,00788 | 93,47%-98,43% |
| Q4-Mixed (PLE-Q4) | 0,01041 | 0,01262 | 0,00825 | 0,01158 | 93,24%-98,43% |
| IQ3-Mixed (PLE-Q8) | 0,02731 | 0,03241 | 0,02012 | 0,02156 | 90,57%-98,04% |

BFCL v3 y HumanEval (llama.cpp, 8K, temp=0):

| Modelo | BFCL parallel (200) | BFCL parallel_multiple (200) | BFCL total (400) | HumanEval | HumanEval+ |
|---|---:|---:|---:|---:|---:|
| Stock Qwen4-35B-A3B UD-IQ4_XS | 64,50% | 77,00% | 70,75% | — | 87,80% |
| Author official v3.0 UD-IQ4_XS | 93,00% | 89,50% | 91,25% | — | 88,41% |
| Q6-Mixed (PLE-Q8) | 93,00% | 89,00% | 91,00% | 92,68% | 88,41% |
| Q4-Mixed (PLE-Q8) | 93,50% | 90,50% | 92,00% | 93,29% | 88,41% |
| Q4-Mixed (PLE-Q4) | 93,00% | 90,00% | 91,50% | 94,51% | 90,24% |
| IQ3-Mixed (PLE-Q8) | 92,50% | 90,00% | 91,25% | 92,68% | 89,02% |

Rendimiento en contexto largo (W7900D 48GB, llama-server):

| Nivel | Contexto | Prefill | Decode | VRAM | Recuperacion |
|---|---|---:|---:|---:|---:|
| IQ3-Mixed | 64K | 1.812,3 tok/s | 56,6 tok/s | 17,1 GiB | 3/3 |
| IQ3-Mixed | 256K | 858,3 tok/s | 34,7 tok/s | 20,4 GiB | 3/3 |
| Q4-Mixed | 64K | 1.971,7 tok/s | 53,1 tok/s | 22,0 GiB | 3/3 |
| Q4-Mixed | 256K | 889,5 tok/s | 33,1 tok/s | 25,3 GiB | 3/3 |
| Q6-Mixed | 64K | 1.905,4 tok/s | 53,8 tok/s | 28,1 GiB | 3/3 |
| Q6-Mixed | 256K | 876,1 tok/s | 33,5 tok/s | 31,5 GiB | 3/3 |

## Requisitos de hardware
- IQ3-Mixed: 15,17 GiB de pesos; 16 GB de VRAM recomendados; minimo 8 GB de VRAM mas 24-32 GB de RAM con offload.
- Q4-Mixed (recomendado): 20,08 GiB de pesos; 12-24 GB de VRAM; con 24 GB cabe entero en VRAM.
- Q6-Mixed: 26,15 GiB de pesos; 32-48 GB de VRAM; 256K de contexto requiere 31,5 GiB.
- Sidecar PLE obligatorio: PLE-Q4 (11,52 GB) o PLE-Q8_0 (21,76 GB), compartido entre todos los niveles.
- GPU validadas: AMD Radeon PRO W7900D 48GB (ROCm) y NVIDIA RTX 4060 Laptop 8GB con 32 GB de RAM (Windows).
- Despliegue: llama.cpp (llama-server) y Strata (0.1.76 en Linux, 0.1.77 en Windows).
- Throughput: en W7900D con Strata y DFlash2, 99-174,9 tok/s (IQ3), 105-163,8 tok/s (Q4) y 109-156,8 tok/s (Q6); con llama-server y MTP, 85-128,5 tok/s segun nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL total | HumanEval+ | Licencia |
|---|---|---:|---:|---:|---|
| Qwen4-35B-A3B-Pi-Agent-v3 Q4-Mixed | 35B (3B activos) | 256K | 91,50-92,00% | 88,41-90,24% | Apache 2.0 |
| Qwen4-35B-A3B stock UD-IQ4_XS | 35B (3B activos) | 256K | 70,75% | 87,80% | Apache 2.0 |
| Qwen4-35B-A3B Pi-Agent v3.0 UD-IQ4_XS | 35B (3B activos) | 256K | 91,25% | 88,41% | Apache 2.0 |

No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta chino e ingles de forma declarada; el rendimiento en castellano no esta verificado.
- El modelo es una cuantizacion: introduce divergencia respecto al BF16, mayor en IQ3 (KLD de hasta 0,03241 en zh_think) que en Q6.
- Requiere el sidecar PLE como dependencia separada; sin el, el modelo no funciona correctamente.
- Las evaluaciones se hicieron con temperature=0, seed fija y reasoning_effort="none"; el comportamiento puede variar con otros ajustes de muestreo.
- Riesgo de alucinacion inherente al modelo base y al adaptador de agente; no se han publicado evaluaciones de sesgo.
- El adaptador Pi-Agent esta optimizado para function calling; su comportamiento fuera de ese dominio no esta caracterizado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del adaptador LoRA por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Repositorio de recetas y procedencia: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Sidecar PLE Q4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q4.gguf
- Sidecar PLE Q8_0: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q8_0.gguf
- Drafter MTP: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
