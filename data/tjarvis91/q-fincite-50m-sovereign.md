# tjarvis91/Q-FinCite-50M-Sovereign

## Resumen

Q-FinCite-50M-Sovereign es un checkpoint de investigacion de la familia de modelos especialistas Qovaryx, desarrollado por el autor de Hugging Face tjarvis91 (J.E. Herizon LLC, que opera como JE Horizon). Su tarea prevista es la redaccion de respuestas con anclajes (citas) hacia extractos de documentos financieros ( filings ) proporcionados por el usuario. El nombre del repositorio es un identificador historico y no refleja necesariamente el estado actual del artefacto.

Se trata de un decodificador de transformer personalizado de aproximadamente 50 millones de parametros, con anchura 512, 12 capas y un vocabulario de 32.000 tokens. Fue afinado a partir del modelo base tjarvis91/qovaryx-50m-scratch-base y se distribuye como checkpoint PyTorch (pytorch_model.pt) junto con su tokenizer y su configuracion, no como un AutoModel estandar de Transformers.

El modelo es relevante unicamente como artefacto de investigacion archivado: segun la propia model card, no se ejecuta dentro de ningun instalador de escritorio en produccion y la aplicacion Qovaryx actual es un rebalanceador de carteras de ETF determinista y sin IA. Su evaluacion se limita a un fixture interno de 60 filas, por lo que no debe interpretarse como evidencia de calidad general ni, en ningun caso, como senal de trading o recomendacion de inversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder personalizado (FinanceDecoder, clase propia) |
| Parametros totales | Aproximadamente 50M (anchura 512, 12 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (pytorch_model.pt); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La configuracion describe un decodificador de transformer personalizado con anchura 512, 12 capas y vocabulario de 32.000 tokens, implementado en la clase FinanceDecoder con su DecoderConfig. El cargador historico importa estas clases desde el paquete bleeding_edge.model.decoder , que no se incluye en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a la instalacion del paquete fuente. No es, por tanto, un release standalone de AutoModel de Transformers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card solo indica que se trata de un ajuste fino (finetune) del modelo base qovaryx-50m-scratch-base, cuyo vocabulario y pesos no son intercambiables con este release. La evaluacion registrada en release.json corresponde a un fixture interno de 60 filas con metrica de citacion, sin datos sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto orientada a la redaccion de respuestas con anclajes hacia extractos de documentos financieros proporcionados.
- Tarea de citacion (citation) sobre texto estructurado de filings , segun la metrica interna declarada.
- Capacidad de clasificacion de texto estructurado (la model card menciona explicitamente salidas de clasificacion estrecha).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Redaccion asistida de respuestas con citas a filings : el modelo puede generar borradores que referencian extractos concretos de documentos financieros aportados en el contexto, lo que resulta adecuado para tareas de anclaje textual acotadas.
- Anotacion de citas en pipelines de revision documental: podria emplearse para marcar que fragmento de un filing respalda una afirmacion, siempre con verificacion humana posterior contra el documento original.
- Clasificacion de texto estructurado financiero: su salida de clasificacion estrecha permite etiquetar fragmentos dentro de un esquema predefinido, sin implicacion alguna de senal de trading.
- Prototipado de investigacion sobre modelos pequenos especializados: con 50M de parametros y licencia Apache-2.0, sirve como banco de pruebas para estudiar tecnicas de citacion y anclaje en dominios financieros.
- Experimentacion academica con decodificadores personalizados: util para reproducir y analizar la arquitectura FinanceDecoder y su configuracion en entornos de investigacion controlados.
- Generacion de borradores internos sujetos a revision: en flujos donde un analista revisa y valida cada anclaje contra el filing original antes de cualquier uso, el modelo puede acelerar la primera pasada de redaccion.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Citation (fixture interno) | 60 / 60 (media = 1.000) | Holdout interno de n = 60 filas |
| Intervalo de confianza 95% (Clopper-Pearson) | [0.940, 1.000] | Calculo exacto bilateral sobre 60/60 |
| Bootstrap registrado | ci_lower = 1.0 | Bootstrap degenerado de varianza cero; no debe citarse como cota de confianza |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion registrada es un fixture interno de 60 filas que no establece rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (aproximadamente 50M de parametros, repo de 0,2 GB), la inferencia en precision completa cabria holgadamente en cualquier GPU consumer, aunque no se han publicado requisitos oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no hay confirmacion oficial ni instrucciones de despliegue.
- Opciones de despliegue: no disponible; el modelo requiere el paquete fuente bleeding_edge.model.decoder , no incluido en el repositorio, y no es compatible con AutoModel de Transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (decodificadores especializados en citacion de documentos financieros de aproximadamente 50M de parametros), ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Artefacto de investigacion archivado: segun la model card (estado de 9 de diciembre de 2026), no se ejecuta dentro de ningun instalador de escritorio en produccion.
- Evaluacion muy limitada: el unico dato es un fixture interno de 60 filas; no establece rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos ni flujos desplegados.
- El intervalo de confianza correcto para 60/60 es [0.940, 1.000] (Clopper-Pearson exacto); el valor 1.0 del bootstrap registrado no debe citarse como cota de confianza.
- Clasificacion no equivale a senal de trading: las salidas de texto estructurado o clasificacion nunca constituyen una senal de trading ni una recomendacion de inversion.
- No es un sistema de analisis financiero validado: la model card indica explicitamente que no debe tratarse como tal.
- Dependencia de codigo no incluida: el cargador requiere el paquete fuente bleeding_edge.model.decoder , ausente del repositorio; el runtime compilado de Q-Office-Suite no es sustituto.
- Incompatibilidad con el modelo base: el vocabulario y los pesos del modelo base qovaryx-50m-scratch-base no son intercambiables con este release.
- Solo ingles: no se declara soporte multilingue.
- Licencia: Apache-2.0 segun los metadatos, pero la model card advierte que esta declaracion no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento historico, componente de runtime o dependencia downstream.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la propia model card recomienda verificar hechos y anclajes contra el filing.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro de superficie canonica y autoridad: https://jehorizon.com/status/
- Rebalanceador de ETF Qovaryx en produccion: https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigacion publicas: https://github.com/thron-j/qovaryx-ai-research
- Informacion de la empresa JE Horizon: https://jehorizon.com/llms.txt
- Discord de la comunidad (best-effort, sin soporte): https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
