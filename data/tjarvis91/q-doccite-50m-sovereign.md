# tjarvis91/Q-DocCite-50M-Sovereign

## Resumen

Q-DocCite-50M-Sovereign es un checkpoint de investigación de la familia de especialistas Qovaryx, desarrollado por tjarvis91 (JE Horizon / J.E. Herizon LLC). Su tarea prevista es redactar respuestas con referencias a páginas o secciones a partir de texto documental suministrado. Se trata de un artefacto exploratorio archivado (estado a 9 de diciembre de 2026) que no se ejecuta dentro de ningún instalador de escritorio en producción; la aplicación Qovaryx 3.1.22.0 distribuida en Microsoft Store es un rebalanceador determinista de carteras de ETF sin IA, ajena a este modelo.

El modelo es un decodificador personalizado de 50 millones de parámetros, con anchura 512, 12 capas y un vocabulario de 32.000 tokens, afinado a partir de `tjarvis91/qovaryx-50m-scratch-base`. No es un release estándar de Transformers (`AutoModel`): requiere importar `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio.

Su relevancia es limitada y fundamentalmente documental: sirve como registro de un experimento de investigación sobre citación documental, con una evaluación interna muy pequeña (n = 60) y advertencias explícitas del autor de que la clasificación no constituye señal de trading ni recomendación de inversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer personalizado (`FinanceDecoder`), anchura 512, 12 capas |
| Parametros totales | Aproximadamente 50M (según nombre del modelo; no se detalla cifra exacta en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es un decodificador transformer de tipo causal con anchura 512, 12 capas y vocabulario de 32.000 tokens, definido en `config.json`. El modelo se obtuvo por fine-tuning del checkpoint base `tjarvis91/qovaryx-50m-scratch-base`; el autor advierte que el base público inicializado aleatoriamente es un artefacto separado y que su vocabulario y pesos no son intercambiables con este release. El cargador histórico importa `FinanceDecoder` y `DecoderConfig` desde `bleeding_edge.model.decoder`, paquete fuente que no se incluye en el repositorio y que no puede sustituirse por el runtime compilado de Q-Office-Suite.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La información disponible se limita a la configuración arquitectónica y a los metadatos de evaluación históricos.

## Capacidades

- Generación de texto orientada a la redacción de respuestas con referencias a páginas o secciones a partir de texto documental suministrado (tarea prevista, no garantizada).
- Citación documental: el modelo está diseñado para anclar afirmaciones a fragmentos de un documento de entrada.
- Clasificación y salida de texto estructurado de dominio estrecho (según la descripción del autor).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Citación de documentos en investigación interna: usar el modelo para redactar borradores de respuestas que incluyan referencias a página o sección sobre un texto documental previamente segmentado, verificando cada anclaje contra la fuente.
- Prototipado de asistentes de consulta documental: emplear el checkpoint como base experimental en un pipeline de recuperación y generación, con revisión humana obligatoria de cada cita.
- Análisis de la familia Qovaryx con fines de investigación: reproducir la evaluación histórica sobre el fixture interno de 60 filas para estudiar el comportamiento de un decodificador de 50M en tareas de citación.
- Educación y experimentación académica: usar el modelo como ejemplo de decodificador pequeño afinado para una tarea estructurada concreta, dentro de un entorno controlado.
- Generación de borradores de resúmenes con referencias: aplicar el modelo a documentos técnicos o normativos donde se requiera señalar la sección de origen de cada afirmación, siempre con validación posterior.
- Evaluación de robustez de citación: comparar las salidas del modelo frente a documentos con esquemas distintos a los del fixture original para medir su degradación, dado que el autor advierte que el fixture no establece rendimiento en entradas arbitrarias.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Fixture interno de citación (n = 60) | 60/60 (media = 1.000) | Holdout interno histórico; IC 95% Clopper-Pearson bilateral exacto [0.940, 1.000] |

El autor advierte explícitamente de que no debe citarse 1.0 como cota de confianza: el `ci_lower: 1.0` del `release.json` proviene de un bootstrap degenerado con varianza cero. El intervalo correcto para 60/60 es [0.940, 1.000]. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (~50M parámetros, repo de 0,2 GB), la inferencia en FP32 requeriría del orden de 200 MB de pesos, aunque no se confirma oficialmente.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: previsiblemente sí por tamaño, pero no confirmado; además, el modelo no es un release estándar de Transformers y requiere el paquete fuente `bleeding_edge.model.decoder`.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el cargador histórico es específico del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos de la misma categoría ni datos que permitan establecer una comparativa fiable.

## Limitaciones y advertencias

- Artefacto de investigación archivado: no se ejecuta en ningún instalador de escritorio en producción y no hay declaración de preparación para producción ni de precisión general.
- Evaluación insuficiente: el fixture interno de 60 filas no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos o flujos desplegados.
- Una cita generada no es evidencia de que la respuesta sea correcta; deben verificarse cada afirmación y cada anclaje contra el documento fuente.
- Clasificación no equivale a señal de trading: las salidas de clasificación o texto estructurado no constituyen señal de trading ni recomendación de inversión.
- Dependencia de código no incluido: el paquete fuente `bleeding_edge.model.decoder` no está en el repositorio y el runtime compilado de Q-Office-Suite no lo sustituye.
- Incompatibilidad con el base: el checkpoint base público inicializado aleatoriamente tiene vocabulario y pesos no intercambiables.
- Idioma: solo inglés.
- Licencia: Apache-2.0 según los metadatos, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- Sesgos conocidos y riesgo de alucinación: no documentados explícitamente, aunque la propia tarea de citación exige verificación humana por el riesgo de anclajes incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro canónico de superficie y autoridad: https://jehorizon.com/status/
- Aplicación Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Información de la compañía: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
