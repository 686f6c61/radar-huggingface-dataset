# Walkowicz/kairos-sotos-3.5-1.7b

## Resumen

Kairos Sotos 3.5 1.7B (GGUF) es un ajuste fino especializado en ciberseguridad defensiva, inteligencia de amenazas (CTI), aritmetica CVSS v3.1 y privacidad, desarrollado por Walkowicz sobre el modelo base LiquidAI/LFM3-1.7B. El modelo se distribuye en formato GGUF para su uso con llama.cpp y Ollama, con un enfoque "local-first" que prioriza el despliegue en hardware modesto.

El ajuste se realizo mediante un pipeline de cuatro etapas (mid-training de seguridad, SFT dual-mode, DPO dirigido y RLVR con GRPO determinista) mas una calibracion quirurgica v3.5.1. Con 1.728.801.600 parametros, el modelo ocupa entre 1,06 y 1,22 GB en cuantizaciones bajas y alcanza unos 167 tok/s segun el autor, lo que lo hace viable en equipos de consumo.

Su relevancia radica en que, segun los datos publicados por el autor, supera a modelos mucho mayores (Llama-Primus-Nemotron-70B en error de severidad CVSS y NVIDIA Nemotron 3.5 Super VL 120B en CyberSecEval-AA) en tareas acotadas de seguridad, a una fraccion del coste computacional. El modelo es bilingue ingles y portugues (50/50 EN · PT-BR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (IQ4_XS, Q5; el autor menciona BF16 como referencia) |
| Idiomas soportados | ingles, portugues (50/50 EN · PT-BR) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a LiquidAI/LFM3-1.7B, pero la model card no detalla la arquitectura interna (transformer, SSM o hibrida) ni la longitud de contexto. El autor indica que el ajuste se realizo sobre una "GPU IMATRIX de 154 tensores" y mediante un pipeline de cuatro etapas: Security Mid-Training, Dual-Mode SFT, Targeted DPO y Deterministic GRPO RLVR, seguido de una calibracion quirurgica v3.5.1.

No se especifican el numero de tokens de entrenamiento ni la composicion del dataset. La model card menciona soporte de "dual-mode thinking" (etiquetas think) y una distribucion bilingue equilibrada 50/50 entre ingles y portugues de Brasil, orientada a tareas de seguridad y privacidad (OWASP, CWE, MITRE ATT&CK, Sigma, GDPR, LGPD).

## Capacidades

- Generacion de texto conversacional en ingles y portugues.
- Razonamiento de ciberseguridad defensiva: mapeo de causa raiz CTI, clasificacion CVE a CWE y calculo aritmetico de CVSS v3.1.
- Modo de razonamiento dual (etiquetas think) para tareas que requieren cadena de pensamiento.
- Cobertura de marcos y estandares: OWASP, CWE, MITRE ATT&CK, Sigma, GDPR y LGPD.
- Especializacion en AppSec y privacidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Triaje de vulnerabilidades en pipelines de seguridad: el modelo clasifica CVE a CWE (74,0% en CTIBench-RCM segun el autor) y calcula puntuaciones CVSS v3.1, integrable en flujos de gestion de parches.
- Analisis de causa raiz CTI: mapeo de indicadores y tecnicas a MITRE ATT&CK para enriquecer alertas en un SOC, aprovechando su especializacion en CTI.
- Revision de cumplimiento de privacidad: asistencia en evaluaciones GDPR/LGPD sobre flujos de datos y controles, en un entorno local sin enviar datos sensibles a la nube.
- Generacion de reglas Sigma: redaccion y revision de reglas de deteccion a partir de descripciones de incidentes.
- Asistencia AppSec en revision de codigo: identificacion de patrones OWASP y CWE en fragmentos de codigo durante revisiones de pull requests.
- Despliegue en entornos air-gapped: al ejecutarse en local con Ollama o llama.cpp y ocupar ~1,1-1,2 GB, es adecuado para equipos sin acceso a internet donde no se pueden usar APIs externas.
- Chatbot de soporte en portugues o ingles para equipos de seguridad: conversaciones multi-turno sobre politicas y procedimientos, con la limitacion de contexto no documentada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Benchmark | Resultado | Notas |
|---|---|---|
| CTIBench-RCM (CVE a CWE) | 74,0% / 72,0% | IQ4_XS / Q5; +34 puntos frente a Sotos 3.0 |
| CTIBench-VSP (CVSS MAD, menor es mejor) | 0,973 MAD | BF16; 0,879 en IQ4; supera a Primus-70B (1,028) |
| CyberSecEval-AA (0-100) | 80,0 / 77,8 | BF16 / Q5; supera a Nemotron 3.5 Super VL 120B segun el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos provienen unicamente de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: entre 1,06 y 1,22 GB en cuantizaciones GGUF IQ4_XS y Q5; el autor cita ~1,1 GB como referencia.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe en cualquier GPU de consumo con 2 GB o mas de VRAM.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060, 4060, 4090, etc.) y en Apple Silicon (existe edicion MLX separada).
- Opciones de despliegue: llama.cpp, Ollama y GGUF en general; el autor ofrece una edicion MLX para Apple Silicon (Walkowicz/kairos-sotos-3.5-1.7b-mlx, en bf16, 8bit y 5bit).
- Throughput estimado: ~167 tok/s segun el autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|
| Kairos Sotos 3.5 1.7B | 1,73B | no disponible | CVSS MAD 0,973; CyberSecEval-AA 80,0 (BF16) | lfm1.0 |
| Llama-Primus-Nemotron-70B | 70B | no disponible | CVSS MAD 1,028 (peor que Kairos segun el autor) | no disponible |
| NVIDIA Nemotron 3.5 Super VL 120B | 120B | no disponible | CyberSecEval-AA inferior a 80,0 segun el autor | no disponible |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | no disponible | lfm1.0 |

La comparativa se basa exclusivamente en los datos de la model card; no se dispone de evaluaciones independientes que confirmen estas cifras.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- El modelo esta especializado en ciberseguridad defensiva y privacidad; su rendimiento en tareas generales fuera de ese dominio no esta evaluado y podria ser inferior al del modelo base.
- Riesgo de alucinacion en clasificaciones CVE/CWE y calculos CVSS: no se documentan tasas de error ni mecanismos de verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura linguistica limitada a ingles y portugues (PT-BR); el rendimiento en castellano no esta documentado.
- Licencia lfm1.0: es necesario revisar los terminos del archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las restricciones no se detallan en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni comunidad que lo respalde.
- El modelo es un ajuste fino de terceros sobre LFM3-1.7B; la calidad depende de la del modelo base y de la del pipeline de ajuste, cuyo dataset no es publico.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b
- Edicion MLX para Apple Silicon: https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b-mlx
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (lfm1.0): https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b/blob/main/LICENSE
