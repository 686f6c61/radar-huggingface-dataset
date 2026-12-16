# Walkowicz/kairos-sotos-3.5-1.7b-mlx

## Resumen

Kairos Sotos 3.5 · 1.7B (MLX) es un ajuste fino especializado en ciberseguridad defensiva, mapeo de causa raiz en inteligencia de amenazas (CTI) y puntuacion CVSS v3.1, desarrollado por Walkowicz sobre el modelo base LiquidAI/LFM3-1.7B. Esta distribuido en formato MLX para Apple Silicon, con variantes en bf16, 8 bits y 5 bits, y esta orientado a un publico bilingue ingles y portugues (PT-BR).

El modelo resuelve una tarea concreta: asistir en analisis defensivo de vulnerabilidades, clasificacion segun OWASP, cumplimiento normativo (LGPD y GDPR) y priorizacion de riesgos mediante CVSS. Su relevancia radica en ser un modelo pequeno (1.7B parametros) que puede ejecutarse localmente en equipos Apple Silicon, lo que permite desplegar asistencia de ciberseguridad sin enviar datos sensibles a servicios en la nube.

La ficha se basa en la informacion publicada en la model card del repositorio de Hugging Face; no se han publicado resultados de benchmarks estandar ni detalles completos del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: LiquidAI/LFM3-1.7B, familia LFM3) |
| Parametros totales | 1.7B (segun denominacion del modelo y del base model) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (completa), 8 bits, 5 bits (MLX, grupo 64, affine); 4 bits omitida en esta edicion |
| Idiomas soportados | en, pt (PT-BR), con proporciones declaradas 50/50 |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX); existe edicion GGUF separada con BF16, Q5_K_M e IQ4_XS |

Variantes MLX verificadas (strict=True, grupo 64 affine):

| Directorio | Cuantizacion | Tamano | Tensores | KL vs BF16 | Cosine | Sondas bilingues |
|---|---|---|---|---|---|---|
| bf16/ | bfloat16 completa | 3.46 GB | 286 | 0.0000 | 1.0000 | 4/4 PASS |
| 8bit/ | 8 bits | no disponible | no disponible | 0.2091 | no disponible | no disponible |
| 5bit/ | 5 bits | no disponible | no disponible | 0.1610 | no disponible | no disponible |

El autor declara un umbral de calidad KL inferior a 0.35 para las variantes cuantizadas; la variante de 4 bits se omite deliberadamente. El tamano total del repositorio es de 6.5 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base LiquidAI/LFM3-1.7B, de la familia LFM3 de LiquidAI. La model card no detalla la arquitectura interna (tipo de transformer, mecanismos de atencion ni si emplea componentes hibridos o SSM), por lo que este dato no esta disponible en la informacion proporcionada.

El ajuste fino esta orientado a dominios de ciberseguridad defensiva: CTI, mapeo de causa raiz, CVSS v3.1, OWASP, LGPD y GDPR. El autor declara un entrenamiento bilingue con proporcion 50/50 entre ingles y portugues de Brasil, y publica sondas bilingues de evaluacion (4/4 PASS en la variante bf16). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas propias del ajuste.

## Capacidades

- Generacion de texto en ingles y portugues (PT-BR) con reparto declarado 50/50.
- Analisis de ciberseguridad defensiva: interpretacion de vulnerabilidades y riesgos.
- Puntuacion CVSS v3.1: asignacion y explicacion de metricas de severidad.
- Mapeo de causa raiz en inteligencia de amenazas (CTI).
- Clasificacion y referencia a categorias OWASP.
- Asistencia en cumplimiento normativo LGPD y GDPR.
- Ejecucion local en Apple Silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (pipeline text-generation).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de vulnerabilidades en un SOC: el modelo puede recibir la descripcion de un hallazgo y devolver una puntuacion CVSS v3.1 con justificacion, agilizando la priorizacion de parches en equipos pequenos que no disponen de analistas dedicados.
- Mapeo de causa raiz en CTI: a partir de indicadores y descripciones de incidentes, el modelo ayuda a vincular tecnicas y vectores de ataque con categorias conocidas, reduciendo el tiempo de analisis preliminar.
- Revision de cumplimiento LGPD/GDPR: el modelo puede asistir en la identificacion de requisitos normativos afectados por un incidente o por un tratamiento de datos, como primera capa de revision antes de la validacion legal.
- Clasificacion OWASP en revision de codigo o configuracion: integrado en un flujo de revision, el modelo puede etiquetar hallazgos con categorias OWASP y sugerir la naturaleza del riesgo.
- Asistencia local y privada en Apple Silicon: al ejecutarse con MLX en un Mac, permite analizar informacion sensible de seguridad sin enviarla a APIs externas, lo que encaja con politicas de confidencialidad estrictas.
- Generacion de informes bilingues: el modelo puede redactar resumenes de incidentes o hallazgos en ingles y portugues, util en equipos o clientes de Brasil y entornos internacionales.
- Formacion y simulacion: puede usarse como apoyo en ejercicios de concienciacion o en la explicacion de conceptos de CVSS y OWASP a personal no especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas internas de fidelidad de cuantizacion y sondas bilingues:

| Metrica | bf16 | 8 bits | 5 bits |
|---|---|---|---|
| KL vs BF16 | 0.0000 | 0.2091 | 0.1610 |
| Cosine vs BF16 | 1.0000 | no disponible | no disponible |
| Sondas bilingues | 4/4 PASS | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3.5 GB para la variante bf16 (3.46 GB de pesos), con memoria adicional para el contexto y el runtime de MLX; las variantes de 8 y 5 bits reducen el peso, aunque el autor no publica sus tamanos exactos.
- GPU recomendadas: Apple Silicon (M-series) con MLX, que es el objetivo declarado de esta edicion. Para la edicion GGUF equivalente, GPUs NVIDIA consumer o de datacenter con llama.cpp/Ollama.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (8 GB o mas es plausible para bf16 con contexto corto; 16 GB o mas da margen). En GPUs NVIDIA, la edicion GGUF Q5_K_M o IQ4_XS es adecuada para tarjetas de 8 GB o mas.
- Opciones de despliegue: MLX (esta edicion); llama.cpp, Ollama y runtimes compatibles con GGUF mediante la edicion Walkowicz/kairos-sotos-3.5-1.7b. vLLM y TGI no estan documentados para esta edicion MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sotos 3.5 1.7B (MLX) | 1.7B | no disponible | Ciberseguridad defensiva, CTI, CVSS, OWASP, LGPD/GDPR; EN/PT | lfm1.0 | Hugging Face (MLX y GGUF) |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | Modelo base generalista | lfm1.0 (segun base model) | Hugging Face |
| Alternativas especializadas en ciberseguridad de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base LiquidAI/LFM3-1.7B, del que este ajuste hereda arquitectura y licencia. No se dispone de datos de rendimiento comparativo frente a otros modelos especializados en ciberseguridad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado con datos bilingues 50/50 EN/PT-BR, el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en tareas de CVSS y cumplimiento normativo, cualquier salida debe validarse por un profesional antes de usarse en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte se limita a ingles y portugues.
- Restricciones de licencia: la licencia lfm1.0 (etiquetada como "other") puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; las metricas publicadas son internas (KL, cosine, sondas bilingues) y no sustituyen una evaluacion independiente. La edicion MLX solo es ejecutable en Apple Silicon; para otros entornos debe usarse la edicion GGUF.
- La variante de 4 bits se omite deliberadamente, por lo que no existe una opcion de cuantizacion mas agresiva en esta edicion.

## Enlaces

- Repositorio MLX: https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b-mlx
- Repositorio GGUF/Ollama: https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
