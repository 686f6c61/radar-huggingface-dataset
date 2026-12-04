# sautilm/SautiLM-Kuu-Med

## Resumen

SautiLM-Kuu-Med es un modelo de generacion de texto especializado en dominio medico, desarrollado por MusanTek Research para el ecosistema SautiLM desde Bunia (Ituri, Republica Democratica del Congo). Se construye como un ajuste fino mediante LoRA sobre `unsloth/medgemma-4b-it`, el modelo medico multimodal de Google derivado de Gemma 3, y se distribuye cuantizado en formato GGUF Q4_K_M para despliegue en estaciones de trabajo de escritorio con conectividad limitada o nula.

El modelo forma parte de una arquitectura por niveles del proyecto SautiLM: desde clasificadores de vision ultraligeros (SautiLM-Nuru, hasta 45 MB en TFLite) y modelos moviles de 270M parametros (SautiLM-Jua), hasta esta variante de 4B para PC (SautiLM-Kuu) y un futuro nivel de baja latencia (SautiLM-Radi). Su proposito declarado es servir de motor de documentacion clinica en el producto AfyaSpeak, orientado a entornos sanitarios de Africa Oriental y la RDC.

La relevancia del modelo es doble: por un lado, ejemplifica el ajuste fino de un modelo medico abierto para contextos de bajos recursos y despliegue offline; por otro, su model card es explicitamente conservadora, calificandolo como prototipo de investigacion clinica pre-piloto y no como dispositivo medico certificado. El entrenamiento se realizo sobre solo 356 ejemplos verificados, con 38 pasos de LoRA, lo que conviene tener muy presente al evaluar su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MedGemma 4B IT, derivado de Gemma 3), cuantizado con llama.cpp a GGUF Q4_K_M |
| Parametros totales | 3.880.263.168 (3,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (n_ctx configurado en la cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (GGUF 4 bits); el repo incluye tambien safetensors |
| Idiomas soportados | Frances (fr), ingles (en), suajili (sw) |
| Licencia | Health AI Developer Foundations (HAI-DEF) de Google, etiquetada como "other" |
| Formato de pesos | GGUF (`sautilm-kuu-med-q4_k_m.gguf`, 2382,37 MB) y safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MedGemma 4B IT, un transformer decoder-only de la familia Gemma 3 adaptado al dominio medico por Google. Sobre esa base, MusanTek aplico un ajuste fino con LoRA de rango 8 y alpha 16 durante 38 pasos, con un dataset de 356 ejemplos verificados y aislamiento estricto de dominio (declaran 0% de filtracion desde el corpus Bbadha, asociado a su variante juridica). La perdida de entrenamiento final fue 2,7135 y la mejor de validacion 2,8922; la verificacion en tiempo de ejecucion paso de 6/8 en la base sin pasos a 8/8 en el modelo seleccionado.

El artefacto distribuido es una cuantizacion Q4_K_M generada con llama.cpp, con contexto fijado en 4096 tokens. No se documentan en la informacion disponible detalles sobre el volumen total de tokens de entrenamiento del modelo base, la composicion del dataset medico original de MedGemma ni si hubo fases de RLHF o DPO. La innovacion tecnica del proyecto no reside en la arquitectura, sino en el empaquetado para edge computing: cuantizacion de 4 bits, ejecucion offline y un conjunto de guardrails deterministas (calculadoras de dosis mg/kg y un verificador numerico post-generacion) que se declaran obligatorios en produccion.

## Capacidades

- Generacion de texto conversacional en frances, ingles y suajili, orientada a documentacion clinica.
- Redaccion de notas SOAP (subjetivo, objetivo, analisis, plan) a partir de consultas, segun el flujo descrito para AfyaSpeak.
- Razonamiento en dominio medico heredado de MedGemma 4B IT, incluyendo comprension de terminologia clinica.
- Capacidades multimodales potenciales heredadas del modelo base (MedGemma es un modelo de imagen y texto); la model card no confirma que la cuantizacion GGUF conserve la torre de vision.
- Integracion con herramientas externas mediante el SDK `sautilm_sdk` para calculos deterministas de dosis.
- Verificacion numerica post-generacion mediante `AfyaSpeakCopilot.verify_soap_dosing_safety()`, que bloquea dosis no verificadas.
- No se documenta soporte explicito de function calling generico, agentes multi-paso ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Documentacion clinica asistida en consulta: el modelo genera borradores de notas SOAP a partir de la transcripcion de la consulta, con revision obligatoria del clinico; encaja por su contexto de 4096 tokens y su ajuste al formato SOAP.
- Despliegue en estaciones de trabajo sin conectividad: al ser un GGUF de 2,38 GB ejecutable con llama.cpp, puede correr en un PC de clinica con 8 GB de RAM y GPU Vulkan/CUDA, sin dependencia de la nube.
- Apoyo a personal sanitario en zonas con conectividad intermitente de la RDC y Africa Oriental: el soporte de frances, ingles y suajili cubre los idiomas de trabajo de la region.
- Calculo de dosis con verificacion determinista: el modelo se combina con calculadoras mg/kg del SDK y un verificador numerico que rechaza dosis pediatricas sin peso registrado, reduciendo el riesgo de alucinacion en un area critica.
- Prototipado e investigacion clinica pre-piloto: util para equipos que quieran evaluar pipelines de IA medica offline antes de un despliegue regulado.
- Formacion y simulacion de casos clinicos: generar escenarios y notas de ejemplo en los tres idiomas soportados para entrenamiento de personal.
- Base para ajustes de dominio posteriores: al estar disponible en safetensors ademas de GGUF, sirve como punto de partida para LoRA adicionales en subespecialidades medicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K ni evaluaciones clinicas estandar). El unico dato de evaluacion es interno: verificacion en tiempo de ejecucion de 8/8 frente a 6/8 del modelo base sin pasos de ajuste.

| Metrica interna | Modelo base (0 pasos) | SautiLM-Kuu-Med |
|---|---|---|
| Verificacion en tiempo de ejecucion | 6/8 | 8/8 |
| Perdida de entrenamiento | no disponible | 2,7135 |
| Mejor perdida de validacion | no disponible | 2,8922 |

## Requisitos de hardware

- VRAM/RAM estimada: al menos 8 GB de RAM para el GGUF Q4_K_M de 2,38 GB con contexto de 4096 tokens; se recomienda GPU con Vulkan o CUDA.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090) usando `-ngl 99` para descargar todas las capas; tambien A100 o H100 para despliegues multiusuario.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M y contexto moderado.
- Opciones de despliegue: llama.cpp (referencia del autor), Ollama y otros runners compatibles con GGUF; el repo incluye safetensors para vLLM o TGI si se dispone de VRAM suficiente.
- Rendimiento medido por el autor: 45-46 segundos por nota SOAP en GPU Vulkan, con 4,96 tokens/s de decodificacion. El ASR con `faster-whisper small` en CPU opera en modo diferido (RTF > 1.0), es decir, mas lento que tiempo real.
- Excluido explicitamente del despliegue movil: no forma parte de los APK moviles del ecosistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| SautiLM-Kuu-Med | 3,88B | 4096 | fr, en, sw | HAI-DEF (Google) | Medico offline en GGUF Q4_K_M |
| google/medgemma-4b-it | 4B (aprox.) | no disponible en la informacion | no disponible en la informacion | HAI-DEF (Google) | Modelo medico multimodal base |
| unsloth/medgemma-4b-it | 4B (aprox.) | no disponible en la informacion | no disponible en la informacion | HAI-DEF (Google) | Version del base optimizada para ajuste fino |
| Gemma 3 4B IT | 4B (aprox.) | no disponible en la informacion | multilingue | Gemma Terms | Modelo generalista base |

La comparacion con alternativas de la misma categoria (por ejemplo, otros MedGemma ajustados o modelos medicos abiertos como BioMistral) no puede completarse con datos verificados en la informacion disponible. La diferencia principal de SautiLM-Kuu-Med frente a su base es el ajuste LoRA de dominio y el empaquetado GGUF para edge, no una mejora de capacidades generales demostrada con benchmarks.

## Limitaciones y advertencias

- Prototipo de investigacion clinica pre-piloto: no es un dispositivo medico certificado y requiere revision de un clinico y firma AuthMed antes de cualquier uso real.
- Entrenamiento con solo 356 ejemplos y 38 pasos de LoRA: riesgo alto de sobreajuste y de generalizacion limitada a casos fuera del dominio ajustado.
- Riesgo de alucinacion en dosis y valores numericos: el autor exige un verificador post-generacion y prohibe dosis pediatricas en texto libre cuando falta el peso.
- Licencia HAI-DEF de Google, no licencia Gemma estandar: impone restricciones especificas de uso; revisar los terminos antes de cualquier despliegue comercial.
- Cobertura linguistica limitada a frances, ingles y suajili; no se documenta soporte de lingala, swahili congoles ni otras lenguas locales.
- Contexto de 4096 tokens: suficiente para una consulta pero restrictivo para historiales clinicos largos.
- Solo para escritorio: excluido de moviles; requiere al menos 8 GB de RAM y, preferiblemente, GPU.
- Sin grabaciones clinicas humanas reales recogidas hasta la fecha, segun el propio autor.
- Rendimiento de decodificacion bajo (4,96 tokens/s) y ASR en CPU mas lento que tiempo real (RTF > 1.0), lo que limita su uso interactivo.
- No se han publicado evaluaciones independientes ni benchmarks estandar; la unica metrica es una verificacion interna de 8 casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Kuu-Med
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Sitio web del proyecto SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
