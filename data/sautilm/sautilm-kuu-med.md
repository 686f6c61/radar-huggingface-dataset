# sautilm/SautiLM-Kuu-Med

## Resumen

SautiLM-Kuu-Med es un modelo de generación de texto orientado a salud, derivado de MedGemma 4B IT y ajustado por SautiLM Research en Bunia (Ituri, República Democrática del Congo) para despliegue 100 % offline en estaciones de trabajo clínicas. El objetivo es ofrecer asistencia médica en entornos con conectividad limitada o nula, como centros de salud rurales de África Oriental, con soporte para francés, inglés y suajili.

El modelo parte de la arquitectura de MedGemma 4B IT, propiedad de Google y publicada bajo los términos HAI-DEF, y se distribuye como GGUF cuantizado en Q4_K_M (2.382,37 MB), pensado para equipos con 8 GB de RAM o más. El ajuste se realizó con 356 ejemplos verificados y sin fuga de dominios (0 % de contaminación con el componente jurídico Bbadha), mediante LoRA de rango 8 y 38 pasos de entrenamiento.

Su relevancia actual radica en que combina un modelo médico base de 4B con un empaquetado ligero para inferencia local, incluyendo verificadores deterministas para dosis pediátricas y notas SOAP. Se trata de un prototipo pre-piloto de investigación clínica, no de un dispositivo médico certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MedGemma 4B IT (transformer) cuantizada con llama.cpp en GGUF Q4_K_M |
| Parametros totales | No disponible (modelo base de familia 4B; no se publica recuento exacto) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (`n_ctx=4096`) |
| Tipos de cuantizacion | Q4_K_M (etiquetado por el autor como Q4_K_M_WORKSTATION) |
| Idiomas soportados | Frances, ingles y suajili (fr, en, sw) |
| Licencia | other: Health AI Developer Foundations (HAI-DEF) de Google |
| Formato de pesos | GGUF y safetensors (repo tamaño 5.2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de MedGemma 4B IT de Google, orientada a texto clínico y conversación médica, y se ajustó mediante LoRA con rango 8 y alpha 16 sobre 356 ejemplos verificados en 38 pasos. El autor indica un aislamiento de dominio estricto: 0 % de fuga de datos del corpus legal Bbadha, que pertenece a otra variante del ecosistema SautiLM.

El ajuste reporta una pérdida de entrenamiento de 2,7135 y una mejor pérdida de validación de 2,8922. Tras la selección de checkpoint, la verificación en tiempo de ejecución pasa de 6/8 a 8/8 casos superados. No se documentan datos de entrenamiento de refuerzo (RLHF, DPO) ni detalles sobre la composición del corpus base más allá de esa cifra de 356 ejemplos verificados y la referencia a protocolos clínicos en la base `afyaspeak_oms_msf.sqlite` (12.793 protocolos) que se emplea como guardrail en producción.

## Capacidades

- Generación de texto conversacional en contexto médico y asistencia clínica en francés, inglés y suajili.
- Soporte de casos de uso tipo «copiloto» de consulta: elaboración de notas SOAP y estructuración de consultas.
- Integración con calculadores deterministas de dosis en mg/kg en el entorno del autor (`sautilm_sdk`) para evitar errores numéricos del modelo.
- Verificación numérica posterior mediante `AfyaSpeakCopilot.verify_soap_dosing_safety()`, que bloquea sobredosificaciones o valores de mg/mL no verificados.
- Capacidad multilingüe limitada a los tres idiomas declarados (fr, en, sw).
- Modalidad exclusivamente text-to-text (la model card no declara visión ni audio para este checkpoint; el ASR del entorno se delega a faster-whisper en modo diferido).
- Ejecución 100 % offline en GPU Vulkan o CPU, con soporte de tool calling no documentado explícitamente.

## Casos de uso

- Asistencia en consulta rural: generar borradores de notas SOAP a partir de transcripciones de la consulta, con verificación determinista de dosis antes de la firma clínica final. Adecuado porque el modelo cubre fr, en y sw y funciona sin conexión.
- Detección y triaje de síntomas: resumir la descripción del paciente en categorías clínicas estructuradas para revisión del personal sanitario, aprovechando el ajuste sobre 356 ejemplos verificados y el entorno con base de protocolos OMS.
- Cálculo asistido de dosis pediátricas: el modelo propone una dosificación y el verificador numérico bloquea cualquier resultado fuera de rango o sin peso del paciente disponible.
- Apoyo en documentación y protocolos WASH/OMS: búsqueda guiada y redacción de fichas de protocolo usando los 12.793 protocolos de la base `afyaspeak_oms_msf.sqlite`, manteniendo aislado el dominio legal.
- Formación y simulaciones clínicas sin red: generación de casos de práctica y preguntas formativas en francés e inglés para centros de salud sin cobertura.
- Tareas multilingües de comunicación con pacientes: generación de instrucciones o resúmenes en suajili a partir de notas clínicas en inglés o francés.
- Prototipado de copilotos clínicos para investigación: uso como base para estudios pre-piloto en Ituri y la región de África Oriental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí reporta dos datos de rendimiento propios en la model card: verificación en tiempo de ejecución (8/8 casos superados frente a 6/8 de la base) y velocidad de decodificación medida de 4,96 tok/s con GPU Vulkan (`-ngl 99`), que corresponde a aproximadamente 45-46 s por nota SOAP. También indica que `faster-whisper small` en CPU opera en modo diferido con RTF > 1,0 para el componente de ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el artefacto GGUF Q4_K_M ocupa 2.382,37 MB, por lo que encaja en GPUs con 4-6 GB de VRAM con capas descargadas parcialmente a CPU.
- RAM: 8 GB de memoria como mínimo para el ordenador de clínica.
- GPU recomendada: Vulkan o CUDA (el autor recomienda Vulkan con `-ngl 99` para descargar todas las capas). Se reporta 45-46 s por nota SOAP en ese perfil.
- GPUs de consumo: cabe en tarjetas Ampere o posteriores con 4-8 GB (por ejemplo RTX 3060 o RTX 4060); también es viable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF; el autor no documenta vLLM ni TGI.
- Excluido explícitamente de APKs móviles; la tier móvil del ecosistema es SautiLM-Jua (270M).
- Throughput de referencia: 4,96 tok/s en decodificación con 8 capas descargadas a GPU vía Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SautiLM-Kuu-Med | No disponible (base 4B) | 4096 | HAI-DEF (other) | GGUF + safetensors | Ajuste LoRA con 356 ejemplos; orientado a offline y fr/en/sw |
| Google MedGemma 4B IT (base) | 4B (no detallado) | No disponible | HAI-DEF | Hugging Face | Base de partida; sin ajuste de dominio |
| SautiLM-Kuu-STEM / Ius | No disponible | No disponible | HAI-DEF (régimen aplicable al ecosistema) | Repos del mismo autor | Variantes por dominio; Ius centrada en Derecho de la RDC |
| SautiLM-Jua-Med | 270M | No disponible | No disponible | No disponible | Tier móvil LiteRT-LM del mismo ecosistema |

No se han publicado resultados de benchmarks comparativos en la información disponible que permitan contrastar cuantitativamente con MedGemma 4B IT u otros modelos médicos abiertos de tamaño similar.

## Limitaciones y advertencias

- Prototipo pre-piloto de investigación clínica: no es un dispositivo médico certificado y no sustituye la evaluación de un profesional.
- Licencia HAI-DEF de Google, no licencia estándar Gemma; impone condiciones de uso adicionales que deben revisarse antes de cualquier despliegue comercial.
- Riesgo de alucinación en dosis: el propio autor exige verificación numérica obligatoria (`verify_soap_dosing_safety()`) y bloquea la dosificación pediátrica libre cuando falta el peso del paciente.
- Requiere el entorno `afyaspeak_oms_msf.sqlite` y el `sautilm_sdk` determinista para operar con los guardarraíles declarados; el modelo aislado no está pensado para producción.
- Contexto limitado a 4096 tokens, suficiente para notas SOAP breves pero no para historiales largos.
- Solo fr, en y sw: no hay cobertura documentada de lingala, swahili regional, lingála u otras lenguas locales de la RDC.
- No se han recogido grabaciones reales de campo con pacientes humanos; la validación clínica es aún preliminar.
- Rendimiento bajo en CPU: 4,96 tok/s en GPU Vulkan implica notebooks de nota SOAP de 45-46 s; en CPU la latencia será mayor.
- Excluido de despliegues móviles (APK): solo PC o estación de trabajo clínica.
- Repositorio con 595 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sautilm/SautiLM-Kuu-Med
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Sitio web del autor: https://sautilm.com
- Socio técnico: https://www.musantek.com
