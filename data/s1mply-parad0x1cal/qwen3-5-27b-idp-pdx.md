# s1mply-parad0x1cal/Qwen3.5-27B-IDP-PDX

## Resumen

Qwen3.5-27B-IDP-PDX es una distribucion empaquetada del modelo Qwen3.5-27B (desarrollado por el equipo Qwen de Alibaba Cloud) publicada por el usuario s1mply-parad0x1cal. No se trata de un ajuste fino de pesos en el sentido habitual, sino de una conversion del checkpoint original a un contenedor propietario `.pdx v2` del runtime Paradox Engine, disenado para ejecutar el modelo completo con su ventana de contexto de 65.536 tokens dentro de una arena GPU estatica de 13.705.961.472 bytes (unos 12,76 GiB) sin derrame a memoria GTT.

El interes tecnico de esta publicacion reside en el motor de inferencia, no en el modelo subyacente: el autor reporta que el modelo corre en una AMD RX 6900 XT (gfx1030, 16 GiB) manteniendo una divergencia media de 0,01173009 nats de KL respecto a BF16, con cero flips de alta confianza sobre 12.552 evaluados. Es, por tanto, una propuesta de despliegue de bajo nivel orientada a hardware consumer AMD y a un control fino de energia y latencia.

La relevancia es limitada y muy especifica: el formato `.pdx` no es compatible con llama.cpp, Ollama, LM Studio, Transformers ni vLLM, y exige el binario `paradox-run` (>=0.5.1). Para la mayoria de desarrolladores esta ficha sirve como referencia de un experimento de empaquetado y de las metricas de rendimiento asociadas, no como sustituto directo del checkpoint Qwen3.5-27B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-27B; no se detalla en la model card) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (soportada en una unica arena GPU) |
| Tipos de cuantizacion | no disponible (formato propietario `.pdx v2`; no se especifica precision interna) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pdx v2` (contenedor propietario de Paradox Engine; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-27B ni detalla el proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de empaquetado: el checkpoint original se convierte a un contenedor `.pdx v2` (version de formato 2, actualizacion sin perdida desde `.pdx v1`) que se carga como una arena estatica en GPU. El autor declara que la conversion mantiene una divergencia media de 0,01173009 nats de KL frente a BF16, con 0 de 12.552 flips de alta confianza, lo que sugiere una preservacion numerica muy alta de las capacidades del modelo original.

La innovacion tecnica destacable no esta en el modelo sino en el runtime: Paradox Engine v2 organiza los pesos en una arena fija de 13.705.961.472 bytes que cabe en los 16 GiB de una RX 6900 XT sin spill a GTT, e incorpora un modo `Hot K=6` (decodificacion especulativa con K=6) que acelera la generacion estocastica. Tambien incluye gestion de estados de potencia en GPUs NVIDIA (transicion P2 -> P5 -> P8 y asentamiento en 4,894 W en idle cargado sobre una GTX 1070 FE con driver 580.196.07).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3.5-27B original, aunque la model card no las enumera.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la documentacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (la model card no lista idiomas).
- Decodificacion especulativa `Hot K=6`: modo de generacion acelerada propio del runtime, con ganancias de 2,511x a 2,630x frente al modo estocastico K=0.
- Telemetria de energia por token: el runtime reporta consumo energetico (4,5750 J/tok en contexto 65.536 con `Hot K=6`, 4,1955 J/tok en modo greedy).
- Verificacion de integridad: el bundle incluye `SHA256SUMS` y la herramienta `paradox-probe` para validacion por etapas (inventario, operadores, cualificacion).

## Casos de uso

- Despliegue en GPU AMD consumer de gama alta: el modelo completo con 65.536 tokens de contexto cabe en una RX 6900 XT de 16 GiB sin derrame, lo que permite ejecutar un modelo de 27B en hardware que normalmente no lo soportaria a esa ventana.
- Investigacion en motores de inferencia: el bundle sirve para reproducir y auditar las metricas de divergencia (KL frente a BF16) y de rendimiento (tok/s) declaradas por el autor, comparando el runtime Paradox Engine con otras implementaciones.
- Evaluacion de decodificacion especulativa: el modo `Hot K=6` permite medir en produccion la ganancia real de una estrategia especulativa sobre un modelo de 27B, con datos de throughput a distintos contextos (4.096, 32.768 y 65.536 tokens).
- Monitorizacion energetica de inferencia: la telemetria J/tok y la gestion de estados P2/P5/P8 permiten construir perfiles de consumo para despliegues con restricciones de energia o coste electrico.
- Procesamiento de documentos largos: la ventana de 65.536 tokens habilita tareas de resumen, extraccion o analisis sobre corpus extensos en una sola pasada, sin troceado.
- Entornos de investigacion con hardware heterogeneo: la combinacion de soporte AMD (gfx1030) y NVIDIA (sm_61, Ada/Blackwell) permite desplegar el mismo bundle en estaciones de trabajo mixtas.
- Servicio local con `paradox-run --serve --coexist`: el modo servidor con coexistencia permite mantener el modelo residente compartiendo GPU con otras cargas, con un consumo en idle cargado de 4,894 W documentado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los unicos datos disponibles son metricas de rendimiento del runtime y de fidelidad numerica:

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,01173009 nats |
| Flips de alta confianza | 0 / 12.552 |
| Throughput greedy `Hot K=6`, contexto 4.096 | 93,19 tok/s |
| Throughput greedy `Hot K=6`, contexto 32.768 | 70,52 tok/s |
| Throughput greedy `Hot K=6`, contexto 65.536 | 63,33 tok/s |
| Throughput estocastico K=0 (T=0.6), contexto 32.768 | 24,71 tok/s |
| Throughput estocastico `Hot K=6` (T=0.6, top_p=0.95), contexto 32.768 | 65,01 tok/s (2,630x) |
| Throughput estocastico `Hot K=6` (T=0.6, top_p=0.95), contexto 65.536 | 58,12 tok/s (2,511x) |
| Energia por token, contexto 65.536, `Hot K=6` | 4,5750 J/tok |
| Energia por token, contexto 65.536, greedy | 4,1955 J/tok |
| Arena GPU estatica | 13.705.961.472 bytes (0 B GTT spill) |
| Consumo en idle cargado (GTX 1070 FE) | 4,894 W |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13.705.961.472 bytes (unos 12,76 GiB) de arena GPU estatica; el bundle completo en disco ocupa 10,8 GB.
- GPU verificada por el autor: AMD RX 6900 XT (gfx1030, 16 GiB), ejecutando 65.536 tokens de contexto sin spill.
- GPU NVIDIA verificada: GTX 1070 FE (sm_61) con driver 580.196.07, arena residente de 5,17 GiB en modo `--coexist` (configuracion de menor contexto).
- Cabe en GPU consumer: si, en tarjetas con al menos 16 GiB de VRAM para el contexto completo; configuraciones de menor contexto reducen la arena.
- Opciones de despliegue: exclusivamente `paradox-run` (>=0.5.1) con `paradox-probe` (v0.2.1) para validacion. No es compatible con vLLM, llama.cpp, Ollama, LM Studio, TGI ni Transformers.
- Latencia y throughput: 93,19 tok/s a 4.096 tokens de contexto y 58,12 tok/s a 65.536 tokens en modo estocastico con `Hot K=6`; el throughput decae aproximadamente un 38% entre el contexto minimo y el maximo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-IDP-PDX | 27B | 65.536 | `.pdx v2` | Apache 2.0 | Hugging Face, requiere `paradox-run` |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible en la informacion | safetensors (presumible) | Apache 2.0 | Hugging Face, compatible con Transformers y vLLM |
| Alternativas de 27B en formato GGUF | no disponible | no disponible | GGUF | segun modelo | llama.cpp, Ollama, LM Studio |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoria. La comparativa relevante es de formato y runtime: frente al checkpoint original, esta distribucion ofrece un contenedor optimizado para un motor propietario pero pierde compatibilidad con el ecosistema estandar.

## Limitaciones y advertencias

- Incompatibilidad de formato: el contenedor `.pdx v2` no funciona con llama.cpp, Ollama, LM Studio, Transformers ni vLLM; requiere el binario `paradox-run` >=0.5.1, lo que limita su adopcion a usuarios de ese runtime.
- Dependencia de un runtime propietario y de un unico autor: la herramienta y el formato no son estandar de la comunidad, lo que introduce riesgo de mantenimiento y de continuidad.
- Ausencia de benchmarks de calidad: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar el rendimiento cognitivo del modelo a partir de esta ficha.
- Idiomas no documentados: la model card no especifica la cobertura linguistica, lo que impide garantizar calidad multilingue.
- Sesgos y alucinacion: no documentados en la informacion disponible; se heredan los del modelo base Qwen3.5-27B, no evaluados aqui.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion externa de las metricas declaradas.
- Licencia Apache 2.0: permite uso comercial, pero la atribucion a Qwen Team / Alibaba Cloud debe mantenerse segun `LICENSE` y `NOTICE`.
- Requisito de VRAM: el contexto completo exige al menos 16 GiB; en GPUs menores hay que reducir la ventana o el modo de coexistencia.
- Verificacion obligatoria: el autor recomienda validar con `sha256sum --strict -c SHA256SUMS` y `paradox-probe` antes de servir, lo que anade pasos operativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Qwen3.5-27B-IDP-PDX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del runtime Paradox Engine: referenciado en la model card como `paradox-engine` (documentacion de ajuste de energia en `docs/power-tuning.md`); URL no disponible en la informacion proporcionada.
