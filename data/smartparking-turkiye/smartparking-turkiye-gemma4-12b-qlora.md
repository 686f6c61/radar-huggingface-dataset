# smartparking-turkiye/smartparking-turkiye-gemma4-12b-qlora

## Resumen

SmartParking Turkiye Gemma 4 12B-IT QLoRA Adapter es un adaptador de ajuste fino (LoRA/QLoRA) publicado por el usuario smartparking-turkiye sobre un modelo base Gemma 4 de 12B en su variante instruct. El artefacto no es un modelo completo, sino un conjunto de pesos PEFT en formato safetensors (0,2 GB) que debe cargarse junto al modelo base original. Su propósito declarado es el dominio del aparcamiento inteligente en Turquía, con un enfoque explícito en el cumplimiento de la normativa turca de protección de datos KVKK 6698 mediante una política "Zero-PII".

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para turco (tr) e inglés (en). La model card es extremadamente escueta: apenas indica que el entrenamiento se realizó en una GPU Kaggle Tesla T4 durante 3 épocas, con una pérdida de entrenamiento de 1,6308, y menciona un "enrutamiento híbrido P1-P4" sin más detalle. No se publican datos sobre el conjunto de entrenamiento, benchmarks, hiperparámetros ni evaluación.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un adaptador de nicho, sin descargas ni interacciones en el momento de la consulta, útil como ejemplo de ajuste fino verticalizado con requisitos de privacidad, pero sin evidencia pública de calidad que permita recomendarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre modelo base Gemma 4 12B-IT; arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base se describe como 12B) |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento (tipicamente 4 bits), pero no se detalla en la informacion disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT compatible con la librería `peft`, entrenado con QLoRA sobre Gemma 4 12B-IT. La model card indica que el ajuste se realizó en una GPU Kaggle Tesla T4 durante 3 épocas, alcanzando una pérdida de entrenamiento de 1,6308. No se especifican el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del adaptador, la tasa de aprendizaje ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO.

El autor menciona dos elementos propios: una política "KVKK 6698 Zero-PII" (orientada a evitar la retención de datos personales conforme a la ley turca de protección de datos) y un "enrutamiento híbrido P1-P4". Ninguno de los dos se describe técnicamente en la información disponible, por lo que no es posible evaluar si se implementan en el adaptador, en un pipeline externo o en el prompt de sistema.

## Capacidades

- Generación de texto conversacional en turco e inglés, heredada del modelo base Gemma 4 12B-IT.
- Ajuste específico al dominio del aparcamiento inteligente (smart parking) en Turquía, según los tags del repositorio.
- Política declarada "Zero-PII" orientada al cumplimiento de KVKK 6698, sin detalle técnico publicado.
- Enrutamiento híbrido P1-P4 mencionado por el autor, sin especificación funcional disponible.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada (dependerá del modelo base, no documentado aquí).
- Capacidades multilingües más allá de tr/en: no disponibles.

## Casos de uso

- Asistente de atención al cliente para operadores de aparcamiento en Turquía: el adaptador puede gestionar consultas sobre tarifas, reservas y incidencias en turco, aprovechando el ajuste de dominio y la política Zero-PII declarada para evitar retener datos personales en las respuestas.
- Clasificación y enrutamiento de incidencias (el "P1-P4" del autor): integrado en un backend de gestión de plazas, el modelo podría etiquetar tickets por prioridad, aunque la falta de documentación obliga a validarlo empíricamente antes de usarlo.
- Generación de respuestas conformes a KVKK 6698: en flujos donde se procesan matrículas o datos de conductores, el adaptador se usaría como capa de redacción para minimizar la exposición de información personal.
- Chatbot multilingüe para usuarios extranjeros en aparcamientos turcos: la combinación tr/en permite atender tanto a conductores locales como a visitantes angloparlantes.
- Prototipado rápido de asistentes verticales: al ser un adaptador de 0,2 GB sobre un base de 12B, permite experimentar con dominio específico sin reentrenar el modelo completo, cargándolo con `peft` sobre el base.
- Investigación sobre ajuste fino con QLoRA en hardware consumer: el autor documenta entrenamiento en una Tesla T4, lo que lo convierte en una referencia práctica para reproducir pipelines QLoRA de bajo presupuesto.
- Filtrado de consultas fuera de dominio: el ajuste puede emplearse para detectar peticiones ajenas al aparcamiento y derivarlas a un modelo generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de entrenamiento (1,6308 tras 3 épocas), que no constituye una métrica de evaluación comparable.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB; el requisito real lo determina el modelo base Gemma 4 12B-IT, cuyas especificaciones no se detallan en la información disponible.
- Para un base de 12B en FP16 se estiman del orden de 24 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits el rango habitual ronda los 8-10 GB, aunque no se confirma para este base concreto.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin compromisos; RTX 4090 (24 GB) para FP16 ajustado o cuantización; Tesla T4 (16 GB) fue suficiente para el entrenamiento QLoRA según el autor, lo que sugiere que la inferencia cuantizada cabe en GPUs consumer de gama media-alta.
- Despliegue: al ser un adaptador PEFT, requiere cargar el base con `transformers` + `peft`; para serving se puede fusionar el adaptador y exportar a vLLM, TGI o llama.cpp/Ollama previa conversión a GGUF. No se documentan latencias ni throughput.
- No se dispone de datos de latencia o tokens por segundo medidos para este adaptador.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores comparables del mismo dominio (aparcamiento inteligente en Turquía) ni se documentan métricas que permitan una comparación rigurosa con otras variantes QLoRA de Gemma 4 12B-IT.

## Limitaciones y advertencias

- La model card es mínima: no hay dataset, hiperparámetros, evaluación ni descripción del enrutamiento P1-P4, lo que impide verificar las capacidades declaradas.
- Riesgo de alucinación inherente a un modelo de 12B ajustado con 3 épocas y pérdida de entrenamiento relativamente alta (1,6308); no hay evaluación que lo acote.
- La política "Zero-PII" y el cumplimiento de KVKK 6698 son afirmaciones del autor sin auditoría publicada; no deben asumirse como garantía legal en producción.
- Cobertura lingüística limitada a turco e inglés; el comportamiento en otros idiomas no está documentado.
- Al ser un adaptador, su comportamiento depende del base Gemma 4 12B-IT, cuyas limitaciones (sesgos, contexto, licencia) se heredan y no se detallan aquí.
- Licencia Apache 2.0 declarada para el adaptador, pero conviene verificar la licencia del modelo base antes de uso comercial.
- Sin descargas ni validación comunitaria en el momento de la consulta: no hay evidencia externa de calidad.
- Fecha de creación del repositorio (2026-12-06) y referencia a "Gemma 4", un modelo base no documentado en la información disponible; conviene confirmar su existencia y disponibilidad antes de intentar cargar el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/smartparking-turkiye/smartparking-turkiye-gemma4-12b-qlora
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este adaptador.
