# Rish132/bhashapolicy-qwen3.5-9b

## Resumen

BhashaPolicy-qwen3.5-9b es un ajuste fino (LoRA SFT) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Rish132 en el marco de la Adaptive Intelligence Challenge. Resuelve un problema muy concreto: ofrecer informacion regulatoria y civica multilingue sobre el marco legal indio (DPDP Act 2023, Consumer Protection Act 2019, RBI Integrated Ombudsman Scheme 2021 y RTI Act 2005) con citas estatutarias verificables y rechazo determinista ante consultas fuera de alcance.

El modelo se entrena de extremo a extremo sobre la plataforma Adaption (Adaptive Data, AutoScientist y Visualize) y se distribuye como adaptador sobre el modelo base Qwen3.5-9B. Cubre cinco idiomas (ingles, hindi, tamil, bengali y marati) y produce salidas estructuradas en JSON validadas, lo que lo hace relevante para flujos de asistencia civica y legal automatizados donde la trazabilidad de las citas es critica.

El repositorio ocupa 0,1 GB, lo que confirma que se publican unicamente los pesos del adaptador y no el modelo completo. La licencia es Apache 2.0 y el modelo base es de la familia Qwen3.5, con arquitectura transformer y ventana de contexto no especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B) con adaptador LoRA SFT |
| Parametros totales | 9 mil millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, ta, bn, mr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9 mil millones de parametros, y se especializa mediante un adaptador LoRA entrenado con supervision (SFT). El pipeline de Adaption consta de cuatro fases documentadas: extraccion de PDFs estatutarios primarios y sintesis de escenarios de rechazo adversariales (Forge e Invent); aplicacion de recetas de deduplicacion, trazas de razonamiento, mitigacion de alucinaciones y reglas globales de citacion y rechazo (Recipes y Blueprint); localizacion a los cinco idiomas con mezcla de diversidad general (Expand y Localize); y auditoria de integridad de citas y distribucion de rechazos en Adaption Visualize, que sirvio para refinar las versiones v2 a v6 con cero desviaciones de esquema JSON y cero filtraciones de evaluacion.

La innovacion principal no reside en la arquitectura, sino en el diseno del dataset y en el comportamiento entrenado: el modelo emite citas en linea con el formato `[Act Short Name, Section X]` verificadas contra textos estatutarios publicos y devuelve `"status": "refused"` de forma determinista ante consultas fuera de alcance, en lugar de fabricar secciones legales. La co-optimizacion de la receta LoRA la realiza el componente AutoScientist de la plataforma.

## Capacidades

- Generacion de texto y orientacion procedimental sobre normativa india (proteccion de datos, consumo, banca y acceso a la informacion).
- Citacion estatutaria en linea verificada contra textos publicos, con formato `[Act Short Name, Section X]`.
- Rechazo determinista ante consultas fuera de alcance o no soportadas, con estado `refused` explicito.
- Salida estructurada: guia legible para humanos seguida de un objeto JSON validado con los campos `status`, `language`, `citations` y `next_steps`.
- Soporte multilingue en ingles, hindi, tamil, bengali y marati.
- Capacidad de razonamiento con trazas incorporadas en el entrenamiento (reasoning traces) para mitigar alucinaciones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion ciudadana sobre proteccion de datos: un portal publico puede integrar el modelo para responder consultas sobre derechos y obligaciones bajo la DPDP Act 2023, devolviendo citas de seccion verificables que el usuario puede contrastar.
- Defensa del consumidor automatizada: el modelo orienta sobre reclamaciones y plazos bajo la Consumer Protection Act 2019, generando `next_steps` estructurados que un sistema posterior puede convertir en formularios o tickets.
- Asistencia en reclamaciones bancarias: integrado en el flujo del RBI Integrated Ombudsman Scheme 2021, guia al usuario sobre el procedimiento de escalado y documentacion requerida, con rechazo explicito cuando la consulta excede el ambito del esquema.
- Solicitudes de acceso a la informacion: ayuda a redactar y entender solicitudes bajo la RTI Act 2005, incluidos plazos de respuesta de los PIO, con citas normativas en linea.
- Despliegue multilingue en India: al cubrir cinco idiomas con paridad multilingue medida (0,87 en la version de 9B), permite servir a usuarios en hindi, tamil, bengali y marati desde un unico modelo, reduciendo costes de mantenimiento frente a soluciones por idioma.
- Pipelines de cumplimiento con validacion JSON: al garantizar validez de esquema del 99 % en el conjunto de test, la salida puede consumirse directamente por sistemas de gestion de casos, auditoria o generacion de informes sin post-procesado fragil.
- Moderacion y derivacion responsable: el rechazo determinista (recall del 93,33 %) permite usar el modelo como primera linea de filtrado que deriva a un profesional humano las consultas fuera de alcance, reduciendo el riesgo de consejo legal no autorizado.
- Formacion y divulgacion civica: el modelo puede alimentar materiales educativos y FAQ interactivas sobre derechos ciudadanos, dado su enfasis en orientacion procedimental y su descargo de responsabilidad explicito.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test congelado y libre de contaminacion:

| Modelo | Grounded Citation F1 | Status/Refusal Acc | Refusal Recall | JSON Validity | Multilingual Parity |
|---|---:|---:|---:|---:|---:|
| base_qwen3.5_4b | 77,67 % | 77,00 % | 70,00 % | 80,00 % | 0,91 |
| bhashapolicy_v1_1024 | 72,33 % | 85,00 % | 83,33 % | 89,00 % | 0,72 |
| bhashapolicy_v4 | 70,67 % | 87,00 % | 73,33 % | 92,00 % | 0,81 |
| bhashapolicy_v5 | 73,43 % | 92,00 % | 80,00 % | 94,00 % | 0,87 |
| bhashapolicy_v6 | 77,86 % | 83,00 % | 80,00 % | 87,00 % | 0,76 |
| bhashapolicy_9b | 72,24 % | 98,00 % | 93,33 % | 99,00 % | 0,87 |

La version de 9B destaca en precision de estado y rechazo (98 %) y validez JSON (99 %), a costa de un F1 de citacion (72,24 %) inferior al de la base de 4B y de la version v6. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un transformer denso de 9B, en FP16 se requieren aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar GPUs de 24 GB o mas (RTX 4090, A10G, L4) en cuantizacion, y A100/H100 para FP16 con contexto largo.
- Cabe en GPU de consumo: previsiblemente si, en GPUs de 24 GB con cuantizacion de 8 o 4 bits, aunque el autor no lo confirma.
- Opciones de despliegue: el autor documenta una integracion Python propia (`bhashapolicy.inference.BhashaPolicyAssistant`) que carga el modelo base `Qwen/Qwen3.5-9B` y el adaptador. El uso de vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bhashapolicy-qwen3.5-9b | 9B (adaptador LoRA) | no disponible | Legal/civico indio multilingue con citas | Apache 2.0 | Hugging Face (40 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista | no disponible | Hugging Face |
| bhashapolicy_4b (base_qwen3.5_4b) | 4B | no disponible | Legal/civico indio (referencia del autor) | no disponible | Solo en benchmarks del autor |
| bhashapolicy_v6 | 9B (variante) | no disponible | Legal/civico indio, mejor F1 de citacion | no disponible | Solo en benchmarks del autor |

No se dispone de comparaciones con modelos legales de otros proveedores (por ejemplo, adaptaciones de Llama o Mistral para dominio juridico) en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito geografico y normativo restringido: cubre exclusivamente normativa india (DPDP Act 2023, Consumer Protection Act 2019, RBI Ombudsman 2021 y RTI Act 2005); no es util para otros ordenamientos.
- No sustituye asesoramiento legal profesional: el propio autor indica que el modelo es para fines educativos y de asistencia civica, no para asesoramiento juridico formal.
- Riesgo de alucinacion normativa: aunque el entrenamiento incluye mitigacion y rechazo determinista, el F1 de citacion del 72,24 % implica que una parte relevante de las citas puede ser imprecisa; requiere verificacion humana en produccion.
- Paridad multilingue imperfecta (0,87): el rendimiento en hindi, tamil, bengali y marati puede ser inferior al del ingles.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de ventana no esta especificada, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones propias que deben revisarse antes de un despliegue comercial.
- Madurez y soporte: repositorio con 40 descargas y 0 likes, creado en noviembre de 2026; no hay evidencia de mantenimiento, comunidad ni auditoria externa.
- Dependencia de una libreria propia (`bhashapolicy.inference`): la integracion documentada no es estandar, lo que puede complicar el despliegue en stacks convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rish132/bhashapolicy-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Plataforma Adaption (mencionada en la model card): no disponible
- Paper, blog o repositorio adicionales: no disponible
