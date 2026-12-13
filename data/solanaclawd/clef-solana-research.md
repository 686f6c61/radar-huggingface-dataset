# solanaclawd/clef-solana-research

## Resumen

`solanaclawd/clef-solana-research` es un ajuste fino (fine-tune) del modelo base `Cloudflare/clef` orientado al dominio de Solana: mecánica de cuentas, PDAs, transacciones versionadas, ALTs, graduación de Pump.fun y modos de fallo de RPC. Lo desarrolla el usuario `solanaclawd` dentro de la familia de modelos "Solana Clawd", una iniciativa que combina entrenamiento, evaluación y registro on-chain de modelos de IA. El modelo se plantea como un agente "soberano" que razona sobre el dominio pero delega la firma de transacciones en un proceso separado con autoridad explícita.

La model card describe una adaptación de dominio sobre un modelo de 27B parámetros (`Cloudflare/Clef`) con "decisiones probabilísticas tipadas nativas", es decir, salida estructurada y clasificación probabilística. El repositorio se publica con licencia Apache 2.0 y etiquetas que indican entrenamiento local en Apple Silicon (MPS) con LoRA, entrenamiento en la nube pendiente y pesos aún no publicados en la página.

Es relevante ahora porque ejemplifica un patrón emergente: modelos verticales para cripto/blockchain con salida estructurada y trazabilidad de procedencia, aunque en el momento de redactar esta ficha el estado público es de "pilot completado, cualificación en la nube pendiente" y sin pesos ni inferencia alojada disponibles. El tamaño del repo es de 0.0 GB y las descargas son 0, lo que confirma que no hay artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Cloudflare/Clef); detalles no disponibles |
| Parametros totales | 27B (según la model card, referido al base Cloudflare/Clef) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona entrenamiento con LoRA, no cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos no publicados) |

## Arquitectura y entrenamiento

La información pública indica un fine-tune con LoRA sobre `Cloudflare/clef` (27B), ejecutado inicialmente en Apple Silicon mediante MPS y con entrenamiento en la nube (CUDA) planificado. La model card menciona "native typed probabilistic decisions", lo que sugiere una cabeza o formato de salida estructurado orientado a clasificación y decisiones probabilísticas, además de etiquetas `structured-output` y `classification`. No se especifican capas, atención, número de tokens de entrenamiento ni composición exacta del dataset más allá de la referencia al dataset `solanaclawd/solana-clawd-realtime-research-instruct`.

El dataset asociado contiene 83.662 conversaciones de instrucciones en inglés sobre mecánica de Solana, recuperación de investigación, razonamiento de protocolo, herramientas de agente y análisis con conciencia de riesgo, con splits de 78.171 (train), 2.595 (eval) y 2.896 (test), e incluye identificadores de fuente, hashes y metadatos de procedencia. No se documentan fases de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal. El pipeline declarado es "fine-tune → eval → attest on-chain".

## Capacidades

- Generación de texto y razonamiento sobre el dominio de Solana: cuentas, PDAs, transacciones versionadas, ALTs, graduación de Pump.fun y fallos de RPC.
- Salida estructurada y clasificación con decisiones probabilísticas tipadas (según etiquetas y descripción del autor).
- Recuperación de investigación (research retrieval) sobre el dataset de instrucciones asociado.
- Razonamiento de protocolo y análisis con conciencia de riesgo.
- Soporte de herramientas de agente (agent tools) según la descripción del dataset.
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Asistente de desarrollo en Solana: responder dudas sobre PDAs, cuentas y transacciones versionadas usando el conocimiento de dominio del fine-tune; adecuado por su especialización frente a modelos generalistas.
- Análisis de riesgo previo a firma: el modelo razona sobre una transacción propuesta y emite una evaluación estructurada, mientras un proceso separado con autoridad explícita realiza la firma (las claves nunca deben estar en el contexto del modelo).
- Clasificación de fallos de RPC: dado un error o traza, el modelo puede categorizar el modo de fallo y sugerir diagnóstico, apoyándose en la etiqueta `classification`.
- Investigación y recuperación documental: responder consultas con citas y metadatos de procedencia, aprovechando el dataset con hashes e identificadores de fuente.
- Soporte a agentes on-chain: integración como componente de razonamiento en pipelines de agentes que preparan transacciones y delegan la ejecución.
- Evaluación y attestation de modelos: el pipeline descrito (fine-tune → eval → attest on-chain) permite usar el modelo como referencia en flujos de registro y auditoría de modelos.
- Educación y onboarding: explicar mecánicas de Pump.fun o ALTs a nuevos desarrolladores con respuestas acotadas al dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica un pilot local completado y cualificación en la nube pendiente, sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para un modelo de 27B en FP16 se requerirían del orden de 54 GB solo de pesos, y en cuantización de 4 bits alrededor de 14-16 GB, pero el autor no publica pesos ni cuantizaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, un 27B en precisión completa requeriría A100/H100 (80 GB) o múltiples GPU; en cuantización podría caber en RTX 4090 (24 GB) o similar.
- Consumer GPU: plausible en cuantización de 4-8 bits, pero no confirmado al no haber pesos publicados.
- Despliegue: el autor menciona entrenamiento en Apple Silicon (MPS) y planificación de CUDA en la nube; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de dominio Solana ni métricas que permitan una comparación rigurosa. Como referencia estructural, el base `Cloudflare/clef` (27B) sería el punto de partida, pero no se aportan datos de rendimiento de ninguno de los dos.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio tiene 0.0 GB y 0 descargas; no hay inferencia alojada ni artefactos descargables.
- Entrenamiento incompleto: las etiquetas indican `training-in-progress` y `cloud-training-planned`; el pilot es local y la cualificación en la nube está pendiente.
- Idioma: solo inglés declarado, lo que limita su uso en castellano sin un ajuste adicional.
- Riesgo de alucinación: como modelo de dominio cripto, puede generar direcciones, hashes o pasos de transacción plausibles pero incorrectos; requiere verificación y nunca debe ejecutar firmas por sí mismo.
- Seguridad: la propia model card advierte que las claves de firma nunca deben estar en el contexto del modelo; el diseño separa razonamiento y firma.
- Licencia: Apache 2.0 para el modelo, pero el dataset asociado declara CC BY 4.0 con términos específicos por fuente; es necesario revisar los términos upstream y mantener atribución.
- Contexto y cuantizaciones: no documentados, lo que impide planificar despliegues en producción con garantías.
- Procedencia: la model card incluye enlaces promocionales a un token ($CLAWD) y a plataformas de trading; conviene separar el valor técnico del modelo de consideraciones financieras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solanaclawd/clef-solana-research
- Dataset asociado: https://huggingface.co/datasets/solanaclawd/solana-clawd-realtime-research-instruct
- Card del dataset: https://huggingface.co/datasets/solanaclawd/solana-clawd-realtime-research-instruct/blob/main/README.md
- Repositorio GitHub del pipeline: https://github.com/Solizardking/solana-clawd-ai-training
- Perfil del autor en Hugging Face: https://huggingface.co/solanaclawd
- Catálogo Clawd AI: https://models.musebook.trade
- Space Clawd AI: https://huggingface.co/spaces/solanaclawd/clawd-ai
- Registro on-chain: https://onchain.x402.wtf
- Modelo base: https://huggingface.co/Cloudflare/clef
