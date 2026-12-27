# neronain/Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4

## Resumen

Nemotron-3.5-Bolt-74B-TH-Sec NVFP4 es un asistente de ciberseguridad orientado al tailandes, publicado por el usuario neronain, que parte de OpenThai 2.1 Bolt (iApp Technology), adaptacion tailandesa del NVIDIA Nemotron-3.5-Bolt-74B-A9B. El modelo esta afinado para trabajo de seguridad autorizado: planificacion de pruebas de penetracion, analisis de incidentes, hardening, estandares de seguridad y legislacion tailandesa de ciberseguridad y proteccion de datos.

Tecnicamente se trata de un modelo hibrido Mamba-2 / Transformer con mezcla de expertos latente (MoE) de 74 000 millones de parametros totales y unos 9 000 millones activos por token, equipado con un codificador de vision RADIO, lo que le permite procesar imagen y texto. La ventana de contexto es de 131 072 tokens por defecto y hasta 262 144 en configuraciones validadas.

Su relevancia practica reside en la distribucion: es un checkpoint NVFP4 autocontenido de 47 GB con el fine-tune ya fusionado en los pesos, validado sobre una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) con vLLM. Esto permite servir un modelo de 74B en un equipo de escritorio con memoria unificada en lugar de un clúster multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / Transformer con mezcla de expertos (MoE) latente; codificador de vision RADIO |
| Parametros totales | 74 000 millones (recuento del autor, no verificado) |
| Parametros activos | ~9 000 millones por token |
| Longitud de contexto | 131 072 tokens por defecto; hasta 262 144 en configuracion probada |
| Tipos de cuantizacion | NVFP4 para expertos enrutados y compartidos; FP8 para proyecciones de entrada/salida de Mamba, attention q/k/v/o y LM head; BF16 para proyecciones latentes, router, embeddings y torre de vision |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | OpenMDW-1.1 (licencia "other", enlace https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (NVFP4), libreria vllm, requiere trust_remote_code |

Datos adicionales relevantes: tamano del repositorio 47,0 GB; backend de inferencia vLLM; hardware validado 1 x NVIDIA DGX Spark (GB10, memoria unificada de 128 GB); pipeline image-text-to-text; modo de razonamiento desactivado por defecto.

## Arquitectura y entrenamiento

La arquitectura combina capas Mamba-2 con capas de atencion Transformer y una mezcla de expertos latente que activa aproximadamente 9B de los 74B parametros por token, lo que reduce el coste por token frente a un modelo denso de tamano equivalente. El codificador de vision RADIO habilita la entrada multimodal imagen+texto, y el modelo incluye un parser de razonamiento propio (`ultra_v3_reasoning_parser.py`) que gestiona el modo de razonamiento opcional del modelo.

La precision es mixta por componente: expertos en NVFP4, proyecciones Mamba y de atencion en FP8, y router, embeddings, proyecciones latentes y torre de vision en BF16. El fine-tuning para ciberseguridad tailandesa se realizo sobre la adaptacion OpenThai 2.1 Bolt y esta fusionado directamente en los pesos del checkpoint. El modelo card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineacion posteriores: no disponible.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles, con especializacion en dominios de seguridad.
- Entrada multimodal imagen-texto mediante el codificador RADIO (pipeline image-text-to-text).
- Planificacion de pruebas de penetracion, analisis de incidentes, guias de hardening y consultas sobre estandares de seguridad.
- Conocimiento de legislacion tailandesa de ciberseguridad y proteccion de datos, con consideracion del contexto y la autorizacion declarados por el usuario.
- Modo de razonamiento opcional (desactivado por defecto), gestionado mediante un parser de razonamiento dedicado en vLLM.
- Tool calling / function calling: el comando de despliegue habilita `--enable-auto-tool-choice` con `--tool-call-parser qwen3_coder`.
- Capacidad de contexto largo (128K por defecto, 256K probado) para documentos extensos, registros de incidentes o analisis de trafico.
- Soporte de prefix caching en vLLM para reducir latencia en conversaciones multi-turno.

## Casos de uso

- Planificacion de pruebas de penetracion autorizadas: el modelo genera planes, vectores y checklists de evaluacion considerando el alcance y la autorizacion proporcionados en el contexto, con hasta 128K tokens para incluir contratos y arquitecturas completas del objetivo.
- Analisis de incidentes y triaje de registros: con ventana de 128K y soporte de prefix caching, se pueden cargar logs extensos junto con la cronologia del incidente y mantener conversaciones multi-turno sobre la investigacion.
- Hardening y revisiones de configuracion: el modelo puede acompanar guias de endurecimiento de sistemas con entrada de imagen (capturas de paneles de administracion) o texto (ficheros de configuracion), dado su codificador de vision.
- Consultoria en cumplimiento normativo tailandes: responder consultas sobre legislacion de ciberseguridad y proteccion de datos de Tailandia integrando el texto legal en el contexto.
- Asistente para operaciones de seguridad (SOC): integrado via API compatible con OpenAI en vLLM, con tool calling habilitado para invocar funciones internas de enriquecimiento de alertas.
- Entrenamiento y CTF: asistencia en ejercicios formativos y competiciones dentro del alcance permitido, incluyendo explicaciones en tailandes para publico local.
- Despliegue en campo con hardware unico: su ajuste en una DGX Spark (73 GB de memoria unificada reservada) permite usarlo en entornos aislados sin acceso a la nube, algo relevante en escenarios de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: un servidor vLLM necesita aproximadamente 73 GB libres en el pool de memoria unificada de la DGX Spark; los pesos ocupan 47,0 GB en disco.
- GPU recomendadas: entorno validado 1 x NVIDIA DGX Spark (GB10, arm64, sm_121, 128 GB de memoria unificada). El modelo esta empaquetado para NVFP4 y FP8, por lo que no es ejecutable en GPUs consumer sin soporte de esos formatos.
- GPU consumer: no disponible; la validacion publicada es unicamente sobre DGX Spark, y el modelo NVFP4/FP8 con codigo personalizado requiere hardware con soporte de esas precisiones.
- Opciones de despliegue: vLLM mediante la imagen comunitaria `eugr/spark-vllm:nightly-20261211` (build para Spark arm64, sm_121). Se usan `--tensor-parallel-size 1`, `--max-model-len 131072`, `--mamba-backend flashinfer`, `--attention-backend FLASHINFER`, `--enable-prefix-caching` y `--gpu-memory-utilization 0.6`. No se mencionan soporte de llama.cpp, Ollama, TGI ni otras alternativas.
- Latencia y throughput: no se publican cifras exactas. Se indica que la primera carga paga un calentamiento de varios minutos (compilacion de kernels) y que los reinicios posteriores con cache de kernels tardan unos 3 minutos. Con `--gpu-memory-utilization 0.6` vLLM reporta una cache KV de aproximadamente 1,56 millones de tokens, suficiente para unas 12 peticiones concurrentes a contexto completo de 128K.
- Disco: 47 GB de pesos mas unos 29 GB de imagen vLLM (unos 76 GB de descarga inicial). Un enlace de ~180 Mbps tardo unas 45 minutos en un Spark recien instalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-TH-Sec NVFP4 (este) | 74B totales / ~9B activos | 128K (hasta 256K) | OpenMDW-1.1 | Publico en Hugging Face, checkpoint NVFP4 | Fine-tune en tailandes para ciberseguridad, multimodal |
| OpenThai2.1-Nemotron-3.5-Bolt-74B-A9B-NVFP4 (modelo base) | 74B totales / ~9B activos | no disponible | no disponible | Publico en Hugging Face | Adaptacion tailandesa sin el fine-tune de ciberseguridad; no es multimodal declarado |
| NVIDIA Nemotron-3.5-Bolt-74B-A9B (origen) | 74B totales / ~9B activos | no disponible | no disponible | Publico | Modelo original en ingles sobre el que se construye la linea |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido a seguridad autorizada: el modelo esta entrenado para pruebas de penetracion con contrato, ejercicios red-team dentro de alcance, CTF, formacion y defensa de sistemas propios. El usuario es responsable del cumplimiento legal y de los terminos del encargo.
- Riesgo de alucinacion en un dominio sensible: puede producir comandos, referencias legales o procedimientos incorrectos; los resultados deben verificarse, especialmente en materia normativa tailandesa.
- Sesgo linguistico y de dominio: solo se declaran tailandes e ingles; el rendimiento en otros idiomas no esta documentado y puede degradarse.
- Licencia OpenMDW-1.1: revisar el texto en https://openmdw.ai/license/1-1/ antes de uso comercial o redistribucion; el campo `license` aparece como "other".
- Dependencia de codigo personalizado: requiere `--trust-remote-code` y un plugin de parser de razonamiento (`ultra_v3_reasoning_parser.py`) presente en el repositorio, lo que implica confiar en codigo de terceros.
- Compatibilidad de software limitada: validado sobre un build comunitario de vLLM para Spark (`eugr/spark-vllm:nightly-20261211`); versiones mas recientes "se espera que funcionen" pero no se han probado.
- Servidor expuesto por defecto: el ejemplo de despliegue usa `--host 0.0.0.0` sin clave de API; en redes compartidas hay que restringir a `127.0.0.1` o anadir `--api-key`.
- Memoria ajustada: necesita unos 73 GB libres de memoria unificada, obligando a detener otros modelos grandes en la DGX Spark.
- Recuento de parametros no verificado: el propio repositorio advierte de que el recuento de parametros no esta verificado.
- Sin datos de benchmarks publicados: no es posible comparar su rendimiento real con otras alternativas a partir de la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/neronain/Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-Nemotron-3.5-Bolt-74B-A9B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Imagen vLLM para Spark: `eugr/spark-vllm:nightly-20261211` (Docker)
