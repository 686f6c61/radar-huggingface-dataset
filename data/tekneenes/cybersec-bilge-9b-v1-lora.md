# tekneenes/CyberSec-Bilge-9B-v1-LoRA

## Resumen

CyberSec-Bilge-9B-v1-LoRA es un adaptador LoRA de PEFT entrenado sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario tekneenes de la comunidad independiente. El adaptador especializa al modelo base en ciberseguridad bilingue (turco e ingles) mediante ajuste fino supervisado (SFT) sobre 55.000 ejemplos depurados que suman 23,32 millones de tokens.

El adaptador tiene rango r=128 y alpha=256, con 377 millones de parametros entrenables en bfloat16 puro, y fue entrenado en una NVIDIA A100 de 80 GB. El modelo base pertenece a la familia Bilge, asociada a la arquitectura Qwen3 segun las etiquetas del repositorio, con aproximadamente 9.000 millones de parametros. Su relevancia radica en ofrecer una especializacion vertical en seguridad informatica con soporte bilingue turco-ingles sobre un modelo de tamano medio desplegable en hardware de consumo.

El adaptador se publica bajo la licencia bilge-community-1.0 y no cuenta con afiliacion ni respaldo de TUBITAK BILGEM. El repositorio ocupa 1,5 GB y acumula 20 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 segun etiquetas del repo), adaptador LoRA PEFT sobre BILGEM-AI/Bilge-9B-base |
| Parametros totales | Aproximadamente 9.000 millones (modelo base); 377 millones entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 en el adaptador; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | r=128, alpha=256 |
| Libreria | peft |
| Tamano del repositorio | 1,5 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base BILGEM-AI/Bilge-9B-base, que segun las etiquetas del repositorio corresponde a la familia Qwen3 con aproximadamente 9.000 millones de parametros. El adaptador LoRA emplea rango r=128 y alpha=256 en precision bfloat16 pura, con 377 millones de parametros entrenables, lo que representa aproximadamente un 4 por ciento del total del modelo base.

El entrenamiento se realizo mediante ajuste fino supervisado (SFT) sobre 55.000 ejemplos limpios que totalizan 23,32 millones de tokens, ejecutado en una NVIDIA A100 de 80 GB. La model card reporta una mejora en perplejidad fuera de distribucion (OOD PPL) de 15,811 a 13,388 tras el ajuste. No se detalla la composicion exacta del dataset de entrenamiento, el numero de epocas, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. Existe tambien una version fusionada independiente en BF16 (tekneenes/CyberSec-Bilge-9B-v1) y un modelo hermano de proposito general (tekneenes/RaceOfTech-Bilge-9B-Instruct-v1).

## Capacidades

- Generacion de texto y razonamiento en turco e ingles.
- Especializacion en ciberseguridad: la model card reporta resultados verificados de 17/20 (85 por ciento) en una evaluacion bilingue de ciberseguridad.
- Razonamiento general en cinco dominios con 50/54 (92,6 por ciento), desglosado en turco 12/12, matematicas 12/12 y conocimiento 8/8.
- Capacidad de codigo y matematicas heredada del modelo base Qwen3.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a turco e ingles segun las etiquetas del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades y explicacion de CVE: el modelo puede redactar informes tecnicos bilingues sobre vulnerabilidades conocidas, explicando el impacto y las mitigaciones en turco o ingles, aprovechando su ajuste especifico en ciberseguridad.
- Asistencia en respuesta a incidentes: puede generar guias paso a paso para triaje y contencion de incidentes, con la ventaja de operar en turco para equipos locales de habla turca.
- Formacion y concienciacion en seguridad: generacion de material didactico, cuestionarios y escenarios de phishing simulado en ambos idiomas para programas internos de formacion.
- Revision de configuraciones y politicas de seguridad: el modelo puede analizar fragmentos de configuracion (firewalls, IAM, hardening) y sugerir correcciones, integrándose en revisiones de codigo o pipelines de auditoria.
- Chatbot de soporte SOC de nivel 1: atencion de consultas recurrentes de analistas sobre procedimientos, playbooks y clasificacion inicial de alertas, con la ventaja de un modelo de 9B desplegable en infraestructura propia.
- Generacion de documentacion tecnica de seguridad: redaccion de runbooks, politicas y procedimientos en turco e ingles a partir de notas o esquemas, reduciendo el trabajo manual de los equipos.
- Evaluacion de riesgos en entornos OT/IT: explicacion de vectores de ataque y recomendaciones de segmentacion para equipos industriales, un nicho poco cubierto por modelos generalistas en turco.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son evaluaciones internas del autor, no benchmarks estandar:

| Evaluacion | Resultado | Desglose |
|---|---|---|
| Ciberseguridad bilingue | 17/20 (85 por ciento) | No disponible |
| General 5 dominios | 50/54 (92,6 por ciento) | TR 12/12, MAT 12/12, KOR 8/8 |
| Perplejidad OOD (fija) | 13,388 | Reduccion desde 15,811 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores provienen de evaluaciones propias del autor sin metodologia detallada ni comparacion con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado en BF16: aproximadamente 18-20 GB para pesos mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion 4 bits (si se genera GGUF del modelo fusionado): aproximadamente 5-6 GB.
- GPU recomendadas para BF16: NVIDIA A100 40/80 GB, H100, o RTX 4090 (24 GB, ajustado para contexto corto).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers con peft para cargar el adaptador sobre el base; vLLM y TGI requieren fusionar el adaptador primero; llama.cpp y Ollama son viables tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Bilge-9B-v1-LoRA | ~9B (377M entrenables) | No disponible | Ciberseguridad TR/EN | bilge-community-1.0 | Hugging Face (20 descargas) |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | Generalista | No disponible | Hugging Face |
| tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | ~9B | No disponible | Generalista instruct | No disponible | Hugging Face |
| Qwen3 8B/9B (familia base) | ~8-9B | No disponible | Generalista | Apache 2.0 (segun familia Qwen3) | Hugging Face |

La comparativa con modelos de ciberseguridad especializados de tamano similar no esta disponible en la informacion proporcionada. El modelo se posiciona como una especializacion vertical sobre la familia Bilge/Qwen3, con la particularidad del soporte bilingue turco-ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base, es previsible que arrastre sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de 9B; en dominio de ciberseguridad, las respuestas sobre CVE, configuraciones o comandos deben verificarse antes de aplicarse en produccion.
- Limitaciones de contexto e idioma: solo turco e ingles; la longitud de contexto no esta documentada, lo que dificulta planificar despliegues con documentos largos.
- Restricciones de licencia: licencia bilge-community-1.0 con enlace a bilge.gov.tr/license; las condiciones exactas de uso comercial no estan detalladas en la informacion proporcionada y deben consultarse antes de un despliegue productivo.
- El adaptador no esta afiliado ni respaldado por TUBITAK BILGEM, segun indica la propia model card.
- Los benchmarks publicados son evaluaciones internas del autor sin metodologia detallada ni comparacion con modelos de referencia, por lo que deben tomarse con cautela.
- El modelo se distribuye como adaptador LoRA: requiere cargar el modelo base BILGEM-AI/Bilge-9B-base, con la dependencia y el coste de almacenamiento asociados.
- El repositorio tiene un historial muy reciente (creado en diciembre de 2026) y solo 20 descargas, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Version fusionada BF16: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Modelo hermano generalista: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Licencia Bilge: https://bilge.gov.tr/license
